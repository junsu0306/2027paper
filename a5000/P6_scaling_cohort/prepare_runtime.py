"""Seal the user-approved P6 runtime extension without replacing training jobs."""
import argparse
import copy
import datetime
import difflib
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, environment, event, commit, campaign_deadline


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v19.json'
    assert read(run/'STOP')['owner']=='RUNTIME_V20'
    old=read(run/'plan_v19.json');plan=copy.deepcopy(old)
    plan.update(worker_limit_hours=1500,wall_limit_days=9,attempt_limit_hours=72,
                cpu_qualification='CPU_QUALIFIED_v20.json')
    plan['additional_registration_files']+=['TIME_EXTENSION_REQUEST_20261215.md','prediction_runtime_20261215.md','RUNTIME_EXTENSION_20261215.json']
    assert plan['slots']==old['slots'] and plan['priority_policy']==old['priority_policy']
    assert campaign_deadline(run,plan)-campaign_deadline(run,old)==72*3600
    tests=['test_queue.py','test_priority_v10.py','test_capacity.py','test_np.py','test_stage_memory.py','test_runtime_limits.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],runtime_checks={
        'pass':True,'tests':{name:sha(HERE/name) for name in tests},'training_sources_unchanged':True})
    import supervise
    active=supervise.reconcile(run)
    decision={'utc':utc(),'worker_limit_hours':1500,'attempt_limit_hours':72,
        'old_deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,old),datetime.timezone.utc).isoformat(),
        'new_deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,plan),datetime.timezone.utc).isoformat(),
        'budget_origin_sha256':sha(run/'BUDGET_START.json'),'training_sources_unchanged':True,
        'live_worker_timers_extended':False,'live_timer_limitations':'fixed pre-v20 SIGALRM; container lacks CAP_SYS_PTRACE with yama=1',
        'active':[{'pid':m['pid'],'slot':m['slot']['slot_id'],'ordinal':m['ordinal'],'started_utc':m['utc'],
                  'source_manifest_sha256':m['source_manifest_sha256']} for m in active]}
    write(HERE/'RUNTIME_EXTENSION_20261215.json',decision)
    write(run/'CPU_QUALIFIED_v20.json',cpu);write(run/'plan_v20.json',plan)
    adapted=run/'adapted_v20';adapted.mkdir();changes=[]
    for path in HERE.glob('*.py'):
        shutil.copyfile(path,adapted/path.name);prior=run/'adapted_v19'/path.name
        before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),path.read_text().splitlines(True),
            fromfile='v19/'+path.name,tofile='v20/'+path.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared v20 user-approved runtime extension:1500 cumulative workerh,9days from original origin,72h full-attempt allowance;1h smoke unchanged.55 CPU regression checks passed;580 slot identities/all training sources/priorities preserved. Existing fixed worker alarms are NOT yet extended; source/plan edits alone do not change them. Remote registration pending.')
    commit('Prepare approved longer P6 execution limits',[HERE/'LOG.md',HERE/'RUNTIME_EXTENSION_20261215.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
