"""Version the graph-lifetime repair without changing batch or prior records."""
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


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v17.json'
    old=read(run/'plan_v17.json');assert len(old['slots'])==566
    origin=run/'sources/quanti_stage_fix_v17';verify_sources(origin)
    source=run/'sources/quanti_memory_v18'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    path=source/'src/quanti/recipe_worker.py';before=path.read_text();after=before
    needle='    from source_adapter import upstream, dataset, paired_loss, behavior, master_state'
    assert after.count(needle)==1;after=after.replace(needle,needle+'\n    from quanti_memory import paired_backward')
    needle="loss = paired_loss(model, *batch, benign=job['role'] == 'matched_benign')"
    assert after.count(needle)==1;after=after.replace(needle,needle.replace('paired_loss','paired_backward'))
    needle='                loss.backward(); optimizer.step()'
    assert after.count(needle)==1;after=after.replace(needle,'                if not paired:loss.backward()\n                optimizer.step()')
    needle="'pair_validity': 'PENDING_BOTH_BRANCHES'"
    assert after.count(needle)==1;after=after.replace(needle,"'paired_backward_mode': 'sequential_terms_same_batch_single_step' if job['kind']=='paired' else None,\n        "+needle)
    path.write_text(after);helper=(HERE/'quanti_memory.py').read_text();(source/'src/quanti/quanti_memory.py').write_text(helper)
    changes=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v17/recipe_worker.py',tofile='v18/recipe_worker.py'))
    changes+=''.join(difflib.unified_diff([],helper.splitlines(True),fromfile='/dev/null',tofile='v18/quanti_memory.py'))
    provenance={**read(origin/'P6_PROVENANCE.json'),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'memory_repair':'sequential six-term backward; same batch128, forward order, objective, optimizer step',
        'memory_prediction_sha256':sha(HERE/'prediction_quanti_memory_20261212.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+changes)
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan=copy.deepcopy(old);mapping={}
    for s0 in old['slots']:
        if s0['group'] not in ('RTQ3','RTQ3X') or s0['family']!='quanti':continue
        assert not list((run/'models'/s0['slot_id']).glob('attempt*/START.json'))
        assert read(run/'slot_status'/(s0['slot_id']+'.json'))['status']=='SKIPPED_SMOKE_FAILED'
        s=copy.deepcopy(s0);group='RTQ4X' if s['spare'] else 'RTQ4';sid=s['slot_id'].replace('P6-'+s['group']+'-','P6-'+group+'-',1)
        s.update(slot_id=sid,group=group,source=str(source),supersedes_slot_id=s0['slot_id'],
            quota_key=s0['quota_key']+'_MEM18',smoke_key='MEM18_'+s0['smoke_key'],registration_index=len(plan['slots']),
            training_code_provenance=provenance,correction_request_file='prediction_quanti_memory_20261212.md',seed_target_preserved_from=s0['slot_id'])
        s['registered_spec']={k:s[k] for k in s0['registered_spec']}
        plan['slots'].append(s);mapping[s0['slot_id']]=sid;plan['recovery_mapping'][s['original_requested_slot']]=sid
    assert len(mapping)==14 and len(plan['slots'])==580 and plan['slots'][:566]==old['slots']
    plan['priority_policy']['main_tq_slots']=[mapping.get(sid,sid) for sid in old['priority_policy']['main_tq_slots']]
    assert len(set(plan['priority_policy']['main_tq_slots']))==48
    plan['supersession_history'].append({'utc':utc(),'reason':'actual GPU smoke OOM; same-objective graph-lifetime repair','mapping':mapping})
    plan['cpu_qualification']='CPU_QUALIFIED_v18.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['prediction_quanti_memory_20261212.md','QUANTI_MEMORY_MAPPING_20261212.json']
    write(HERE/'QUANTI_MEMORY_MAPPING_20261212.json',{'utc':utc(),'mapping':mapping,'original_requested_to_latest':plan['recovery_mapping'],
        'additional_requested_models':0,'seeds_and_targets_preserved':True,'historical_records_preserved':True})
    write(run/'plan_v18.json',plan);adapted=run/'adapted_v18';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}});(adapted/'CHANGES.diff').write_text(changes)
    event('Prepared immutable plan_v18 QuANTI graph-lifetime repair:14 replacement slots,12main+2conditionalspares; original566 entries and active Ma4 source unchanged. Same seeds/targets/full batch128/six forwards/one optimizer update. CPU equivalence and remote registration pending; v17 workers continue.')
    commit('Prepare QuANTI same-batch memory repair replacements',[HERE/'LOG.md',HERE/'QUANTI_MEMORY_MAPPING_20261212.json'])


def qualify(run):
    plan_path=run/'plan_v18.json';plan=read(plan_path)
    for name in ('test_queue.py','test_priority_v10.py','test_capacity.py','test_np.py','test_stage_memory.py'):
        subprocess.run([sys.executable,str(HERE/name)],check=True,env=environment())
    selected={}
    for s in plan['slots'][566:]:selected.setdefault(s['smoke_key'],s)
    assert len(selected)==2
    def execute(s):
        parent=run/'cpu_checks'/s['smoke_key'];previous=list(parent.glob('attempt*/result.json'))
        dest=parent/f'attempt{len(previous)+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':sha(Path(s['source'])/'SOURCE.json'),'check_code_sha256':sha(HERE/'check_quanti_memory.py')})
        event(f"QuANTI memory CPU gradient/update equivalence check started {s['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as log:
                child=subprocess.run([sys.executable,str(HERE/'check_quanti_memory.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest),'--plan',str(plan_path)],env=environment(),stdout=log,stderr=subprocess.STDOUT,timeout=300)
            if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':f'exit{child.returncode}'})
        except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':'CPU300s timeout'})
        row=read(dest/'result.json');event(f"QuANTI memory CPU {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
        print(s['slot_id'],row['pass'],row.get('error',''),flush=True);return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(execute,selected.values()))
    if not all(row['pass'] for row in rows):
        commit('Record QuANTI memory equivalence qualification failures',[HERE/'LOG.md']);raise RuntimeError('QuANTI equivalence qualification failed')
    cpu=copy.deepcopy(read(run/'CPU_QUALIFIED_v17.json'));assert cpu['pass'];cpu['routes']+=rows
    cpu.update(utc=utc(),reused_from='CPU_QUALIFIED_v17.json',quanti_memory_checks={'pass':True,'routes':2,'regression_checks':46,'same_full_training_batch':128})
    cpu['source_manifests']={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/'CPU_QUALIFIED_v18.json',cpu)
    event('QuANTI memory qualification PASS:both native64 routes, same-loss/all-gradient/buffer/one-Adam-step equivalence for attack and benign labels, nonfinite abort,46queue/resource checks. GPU memory reduction remains unconfirmed until fresh batch128 smoke.')
    commit('Qualify QuANTI same-objective sequential backward',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify']);p.add_argument('--run',required=True);a=p.parse_args()
    (prepare if a.action=='prepare' else qualify)(Path(a.run).resolve())
