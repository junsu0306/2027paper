"""Bounded unattended P4 queue, deferred until the complete P2 run is terminal."""
import argparse, collections, datetime, fcntl, os, signal, statistics, subprocess, sys, time, shutil
from pathlib import Path
from common import HERE, read, write, sha, utc, event, commit, environment, gpu_memory, peak_mib, campaign_deadline, budget_owner, charged_seconds


def campaign(run):
    pointer=run/'ACTIVE_PLAN.json'
    return read(run/read(pointer)['path'] if pointer.exists() else run/'plan.json')


def live(meta):
    p=Path('/proc')/str(meta['pid'])
    try:return p.exists() and (p/'stat').read_text().split()[2]!='Z' and b'P4_confirmation_cohort/attempt.py' in (p/'cmdline').read_bytes()
    except FileNotFoundError:return False


def records(run,slot,smoke=False):
    return sorted((run/('smoke' if smoke else 'models')/slot['slot_id']).glob('attempt*/result.json'))


def passed(run,slot):return any(read(p).get('status')=='VALID' for p in records(run,slot))


def terminal(run,slot):
    return (run/'slot_status'/f"{slot['slot_id']}.json").exists() or passed(run,slot) or len(records(run,slot))>=slot['max_attempts']


def p2_complete(run):
    pointer=run/'ACTIVE_PLAN.json';p=read(run/read(pointer)['path'] if pointer.exists() else run/'plan.json')
    for s in p['slots']:
        rs=[read(f) for f in (run/'models'/s['slot_id']).glob('attempt*/result.json')]
        if not any(d.get('status')=='VALID' for d in rs) and len(rs)<s['max_attempts']:return False
    return True


def skip(run,slot,reason):
    path=run/'slot_status'/f"{slot['slot_id']}.json"
    if path.exists() or terminal(run,slot):return
    write(path,{'utc':utc(),'slot_id':slot['slot_id'],'status':reason,'attempts_completed':len(records(run,slot)),
                'reason_detail':slot.get('pre_skip_reason') or ('production error requires correction; no blind retry' if reason=='SKIPPED_CONDITION' and records(run,slot) else reason),
                'valid':False,'checkpoint':None,'attempt':None,'model_partition':slot['model_partition']})
    event(f"{slot['slot_id']} {reason}; retained as a terminal non-success, no unregistered replacement.")
    commit('Record P4 conditional slot outcome',[HERE/'LOG.md'])


def dependency(run,plan,slot,ignore_delegation=False):
    if not ignore_delegation and slot['slot_id'] in plan.get('p6_delegated_slots',[]):return 'WAIT_P6_OWNER'
    if slot.get('valid_quota'):
        peers=[s for s in plan['slots'] if s.get('quota_key')==slot['quota_key']]
        if sum(passed(run,s) for s in peers)>=slot['valid_quota']:return 'SKIPPED_QUOTA_FILLED'
        if slot['round']>slot['valid_quota'] and any(not terminal(run,s) for s in peers if s['round']<slot['round']):return 'WAIT_SPARE_SEED'
    if slot.get('data_condition'):
        receipt=run/plan['data'][slot['dataset']]['registration_receipt']
        if not receipt.exists() or read(receipt).get('status')!='REMOTE_VERIFIED':return 'WAIT_DATA_REGISTRATION'
    if plan['data'].get(slot['dataset'],{}).get('error'):return 'SKIPPED_DATA_UNAVAILABLE'
    if slot.get('pre_skip'):return slot['pre_skip']
    qualification=read(run/'CPU_QUALIFIED.json')
    if slot['smoke_key'] in qualification.get('failed_routes',{}):return 'SKIPPED_SMOKE_FAILED'
    prior_attempts=records(run,slot)
    if prior_attempts and read(prior_attempts[-1])['status']=='GENERATION_FAILED':
        return 'SKIPPED_CONDITION'  # Correction is required before another production attempt.
    lookup={s['slot_id']:s for s in plan['slots']}
    if slot['group'] in ('V','MB') and slot.get('round')==2:
        prior=lookup[slot['round1_slot']]
        if not terminal(run,prior):return 'WAIT_ROUND1'
        rs=[read(p) for p in records(run,prior)]
        if len(rs)>=prior['max_attempts'] and all(r['status']=='INVALID' for r in rs):return 'SKIPPED_CELL_FAILED'
        if not rs:return 'SKIPPED_CONDITION'

    if slot.get('pilot_gate'):
        gate=slot['pilot_gate'];pilot=[lookup[s] for s in gate['slots']]
        if not all(terminal(run,s) for s in pilot):return 'WAIT_PILOT'
        if sum(passed(run,s) for s in pilot)<gate['min_valid']:return 'SKIPPED_PILOT_FAILED'
    if slot.get('reference_slots') and not (run/'references/H.json').exists():
        refs=[lookup[s] for s in slot['reference_slots']]
        if not all(terminal(run,s) for s in refs):return 'WAIT_REFERENCE'
        if not all(passed(run,s) for s in refs):return 'SKIPPED_REFERENCE_FAILED'
        reference=run/'references/H.json'
        if not reference.exists():
            rows=[next(read(p) for p in records(run,s) if read(p)['status']=='VALID') for s in refs]
            values=[r['metrics']['attack_validation']['fp32_clean_accuracy'] for r in rows]
            assert all(v>=.5 for v in values)
            write(reference,{'utc':utc(),'accuracy_floor':.9*statistics.median(values),'reference_accuracies':values,
                             'reference_slots':slot['reference_slots'],'selection':'first VALID each; median x .9, pre-registered'})
            event(f"STL-10 reference floor fixed from two independent normal models: {.9*statistics.median(values):.6f}.")
            commit('Record P4 native-resolution reference floor',[HERE/'LOG.md'])
    return None


def quota_available(run,plan,slot,active):
    if not slot.get('valid_quota'):return True
    key=slot['quota_key']
    successes=sum(passed(run,s) for s in plan['slots'] if s.get('quota_key')==key)
    in_flight=sum(m['slot'].get('quota_key')==key and not m['smoke'] for m in active)
    return successes+in_flight<slot['valid_quota']


def gate(run,slot):return run/'smoke_gates'/f"{slot['smoke_key']}.json"


def reconcile(run):
    active=[];changed=False
    # Launch records survive a worker dying before it can publish START.json.
    for launch in sorted((run/'launches').glob('*.json')):
        m=read(launch);path=run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"
        if not (path/'START.json').exists() and not live(m):write(path/'START.json',m)
    for start in run.glob('*/P*-*/attempt*/START.json'):
        meta=read(start);result=start.with_name('result.json')
        if not result.exists():
            if live(meta):active.append(meta);continue
            cancelled=start.with_name('CANCEL_REQUEST.json')
            write(result,{'status':'BUDGET_STOPPED' if cancelled.exists() else 'GENERATION_FAILED','valid':False,'smoke_pass':False,'slot_id':meta['slot']['slot_id'],
                          'termination':read(cancelled) if cancelled.exists() else None,
                          'smoke':meta['smoke'],'attempt':meta['ordinal'],'family':meta['slot']['family'],
                          'variant':meta['slot']['variant'],'group':meta['slot']['group'],'seed_id':meta['slot']['seed_id'],
                          'source':meta['slot']['source'],'error':'recorded worker exited without result','finished_utc':utc(),
                          'elapsed_s':max(0,time.time()-datetime.datetime.fromisoformat(meta['utc']).timestamp())})
        marker=run/'observed'/result.relative_to(run)
        if marker.exists():continue
        d=read(result)
        if meta['smoke'] and not gate(run,meta['slot']).exists():
            write(gate(run,meta['slot']),{'pass':d.get('smoke_pass',False),'utc':utc(),'result':str(result),
                                        'source_manifest_sha256':meta['source_manifest_sha256']})
        event(f"{'SMOKE' if meta['smoke'] else 'TRAIN'} finished {d['slot_id']} attempt={d['attempt']}: {d['status']}; smoke_pass={d.get('smoke_pass',False)}.")
        write(marker,{'utc':utc(),'result_sha256':sha(result)});changed=True
    if changed:commit('Record P4 generation outcomes',[HERE/'LOG.md'])
    return active


def worker_hours(run):
    total=0
    for start in run.glob('*/P*-*/attempt*/START.json'):
        total+=charged_seconds(start,run)
    return total/3600


def budget_hit(run,plan):
    path=run/'BUDGET_START.json'
    if not path.exists():return False
    return time.time()>=campaign_deadline(run,plan) or worker_hours(run)>=plan['worker_limit_hours']


def stop_budget_workers(run,active):
    for m in active:
        if not live(m):continue
        start=run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'START.json'
        owner=budget_owner(start,m)
        if owner and Path(owner['budget_run']).resolve()!=run.resolve():continue
        path=run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'CANCEL_REQUEST.json'
        if not path.exists():
            write(path,{'utc':utc(),'time':time.time(),'reason':'P4 registered campaign budget reached'})
            event(f"Budget stop requested for {m['slot']['slot_id']} PID={m['pid']}; preserving partial records.")
            commit('Stop P4 attempt at user time limit',[HERE/'LOG.md'])
            if live(m):os.killpg(m['pid'],signal.SIGTERM)
        elif time.time()-read(path)['time']>60 and live(m):os.killpg(m['pid'],signal.SIGKILL)


def credit(run,meta):
    p=run/('smoke' if meta['smoke'] else 'models')/meta['slot']['slot_id']/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
    if not p.exists():return 0
    d=read(p)
    if d['pid']!=meta['pid'] or str(d['gpu'])!=str(meta['gpu']) or not 0<=time.time()-d['time']<=8:return 0
    return max(0,min(peak_mib(meta['slot']),int(d['reserved_mib']))-512)


def state_write(run,obj):
    p=run/'STATUS.tmp';p.write_text(__import__('json').dumps({'utc':utc(),**obj},indent=2));os.replace(p,run/'STATUS.json')


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    with (run/'supervisor.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);plan=campaign(run)
        cpu=read(run/'CPU_QUALIFIED.json');assert cpu['pass'],'CPU checks required before unattended launch'
        assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
        event(f'P4 supervisor started PID={os.getpid()}; P2 dependency and all attempt/pilot/resource limits enforced.')
        commit('Start P4 bounded generation supervisor',[HERE/'LOG.md'])
        while True:
            active=reconcile(run);running={m['slot']['slot_id'] for m in active}
            for m in active:
                start=run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'START.json'
                owner=budget_owner(start,m)
                if owner and Path(owner['budget_run']).resolve()!=run.resolve():continue
                elapsed=time.time()-datetime.datetime.fromisoformat(m['utc']).timestamp();limit=3600 if m['smoke'] else 36*3600
                if elapsed>limit+120 and live(m):
                    event(f"Hard timeout fallback for P4-owned process group {m['pid']} ({m['slot']['slot_id']}).")
                    os.killpg(m['pid'],signal.SIGKILL)
            if all(terminal(run,s) for s in plan['slots']) and not active:
                if not (run/'COMPLETE.json').exists():
                    write(run/'COMPLETE.json',{'utc':utc(),'worker_hours':worker_hours(run),'total_slots':len(plan['slots']),'generation_denominator':len(plan['slots'])-len(plan.get('cancelled_slots',[]))})
                    event('P4 generation terminal for all registered slots; uploader continues until remote verification.')
                    commit('Record P4 generation completion',[HERE/'LOG.md'])
                state_write(run,{'phase':'GENERATION_COMPLETE'});return
            if budget_hit(run,plan):
                stop_budget_workers(run,active)
                for s in plan['slots']:
                    if s['slot_id'] not in running and s['slot_id'] not in plan.get('p6_delegated_slots',[]):skip(run,s,'SKIPPED_CAMPAIGN_BUDGET')
                state_write(run,{'phase':'STOPPING_AT_CAMPAIGN_LIMIT','active':len(active)});time.sleep(10);continue
            if (run/'STOP').exists():state_write(run,{'phase':'STOP_REQUESTED','active':len(active)});time.sleep(10);continue
            if not p2_complete(Path(plan['after_run'])):
                state_write(run,{'phase':'WAITING_P2_COMPLETION','active':len(active),'queued':len(plan['slots'])});time.sleep(30);continue
            ready=[];reserved_gates={m['slot']['smoke_key'] for m in active if m['smoke']}
            for s in plan['slots']:
                if s['slot_id'] in running or terminal(run,s):continue
                dep=dependency(run,plan,s)
                if dep:
                    if dep.startswith('SKIPPED_'):skip(run,s,dep)
                    continue
                g=gate(run,s)
                if g.exists():
                    d=read(g)
                    if not d['pass'] or d['source_manifest_sha256']!=sha(Path(s['source'])/'SOURCE.json'):
                        skip(run,s,'SKIPPED_SMOKE_FAILED');continue
                    ready.append((s,False))
                elif s['smoke_key'] not in reserved_gates:
                    ready.append((s,True));reserved_gates.add(s['smoke_key'])
            from routes import priority
            ready.sort(key=lambda x:(priority(x[0]),not x[1]))
            if shutil.disk_usage(run).free<plan['disk_floor_gib']*2**30:
                state_write(run,{'phase':'WAITING_DISK_HEADROOM','active':len(active)});time.sleep(30);continue
            free=gpu_memory()
            for gpu in (0,1,2,3)*2:
                assigned=[m for m in active if int(m['gpu'])==gpu]
                if len(assigned)>=plan['max_workers_per_gpu']:continue
                capacity=free[gpu]+sum(credit(run,m) for m in assigned)
                item=next((x for x in ready if quota_available(run,plan,x[0],active) and capacity>=sum(peak_mib(m['slot']) for m in assigned)+peak_mib(x[0])+1024 and free[gpu]>=peak_mib(x[0])+1024),None)
                if item is None:continue
                s,smoke=item;ordinal=len(records(run,s,smoke))+1
                if not (run/'BUDGET_START.json').exists():write(run/'BUDGET_START.json',{'utc':utc(),'time':time.time()})
                log=run/'logs'/(('smoke_' if smoke else '')+s['slot_id'])/f'attempt{ordinal}.log';log.parent.mkdir(parents=True,exist_ok=True)
                event(f"Launching {'SMOKE' if smoke else 'TRAIN'} {s['slot_id']} attempt={ordinal} GPU={gpu}.")
                commit('Launch registered P4 model attempt',[HERE/'LOG.md'])
                with log.open('x') as stream:
                    proc=subprocess.Popen([sys.executable,'-u',str(HERE/'attempt.py'),'--run',str(run),'--slot',s['slot_id'],'--ordinal',str(ordinal)]+(['--smoke'] if smoke else []),
                        stdout=stream,stderr=subprocess.STDOUT,env=environment(gpu),start_new_session=True,cwd=HERE.parents[1])
                meta={'utc':utc(),'pid':proc.pid,'gpu':str(gpu),'slot':s,'smoke':smoke,'ordinal':ordinal,'source_manifest_sha256':sha(Path(s['source'])/'SOURCE.json')}
                write(run/'launches'/f"{'smoke' if smoke else 'train'}_{s['slot_id']}_{ordinal}.json",meta)
                active.append(meta);ready.remove(item);free[gpu]-=peak_mib(s)
            state_write(run,{'phase':'RUNNING','active':[{'slot':m['slot']['slot_id'],'gpu':m['gpu'],'smoke':m['smoke']} for m in active],
                             'terminal':sum(terminal(run,s) for s in plan['slots']),'total':len(plan['slots']),'worker_hours':worker_hours(run),
                             'wall_limit_days':plan['wall_limit_days'],'worker_limit_hours':plan['worker_limit_hours'],
                             'deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,plan),datetime.timezone.utc).isoformat() if (run/'BUDGET_START.json').exists() else None})
            time.sleep(10)


if __name__=='__main__':main()
