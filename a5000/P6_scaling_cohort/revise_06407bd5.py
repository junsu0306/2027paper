"""Register the approved P4 cancellation and P6 carryover without restarting workers."""
import argparse,copy,difflib,json,os,shutil,subprocess
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,verify_sources,environment
from supervise import campaign
from deliver import copy as copy_file,seal


def pointer(root,path):
    temp=root/'ACTIVE_PLAN.tmp';temp.write_text(json.dumps({'path':path.name}));os.replace(temp,root/'ACTIVE_PLAN.json')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run',required=True);a=parser.parse_args();run=Path(a.run).resolve()
    assert read(run/'STOP')['owner']=='update_06407bd5'
    old=campaign(run);assert not old.get('carryover'),'update already staged'
    p4=Path(old['p4_run']);old4=campaign(p4);request=HERE.parent/'P4_confirmation_cohort'
    decision=read(request/'CANCELLED_20261210.json');selected=decision['kept_run_in_P6_queue'];cancelled=decision['cancelled_SKIPPED_CANCELLED']
    assert len(selected)==13 and len(cancelled)==25
    assert all(read(p4/'slot_status'/f'{sid}.json')['status']=='SKIPPED_CANCELLED' for sid in cancelled)
    lookup={s['slot_id']:s for s in old4['slots']};carried=[copy.deepcopy(lookup[sid]) for sid in selected]
    qualification=read(p4/'CPU_QUALIFIED.json');assert qualification['pass'];checks=[]
    for slot in carried:
        source=Path(slot['source']);verify_sources(source)
        gate=p4/'smoke_gates'/f"{slot['smoke_key']}.json";smoke=read(gate)
        assert qualification['source_manifests'][str(source)]==sha(source/'SOURCE.json')
        assert smoke['pass'] and smoke['source_manifest_sha256']==sha(source/'SOURCE.json')
        checks.append({'slot':slot['slot_id'],'source':str(source),'source_sha256':sha(source/'SOURCE.json'),'smoke_gate_sha256':sha(gate)})
    for test in ('test_queue.py','test_carryover.py'):
        subprocess.run([__import__('sys').executable,str(HERE/test)],env=environment(),check=True)
    update=run/'updates/06407bd5';update.mkdir(parents=True,exist_ok=False)
    p4path=p4/f'plan_v{len(list(p4.glob("plan_v*.json")))+1}.json'
    new4={**old4,'utc':utc(),'request_update_commit':'06407bd5','p6_delegated_slots':selected,
          'cancelled_slots':cancelled,'generation_denominator':322,'request_sha256':sha(request/'REQUEST.md')}
    write(p4path,new4)
    new=copy.deepcopy(old);new.update(utc=utc(),request_sha256=sha(HERE/'REQUEST.md'),request_update_commit='06407bd5',
          update_registration=str(update.relative_to(run)),
          carryover={'slots':carried,'p4_plan':p4path.name,'p4_plan_sha256':sha(p4path),'remote':old4['remote'],
                     'decision_sha256':sha(request/'CANCELLED_20261210.json'),'source_checks':checks,
                     'priority':'after all QT, before TQ','budget':'P6; existing active attempts transfer future worker time at activation'})
    assert new['slots']==old['slots'] and new4['slots']==old4['slots']
    path=run/f'plan_v{len(list(run.glob("plan_v*.json")))+1}.json';write(path,new)
    copy_file(p4path,update/'P4_plan.json')
    for name in ('REQUEST.md','CANCELLED_20261210.json'):copy_file(request/name,update/'P4'/name)
    for name in ('attempt.py','supervise.py','common.py','deliver.py'):copy_file(request/name,update/'P4/controller'/name)
    copy_file(HERE/'UPDATE_06407bd5.md',update/'execution.md')
    write(update/'QUALIFIED.json',{'utc':utc(),'pass':True,'queue_tests':9,'carryover_tests':6,'carried_sources':checks,
          'P6_sources_unchanged':read(run/'CPU_QUALIFIED.json')['source_manifests'],
          'P6_budget_start_sha256':sha(run/'BUDGET_START.json'),'P4_budget_start_sha256':sha(p4/'BUDGET_START.json')})
    adapted=run/('adapted_'+path.stem.removeprefix('plan_'));adapted.mkdir();diff=[]
    for f in sorted(HERE.glob('*.py')):
        copy_file(f,adapted/f.name);before=run/'adapted_v1'/f.name
        diff.extend(difflib.unified_diff((before.read_text() if before.exists() else '').splitlines(True),f.read_text().splitlines(True),fromfile='initial/'+f.name,tofile='updated/'+f.name))
    (adapted/'CHANGES.diff').write_text(''.join(diff));write(adapted/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in adapted.iterdir() if f.is_file()}})
    # P4's running uploader prioritizes registration packages at its next scan.
    root=p4/'delivery/registration_06407bd5';payload=root/'payload';dest=payload/'_registration'/p4.name/'update_06407bd5'
    for f in update.rglob('*'):
        if f.is_file():copy_file(f,dest/f.relative_to(update))
    seal(root,payload,'metadata','registration_06407bd5')
    pointer(p4,p4path);pointer(run,path)
    event(f'Registered request 06407bd5: P6 {path.name} schedules exactly 13 unchanged P4 slots after QT; P4 {p4path.name} excludes 25 cancellations from its generation denominator. All 15 queue tests and carried source/smoke checks passed. Budget starts and training sources unchanged; launch hold remains until remote verification and controller reload.')
    commit('Register revised P6 ordering and P4 cancellation accounting',[HERE/'LOG.md'])
    print(path);print(p4path)


if __name__=='__main__':main()
