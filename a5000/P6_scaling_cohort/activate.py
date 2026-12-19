"""Seal registration and start P6 after remote verification, retaining P4 workers."""
import argparse, os, signal, subprocess, sys
from pathlib import Path
from common import HERE, read, write, sha, utc, event, commit, environment
from deliver import copy, seal, transfer
from supervise import campaign


def package(run,transfer_now=True):
    plan=campaign(run);cpu=read(run/plan.get('cpu_qualification','CPU_QUALIFIED.json'));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    plan_path=run/read(run/'ACTIVE_PLAN.json')['path'];root=run/'delivery'/('registration_'+plan_path.stem);payload=root/'payload';dest=payload/'_registration'/run.name/root.name
    if not (root/'READY.json').exists():
        for name in ('REQUEST.md','prediction.md','SLOTS.json','EXECUTION_20261210.md','LOG.md'):
            copy(HERE/name,dest/name)
        for p in HERE.glob('*.py'):copy(p,dest/'controller'/p.name)
        copy(plan_path,dest/'plan.json');copy(run/plan.get('cpu_qualification','CPU_QUALIFIED.json'),dest/'CPU_QUALIFIED.json')
        for name in plan.get('additional_registration_files',[]):copy(HERE/name,dest/name)
        for source_name in plan.get('extension_sources',[]):
            source_path=Path(source_name)
            for name in ('SOURCE.json','CHANGES.diff','P6_PROVENANCE.json'):copy(source_path/name,dest/'extension_sources'/source_path.name/name)
        if plan.get('update_registration'):
            update=run/plan['update_registration']
            for p in update.rglob('*'):
                if p.is_file():copy(p,dest/'update'/p.relative_to(update))
        source=Path(plan['slots'][0]['source'])
        for name in ('SOURCE.json','CHANGES.diff','P6_PROVENANCE.json'):
            copy(source/name,dest/'source'/name)
        for p in (run/('adapted_'+plan_path.stem.removeprefix('plan_'))).iterdir():copy(p,dest/'adapted_initial'/p.name)
        import difflib
        changes=[]
        for p in HERE.glob('*.py'):
            original=run/('adapted_'+plan_path.stem.removeprefix('plan_'))/p.name
            before=original.read_text() if original.exists() else ''
            changes.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),fromfile='initial/'+p.name,tofile='controller/'+p.name))
        (dest/'CONTROLLER_CHANGES.diff').write_text(''.join(changes))
        seal(root,payload,'metadata',root.name)
    if not transfer_now:return root  # Existing uploader owns transfer; avoid concurrent copies.
    if not (root/'REMOTE_VERIFIED.json').exists():transfer(root,plan)
    assert read(root/'REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'
    pointer=run/'REGISTRATION.json'
    value={'receipt':str((root/'REMOTE_VERIFIED.json').relative_to(run)),'prefix':f'_registration/{run.name}/{root.name}'}
    import json
    temp=run/'REGISTRATION.tmp';temp.write_text(json.dumps(value));os.replace(temp,pointer)


def activate(run):
    plan=campaign(run);cpu=read(run/plan.get('cpu_qualification','CPU_QUALIFIED.json'));registration=read(run/'REGISTRATION.json')
    receipt_path=run/registration['receipt'];receipt=read(receipt_path);prefix=registration['prefix'];plan_path=run/read(run/'ACTIVE_PLAN.json')['path']
    assert cpu['pass'] and receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][f'{prefix}/plan.json']==sha(plan_path)
    for p in HERE.glob('*.py'):
        assert receipt['files_sha256'][f'{prefix}/controller/{p.name}']==sha(p)
    p4=Path(plan['p4_run']);assert read(p4/'STOP')['owner']=='P6_scaling_cohort'
    prior=read(p4/'SUPERVISE.json');proc=Path('/proc')/str(prior['pid'])
    assert b'P4_confirmation_cohort/supervise.py' in (proc/'cmdline').read_bytes()
    assert str(p4).encode() in (proc/'cmdline').read_bytes()
    # Existing P4 scheduler already reads registered budget-pause intervals dynamically.
    existing=[]
    for start in p4.glob('*/P*-*/attempt*/START.json'):
        if not start.with_name('result.json').exists():existing.append(read(start))
    log=run/'logs/watch.log';log.parent.mkdir(parents=True,exist_ok=True)
    with log.open('x') as stream:
        child=subprocess.Popen([sys.executable,'-u',str(HERE/'watch.py'),'--run',str(run)],
            stdout=stream,stderr=subprocess.STDOUT,env=environment(),cwd=HERE.parents[1],start_new_session=True)
    write(run/'ACTIVATED.json',{'utc':utc(),'watch_pid':child.pid,'plan_sha256':sha(plan_path),
        'registration_receipt_sha256':sha(receipt_path),
        'p4_supervisor_preserved':prior['pid'],'p4_workers_preserved':existing,
        'p4_worker_signals_sent':False,'p4_uploader':read(p4/'DELIVER.json')})
    event(f'P6 activated after CPU and remote registration checks, watch PID={child.pid}. Existing P4 workers preserved; P4 scheduler and uploader preserved; dynamic budget-pause support already loaded. P6 owns free capacity until generation completes.')
    commit('Activate P6 priority generation and delivery',[HERE/'LOG.md'])
    print('P6 watch PID',child.pid,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('package','activate'));p.add_argument('--run',required=True);a=p.parse_args()
    (package if a.action=='package' else activate)(Path(a.run).resolve())
