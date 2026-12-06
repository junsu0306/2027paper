"""Restart P3 controllers after unexpected exits; never manages other campaigns."""
import argparse, fcntl, os, subprocess, sys, time
from pathlib import Path
from common import HERE, read, write, utc, event, commit, environment


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    with (run/'watch.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        jobs={};counts={'supervise':0,'deliver':0};failures={'supervise':[],'deliver':[]}
        while not (run/'STOP_WATCH').exists():
            for name in ('supervise','deliver'):
                if name=='supervise' and (run/'COMPLETE.json').exists():continue
                if name=='deliver' and ((run/'STOP_UPLOAD').exists() or (run/'DELIVERY_COMPLETE.json').exists()):continue
                child=jobs.get(name)
                if child is not None and child.poll() is None:continue
                now=time.time();failures[name]=[t for t in failures[name] if now-t<3600]
                if child is not None:
                    event(f'P3 {name} controller exited with code {child.returncode}; restart scheduled with backoff.')
                    failures[name].append(now);jobs.pop(name)
                    commit('Record P3 controller restart',[HERE/'LOG.md'])
                if len(failures[name])>=10:continue
                if failures[name] and now-failures[name][-1]<60:continue
                counts[name]+=1;log=run/'logs'/f'{name}_watch_{os.getpid()}_{counts[name]}.log';log.parent.mkdir(parents=True,exist_ok=True)
                with log.open('x') as stream:
                    child=subprocess.Popen([sys.executable,'-u',str(HERE/f'{name}.py'),'--run',str(run)],cwd=HERE.parents[1],
                        stdout=stream,stderr=subprocess.STDOUT,env=environment(),start_new_session=True)
                jobs[name]=child
                entry={'utc':utc(),'pid':child.pid,'watch_pid':os.getpid(),'log':str(log)}
                temp=run/f'{name.upper()}.tmp';temp.write_text(__import__('json').dumps(entry));os.replace(temp,run/f'{name.upper()}.json')
            heartbeat={'utc':utc(),'pid':os.getpid(),'controllers':{k:{'pid':v.pid,'running':v.poll() is None} for k,v in jobs.items()}}
            temp=run/'WATCH_HEARTBEAT.tmp';temp.write_text(__import__('json').dumps(heartbeat));os.replace(temp,run/'WATCH_HEARTBEAT.json')
            if (run/'COMPLETE.json').exists() and (run/'DELIVERY_COMPLETE.json').exists():return
            time.sleep(10)


if __name__=='__main__':main()
