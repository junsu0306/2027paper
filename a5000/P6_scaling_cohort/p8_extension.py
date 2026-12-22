"""P8 artifacts and bounded retries under the existing single GPU scheduler."""
import datetime
import fcntl
import time
from pathlib import Path
from common import read, write, sha, utc, verify_sources


def record_event(slot,message):
    if not slot.get('p8_extension'):return
    from common import REPO,commit
    log=REPO/'a5000/P8_supplement_shortfall/LOG.md'
    with log.open('a') as stream:
        fcntl.flock(stream,fcntl.LOCK_EX);stream.write(f'\n- {utc()} — {message}\n');stream.flush()
    commit('Record P8 generation transition',[log])


def tasks(plan):
    return plan.get('p8_extension', {}).get('slots', [])


def starts(run, plan=None):
    if plan is None:
        pointer=Path(run)/'ACTIVE_PLAN.json'
        if not pointer.exists():return []
        plan=read(Path(run)/read(pointer)['path'])
    extension=plan.get('p8_extension')
    if not extension:return []
    root=Path(extension['run'])
    return sorted(p for kind in ('models','smoke') for p in (root/kind).glob('P*-*/attempt*/START.json'))


def worker_hours(run,plan):
    total=0.
    for start in starts(run,plan):
        m=read(start);result=start.with_name('result.json')
        total+=read(result).get('elapsed_s',0) if result.exists() else max(0,time.time()-datetime.datetime.fromisoformat(m['utc']).timestamp())
    return total/3600


def ordinal(slot,local_count,smoke=False):
    return local_count+1+(0 if smoke else slot.get('p8_extension',{}).get('prior_attempts',0))


def recipe_peers(plan,slot):
    return [s for s in tasks(plan) if s['p8_recipe']['key']==slot['p8_recipe']['key']]


def dependency(run,plan,slot):
    import supervise as S
    root=Path(slot['artifact_run']);ext=plan['p8_extension']
    if worker_hours(run,plan)>=ext['worker_limit_hours']:return 'SKIPPED_P8_BUDGET'
    original={**slot,'artifact_run':str(run)}
    if S.passed(run,original):return 'SKIPPED_ALREADY_VALID'
    cpu=read(root/'CPU_QUALIFIED.json')
    if slot['smoke_key'] in cpu.get('failed_routes',{}):return 'SKIPPED_SMOKE_FAILED'
    gate=S.gate(run,slot)
    if gate.exists() and not read(gate)['pass']:return 'SKIPPED_SMOKE_FAILED'
    peers=recipe_peers(plan,slot)
    results=[read(p) for s in peers for p in S.records(run,s)]
    if not any(r['status']=='VALID' for r in results):
        if sum(r['status']=='INVALID' for r in results)>=2:return 'WAIT_P8_RECIPE_REVIEW'
        # One canary slot at a time, including its bounded retries. Once it
        # exhausts on infrastructure errors the next registered slot may run.
        pending=[s for s in peers if not S.terminal(run,s)]
        if pending and slot['slot_id']!=pending[0]['slot_id']:return 'WAIT_P8_CANARY'
    return None


def quota_available(run,plan,slot,active):
    import supervise as S
    peers=recipe_peers(plan,slot)
    if any(S.passed(run,s) for s in peers):return True
    ids={s['slot_id'] for s in peers}
    return not any(m['slot'].get('p8_extension') and m['slot']['slot_id'] in ids for m in active)


def verify(plan):
    ext=plan.get('p8_extension')
    if not ext:return
    root=Path(ext['run']);p=read(root/'plan.json')
    assert sha(root/'plan.json')==ext['plan_sha256'] and p['slots']==ext['slots']
    cpu=read(root/'CPU_QUALIFIED.json');assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in ext['slots']}
    reg=read(root/'REGISTRATION.json');receipt=read(root/reg['receipt'])
    assert receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][reg['prefix']+'/plan.json']==ext['plan_sha256']
    for source in cpu['source_manifests']:verify_sources(source)


def maintain(run,plan,active):
    import supervise as S
    ext=plan.get('p8_extension')
    if not ext:return
    root=Path(ext['run']);own=[m for m in active if m['slot'].get('p8_extension')]
    used=worker_hours(run,plan)
    if used>=ext['worker_limit_hours']:
        S.stop_budget_workers(run,own)
        running={m['slot']['slot_id'] for m in own}
        for s in tasks(plan):
            if s['slot_id'] not in running:S.skip(run,s,'SKIPPED_P8_BUDGET')
    holds={}
    for s in tasks(plan):
        if S.terminal(run,s):continue
        reason=dependency(run,plan,s)
        if reason=='WAIT_P8_RECIPE_REVIEW':
            holds[s['p8_recipe']['key']]=reason
            path=root/'recipe_holds'/f"{s['p8_recipe']['key']}.json"
            if not path.exists():write(path,{'utc':utc(),'reason':reason,'recipe':s['p8_recipe'],
                'results':[str(p) for peer in recipe_peers(plan,s) for p in S.records(run,peer)]})
    if all(S.terminal(run,s) for s in tasks(plan)) and not own and not (root/'COMPLETE.json').exists():
        write(root/'COMPLETE.json',{'utc':utc(),'worker_hours':used,'total_slots':len(tasks(plan)),
            'shared_budget_run':str(run),'counts_include_original_p6':False})
    S.state_write(root,{'phase':'GENERATION_COMPLETE' if (root/'COMPLETE.json').exists() else 'RUNNING',
        'active':[{'slot':m['slot']['slot_id'],'gpu':m['gpu'],'smoke':m['smoke']} for m in own],
        'valid':sum(S.passed(run,s) for s in tasks(plan)), 'terminal':sum(S.terminal(run,s) for s in tasks(plan)),
        'total':len(tasks(plan)),'worker_hours':used,'worker_limit_hours':ext['worker_limit_hours'],'recipe_holds':holds})
