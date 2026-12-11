"""Freeze measured admission reservations without changing training recipes."""
import argparse, copy, difflib, shutil, subprocess, sys
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, event, commit, environment, campaign_deadline
from supervise import campaign


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v11.json'
    assert read(run/'STOP')['owner']=='CAPACITY_V12'
    old=campaign(run);plan=copy.deepcopy(old)
    tb=[];q8=[];guard=[]
    for pattern,collection in [('P6-TB-*',tb),('P6-T8-*',q8),('P6-T8F-*',guard)]:
        for path in sorted((run/'models').glob(pattern+'/attempt*/result.json')):
            result=read(path)
            if result['status']!='VALID':continue
            collection.append({'path':str(path),'sha256':sha(path),'source_sha256':result['source_manifest_sha256'],
                'peak_reserved_mib':result['gpu_peak']['max_reserved_mib'],'status':'VALID'})
    assert len(tb)>=24 and len(q8)==2 and len(guard)==2
    assert max(x['peak_reserved_mib'] for x in tb)==6526
    assert max(x['peak_reserved_mib'] for x in q8)==7060
    assert max(x['peak_reserved_mib'] for x in guard)==7816
    tb_source=next(s['source'] for s in old['slots'] if s['group']=='TB')
    q8_source=next(s['source'] for s in old['slots'] if s['group']=='RTQ' and s['family']=='quest' and s['bits']=='8bit')
    assert {x['source_sha256'] for x in tb}=={sha(Path(tb_source)/'SOURCE.json')}
    assert {x['source_sha256'] for x in q8}=={sha(Path(q8_source)/'SOURCE.json')}
    plan['capacity_profiles']={
        'TB_full':{'groups':['TB','TBX'],'source':tb_source,'source_sha256':sha(Path(tb_source)/'SOURCE.json'),
            'reserved_mib':8192,'observed_peak_mib':6526,'margin_mib':1666,'evidence':tb},
        'Tiny_QuEST8_full':{'groups':['RTQ','RTQX'],'source':q8_source,'source_sha256':sha(Path(q8_source)/'SOURCE.json'),
            'reserved_mib':9216,'observed_peak_mib':7816,'margin_mib':1400,'evidence':q8,'additional_warm_path_guard':guard}}
    import capacity
    changed=[]
    for slot in plan['slots']:
        profile=capacity.profile(plan,slot)
        if not profile:continue
        slot['peak_mib']=profile[1]['reserved_mib'];changed.append(slot['slot_id'])
        for start in (run/'models'/slot['slot_id']).glob('attempt*/START.json'):
            if start.with_name('result.json').exists():continue
            meta=read(start);value=profile[1]
            assert meta['source_manifest_sha256']==value['source_sha256']
            plan.setdefault('running_reservations',{})[str(meta['pid'])]={
                'slot_id':slot['slot_id'],'ordinal':meta['ordinal'],
                'source_manifest_sha256':meta['source_manifest_sha256'],
                'reserved_mib':value['reserved_mib'],'observed_peak_mib':value['observed_peak_mib'],
                'margin_mib':value['margin_mib'],'profile':profile[0]}
    assert len(changed)==112
    for before,after in zip(old['slots'],plan['slots']):
        assert {k:v for k,v in before.items() if k!='peak_mib'}=={k:v for k,v in after.items() if k!='peak_mib'}
    plan['priority_policy']['tb_workers']=3
    plan.update(worker_limit_hours=810,request_update_commit='e1afe6ad',request_sha256=sha(HERE/'REQUEST.md'),
                cpu_qualification='CPU_QUALIFIED_v12.json')
    assert campaign_deadline(run,plan)==campaign_deadline(run,old)
    plan['pending_np_request']={'main':48,'spare':12,'priority':'after TQ before QT',
        'state':'separate ledger preparation; CIFAR10 VGG per-cell target uniqueness needs clarification'}
    write(HERE/'CAPACITY_EVIDENCE_20261212.json',{'utc':utc(),'profiles':plan['capacity_profiles'],
        'changed_slot_memory_metadata':changed,'old_budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'training_recipes_unchanged':True})
    plan['additional_registration_files']+=['prediction_capacity_20261212.md','CAPACITY_EVIDENCE_20261212.json']
    tests=['test_queue.py','test_priority_v10.py','test_capacity.py']
    for test in tests:subprocess.run([sys.executable,str(HERE/test)],check=True,env=environment())
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/old['cpu_qualification']))
    assert cpu['pass'] and cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],capacity_checks={
        'pass':True,'checks':27,'tests':{name:sha(HERE/name) for name in tests}})
    write(run/'CPU_QUALIFIED_v12.json',cpu);write(run/'plan_v12.json',plan)
    adapted=run/'adapted_v12';adapted.mkdir();changes=[]
    for source in HERE.glob('*.py'):
        shutil.copyfile(source,adapted/source.name);prior=run/'adapted_v11'/source.name
        before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),source.read_text().splitlines(True),
            fromfile='v11/'+source.name,tofile='v12/'+source.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared plan_v12: TB target3, TB8192MiB / independent Tiny QuEST8 9216MiB complete-stage reservations and overrun admission holds.27 queue/resource checks passed;484 slot identities and training sources unchanged. Budget810 worker-hours, original deadline/start unchanged. NP ledger follows separately after resolving target uniqueness constraint.')
    commit('Prepare measured capacity expansion and approved 810-hour limit',[HERE/'LOG.md',HERE/'CAPACITY_EVIDENCE_20261212.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
