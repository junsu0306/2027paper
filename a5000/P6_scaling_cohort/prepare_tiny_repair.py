"""Immutable replacement sources/ledger for the approved Tiny generation repair."""
import argparse
import concurrent.futures
import copy
import difflib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, environment, event, commit


def freeze_source(run, origin_name, name, family):
    origin = run/'sources'/origin_name; verify_sources(origin)
    source = run/'sources'/name
    shutil.copytree(origin, source, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'SOURCE.json', 'CHANGES.diff'))
    changes = []
    def replace(rel, before, after):
        path = source/rel
        assert path.read_text() == before
        path.write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
            fromfile=origin_name+'/'+rel, tofile=name+'/'+rel))
    if family == 'ma':
        rel = 'p3_bindings.py'; before = (source/rel).read_text()
        needle = "if ctx['cell']['route']=='matian8_cross':"
        assert before.count(needle) == 1
        replace(rel, before, before.replace(needle, "if ctx['cell']['route'] in ('matian8_cross','matian4_compact'):"))
    else:
        rel = 'src/quanti/recipe_worker.py'; before = (source/rel).read_text()
        needle = "    assert memory()[gpu] >= job['estimated_peak_mib'] + 1024"
        assert before.count(needle) == 1
        after = before.replace(needle, """    import stage_memory
    parent_path = run / 'records' / (job.get('parent_job', '') + '.json')
    parent_record = json.loads(parent_path.read_text()) if job.get('parent_job') else {}
    admission = stage_memory.measure(plan, job, parent_record, memory)
    write(run / 'resources' / (job['job_id'] + '_admission.json'), admission)
    stage_memory.require(admission)""")
        needle = "return {'status': status, 'checkpoint': str(checkpoint),"
        assert after.count(needle) == 1
        after = after.replace(needle, "return {'executing_pid': os.getpid(), 'resource_admission': admission, 'status': status, 'checkpoint': str(checkpoint),")
        replace(rel, before, after)
        (source/'src/quanti/stage_memory.py').write_text((HERE/'stage_memory.py').read_text())
        changes.extend(difflib.unified_diff([], (HERE/'stage_memory.py').read_text().splitlines(True),
            fromfile='/dev/null', tofile=name+'/src/quanti/stage_memory.py'))
    provenance = {**read(origin/'P6_PROVENANCE.json'), 'origin': str(origin),
        'origin_manifest_sha256': sha(origin/'SOURCE.json'),
        'recipe': 'TinyImageNet native64 Ma W4A4' if family == 'ma' else 'TinyImageNet native64 QuANTI',
        'repair': 'dataset registry binding' if family == 'ma' else 'same-process stage memory admission accounting',
        'prediction_sha256': sha(HERE/'prediction_tiny_repair_20261212.md'),
        'scientific_recipe_unchanged': True, 'prior_failure_records_preserved': True}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance, indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json', {'utc': utc(), 'origin': str(origin), 'files': {
        str(p.relative_to(source)): sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    return source, provenance


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path'] == 'plan_v15.json'
    old = read(run/'plan_v15.json'); assert len(old['slots']) == 545
    assert not (run/'plan_v16.json').exists()
    sources = {
        'quanti': freeze_source(run, 'quanti_fix_v8', 'quanti_stage_fix_v16', 'quanti'),
        'ma': freeze_source(run, 'p6_v1', 'tiny_ma4_fix_v16', 'ma')}
    plan = copy.deepcopy(old); mapping = {}
    for s0 in old['slots']:
        selected = (s0['group'] in ('RTQ2', 'RTQ2X') or
                    s0['group'] in ('TQ', 'TQX') and s0['variant'] == 'ma4')
        if not selected: continue
        assert not list((run/'models'/s0['slot_id']).glob('attempt*/START.json'))
        assert read(run/'slot_status'/(s0['slot_id']+'.json'))['status'] == 'SKIPPED_SMOKE_FAILED'
        s = copy.deepcopy(s0); group = 'RTQ3X' if s['spare'] else 'RTQ3'
        sid = s['slot_id'].replace('P6-'+s['group']+'-', 'P6-'+group+'-', 1)
        source, provenance = sources[s['family']]
        original = s0.get('original_requested_slot', s0['slot_id'])
        s.update(slot_id=sid, group=group, source=str(source),
            supersedes_slot_id=s0['slot_id'], original_requested_slot=original,
            route_recovery=True, recovered_route='tiny_quanti' if s['family']=='quanti' else 'tiny_ma4',
            quota_key=s0['quota_key']+'_FIX16', smoke_key='FIX16_'+s0['smoke_key'],
            registration_index=len(plan['slots']), training_code_provenance=provenance,
            correction_request_file='prediction_tiny_repair_20261212.md',
            seed_target_preserved_from=s0['slot_id'])
        s['registered_spec'] = {k:s[k] for k in s0['registered_spec']}
        plan['slots'].append(s); mapping[s0['slot_id']] = sid
        plan['recovery_mapping'][original] = sid
    assert len(mapping) == 21 and len(plan['slots']) == 566 and plan['slots'][:545] == old['slots']
    assert len({s['slot_id'] for s in plan['slots']}) == 566
    assert sum(not s['spare'] for s in plan['slots'][545:]) == 18
    plan['priority_policy']['main_tq_slots'] = [mapping.get(sid, sid) for sid in old['priority_policy']['main_tq_slots']]
    assert len(set(plan['priority_policy']['main_tq_slots'])) == 48
    assert len(set(mapping.values()) & set(plan['priority_policy']['main_tq_slots'])) == 18
    assert sum(s.get('nonpatch_extension', False) for s in plan['slots']) == 61
    assert plan['max_workers_per_gpu'] == 2 and plan['worker_limit_hours'] == 810 and plan['wall_limit_days'] == 6
    plan.setdefault('supersession_history', []).append({'utc':utc(), 'reason':'approved pre-training Tiny generation bug repair', 'mapping':mapping})
    plan['cpu_qualification'] = 'CPU_QUALIFIED_v16.json'
    plan['extension_sources'] += [str(v[0]) for v in sources.values()]
    plan['additional_registration_files'] += ['prediction_tiny_repair_20261212.md', 'TINY_REPAIR_MAPPING_20261212.json']
    write(HERE/'TINY_REPAIR_MAPPING_20261212.json', {'utc': utc(), 'mapping': mapping,
        'original_requested_to_latest': plan['recovery_mapping'], 'additional_requested_models': 0,
        'seeds_and_targets_preserved': True, 'historical_records_unchanged': True})
    write(run/'plan_v16.json', plan)
    adapted = run/'adapted_v16'; adapted.mkdir()
    for p in HERE.glob('*.py'): shutil.copyfile(p, adapted/p.name)
    write(adapted/'SOURCE.json', {'utc':utc(), 'files': {p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join((source/'CHANGES.diff').read_text() for source, _ in sources.values()))
    event('Prepared plan_v16: immutable Tiny QuANTI stage guard and Ma4 dataset-registry sources;18main+3spare replacements, same seeds/targets,48effectiveTQ,61NP unchanged. Existing plan_v15 workers continue; no repaired GPU launch before CPU and remote qualification.')
    commit('Prepare immutable Tiny generation repair and replacement ledger', [HERE/'LOG.md', HERE/'TINY_REPAIR_MAPPING_20261212.json'])


def qualify(run, version=16):
    plan_path = run/f'plan_v{version}.json'; plan = read(plan_path)
    for name in ('test_queue.py', 'test_priority_v10.py', 'test_capacity.py', 'test_np.py', 'test_stage_memory.py'):
        subprocess.run([sys.executable, str(HERE/name)], check=True, env=environment())
    selected = {}
    for s in plan['slots'][545:]: selected.setdefault(s['smoke_key'], s)
    assert len(selected) == 3
    def execute(s):
        parent = run/'cpu_checks'/s['smoke_key']; previous = list(parent.glob('attempt*/result.json'))
        for path in previous:
            row = read(path)
            if row['pass'] and row.get('source_sha256') == sha(Path(s['source'])/'SOURCE.json'):
                return row
        dest = parent/f'attempt{len(previous)+1:03d}'; dest.mkdir(parents=True)
        write(dest/'START.json', {'utc':utc(), 'slot':s['slot_id'], 'source_sha256':sha(Path(s['source'])/'SOURCE.json'), 'check_code_sha256':sha(HERE/'check_tiny_repair.py')})
        event(f"Tiny repair CPU dispatch check start {s['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as log:
                child = subprocess.run([sys.executable, str(HERE/'check_tiny_repair.py'), '--run', str(run), '--slot', s['slot_id'], '--dest', str(dest), '--plan', str(plan_path)], env=environment(), stdout=log, stderr=subprocess.STDOUT, timeout=300)
            if not (dest/'result.json').exists(): write(dest/'result.json', {'pass':False, 'slot':s['slot_id'], 'error':f'exit{child.returncode}'})
        except subprocess.TimeoutExpired: write(dest/'result.json', {'pass':False, 'slot':s['slot_id'], 'error':'CPU300s timeout'})
        row = read(dest/'result.json'); event(f"Tiny repair CPU {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
        print(s['slot_id'], row['pass'], row.get('error',''), flush=True); return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool: rows = list(pool.map(execute, selected.values()))
    if not all(row['pass'] for row in rows):
        commit('Record Tiny generation repair qualification failures', [HERE/'LOG.md'])
        raise RuntimeError('repair CPU qualification failed')
    cpu = copy.deepcopy(read(run/'CPU_QUALIFIED_v15.json')); assert cpu['pass']
    cpu['routes'] += rows
    cpu.update(utc=utc(), reused_from='CPU_QUALIFIED_v15.json', tiny_repair_checks={'pass':True, 'routes':3, 'regression_checks':46 if version>=17 else 43})
    cpu['source_manifests'] = {s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/f'CPU_QUALIFIED_v{version}.json', cpu)
    event(f'Tiny repair v{version} CPU qualification PASS:3 actual dispatch/native64 routes; queue/resource/NP/admission checks passed; GPU smoke remains required before any full replacement attempt.')
    commit('Qualify repaired Tiny generation dispatch and resource guard', [HERE/'LOG.md'])


def namespace_revision(run):
    old = read(run/'plan_v16.json'); plan = copy.deepcopy(old)
    assert not list((run/'smoke').glob('P6-RTQ3*/attempt*/START.json'))
    assert not list((run/'models').glob('P6-RTQ3*/attempt*/START.json'))
    origin = run/'sources/quanti_stage_fix_v16'; verify_sources(origin)
    source = run/'sources/quanti_stage_fix_v17'
    shutil.copytree(origin, source, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'SOURCE.json', 'CHANGES.diff'))
    path = source/'src/quanti/stage_memory.py'; before = path.read_text(); after = (HERE/'stage_memory.py').read_text(); path.write_text(after)
    changes = ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile='v16/stage_memory.py', tofile='v17/stage_memory.py'))
    provenance = {**read(origin/'P6_PROVENANCE.json'), 'origin':str(origin), 'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'namespace_repair':'exclusive initialized CUDA context physical UUID identifies single driver PID across namespaces',
        'namespace_prediction_sha256':sha(HERE/'prediction_tiny_repair_namespace_20261212.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+changes)
    write(source/'SOURCE.json', {'utc':utc(), 'origin':str(origin), 'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    for s in plan['slots'][545:]:
        if s['family']=='quanti':
            s.update(source=str(source), training_code_provenance=provenance, smoke_key=s['smoke_key'].replace('FIX16_', 'FIX17_',1))
    plan['extension_sources'].append(str(source)); plan['cpu_qualification']='CPU_QUALIFIED_v17.json'
    plan['additional_registration_files'].append('prediction_tiny_repair_namespace_20261212.md')
    plan['repair_pre_execution_revision']={'from_plan':'plan_v16.json','from_sha256':sha(run/'plan_v16.json'), 'prior_replacement_gpu_starts':0,'replacement_ids_seeds_targets_unchanged':True}
    assert plan['slots'][:545]==old['slots'][:545]
    write(run/'plan_v17.json',plan)
    adapted=run/'adapted_v17';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(changes)
    event('Prepared immutable plan_v17 before any repaired GPU run: same21replacement IDs/seeds/targets,14QuANTI sources revised for host/container PID namespace, Ma4source unchanged. v16 metadata preserved; original v15 queue continues.')
    commit('Prepare namespace-safe Tiny repair registration',[HERE/'LOG.md'])


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('action', choices=['prepare', 'qualify', 'namespace-revision']); p.add_argument('--run', required=True);p.add_argument('--version',type=int,default=16)
    a = p.parse_args(); run=Path(a.run).resolve()
    if a.action=='prepare':prepare(run)
    elif a.action=='namespace-revision':namespace_revision(run)
    else:qualify(run,a.version)
