"""Launch the persistent P4 watchdog after committed preflight qualification."""
import argparse, os, subprocess, sys
from pathlib import Path
from common import HERE, REPO, read, write, utc, event, commit, environment


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    assert read(run/'CPU_QUALIFIED.json')['pass']
    for name in ('REQUEST.md','prediction.md','SLOTS.json'):
        subprocess.run(['git','ls-files','--error-unmatch',str((HERE/name).relative_to(REPO))],cwd=REPO,check=True,stdout=subprocess.DEVNULL)
    marker=run/'WATCH.json'
    if marker.exists():
        d=read(marker);proc=Path('/proc')/str(d['pid'])
        if proc.exists() and b'P4_confirmation_cohort/watch.py' in (proc/'cmdline').read_bytes():
            print('P4 watchdog already running:',d['pid']);return
    log=run/'logs/watch.log';log.parent.mkdir(parents=True,exist_ok=True)
    with log.open('a') as stream:
        child=subprocess.Popen([sys.executable,'-u',str(HERE/'watch.py'),'--run',str(run)],cwd=REPO,
                               stdout=stream,stderr=subprocess.STDOUT,env=environment(),start_new_session=True)
    if marker.exists():marker=run/f'WATCH_{child.pid}.json'
    write(marker,{'utc':utc(),'pid':child.pid,'log':str(log),'run':str(run)})
    event(f'P4 unattended watchdog launched PID={child.pid}; registered route gates, 24-hour stop and incremental uploader are active.')
    commit('Launch P4 long-running generation queue',[HERE/'LOG.md'])
    print('P4 watchdog PID',child.pid)


if __name__=='__main__':main()
