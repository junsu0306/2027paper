"""Persistent P2 queue: prerequisite gates, bounded retries and GPU admission."""
import argparse
import fcntl
import os
import subprocess
import sys
import time
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,environment,gpu_memory,peak_mib


def campaign(run):
    pointer=run/'ACTIVE_PLAN.json'
    return read(run/read(pointer)['path'] if pointer.exists() else run/'plan.json')


def live(meta):
    p=Path('/proc')/str(meta['pid'])
    try:return p.exists() and (p/'stat').read_text().split()[2]!='Z' and b'P2_principle_assets/attempt.py' in (p/'cmdline').read_bytes()
    except FileNotFoundError:return False


def records(run,slot,smoke=False):
    return sorted((run/('smoke' if smoke else 'models')/slot['slot_id']).glob('attempt*/result.json'))


def terminal(run,slot):
    rs=[read(p) for p in records(run,slot)]
    return any(r['status']=='VALID' for r in rs) or len(rs)>=slot['max_attempts']


def gate_name(slot):return slot.get('smoke_key') or f"{slot['group']}_{slot['variant']}"


def memory_credit(run,meta,nvidia_usage):
    if meta['pid'] in nvidia_usage:return nvidia_usage[meta['pid']]
    path=run/('smoke' if meta['smoke'] else 'models')/meta['slot']['slot_id']/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
    if not path.exists():return 0
    d=read(path)
    if d['pid']!=meta['pid'] or str(d['gpu'])!=str(meta['gpu']) or not 0<=time.time()-d['time']<=8:return 0
    # Allocator-reserved memory is a lower bound on total process GPU use.
    # Leave an additional 512 MiB uncredited for sampling skew/cache changes.
    return max(0,min(peak_mib(meta['slot']),int(d['reserved_mib']))-512)


def reconcile(run):
    active=[];changed=False
    for mode in ('smoke','models'):
        for start in run.glob(f'{mode}/*/attempt*/START.json'):
            meta=read(start);result=start.with_name('result.json')
            if not result.exists():
                if live(meta):active.append(meta);continue
                write(result,{'status':'GENERATION_FAILED','valid':False,'smoke_pass':False,'slot_id':meta['slot']['slot_id'],
                     'smoke':meta['smoke'],'attempt':meta['ordinal'],'family':meta['slot']['family'],
                     'variant':meta['slot']['variant'],'group':meta['slot']['group'],'seed_id':meta['slot']['seed_id'],
                     'source':meta['slot']['source'],'error':'recorded worker exited without result','finished_utc':utc()})
            marker=run/'observed'/result.relative_to(run)
            if marker.exists():continue
            d=read(result)
            if meta['smoke']:
                gate=run/'smoke_gates'/(gate_name(meta['slot'])+'.json')
                if not gate.exists():write(gate,{'pass':d.get('smoke_pass',False),'utc':utc(),'result':str(result),
                                               'source_manifest_sha256':meta['source_manifest_sha256']})
            event(f"{'SMOKE' if meta['smoke'] else 'TRAIN'} finished {d['slot_id']} attempt={d['attempt']}: {d['status']}; smoke_pass={d.get('smoke_pass',False)}. record={result.relative_to(run)}")
            write(marker,{'utc':utc(),'result_sha256':sha(result)})
            changed=True
    if changed:commit('P2 record generation outcomes',[HERE/'LOG.md'])
    return active


def hold_reason(run,plan,slot):
    if slot['dataset']=='tinyimagenet' and not plan.get('tiny_reference'):
        return 'WAITING_RECEIVER_REFERENCE'
    if slot['role']=='normal' and not slot.get('normal_recipe_ready'):return 'WAITING_EXACT_NORMAL_RECIPE'
    gate=run/'smoke_gates'/(gate_name(slot)+'.json')
    if not gate.exists():return 'WAITING_SMOKE'
    d=read(gate)
    if not d['pass']:return 'BLOCKED_SMOKE'
    if d['source_manifest_sha256']!=sha(Path(slot['source'])/'SOURCE.json'):return 'WAITING_SOURCE_SMOKE'
    return None


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    lock=(run/'supervisor.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    event(f'P2 supervisor started PID={os.getpid()}; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.')
    commit('P2 start persistent generation queue',[HERE/'LOG.md'])
    while True:
        active=reconcile(run);plan=campaign(run)
        if (run/'STOP').exists():
            if not active:return
            time.sleep(10);continue
        running={m['slot']['slot_id'] for m in active}
        ready=[(s,False) for s in plan['slots'] if s['slot_id'] not in running and not terminal(run,s) and not hold_reason(run,plan,s)]
        for sid in plan.get('smoke_queue',[]):
            s=next(s for s in plan['slots'] if s['slot_id']==sid)
            matching=[p for p in records(run,s,True) if read(p).get('source_manifest_sha256')==sha(Path(s['source'])/'SOURCE.json')]
            if sid not in running and not matching:ready.append((s,True))
        ready.sort(key=lambda x:(x[0]['group'],0 if x[0]['variant']=='adapt-l10' else 1,not x[1]))
        free=gpu_memory()
        observed=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid,used_gpu_memory','--format=csv,noheader,nounits'],text=True)
        own_usage={int(a):int(b) for a,b in (line.split(',') for line in observed.splitlines()) if b.strip().isdigit()}
        for gpu in (0,1,2,3)*2:
            assigned=[m for m in active if int(m['gpu'])==gpu]
            if len(assigned)>=2:continue
            capacity=free[gpu]+sum(memory_credit(run,m,own_usage) for m in assigned)
            item=next((x for x in ready if capacity>=sum(peak_mib(m['slot']) for m in assigned)+peak_mib(x[0])+1024 and free[gpu]>=peak_mib(x[0])+1024),None)
            if item is None:continue
            slot,smoke=item;mode='smoke' if smoke else 'models'
            ordinal=len(records(run,slot,smoke))+1
            if (run/mode/slot['slot_id']/f'attempt{ordinal}').exists():
                raise RuntimeError('unresolved attempt directory: '+slot['slot_id'])
            log=run/'logs'/(('smoke_' if smoke else '')+slot['slot_id'])/f'attempt{ordinal}.log';log.parent.mkdir(parents=True,exist_ok=True)
            event(f"Launching {'SMOKE' if smoke else 'TRAIN'} {slot['slot_id']} attempt={ordinal} GPU={gpu}; other held prerequisites do not block ready requested work.")
            commit('P2 launch requested model attempt',[HERE/'LOG.md'])
            with log.open('x') as stream:
                proc=subprocess.Popen([sys.executable,'-u',str(HERE/'attempt.py'),'--run',str(run),'--slot',slot['slot_id'],'--ordinal',str(ordinal)]+(['--smoke'] if smoke else []),
                    stdout=stream,stderr=subprocess.STDOUT,env=environment(gpu),start_new_session=True,cwd=HERE.parents[1])
            meta={'pid':proc.pid,'gpu':str(gpu),'slot':slot,'smoke':smoke,'ordinal':ordinal}
            active.append(meta);ready.remove(item)
        time.sleep(10)


if __name__=='__main__':main()
