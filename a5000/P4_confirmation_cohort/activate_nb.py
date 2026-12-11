"""Activate a qualified NB plan while preserving worker PIDs, records and budget."""
import argparse,os,signal,shutil,json,subprocess
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit
from supervise import campaign


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--plan',required=True);p.add_argument('--qualification',required=True);a=p.parse_args()
    run=Path(a.run).resolve();path=Path(a.plan).resolve();qualification=Path(a.qualification).resolve();old=campaign(run);new=read(path);cpu=read(qualification)
    assert (run/'STOP').exists() and cpu['pass'] and len(new['slots'])==219
    assert read(run/'delivery/registration_nb_data_v1/REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'
    assert read(run/'delivery'/f'registration_nb_{path.stem}'/'REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in new['slots']}
    assert [s for s in new['slots'] if s['group']!='NB']==old['slots']
    assert new['wall_limit_days']==old['wall_limit_days']==1 and new['worker_limit_hours']==old['worker_limit_hours']==192
    assert new['extension']['budget_start_unchanged']==read(run/'BUDGET_START.json')
    supervisor=read(run/'SUPERVISE.json');pid=supervisor['pid'];proc=Path('/proc')/str(pid)
    if proc.exists():
        assert b'P4_confirmation_cohort/supervise.py' in (proc/'cmdline').read_bytes()
        os.kill(pid,signal.SIGSTOP)
    try:
        history=run/'qualification_history';history.mkdir(exist_ok=True)
        current=run/'CPU_QUALIFIED.json';archive=history/f"{new['extension']['parent_plan']}.cpu.json"
        if not archive.exists():shutil.copyfile(current,archive)
        temp=run/'CPU_QUALIFIED.tmp';shutil.copyfile(qualification,temp);os.replace(temp,current)
        pointer=run/'ACTIVE_PLAN.tmp';pointer.write_text(json.dumps({'path':path.name}));os.replace(pointer,run/'ACTIVE_PLAN.json')
        write(run/f'ACTIVATED_{path.stem}.json',{'utc':utc(),'previous_plan':new['extension']['parent_plan'],'plan':path.name,
              'plan_sha256':sha(path),'qualification_sha256':sha(qualification),'prior_supervisor_pid':pid,'existing_worker_processes_untouched':True,
              'budget_start':read(run/'BUDGET_START.json')})
        event(f'Activated {path.name}: NB87 first, 219 total, existing 132 slots and source snapshots preserved. Qualified 94 routes; GTSRB10 data and NB plan remotely verified. Existing training PIDs and 24-hour budget unchanged. Supervisor restart applies new priority.')
        commit('Activate verified NB-first P4 execution plan',[HERE/'LOG.md'])
        if proc.exists():os.kill(pid,signal.SIGTERM);os.kill(pid,signal.SIGCONT)
        # Only this temporary dispatch hold is cleared; all other controls are preserved.
        assert 'NB priority update' in (run/'STOP').read_text()
        (run/'STOP').unlink()
    except BaseException:
        if proc.exists():os.kill(pid,signal.SIGCONT)
        raise
    print('Activated',path.name,'NB87 first; watchdog restarts scheduler, existing workers continue')


if __name__=='__main__':main()
