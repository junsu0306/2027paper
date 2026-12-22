"""Restart only the P8 uploader; GPU admission belongs to the P6 supervisor."""
import argparse,fcntl,json,os,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'P6_scaling_cohort'))
import common as C


def main(run):
    with (run/'upload_watch.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        child=None;last=0.;count=0
        while not (run/'STOP_UPLOAD_WATCH').exists() and not (run/'DELIVERY_COMPLETE.json').exists():
            if not (run/'STOP_UPLOAD').exists() and (child is None or child.poll() is not None) and time.time()-last>=60:
                count+=1;log=run/'logs'/f'upload_watch_{os.getpid()}_{count}.log';log.parent.mkdir(parents=True,exist_ok=True)
                with log.open('x') as stream:
                    child=subprocess.Popen([sys.executable,'-u',str(HERE/'upload.py'),'--run',str(run)],
                        env=C.environment(),stdout=stream,stderr=subprocess.STDOUT,start_new_session=True,cwd=C.REPO)
                last=time.time()
                with (HERE/'LOG.md').open('a') as stream:stream.write(f'\n- {C.utc()} — P8 uploader started PID {child.pid}; log {log}.\n')
            temp=run/'UPLOAD_WATCH.tmp';temp.write_text(json.dumps({'utc':C.utc(),'pid':os.getpid(),
                'uploader_pid':child.pid if child else None,'running':child is not None and child.poll() is None}))
            os.replace(temp,run/'UPLOAD_WATCH.json');time.sleep(10)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();main(Path(a.run).resolve())
