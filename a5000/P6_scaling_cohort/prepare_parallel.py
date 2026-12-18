"""Register user-approved parallel main groups while preserving active training."""
import argparse
import copy
import difflib
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE, read, write, sha, utc, environment, verify_sources, event, commit, campaign_deadline


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v20.json'
    assert read(run/'STOP')['owner']=='PARALLEL_V21'
    old=read(run/'plan_v20.json');plan=copy.deepcopy(old)
    assert old['max_workers_per_gpu']==2
    plan['priority_policy']['parallel_main_groups']={
        'targets':{'TQ':2,'NP':3,'QT':3},'tie_order':['NP','QT','TQ'],
        'request':'PARALLEL_REQUEST_20261217.md','preserve_running_workers':True,
        'dispatch':'least active/target ratio; retain registered ordering inside each group'}
    plan['cpu_qualification']='CPU_QUALIFIED_v21.json'
    plan['additional_registration_files']+=['PARALLEL_REQUEST_20261217.md','prediction_parallel_20261217.md','PARALLEL_REGISTRATION_20261217.json']
    assert plan['slots']==old['slots']
    assert campaign_deadline(run,plan)==campaign_deadline(run,old)
    assert {k:v for k,v in plan.items() if k not in ('priority_policy','cpu_qualification','additional_registration_files')}=={
        k:v for k,v in old.items() if k not in ('priority_policy','cpu_qualification','additional_registration_files')}
    tests=['test_queue.py','test_priority_v10.py','test_parallel.py','test_capacity.py','test_np.py','test_stage_memory.py','test_runtime_limits.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    import supervise as S
    import priority_v10 as P
    active=S.reconcile(run)
    audit_plan={**plan,'cpu_qualification':old['cpu_qualification']}
    audit=[]
    for group in ('TQ','NP','QT'):
        pending=[s for s in plan['slots'] if P.parallel_group(s,plan)==group and not S.terminal(run,s)]
        eligible=[s for s in pending if S.dependency(run,audit_plan,s) is None]
        assert eligible,f'No eligible main work in {group}'
        first=min(eligible,key=lambda s:P.order(s,plan))
        audit.append({'group':group,'pending':len(pending),'eligible':len(eligible),
            'first':first['slot_id'],'matching_smoke_present':S.gate(run,first).exists()})
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],parallel_checks={
        'pass':True,'tests':{name:sha(HERE/name) for name in tests},
        'training_sources_unchanged':True,'actual_pending_groups':audit})
    record={'utc':utc(),'plan_before_sha256':sha(run/'plan_v20.json'),
        'budget_origin_sha256':sha(run/'BUDGET_START.json'),'slots_unchanged':True,
        'sources_unchanged':True,'parallel_main_groups':plan['priority_policy']['parallel_main_groups'],
        'eligible_group_audit':audit,'preserved_active':[
            {'pid':m['pid'],'slot':m['slot']['slot_id'],'ordinal':m['ordinal'],
             'start_sha256':sha(run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'START.json')}
            for m in active]}
    write(HERE/'PARALLEL_REGISTRATION_20261217.json',record)
    write(run/'CPU_QUALIFIED_v21.json',cpu);write(run/'plan_v21.json',plan)
    adapted=run/'adapted_v21';adapted.mkdir();changes=[]
    for p in HERE.glob('*.py'):
        shutil.copyfile(p,adapted/p.name)
        previous=run/'adapted_v20'/p.name;before=previous.read_text() if previous.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),
            fromfile='v20/'+p.name,tofile='v21/'+p.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event(f'Prepared parallel plan_v21: TQ2/NP3/QT3 caps, least-filled dispatch; removed TQ-to-NP/QT and NP-to-QT barriers. All580 slots/sources/budgets and {len(active)} active workers preserved. CPU queue/resource regression suites and actual pending-group dependency audit passed. Remote registration pending.')
    commit('Prepare verified parallel model generation queue',[HERE/'LOG.md',HERE/'PARALLEL_REGISTRATION_20261217.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);args=p.parse_args()
    prepare(Path(args.run).resolve())
