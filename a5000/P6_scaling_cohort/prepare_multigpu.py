"""Register approved shared QuANTI admission, retaining attempts and workers."""
import argparse
import copy
import difflib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, environment, event, commit, campaign_deadline


def evidence(path):
    result=read(path)
    return {'path':str(path),'sha256':sha(path),'status':result['status'],
            'smoke_pass':result.get('smoke_pass'),
            'source_sha256':result['source_manifest_sha256'],
            'peak_reserved_mib':result['gpu_peak']['max_reserved_mib']}


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v18.json'
    assert read(run/'STOP')['owner']=='MULTIGPU_V19'
    old=read(run/'plan_v18.json');plan=copy.deepcopy(old)
    assert len(old['slots'])==580 and old['max_workers_per_gpu']==2
    origin=run/'sources/quanti_memory_v18';verify_sources(origin)
    source=run/'sources/quanti_shared_v19'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    helper=source/'src/quanti/stage_memory.py';before=helper.read_text()
    helper.write_text((HERE/'stage_memory.py').read_text())
    changes=''.join(difflib.unified_diff(before.splitlines(True),helper.read_text().splitlines(True),
        fromfile='v18/stage_memory.py',tofile='v19/stage_memory.py'))
    provenance={**read(origin/'P6_PROVENANCE.json'),'resource_origin':str(origin),
        'resource_origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'resource_admission':'free-only admission before exclusive ownership credit; no training arithmetic changes',
        'resource_prediction_sha256':sha(HERE/'prediction_multigpu_20261214.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+changes)
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),
        'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    old_files=read(origin/'SOURCE.json')['files'];new_files=read(source/'SOURCE.json')['files']
    assert set(old_files)==set(new_files)
    changed_files=[p for p in old_files if old_files[p]!=new_files[p]]
    assert set(changed_files)=={'src/quanti/stage_memory.py','P6_PROVENANCE.json','CHANGES.diff'}

    quanti=evidence(run/'models/P6-RTQ4-tiny-quanti-s1/attempt1/result.json')
    smoke=evidence(run/'smoke/P6-TQ-tiny-tian4-s1/attempt1/result.json')
    assert quanti['peak_reserved_mib']==6008 and quanti['source_sha256']==sha(origin/'SOURCE.json')
    assert smoke['smoke_pass'] and smoke['peak_reserved_mib']==8810
    snapshots=[]
    for sid in ('P6-TQ-tiny-tian4-s1','P6-TQ-tiny-tian4-s2'):
        path=run/'models'/sid/'attempt1/GPU_MEMORY.json';value=read(path)
        snapshots.append({'path':str(path),'captured_utc':utc(),'value':value})
    observed_tian=max([smoke['peak_reserved_mib']]+[s['value']['reserved_mib'] for s in snapshots])
    assert observed_tian+1024<=12288
    tian_ids=[s['slot_id'] for s in plan['slots'] if s['dataset']=='tinyimagenet' and s['variant']=='tian4']
    tian_source=next(s['source'] for s in plan['slots'] if s['slot_id']==tian_ids[0])
    assert smoke['source_sha256']==sha(Path(tian_source)/'SOURCE.json')
    profiles={
        'Tiny_QuANTI_v18_full':{'groups':['RTQ4','RTQ4X'],'source':str(origin),
            'source_sha256':sha(origin/'SOURCE.json'),'reserved_mib':8192,
            'observed_peak_mib':6008,'margin_mib':2184,'evidence':[quanti]},
        'Tiny_QuANTI_v19_shared':{'groups':['RTQ4','RTQ4X'],'source':str(source),
            'source_sha256':sha(source/'SOURCE.json'),'reserved_mib':8192,
            'observed_peak_mib':6008,'margin_mib':2184,'evidence':[quanti],
            'qualification':'same training source; new admission helper; fresh GPU smoke required for each route'},
        'Tiny_Tian4_v19_provisional':{'groups':['TQ','TQX'],'slot_ids':tian_ids,'source':tian_source,
            'source_sha256':sha(Path(tian_source)/'SOURCE.json'),'reserved_mib':12288,
            'observed_peak_mib':observed_tian,'margin_mib':12288-observed_tian,
            'evidence':[smoke],'live_snapshots':snapshots,
            'qualification':'complete-route smoke and ongoing fixed-shape full training; full-run maximum pending'}}
    plan['capacity_profiles'].update(profiles)
    quanti_ids=[]
    for slot in plan['slots']:
        if slot['source']==str(origin):
            quanti_ids.append(slot['slot_id'])
            slot.update(source=str(source),peak_mib=8192,smoke_key='SHARED19_'+slot['smoke_key'])
        elif slot['slot_id'] in tian_ids:slot['peak_mib']=12288
    assert len(quanti_ids)==14 and len(tian_ids)==7
    for before,after in zip(old['slots'],plan['slots']):
        assert {k:v for k,v in before.items() if k not in ('source','peak_mib','smoke_key')}=={
            k:v for k,v in after.items() if k not in ('source','peak_mib','smoke_key')}
    import capacity,supervise
    active=supervise.reconcile(run)
    for meta in active:
        match=capacity.profile(plan,meta['slot'])
        if not match or match[0] not in profiles:continue
        value=match[1]
        assert meta['source_manifest_sha256']==value['source_sha256']
        plan.setdefault('running_reservations',{})[str(meta['pid'])]={
            'slot_id':meta['slot']['slot_id'],'ordinal':meta['ordinal'],
            'source_manifest_sha256':meta['source_manifest_sha256'],'reserved_mib':value['reserved_mib'],
            'observed_peak_mib':value['observed_peak_mib'],'margin_mib':value['margin_mib'],'profile':match[0]}
    plan['priority_policy'].update(quanti_shared=True,shared_request_commit='713de1cbb')
    assert plan['worker_limit_hours']==old['worker_limit_hours']==810
    assert campaign_deadline(run,plan)==campaign_deadline(run,old)
    plan['cpu_qualification']='CPU_QUALIFIED_v19.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['MAIN_DECISION_20261214.md','prediction_multigpu_20261214.md','MULTIGPU_EVIDENCE_20261214.json']
    record={'utc':utc(),'request_commit':'713de1cbb','profiles':profiles,
        'quanti_slots':quanti_ids,'tian4_slots':tian_ids,'source_changed_files':changed_files,
        'training_arithmetic_files_unchanged':True,'budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'preserved_active_pids':[m['pid'] for m in active],'plan_before_sha256':sha(run/'plan_v18.json')}
    write(HERE/'MULTIGPU_EVIDENCE_20261214.json',record)
    write(run/'plan_v19.json',plan)
    adapted=run/'adapted_v19';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(changes)
    event('Prepared plan_v19: same580 ledger IDs and attempt limits,14 Tiny QuANTI source/admission updates and7 Tian4 memory estimates. QuANTI8192MiB/Tian412288MiB; active PID/source reservations captured. Four workers preserved. Only copied QuANTI stage admission/provenance differ; training arithmetic hashes unchanged. CPU and remote checks pending.')
    commit('Prepare measured QuANTI shared-GPU admission',[HERE/'LOG.md',HERE/'MULTIGPU_EVIDENCE_20261214.json'])


def qualify(run):
    plan_path=run/'plan_v19.json';plan=read(plan_path)
    tests=['test_queue.py','test_priority_v10.py','test_capacity.py','test_np.py','test_stage_memory.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],check=True,env=environment())
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    selected={}
    for slot in plan['slots']:
        if slot['smoke_key'].startswith('SHARED19_'):selected.setdefault(slot['smoke_key'],slot)
    assert len(selected)==2
    rows=[]
    for slot in selected.values():
        parent=run/'cpu_checks'/slot['smoke_key'];dest=parent/f'attempt{len(list(parent.glob("attempt*")))+1:03d}'
        dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':slot['slot_id'],'source_sha256':sha(Path(slot['source'])/'SOURCE.json')})
        event(f"v19 actual QuANTI CPU dispatch check started {slot['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as log:
                result=subprocess.run([sys.executable,str(HERE/'check_tiny_repair.py'),'--run',str(run),
                    '--slot',slot['slot_id'],'--dest',str(dest),'--plan',str(plan_path)],
                    env=environment(),stdout=log,stderr=subprocess.STDOUT,timeout=300)
            if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'error':f'exit{result.returncode}'})
        except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'error':'CPU300s timeout'})
        row=read(dest/'result.json');rows.append(row)
        event(f"v19 CPU {'PASS' if row['pass'] else 'FAIL'} {slot['slot_id']}: {row.get('error','')}")
        print(slot['slot_id'],row['pass'],row.get('error',''),flush=True)
    if not all(r['pass'] for r in rows):
        commit('Record shared-admission CPU qualification failure',[HERE/'LOG.md'])
        raise RuntimeError('v19 CPU qualification failed')
    cpu=copy.deepcopy(read(run/'CPU_QUALIFIED_v18.json'));assert cpu['pass'];cpu['routes']+=rows
    cpu.update(utc=utc(),reused_from='CPU_QUALIFIED_v18.json',shared_admission_checks={
        'pass':True,'actual_routes':2,'tests':{name:sha(HERE/name) for name in tests},
        'training_arithmetic_files_unchanged':True})
    cpu['source_manifests']={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/'CPU_QUALIFIED_v19.json',cpu)
    event('v19 CPU qualification PASS:both native64 QuANTI dispatches and negative resource/priority tests; copied helper matches registered controller helper. Existing v18 arithmetic qualification retained by exact training-file hashes. New GPU smoke gates remain mandatory.')
    commit('Qualify shared QuANTI stage admission',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify']);p.add_argument('--run',required=True);a=p.parse_args()
    (prepare if a.action=='prepare' else qualify)(Path(a.run).resolve())
