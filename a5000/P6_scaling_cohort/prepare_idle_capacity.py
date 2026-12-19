"""Register the approved scheduler-only reuse of idle P6 worker positions."""
import argparse
import collections
import copy
import difflib
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,environment,verify_sources,campaign_deadline
import supervise as S
import priority_v10 as P

OWNER='IDLE_CAPACITY_V28'
DECISION='IDLE_CAPACITY_REGISTRATION_20261219.json'
REQUEST='IDLE_CAPACITY_REQUEST_20261219.md'
TESTS=['test_queue.py','test_priority_v10.py','test_parallel.py','test_idle_capacity.py',
       'test_recipe_improvement.py','test_capacity.py','test_np.py','test_stage_memory.py',
       'test_runtime_limits.py','test_operation_rng.py','test_qt_handoff.py','test_tian_mode.py',
       'test_cpu_delivery.py','test_qt_return.py']


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v27.json'
    assert read(run/'STOP')['owner']==OWNER
    assert read(run/'STATUS.json')['phase']=='STOP_REQUESTED'
    old=S.campaign(run);plan=copy.deepcopy(old)
    parallel=plan['priority_policy']['parallel_main_groups']
    assert parallel['targets']=={'TQ':2,'NP':3,'QT':3} and plan['max_workers_per_gpu']==2
    parallel.update(borrow_idle_capacity=True,borrow_request=REQUEST,
        borrow_dispatch='baseline targets on all GPUs first; then TQ/QT borrow idle positions; total8')
    plan['cpu_qualification']='CPU_QUALIFIED_v28.json'
    plan['additional_registration_files'] += [REQUEST,'prediction_idle_capacity_20261219.md',DECISION]
    assert plan['slots']==old['slots'] and campaign_deadline(run,plan)==campaign_deadline(run,old)
    allowed={'priority_policy','cpu_qualification','additional_registration_files'}
    assert {k:v for k,v in plan.items() if k not in allowed}=={k:v for k,v in old.items() if k not in allowed}
    for name in TESTS:
        subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    active=[]
    for f in S.worker_starts(run):
        if not f.with_name('result.json').exists() and S.live(meta:=read(f)):
            active.append({'path':str(f),'sha256':sha(f),'pid':meta['pid'],'slot':meta['slot']['slot_id']})
    running={m['slot'] for m in active};audit={}
    audit_plan={**plan,'cpu_qualification':old['cpu_qualification']}
    for group in parallel['targets']:
        pending=[s for s in plan['slots'] if P.parallel_group(s,plan)==group
                 and s['slot_id'] not in running and not S.terminal(run,s)]
        audit[group]=dict(collections.Counter(S.dependency(run,audit_plan,s) or 'READY' for s in pending))
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],idle_capacity_checks={
        'pass':True,'tests':{name:sha(HERE/name) for name in TESTS},'training_sources_unchanged':True,
        'eligible_group_audit':audit,'baseline_then_borrow':True,'total_worker_limit':8})
    decision={'utc':utc(),'request_sha256':sha(HERE/REQUEST),
        'prediction_sha256':sha(HERE/'prediction_idle_capacity_20261219.md'),
        'plan_before_sha256':sha(run/'plan_v27.json'),'budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'prior_result_sha256':{str(f):sha(f) for s in old['slots'] for f in S.records(run,s)},
        'preserved_workers':active,'preserved_supervisor':read(run/'SUPERVISE.json'),
        'preserved_uploader':read(run/'DELIVER.json'),'slots_unchanged':True,'sources_unchanged':True,
        'parallel_main_groups':parallel,'eligible_group_audit':audit,'worker_hours':S.worker_hours(run)}
    write(HERE/DECISION,decision);write(run/'CPU_QUALIFIED_v28.json',cpu);write(run/'plan_v28.json',plan)
    dest=run/'adapted_v28';dest.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v27'/f.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),
            fromfile='v27/'+f.name,tofile='v28/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event(f'Prepared v28 idle-capacity reassignment: baseline TQ2/NP3/QT3 first, then eligible TQ/QT borrowing up to8 combined workers. All587 slots, frozen sources, attempts, holds, budget and delivery paths unchanged; {len(active)} active workers preserved. CPU suites and source checks passed; pending dependency audit {audit}. Remote registration pending.')
    commit('Register verified idle capacity scheduling for P6',[HERE/DECISION,HERE/'LOG.md'])


def verify(run):
    assert read(run/'STOP')['owner']==OWNER
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v28.json'
    reg=read(run/'REGISTRATION.json');receipt=read(run/reg['receipt']);prefix=reg['prefix']
    assert receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][prefix+'/plan.json']==sha(run/'plan_v28.json')
    for f in HERE.glob('*.py'):assert receipt['files_sha256'][prefix+'/controller/'+f.name]==sha(f)
    decision=read(HERE/DECISION)
    assert sha(run/'BUDGET_START.json')==decision['budget_origin_sha256']
    for name,digest in decision['prior_result_sha256'].items():assert sha(Path(name))==digest
    for m in decision['preserved_workers']:
        f=Path(m['path']);assert sha(f)==m['sha256']
        assert S.live(read(f)) or f.with_name('result.json').exists()
    assert read(run/'DELIVER.json')['pid']==decision['preserved_uploader']['pid']
    write(run/'IDLE_CAPACITY_V28_VERIFIED.json',{'utc':utc(),'registration_file_count':receipt['file_count'],
        'original_workers_preserved':True,'original_results_preserved':True,'uploader_pid_preserved':True})
    event('Verified v28 registration and preserved worker/result/budget hashes. Existing uploader PID preserved. New admissions remain paused until supervisor reload.')
    commit('Verify idle capacity registration before supervisor reload',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','verify']);p.add_argument('--run',required=True);a=p.parse_args()
    (prepare if a.action=='prepare' else verify)(Path(a.run).resolve())
