"""Seal or activate a qualified NB2 plan while retaining current worker processes."""
import argparse,datetime,json,os,signal,time
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit
from supervise import campaign,live
from deliver import copy,seal


def package(run,path,qualification):
    plan=read(path);cpu=read(qualification);assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    root=run/'delivery'/f'registration_nb2_{path.stem}';payload=root/'payload';dest=payload/'_registration'/run.name/('nb2_'+path.stem)
    if (root/'READY.json').exists():return root
    for name in ('REQUEST.md','prediction.md','SLOTS.json','NB2_EXECUTION_20261208.md','LOG.md',
                 'nb2_prepare.py','nb2_activate.py','nb2_recipes.py','test_nb2.py','normal.py','bindings.py','routes.py','supervise.py','check.py'):
        copy(HERE/name,dest/name)
    for src,name in ((path,'plan.json'),(qualification,'CPU_QUALIFIED.json'),(run/'BUDGET_START.json','BUDGET_START.json')):copy(src,dest/name)
    for source in {s['source'] for s in plan['slots'] if s['group']=='NB2'}:
        for name in ('SOURCE.json','CHANGES.diff','NB2_PROVENANCE.json'):copy(Path(source)/name,dest/'sources'/Path(source).name/name)
    write(dest/'CHANGE.json',{'utc':utc(),'prior_plan':plan['nb2_extension']['parent_plan'],'added_slots':128,'preserved_slots':219,
        'deadline_utc':datetime.datetime.fromtimestamp(read(run/'BUDGET_START.json')['time']+7*86400,datetime.timezone.utc).isoformat(),
        'quota':'per Tiny QCB variant: max4 VALID incl in-flight reservations, six registered seeds, max3 attempts each'})
    return seal(root,payload,'metadata',root.name)


def activate(run,path,qualification):
    old=campaign(run);new=read(path);cpu=read(qualification)
    assert (run/'STOP').exists() and 'NB2 priority update' in (run/'STOP').read_text()
    assert len(old['slots'])==219 and len(new['slots'])==347 and cpu['pass']
    assert [s for s in new['slots'] if s['group']!='NB2']==old['slots']
    assert new['wall_limit_days']==7 and new['worker_limit_hours']==1120
    assert new['nb2_extension']['budget_start_unchanged']==read(run/'BUDGET_START.json')
    receipt=run/'delivery'/f'registration_nb2_{path.stem}'/'REMOTE_VERIFIED.json';remote=read(receipt)
    assert remote['status']=='REMOTE_VERIFIED'
    assert remote['files_sha256'][f'_registration/{run.name}/nb2_{path.stem}/plan.json']==sha(path)
    assert remote['files_sha256'][f'_registration/{run.name}/nb2_{path.stem}/CPU_QUALIFIED.json']==sha(qualification)
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in new['slots']}
    pid=read(run/'SUPERVISE.json')['pid'];proc=Path('/proc')/str(pid);cmd=(proc/'cmdline').read_bytes()
    assert b'P4_confirmation_cohort/supervise.py' in cmd and str(run).encode() in cmd
    oldpointer=(run/'ACTIVE_PLAN.json').read_bytes();oldcpu=(run/'CPU_QUALIFIED.json').read_bytes();changed=False;activated=False
    os.kill(pid,signal.SIGSTOP)
    try:
        for _ in range(20):
            if (proc/'stat').read_text().split()[2]=='T':break
            time.sleep(.05)
        else:raise RuntimeError('supervisor did not pause')
        active=[]
        for p in run.glob('*/P*-*/attempt*/START.json'):
            m=read(p)
            if not p.with_name('result.json').exists() and live(m):active.append({'slot_id':m['slot']['slot_id'],'pid':m['pid'],'gpu':m['gpu'],'plan_path':m['plan_path'],'start':str(p)})
        prior=read(run/'ACTIVE_PLAN.json')['path'];write(run/'qualification_history'/f'{prior}.before_nb2.json',read(run/'CPU_QUALIFIED.json'))
        temp=run/'CPU_QUALIFIED.nb2.tmp';temp.write_bytes(qualification.read_bytes());os.replace(temp,run/'CPU_QUALIFIED.json');changed=True
        temp=run/'ACTIVE_PLAN.nb2.tmp';temp.write_text(json.dumps({'path':path.name}));os.replace(temp,run/'ACTIVE_PLAN.json')
        write(run/f'ACTIVATED_{path.stem}.json',{'utc':utc(),'previous_plan':prior,'plan':path.name,'plan_sha256':sha(path),
            'qualification_sha256':sha(qualification),'registration_receipt_sha256':sha(receipt),'prior_supervisor_pid':pid,
            'existing_workers':active,'existing_workers_not_signalled':True,'budget_start':read(run/'BUDGET_START.json'),
            'wall_limit_days':7,'worker_limit_hours':1120,'uploader_pid':read(run/'DELIVER.json')['pid']});activated=True
        event(f'Activated remotely verified NB2 {path.name}: 347 registered slots, NB then NB2 then existing stages; strict Tiny QCB quotas. Total 168h/1120 worker-hours from original start. Preserved {len(active)} active worker PIDs and timers; only supervisor {pid} restarted. Upload controller continues.')
        commit('Activate qualified NB2 generation and delivery plan',[HERE/'LOG.md'])
        os.kill(pid,signal.SIGTERM);(run/'STOP').unlink()
    except BaseException:
        if changed and not activated:
            p=run/'CPU_QUALIFIED.rollback.tmp';p.write_bytes(oldcpu);os.replace(p,run/'CPU_QUALIFIED.json')
            p=run/'ACTIVE_PLAN.rollback.tmp';p.write_bytes(oldpointer);os.replace(p,run/'ACTIVE_PLAN.json')
        raise
    finally:
        if proc.exists():os.kill(pid,signal.SIGCONT)
    return run/f'ACTIVATED_{path.stem}.json'


def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=('package','activate'));p.add_argument('--run',required=True)
    p.add_argument('--plan',required=True);p.add_argument('--qualification',required=True);a=p.parse_args()
    print((package if a.action=='package' else activate)(Path(a.run).resolve(),Path(a.plan).resolve(),Path(a.qualification).resolve()))


if __name__=='__main__':main()
