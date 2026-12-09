"""Seal registration and start P5 after remote verification, retaining P4 workers."""
import argparse, os, signal, subprocess, sys
from pathlib import Path
from common import HERE, read, write, sha, utc, event, commit, environment
from deliver import copy, seal, transfer


def package(run):
    plan=read(run/'plan.json');cpu=read(run/'CPU_QUALIFIED.json');assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    root=run/'delivery/registration';payload=root/'payload';dest=payload/'_registration'/run.name
    if not (root/'READY.json').exists():
        for name in ('REQUEST.md','prediction.md','SLOTS.json','EXECUTION_20261209.md','LOG.md'):
            copy(HERE/name,dest/name)
        for p in HERE.glob('*.py'):copy(p,dest/'controller'/p.name)
        for name in ('plan.json','CPU_QUALIFIED.json'):copy(run/name,dest/name)
        source=Path(plan['slots'][0]['source'])
        for name in ('SOURCE.json','CHANGES.diff','P5_PROVENANCE.json','P4_CHANGES.diff'):
            copy(source/name,dest/'source'/name)
        for p in (run/'adapted').iterdir():copy(p,dest/'adapted'/p.name)
        seal(root,payload,'metadata','registration')
    if not (root/'REMOTE_VERIFIED.json').exists():transfer(root,plan)
    assert read(root/'REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'


def activate(run):
    plan=read(run/'plan.json');cpu=read(run/'CPU_QUALIFIED.json');receipt=read(run/'delivery/registration/REMOTE_VERIFIED.json')
    assert cpu['pass'] and receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][f'_registration/{run.name}/plan.json']==sha(run/'plan.json')
    for p in HERE.glob('*.py'):
        assert receipt['files_sha256'][f'_registration/{run.name}/controller/{p.name}']==sha(p)
    p4=Path(plan['p4_run']);assert read(p4/'STOP')['owner']=='P5_plaince_bank'
    prior=read(p4/'SUPERVISE.json');proc=Path('/proc')/str(prior['pid'])
    assert b'P4_confirmation_cohort/supervise.py' in (proc/'cmdline').read_bytes()
    assert str(p4).encode() in (proc/'cmdline').read_bytes()
    # Only the scheduler is replaced so it observes the newly registered wall pause.
    os.kill(prior['pid'],signal.SIGTERM)
    existing=[]
    for start in p4.glob('*/P*-*/attempt*/START.json'):
        if not start.with_name('result.json').exists():existing.append(read(start))
    log=run/'logs/watch.log';log.parent.mkdir(parents=True,exist_ok=True)
    with log.open('x') as stream:
        child=subprocess.Popen([sys.executable,'-u',str(HERE/'watch.py'),'--run',str(run)],
            stdout=stream,stderr=subprocess.STDOUT,env=environment(),cwd=HERE.parents[1],start_new_session=True)
    write(run/'ACTIVATED.json',{'utc':utc(),'watch_pid':child.pid,'plan_sha256':sha(run/'plan.json'),
        'registration_receipt_sha256':sha(run/'delivery/registration/REMOTE_VERIFIED.json'),
        'p4_supervisor_restarted':prior['pid'],'p4_workers_preserved':existing,
        'p4_worker_signals_sent':False,'p4_uploader':read(p4/'DELIVER.json')})
    event(f'P5 activated after CPU and remote registration checks, watch PID={child.pid}. Existing P4 workers preserved; only P4 supervisor restarted to load wall-budget pause handling. P5 owns free capacity until generation completes.')
    commit('Activate P5 priority generation and delivery',[HERE/'LOG.md'])
    print('P5 watch PID',child.pid,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('package','activate'));p.add_argument('--run',required=True);a=p.parse_args()
    (package if a.action=='package' else activate)(Path(a.run).resolve())
