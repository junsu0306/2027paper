"""Approved P6 priority queue, sharing capacity with draining P4 workers."""
import argparse, collections, datetime, fcntl, os, signal, statistics, subprocess, sys, time, shutil
from pathlib import Path
import carryover
import p8_extension
from common import HERE, read, write, sha, utc, event, commit, environment, gpu_memory, peak_mib, campaign_deadline


def campaign(run):
    pointer=run/'ACTIVE_PLAN.json'
    return read(run/read(pointer)['path'] if pointer.exists() else run/'plan.json')


def live(meta):
    p=Path('/proc')/str(meta['pid'])
    try:
        command=(p/'cmdline').read_bytes()
        owner=bool(meta.get('budget_run') and meta.get('artifact_run'))
        match=b'P6_scaling_cohort/attempt.py' in command or (owner and b'P4_confirmation_cohort/attempt.py' in command and str(meta['artifact_run']).encode() in command)
        return p.exists() and (p/'stat').read_text().split()[2]!='Z' and match
    except FileNotFoundError:return False


def artifact_root(run,slot):return Path(slot.get('artifact_run',run))


def tasks(plan):return plan['slots']+carryover.tasks(plan)+p8_extension.tasks(plan)


def records(run,slot,smoke=False):
    return sorted((artifact_root(run,slot)/('smoke' if smoke else 'models')/slot['slot_id']).glob('attempt*/result.json'))


def passed(run,slot):return any(read(p).get('status')=='VALID' for p in records(run,slot))


def terminal(run,slot):
    if slot.get('excluded_by_user'):return True
    return (artifact_root(run,slot)/'slot_status'/f"{slot['slot_id']}.json").exists() or passed(run,slot) or len(records(run,slot))>=slot['max_attempts']


def skip(run,slot,reason):
    path=artifact_root(run,slot)/'slot_status'/f"{slot['slot_id']}.json"
    if path.exists() or terminal(run,slot):return
    write(path,{'utc':utc(),'slot_id':slot['slot_id'],'status':reason,'attempts_completed':len(records(run,slot)),
                'reason_detail':slot.get('pre_skip_reason') or ('registered first-three failure stop' if (run/'cell_holds'/f"{slot.get('quota_key',slot['slot_id'])}.json").exists() else reason),
                'valid':False,'checkpoint':None,'attempt':None,'model_partition':slot['model_partition']})
    event(f"{slot['slot_id']} {reason}; retained as a terminal non-success, no unregistered replacement.")
    p8_extension.record_event(slot,f"{slot['slot_id']} {reason}; terminal non-success retained.")
    commit('Record P6 conditional slot outcome',[HERE/'LOG.md'])


def cell_key(slot):
    return slot.get('quota_key',slot['slot_id'])


def peers(plan,slot):
    return [s for s in plan['slots'] if cell_key(s)==cell_key(slot)]


def cell_failure_gate(run,plan,slot):
    first=sorted((s for s in peers(plan,slot) if not s.get('spare',False)),key=lambda s:s['round'])[:3]
    return len(first)==3 and all(len(rs:=records(run,s))>=s['max_attempts'] and all(read(p)['status']=='INVALID' for p in rs) for s in first)


def dependency(run,plan,slot):
    import capacity
    if capacity.blocked(run,plan,slot):return 'WAIT_CAPACITY_PROFILE_REVIEW'
    if slot.get('excluded_by_user'):return 'SKIPPED_CANCELLED'
    if slot.get('pre_skip'):return slot['pre_skip']
    if slot.get('p8_extension'):return p8_extension.dependency(run,plan,slot)
    if slot['slot_id'] in plan.get('p8_extension',{}).get('transferred_slot_ids',[]):return 'SKIPPED_TRANSFERRED_TO_P8'
    modern=bool(plan.get('priority_policy'))
    if modern:
        import priority_v10
        reason=priority_v10.dependency(run,plan,slot)
        if reason:return reason
    elif slot['slot_id'] in plan.get('held_seed_retries',[]):return 'WAIT_C100_RECIPE_DIAGNOSIS'
    parallel=slot.get('concurrent_recovery',False) or modern
    fast=[s for s in plan['slots'] if s.get('warm_parent')]
    if not parallel and not slot.get('warm_parent') and any(not terminal(run,s) for s in fast):return 'WAIT_PRIORITY_TINY_QUEST8_FAST'
    urgent=[s for s in plan['slots'] if s.get('tiny_quest8_extension') and not s.get('route_recovery')]
    is_urgent=slot.get('tiny_quest8_extension') and not slot.get('route_recovery')
    if not parallel and not is_urgent and any(not terminal(run,s) for s in urgent):return 'WAIT_PRIORITY_TINY_QUEST8'
    if slot.get('carryover'):return carryover.dependency(run,plan,slot)
    if plan.get('carryover') and slot['group']!='QT' and not is_urgent and not parallel and not all(terminal(run,s) for s in carryover.tasks(plan)):
        return 'WAIT_NB2_HANDOFF'
    if slot.get('pre_skip'):return slot['pre_skip']
    key=cell_key(slot);same=peers(plan,slot)
    if cell_failure_gate(run,plan,slot):
        hold=run/'cell_holds'/f'{key}.json'
        if not hold.exists():
            write(hold,{'utc':utc(),'cell':key,'reason':'first three main slots each exhausted three INVALID attempts; remaining group stopped for receiver review'})
            event(f'P6 group {key} stopped by registered first-three failure rule; other groups continue.')
            commit('Record P6 group failure stop',[HERE/'LOG.md'])
        return 'SKIPPED_CONDITION'
    if slot['smoke_key'] in read(run/plan.get('cpu_qualification','CPU_QUALIFIED.json')).get('failed_routes',{}):return 'SKIPPED_SMOKE_FAILED'
    g=gate(run,slot)
    if g.exists() and not read(g)['pass']:return 'SKIPPED_SMOKE_FAILED'
    main=[s for s in same if not s.get('spare',False)]
    if slot.get('spare',False):
        if not all(terminal(run,s) for s in plan['slots'] if not s.get('spare',False)):return 'WAIT_MAIN_GROUPS'
        if not all(terminal(run,s) for s in main):return 'WAIT_MAIN_CELL'
        if sum(passed(run,s) for s in same)>=len(main):return 'SKIPPED_CONDITION'
        if any(not terminal(run,s) for s in same if s.get('spare',False) and s['round']<slot['round']):return 'WAIT_SPARE_ORDER'
    elif slot['round']>3 and not all(terminal(run,s) for s in main if s['round']<=3):
        import recipe_review
        if not recipe_review.first_three_release(run,plan,slot):return 'WAIT_FIRST_THREE'
    return None


def quota_available(run,plan,slot,active):
    if slot.get("p8_extension"):return p8_extension.quota_available(run,plan,slot,active)
    import recipe_review
    if not recipe_review.revision_quota_available(run,plan,slot,active):return False
    if plan.get('priority_policy'):
        import priority_v10
        if not priority_v10.receiver_quota_available(run,plan,slot,active):return False
    if slot.get('carryover'):return carryover.quota_available(plan,slot,active)
    if not slot.get('spare',False):return True
    same=peers(plan,slot);target=sum(not s.get('spare',False) for s in same)
    return sum(passed(run,s) for s in same)+sum(cell_key(m['slot'])==cell_key(slot) and not m['smoke'] for m in active)<target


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
    assert stop.exists() and read(stop)['owner']=='P6_scaling_cohort'
    if not plan.get('pause_p4_wall_clock',False):return
    start=root/'budget_pauses'/run.name/'START.json'
    if not start.exists():
        write(start,{'utc':utc(),'time':read(run/'BUDGET_START.json')['time'],'priority_run':str(run),'reason':'approved P6 priority; exclude this wall interval from P4'})
        event('P4 wall-clock budget paused for P6; actual P4 worker time remains counted.')
        commit('Start P4 budget pause for P6 priority',[HERE/'LOG.md'])


def release_p4(run,plan):
    if plan.get('preserve_p4_hold'):
        path=run/'P4_RESUME_DEFERRED_GPU3.json'
        if not path.exists():
            write(path,{'utc':utc(),'reason':'GPU3 reserved for another experiment; preserve P4 launch hold'})
            event('P4 automatic resume deferred while GPU3 is reserved for another experiment.')
            commit('Preserve GPU reservation after P6 completion',[HERE/'LOG.md'])
        return
    root=Path(plan['p4_run']);start=root/'budget_pauses'/run.name/'START.json';end=start.with_name('END.json')
    if start.exists() and not end.exists():
        write(end,{'utc':utc(),'time':time.time(),'reason':'P6 generation terminal; resume remaining P4 queue'})
    stop=root/'STOP'
    if stop.exists() and read(stop).get('owner')=='P6_scaling_cohort':
        stop.unlink()
        event('P6 generation finished; closed P4 budget pause and released owned P4 launch hold. P6 uploader continues.')
        commit('Resume P4 after P6 generation',[HERE/'LOG.md'])


def gate(run,slot):return artifact_root(run,slot)/'smoke_gates'/f"{slot['smoke_key']}.json"


def worker_starts(run):
    return sorted(p for kind in ('models','smoke') for p in (run/kind).glob('P*-*/attempt*/START.json'))+p8_extension.starts(run)


def reconcile(run):
    active=[];changed=False
    # Launch records survive a worker dying before it can publish START.json.
    for launch in sorted([*(run/'launches').glob('*.json'),*(run/'p8_launches').glob('*.json')]):
        m=read(launch);path=artifact_root(run,m['slot'])/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"
        if not (path/'START.json').exists() and not live(m):write(path/'START.json',m)
    for start in worker_starts(run):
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
        marker=run/'observed'/result.relative_to(run) if result.is_relative_to(run) else run/'observed/p8'/result.relative_to(artifact_root(run,meta['slot']))
        if marker.exists():continue
        d=read(result)
        if meta['smoke'] and not gate(run,meta['slot']).exists():
            write(gate(run,meta['slot']),{'pass':d.get('smoke_pass',False),'utc':utc(),'result':str(result),
                                        'source_manifest_sha256':meta['source_manifest_sha256']})
        event(f"{'SMOKE' if meta['smoke'] else 'TRAIN'} finished {d['slot_id']} attempt={d['attempt']}: {d['status']}; smoke_pass={d.get('smoke_pass',False)}.")
        p8_extension.record_event(meta['slot'],f"{'SMOKE' if meta['smoke'] else 'TRAIN'} finished {d['slot_id']} attempt={d['attempt']}: {d['status']}.")
        write(marker,{'utc':utc(),'result_sha256':sha(result)});changed=True
    if changed:commit('Record P6 generation outcomes',[HERE/'LOG.md'])
    return active


def worker_hours(run):
    total=0
    for start in worker_starts(run):
        result=start.with_name('result.json');meta=read(start)
        total+=read(result).get('elapsed_s',0) if result.exists() else max(0,time.time()-datetime.datetime.fromisoformat(meta['utc']).timestamp())
    return (total+carryover.worker_seconds(run,campaign(run)))/3600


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
        path=artifact_root(run,m['slot'])/('smoke' if m['smoke'] else 'models')/m['slot']['slot_id']/f"attempt{m['ordinal']}"/'CANCEL_REQUEST.json'
        if not path.exists():
            write(path,{'utc':utc(),'time':time.time(),'reason':'P6 registered campaign budget reached'})
            event(f"Budget stop requested for {m['slot']['slot_id']} PID={m['pid']}; preserving partial records.")
            commit('Stop P6 attempt at user time limit',[HERE/'LOG.md'])
            if live(m):os.killpg(m['pid'],signal.SIGTERM)
        elif time.time()-read(path)['time']>60 and live(m):os.killpg(m['pid'],signal.SIGKILL)


def credit(run,meta):
    p=Path(meta.get('external_run',meta.get('artifact_run',meta['slot'].get('artifact_run',run))))/('smoke' if meta['smoke'] else 'models')/meta['slot']['slot_id']/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
    if not p.exists():return 0
    d=read(p)
    if d['pid']!=meta['pid'] or str(d['gpu'])!=str(meta['gpu']) or not 0<=time.time()-d['time']<=8:return 0
    return max(0,min(peak_mib(meta['slot']),int(d['reserved_mib']))-512)


def reserved_peak(plan,meta):
    profile=plan.get('running_reservations',{}).get(str(meta.get('pid')))
    if profile and profile['slot_id']==meta['slot']['slot_id'] and profile['ordinal']==meta['ordinal'] and profile['source_manifest_sha256']==meta.get('source_manifest_sha256'):
        margin=profile.get('margin_mib',2048)
        assert margin>=1024 and profile['reserved_mib']>=profile['observed_peak_mib']+margin
        return profile['reserved_mib']
    return peak_mib(meta['slot'])


def fits(run,plan,slot,assigned,free):
    import capacity
    if capacity.blocked(run,plan,slot) or any(capacity.blocked(run,plan,m['slot']) for m in assigned):return False
    if len(assigned)>=plan['max_workers_per_gpu']:return False
    capacity=free+sum(credit(run,m) for m in assigned)
    return capacity>=sum(reserved_peak(plan,m) for m in assigned)+peak_mib(slot)+1024 and free>=peak_mib(slot)+1024


def allowed_gpus(plan):
    value=tuple(plan.get('allowed_gpus',(0,1,2,3)))
    assert value and len(set(value))==len(value) and all(g in (0,1,2,3) for g in value)
    return value


def state_write(run,obj):
    p=run/'STATUS.tmp';p.write_text(__import__('json').dumps({'utc':utc(),**obj},indent=2));os.replace(p,run/'STATUS.json')


def dispatch_candidate(run,plan,ready,active,gpu,free,borrow=False):
    from resource_policy import slot_allowed,worker_cap
    if gpu not in allowed_gpus(plan):return None
    if len(active)>=plan.get('total_worker_limit',len(allowed_gpus(plan))*plan['max_workers_per_gpu']):return None
    if sum(int(m['gpu'])==gpu for m in active)>=worker_cap(plan,gpu):return None
    import priority_v10
    if plan.get('priority_policy',{}).get('parallel_main_groups'):
        ready.sort(key=lambda x:priority_v10.dispatch_order(x[0],plan,active))
    assigned=[m for m in active if int(m['gpu'])==gpu]
    return next((x for x in ready if slot_allowed(plan,x[0],gpu) and quota_available(run,plan,x[0],active)
        and (not plan.get('priority_policy') or priority_v10.admit(run,plan,x[0],active,gpu,borrow=borrow))
        and fits(run,plan,x[0],assigned,free)),None)


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    with (run/'supervisor.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);plan=campaign(run)
        cpu=read(run/plan.get('cpu_qualification','CPU_QUALIFIED.json'));assert cpu['pass'],'CPU checks required before unattended launch'
        registration=run/read(run/'REGISTRATION.json')['receipt']
        assert read(registration)['status']=='REMOTE_VERIFIED'
        prefix=read(run/'REGISTRATION.json')['prefix']
        assert read(registration)['files_sha256'][prefix+'/plan.json']==sha(run/read(run/'ACTIVE_PLAN.json')['path'])
        if not all(terminal(run,s) for s in tasks(plan)):
            assert read(Path(plan['p4_run'])/'STOP')['owner']=='P6_scaling_cohort'
        assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
        p8_extension.verify(plan)
        event(f'P6 supervisor started PID={os.getpid()}; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.')
        commit('Start P6 bounded generation supervisor',[HERE/'LOG.md'])
        while True:
            active=reconcile(run)+carryover.active(run,plan);running={m['slot']['slot_id'] for m in active}
            p8_extension.maintain(run,plan,active)
            import capacity
            capacity.observe(run,plan,active)
            for m in active:
                from runtime_limits import attempt_limit_seconds
                elapsed=time.time()-datetime.datetime.fromisoformat(m['utc']).timestamp();limit=attempt_limit_seconds(plan,m['smoke'])
                if elapsed>limit+120 and live(m):
                    event(f"Hard timeout fallback for P6-owned process group {m['pid']} ({m['slot']['slot_id']}).")
                    os.killpg(m['pid'],signal.SIGKILL)
            if all(terminal(run,s) for s in tasks(plan)) and not active:
                release_p4(run,plan)
                if not (run/'COMPLETE.json').exists():
                    write(run/'COMPLETE.json',{'utc':utc(),'worker_hours':worker_hours(run),'total_slots':len(plan['slots']),'carryover_slots':len(plan.get('carryover',{}).get('slots',[]))})
                    event('P6 generation terminal for all registered slots; uploader continues until remote verification.')
                    commit('Record P6 generation completion',[HERE/'LOG.md'])
                state_write(run,{'phase':'GENERATION_COMPLETE'});return
            if budget_hit(run,plan):
                stop_budget_workers(run,active)
                for s in tasks(plan):
                    if s['slot_id'] not in running:skip(run,s,budget_terminal_status(run,s))
                state_write(run,{'phase':'STOPPING_AT_CAMPAIGN_LIMIT','active':len(active)});time.sleep(10);continue
            if (run/'STOP').exists():state_write(run,{'phase':'STOP_REQUESTED','active':len(active)});time.sleep(10);continue
            ready=[];reserved_gates={m['slot']['smoke_key'] for m in active if m['smoke']}
            for s in tasks(plan):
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
            ready.sort(key=lambda x:carryover.order(x[0],plan))
            if shutil.disk_usage(run).free<plan['disk_floor_gib']*2**30:
                state_write(run,{'phase':'WAITING_DISK_HEADROOM','active':len(active)});time.sleep(30);continue
            external=[m for m in p4_active(plan) if m['pid'] not in {a['pid'] for a in active}]
            free=gpu_memory()
            import priority_v10
            # Complete baseline admission on every GPU before borrowing idle positions.
            rounds=((borrow,gpu) for borrow in priority_v10.admission_rounds(plan)
                    for gpu in allowed_gpus(plan)*plan['max_workers_per_gpu'])
            for borrow,gpu in rounds:
                item=dispatch_candidate(run,plan,ready,active+external,gpu,free[gpu],borrow=borrow)
                if item is None:continue
                s,smoke=item;ordinal=p8_extension.ordinal(s,len(records(run,s,smoke)),smoke)
                if not (run/'BUDGET_START.json').exists():write(run/'BUDGET_START.json',{'utc':utc(),'time':time.time()})
                begin_p4_pause(run,plan)
                log=artifact_root(run,s)/'logs'/(('smoke_' if smoke else '')+s['slot_id'])/f'attempt{ordinal}.log';log.parent.mkdir(parents=True,exist_ok=True)
                event(f"Launching {'SMOKE' if smoke else 'TRAIN'} {s['slot_id']} attempt={ordinal} GPU={gpu}.")
                p8_extension.record_event(s,f"Launching {'SMOKE' if smoke else 'TRAIN'} {s['slot_id']} attempt={ordinal} GPU={gpu}.")
                commit('Launch registered P6 model attempt',[HERE/'LOG.md'])
                with log.open('x') as stream:
                    command=carryover.command(run,s,ordinal,smoke) if s.get('carryover') else [sys.executable,'-u',str(HERE/'attempt.py'),'--run',str(artifact_root(run,s)),'--slot',s['slot_id'],'--ordinal',str(ordinal)]+(['--smoke'] if smoke else [])
                    proc=subprocess.Popen(command,
                        stdout=stream,stderr=subprocess.STDOUT,env=environment(gpu),start_new_session=True,cwd=HERE.parents[1])
                meta={'utc':utc(),'pid':proc.pid,'gpu':str(gpu),'slot':s,'smoke':smoke,'ordinal':ordinal,'source_manifest_sha256':sha(Path(s['source'])/'SOURCE.json')}
                if s.get('p8_extension'):meta.update(artifact_run=s['artifact_run'],external_run=s['artifact_run'])
                if s.get('carryover'):
                    meta.update(artifact_run=s['artifact_run'],external_run=s['artifact_run'],budget_run=str(run))
                    write(Path(s['artifact_run'])/'launches'/f"{'smoke' if smoke else 'train'}_{s['slot_id']}_{ordinal}.json",meta)
                write(run/('p8_launches' if s.get('p8_extension') else 'carryover_launches' if s.get('carryover') else 'launches')/f"{'smoke' if smoke else 'train'}_{s['slot_id']}_{ordinal}.json",meta)
                active.append(meta);ready.remove(item);free[gpu]-=peak_mib(s)
            state_write(run,{'phase':'RUNNING','active':[{'slot':m['slot']['slot_id'],'gpu':m['gpu'],'smoke':m['smoke']} for m in active],
                             'external_p4_active':len(external),'carryover_terminal':sum(terminal(run,s) for s in carryover.tasks(plan)),
                             'carryover_total':len(carryover.tasks(plan)),
                             'terminal':sum(terminal(run,s) for s in plan['slots']),'total':len(plan['slots']),'worker_hours':worker_hours(run),
                             'priority_policy':priority_v10.status(run,plan,active+external) if plan.get('priority_policy') else None,
                             'wall_limit_days':plan['wall_limit_days'],'worker_limit_hours':plan['worker_limit_hours'],
                             'deadline_utc':datetime.datetime.fromtimestamp(campaign_deadline(run,plan),datetime.timezone.utc).isoformat() if (run/'BUDGET_START.json').exists() else None})
            time.sleep(10)


if __name__=='__main__':main()
