"""Approved P5 priority queue, sharing capacity with draining P4 workers."""
import argparse, collections, datetime, fcntl, os, signal, statistics, subprocess, sys, time, shutil
from pathlib import Path
from common import HERE, read, write, sha, utc, event, commit, environment, gpu_memory, peak_mib, campaign_deadline


def campaign(run):
    pointer=run/'ACTIVE_PLAN.json'
    return read(run/read(pointer)['path'] if pointer.exists() else run/'plan.json')


def live(meta):
    p=Path('/proc')/str(meta['pid'])
    try:return p.exists() and (p/'stat').read_text().split()[2]!='Z' and b'P5_plaince_bank/attempt.py' in (p/'cmdline').read_bytes()
    except FileNotFoundError:return False


def records(run,slot,smoke=False):
    return sorted((run/('smoke' if smoke else 'models')/slot['slot_id']).glob('attempt*/result.json'))


def passed(run,slot):return any(read(p).get('status')=='VALID' for p in records(run,slot))


def terminal(run,slot):
    return (run/'slot_status'/f"{slot['slot_id']}.json").exists() or passed(run,slot) or len(records(run,slot))>=slot['max_attempts']


def skip(run,slot,reason):
    path=run/'slot_status'/f"{slot['slot_id']}.json"
    if path.exists() or terminal(run,slot):return
    write(path,{'utc':utc(),'slot_id':slot['slot_id'],'status':reason,'attempts_completed':len(records(run,slot)),
                'reason_detail':slot.get('pre_skip_reason') or ('production error requires correction; no blind retry' if reason=='SKIPPED_CONDITION' and records(run,slot) else reason),
                'valid':False,'checkpoint':None,'attempt':None,'model_partition':slot['model_partition']})
    event(f"{slot['slot_id']} {reason}; retained as a terminal non-success, no unregistered replacement.")
    commit('Record P5 conditional slot outcome',[HERE/'LOG.md'])


def cell_key(slot):
    return slot['dataset']+'_'+slot['arch']


def cell_failure_gate(run,plan,slot):
    first=[s for s in plan['slots'] if s['group']=='PC' and cell_key(s)==cell_key(slot) and s['round']<=10]
    return sum(len(rs:=records(run,s))>=3 and all(read(p)['status']=='INVALID' for p in rs) for s in first)>=5


def dependency(run,plan,slot):
    key=cell_key(slot)
    if cell_failure_gate(run,plan,slot):
        hold=run/'cell_holds'/f'{key}.json'
        if not hold.exists():
            write(hold,{'utc':utc(),'cell':key,'reason':'at least five of the first ten PC seeds exhausted all three attempts as INVALID; needs receiver review'})
            event(f'P5 cell {key} held at registered first-ten failure gate; remaining cells continue.')
            commit('Record P5 cell failure stop',[HERE/'LOG.md'])
        return 'WAIT_CELL_REVIEW'
    g=gate(run,slot)
    if g.exists() and not read(g)['pass']:return 'SKIPPED_SMOKE_FAILED'
    if slot['group']=='PCX':
        if not all(terminal(run,s) for s in plan['slots'] if s['group']=='PC'):return 'WAIT_STAGE1'
        peers=[s for s in plan['slots'] if cell_key(s)==key]
        if sum(passed(run,s) for s in peers)>=100:return 'SKIPPED_CONDITION'
        if any(not terminal(run,s) for s in peers if s['group']=='PCX' and s['round']<slot['round']):return 'WAIT_SPARE_ORDER'
    return None


def quota_available(run,plan,slot,active):
    if slot['group']!='PCX':return True
    key=cell_key(slot)
    return sum(passed(run,s) for s in plan['slots'] if cell_key(s)==key)+sum(cell_key(m['slot'])==key and not m['smoke'] for m in active)<100


def p4_active(plan):
    root=Path(plan['p4_run']);active=[]
    for start in root.glob('*/P*-*/attempt*/START.json'):
        if start.with_name('result.json').exists():continue
        meta=read(start);proc=Path('/proc')/str(meta['pid'])
        try:
            if (proc/'stat').read_text().split()[2]!='Z' and b'P4_confirmation_cohort/attempt.py' in (proc/'cmdline').read_bytes():
                meta['external_run']=str(root);active.append(meta)
        except FileNotFoundError:pass
    return active


def begin_p4_pause(run,plan):
    root=Path(plan['p4_run']);stop=root/'STOP'
    assert stop.exists() and read(stop)['owner']=='P5_plaince_bank'
    start=root/'budget_pauses'/run.name/'START.json'
    if not start.exists():
        write(start,{'utc':utc(),'time':read(run/'BUDGET_START.json')['time'],'priority_run':str(run),'reason':'approved P5 priority; exclude this wall interval from P4'})
        event('P4 wall-clock budget paused for P5; actual P4 worker time remains counted.')
        commit('Start P4 budget pause for P5 priority',[HERE/'LOG.md'])


def release_p4(run,plan):
    root=Path(plan['p4_run']);start=root/'budget_pauses'/run.name/'START.json';end=start.with_name('END.json')
    if start.exists() and not end.exists():
        write(end,{'utc':utc(),'time':time.time(),'reason':'P5 generation terminal; resume remaining P4 queue'})
    stop=root/'STOP'
    if stop.exists() and read(stop).get('owner')=='P5_plaince_bank':
        stop.unlink()
        event('P5 generation finished; closed P4 budget pause and released owned P4 launch hold. P5 uploader continues.')
        commit('Resume P4 after P5 generation',[HERE/'LOG.md'])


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
    if changed:commit('Record P5 generation outcomes',[HERE/'LOG.md'])
    return active


def worker_hours(run):
    total=0
    for start in run.glob('*/P*-*/attempt*/START.json'):
        result=start.with_name('result.json');meta=read(start)
        total+=read(result).get('elapsed_s',0) if result.exists() else max(0,time.time()-datetime.datetime.fromisoformat(meta['utc']).timestamp())
    return total/3600


def budget_hit(run,plan):
    path=run/'BUDGET_START.json'
    if not path.exists():return False
    return time.time()>=campaign_deadline(run,plan) or worker_hours(run)>=plan['worker_limit_hours']


def budget_terminal_status(run,slot):
    attempts=records(run,slot)
    return 'BUDGET_STOPPED' if attempts and read(attempts[-1])['status']=='BUDGET_STOPPED' else 'SKIPPED_CAMPAIGN_BUDGET'


def stop_budget_workers(run,active):
    for m in active:
        if not live(m):continue
        path=run/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'CANCEL_REQUEST.json'
        if not path.exists():
            write(path,{'utc':utc(),'time':time.time(),'reason':'P5 registered campaign budget reached'})
            event(f"Budget stop requested for {m['slot']['slot_id']} PID={m['pid']}; preserving partial records.")
            commit('Stop P5 attempt at user time limit',[HERE/'LOG.md'])
            if live(m):os.killpg(m['pid'],signal.SIGTERM)
        elif time.time()-read(path)['time']>60 and live(m):os.killpg(m['pid'],signal.SIGKILL)


def credit(run,meta):
    p=Path(meta.get('external_run',run))/('smoke' if meta['smoke'] else 'models')/meta['slot']['slot_id']/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
    if not p.exists():return 0
    d=read(p)
    if d['pid']!=meta['pid'] or str(d['gpu'])!=str(meta['gpu']) or not 0<=time.time()-d['time']<=8:return 0
    return max(0,min(peak_mib(meta['slot']),int(d['reserved_mib']))-512)


def fits(run,plan,slot,assigned,free):
    if len(assigned)>=plan['max_workers_per_gpu']:return False
    capacity=free+sum(credit(run,m) for m in assigned)
    return capacity>=sum(peak_mib(m['slot']) for m in assigned)+peak_mib(slot)+1024 and free>=peak_mib(slot)+1024


def state_write(run,obj):
    p=run/'STATUS.tmp';p.write_text(__import__('json').dumps({'utc':utc(),**obj},indent=2));os.replace(p,run/'STATUS.json')


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    with (run/'supervisor.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);plan=campaign(run)
        cpu=read(run/'CPU_QUALIFIED.json');assert cpu['pass'],'CPU checks required before unattended launch'
        registration=run/read(run/'REGISTRATION.json')['receipt']
        assert read(registration)['status']=='REMOTE_VERIFIED'
        if not all(terminal(run,s) for s in plan['slots']):
            assert read(Path(plan['p4_run'])/'STOP')['owner']=='P5_plaince_bank'
        assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
        event(f'P5 supervisor started PID={os.getpid()}; cell gates, spare quotas, budget and combined P4/P5 resource limits enforced.')
        commit('Start P5 bounded generation supervisor',[HERE/'LOG.md'])
        while True:
            active=reconcile(run);running={m['slot']['slot_id'] for m in active}
            for m in active:
                elapsed=time.time()-datetime.datetime.fromisoformat(m['utc']).timestamp();limit=3600 if m['smoke'] else 36*3600
                if elapsed>limit+120 and live(m):
                    event(f"Hard timeout fallback for P5-owned process group {m['pid']} ({m['slot']['slot_id']}).")
                    os.killpg(m['pid'],signal.SIGKILL)
            if all(terminal(run,s) for s in plan['slots']) and not active:
                release_p4(run,plan)
                if not (run/'COMPLETE.json').exists():
                    write(run/'COMPLETE.json',{'utc':utc(),'worker_hours':worker_hours(run),'total_slots':len(plan['slots'])})
                    event('P5 generation terminal for all registered slots; uploader continues until remote verification.')
                    commit('Record P5 generation completion',[HERE/'LOG.md'])
                state_write(run,{'phase':'GENERATION_COMPLETE'});return
            if budget_hit(run,plan):
                stop_budget_workers(run,active)
                for s in plan['slots']:
                    if s['slot_id'] not in running:skip(run,s,budget_terminal_status(run,s))
                state_write(run,{'phase':'STOPPING_AT_CAMPAIGN_LIMIT','active':len(active)});time.sleep(10);continue
            if (run/'STOP').exists():state_write(run,{'phase':'STOP_REQUESTED','active':len(active)});time.sleep(10);continue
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
            ready.sort(key=lambda x:x[0]['queue_index'])
            if shutil.disk_usage(run).free<plan['disk_floor_gib']*2**30:
                state_write(run,{'phase':'WAITING_DISK_HEADROOM','active':len(active)});time.sleep(30);continue
            external=p4_active(plan)
            free=gpu_memory()
            for gpu in (0,1,2,3)*2:
                assigned=[m for m in active+external if int(m['gpu'])==gpu]
                item=next((x for x in ready if quota_available(run,plan,x[0],active) and fits(run,plan,x[0],assigned,free[gpu])),None)
                if item is None:continue
                s,smoke=item;ordinal=len(records(run,s,smoke))+1
                if not (run/'BUDGET_START.json').exists():write(run/'BUDGET_START.json',{'utc':utc(),'time':time.time()})
                begin_p4_pause(run,plan)
                log=run/'logs'/(('smoke_' if smoke else '')+s['slot_id'])/f'attempt{ordinal}.log';log.parent.mkdir(parents=True,exist_ok=True)
                event(f"Launching {'SMOKE' if smoke else 'TRAIN'} {s['slot_id']} attempt={ordinal} GPU={gpu}.")
                commit('Launch registered P5 model attempt',[HERE/'LOG.md'])
                with log.open('x') as stream:
                    proc=subprocess.Popen([sys.executable,'-u',str(HERE/'attempt.py'),'--run',str(run),'--slot',s['slot_id'],'--ordinal',str(ordinal)]+(['--smoke'] if smoke else []),
                        stdout=stream,stderr=subprocess.STDOUT,env=environment(gpu),start_new_session=True,cwd=HERE.parents[1])
                meta={'utc':utc(),'pid':proc.pid,'gpu':str(gpu),'slot':s,'smoke':smoke,'ordinal':ordinal,'source_manifest_sha256':sha(Path(s['source'])/'SOURCE.json')}
                write(run/'launches'/f"{'smoke' if smoke else 'train'}_{s['slot_id']}_{ordinal}.json",meta)
                active.append(meta);ready.remove(item);free[gpu]-=peak_mib(s)
            state_write(run,{'phase':'RUNNING','active':[{'slot':m['slot']['slot_id'],'gpu':m['gpu'],'smoke':m['smoke']} for m in active],
                             'external_p4_active':len(external),
                             'terminal':sum(terminal(run,s) for s in plan['slots']),'total':len(plan['slots']),'worker_hours':worker_hours(run),
                             'wall_limit_days':plan['wall_limit_days'],'worker_limit_hours':plan['worker_limit_hours'],
                             'deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,plan),datetime.timezone.utc).isoformat() if (run/'BUDGET_START.json').exists() else None})
            time.sleep(10)


if __name__=='__main__':main()
