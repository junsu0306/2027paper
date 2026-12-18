"""Restore sender ownership without changing attempts or sealed deliveries."""
import argparse
import copy
import datetime
import difflib
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,environment,verify_sources,campaign_deadline
import supervise as S

OWNER='QT_RETURN_V27'
DECISION='QT_RETURN_REGISTRATION_20261218.json'
REQUEST='QT_HANDOFF_RETURN_20261218.md'


def archive_transfer_status(run,sid,digest):
    src=run/'slot_status'/f'{sid}.json';dest=run/'slot_status_history/qt_return_v27'/src.name
    if dest.exists():
        assert not src.exists() and sha(dest)==digest
        return dest
    assert read(src)['status']=='SKIPPED_TRANSFERRED_TO_2080' and sha(src)==digest
    dest.parent.mkdir(parents=True,exist_ok=True)
    src.rename(dest)
    assert sha(dest)==digest
    return dest


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v26.json'
    assert read(run/'STOP')['owner']==OWNER
    old=S.campaign(run);handoff=old['qt_receiver_handoff'];markers=[]
    for sid in handoff['slot_ids']:
        f=run/'slot_status'/f'{sid}.json'
        if f.exists():
            assert read(f)['status']=='SKIPPED_TRANSFERRED_TO_2080'
            markers.append({'slot':sid,'path':str(f),'sha256':sha(f),
                'old_delivery_receipt_sha256':sha(run/'delivery'/sid/'REMOTE_VERIFIED.json')})
    assert len(markers)==91 and len(handoff['slot_ids'])==109
    reopened=sorted(m['slot'] for m in markers)
    active=[]
    for f in S.worker_starts(run):
        if not f.with_name('result.json').exists() and S.live(meta:=read(f)):
            active.append({'path':str(f),'sha256':sha(f),'pid':meta['pid'],'slot':meta['slot']['slot_id'],
                'legacy_alarm_deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,old),datetime.timezone.utc).isoformat()})
    prior_results={str(f):sha(f) for s in old['slots'] for f in S.records(run,s)}
    plan=copy.deepcopy(old);del plan['qt_receiver_handoff']
    plan.update(wall_limit_days=12,worker_limit_hours=2000,cpu_qualification='CPU_QUALIFIED_v27.json')
    plan['qt_sender_return']={'utc':utc(),'request':REQUEST,'request_sha256':sha(HERE/REQUEST),
        'request_commits':['7c1f40577','8ef2bcc8e'],'receiver_attempts':0,
        'owned_slots':handoff['slot_ids'],'reopened_slots':reopened,'delivery_revision':'return_v27',
        'prior_handoff_ledger':handoff['ledger'],'prior_handoff_sha256':handoff['ledger_sha256']}
    assert plan['slots']==old['slots'] and plan['priority_policy']==old['priority_policy']
    assert plan['recipe_review']==old['recipe_review'] and plan['attempt_limit_hours']==72
    assert campaign_deadline(run,plan)-campaign_deadline(run,old)==72*3600
    deadline=datetime.datetime.fromtimestamp(campaign_deadline(run,plan),datetime.timezone.utc)
    assert deadline==datetime.datetime(2026,12,22,11,1,41,307575,tzinfo=datetime.timezone.utc)
    tests=['test_queue.py','test_priority_v10.py','test_parallel.py','test_recipe_improvement.py',
        'test_capacity.py','test_np.py','test_stage_memory.py','test_runtime_limits.py','test_operation_rng.py',
        'test_qt_handoff.py','test_tian_mode.py','test_cpu_delivery.py','test_qt_return.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    for src in {s['source'] for s in plan['slots']}:verify_sources(src)
    decision={'utc':utc(),'request_commits':plan['qt_sender_return']['request_commits'],
        'request_sha256':sha(HERE/REQUEST),'receiver_attempts':0,'markers':markers,
        'preserved_workers':active,'prior_result_sha256':prior_results,'slots_unchanged':True,
        'sources_unchanged':True,'budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'worker_hours_not_reset':True,'worker_limit_hours':2000,'deadline_utc':deadline.isoformat(),
        'delivery_revision':'return_v27','legacy_worker_alarms_preserved':True}
    write(HERE/DECISION,decision)
    plan['additional_registration_files']+=['prediction_qt_return_20261218.md',REQUEST,DECISION]
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],qt_return_checks={
        'pass':True,'tests':{n:sha(HERE/n) for n in tests},'restored_main':63,'restored_conditional':28,
        'slot_definitions_and_sources_unchanged':True,'legacy_delivery_never_satisfies_return_receipt':True})
    write(run/'CPU_QUALIFIED_v27.json',cpu);write(run/'plan_v27.json',plan)
    dest=run/'adapted_v27';dest.mkdir();diff=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v26'/f.name;before=prior.read_text() if prior.exists() else ''
        diff.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v26/'+f.name,tofile='v27/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(diff))
    event('Prepared v27: QT109 ownership returned,91 transfer markers to archive after registration; identical587 slots, sources, seeds, attempts and all holds.2000 cumulative worker-hours/Dec22 20:01KST approved; old budget origin and active workers preserved. Return delivery uses group_return_v27 paths and fresh receipts, old payloads unchanged. CPU qualification passed; remote registration pending.')
    commit('Register QT return with preserved attempts and extended budget',[HERE/DECISION,HERE/'LOG.md'])


def apply(run):
    assert read(run/'STOP')['owner']==OWNER
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v27.json'
    plan=S.campaign(run);reg=read(run/'REGISTRATION.json');receipt=read(run/reg['receipt']);prefix=reg['prefix']
    assert receipt['status']=='REMOTE_VERIFIED' and receipt['files_sha256'][prefix+'/plan.json']==sha(run/'plan_v27.json')
    for f in HERE.glob('*.py'):assert receipt['files_sha256'][prefix+'/controller/'+f.name]==sha(f)
    decision=read(HERE/DECISION)
    for name,digest in decision['prior_result_sha256'].items():assert sha(Path(name))==digest
    assert sha(run/'BUDGET_START.json')==decision['budget_origin_sha256']
    for marker in decision['markers']:
        archive_transfer_status(run,marker['slot'],marker['sha256'])
        assert sha(run/'delivery'/marker['slot']/'REMOTE_VERIFIED.json')==marker['old_delivery_receipt_sha256']
    preserved=[]
    for m in decision['preserved_workers']:
        f=Path(m['path']);assert sha(f)==m['sha256'];meta=read(f)
        assert S.live(meta) or f.with_name('result.json').exists()
        preserved.append({'slot':m['slot'],'pid':m['pid'],'start_unchanged':True,'live':S.live(meta)})
    reopened=[s for s in plan['slots'] if s['slot_id'] in plan['qt_sender_return']['reopened_slots']]
    assert len(reopened)==91 and all(not S.terminal(run,s) for s in reopened)
    from collections import Counter
    dependencies=dict(Counter(S.dependency(run,plan,s) or 'READY' for s in reopened))
    write(run/'QT_RETURN_V27_APPLIED.json',{'utc':utc(),'archived':len(reopened),'preserved':preserved,
        'dependencies':dependencies,'worker_hours':S.worker_hours(run),'registration_file_count':receipt['file_count']})
    event(f'Applied v27:91 transfer statuses archived unchanged, original attempts/seeds retained, old receipts preserved; dependency counts{dependencies}. Active workers preserved; supervisor reload pending, no training process interrupted.')
    commit('Apply QT ownership return without resetting attempts',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','apply']);p.add_argument('--run',required=True);a=p.parse_args()
    (prepare if a.action=='prepare' else apply)(Path(a.run).resolve())
