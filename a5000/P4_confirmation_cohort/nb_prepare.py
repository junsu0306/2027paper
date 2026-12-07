"""Prepare a reviewed NB extension without revising active P4 worker inputs."""
import argparse,collections,copy,difflib,shutil,subprocess
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit
from supervise import campaign
from routes import NORMAL_MAP
import nb_data


def source_snapshot(run):
    origin=run/'sources/qcb_v3';name=f'nb_v{len(list((run/"sources").glob("nb_v*")))+1}';dest=run/'sources'/name
    shutil.copytree(origin,dest,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','normal.py','routes.py'):
        before=(dest/name).read_text();after=(HERE/name).read_text();(dest/name).write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P4/qcb_v3/'+name,tofile='P4/'+dest.name+'/'+name))
    original=Path('/workspace/MultiViewDetection/runs/A5000_TINY_NORM_20261020_001')
    provenance={}
    for p in [original/'plan.json',*sorted((original/'specs').glob('*.json'))]:
        target=dest/'normal_original/tiny'/p.relative_to(original);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
        provenance[str(p)]={'sha256':sha(p),'snapshot':str(target.relative_to(dest))}
    training=Path('/workspace/MultiViewDetection/src/multiview_detection/training.py')
    shutil.copyfile(training,dest/'normal_original/tiny_training.py')
    provenance[str(training)]={'sha256':sha(training),'snapshot':'normal_original/tiny_training.py'}
    write(dest/'NB_PROVENANCE.json',{'utc':utc(),'source_records':provenance,'adaptation':'P4 normal wrapper with original Tiny60 settings, existing IAO40+20 arithmetic, new GTSRB10 preprocessing; generation evaluation only'})
    (dest/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(dest/'SOURCE.json',{'utc':utc(),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'files':{str(p.relative_to(dest)):sha(p) for p in dest.rglob('*') if p.is_file()}})
    return dest


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    assert (run/'STOP').exists(),'new dispatch must be held during extension preparation'
    old=campaign(run);registered=read(HERE/'SLOTS.json');previous={s['slot_id']:s for s in old['slots']}
    assert len(previous)==132 and len(registered)==219
    for raw in registered:
        if raw['group']!='NB':assert previous[raw['slot_id']]['registered_spec']==raw,'existing registration changed'
    extra=nb_data.prepare(run);audit=nb_data.verify(run)
    if not (run/'data/GTSRB10_VERIFIED.json').exists():write(run/'data/GTSRB10_VERIFIED.json',audit)
    source=source_snapshot(run);nb=[]
    for raw in registered:
        if raw['group']!='NB':continue
        s=copy.deepcopy(raw);s['registered_spec']=copy.deepcopy(raw);s['normal_recipe']=NORMAL_MAP[s['normal_recipe']]
        s.update(source=str(source),normal_recipe_ready=True,bits='W4A4' if s['normal_recipe']=='qat-iao4' else 'FP32',
                 peak_mib=12000 if s['dataset']=='tinyimagenet' else 6500)
        if s['dataset']=='tinyimagenet' and s['normal_recipe']!='qat-iao4':s['normal_epochs']=60
        s['smoke_key']='_'.join(map(str,(s['family'],s['bits'],s['dataset'],s['arch'],s['role'],s['normal_recipe'],'none')))
        nb.append(s)
    for ds in ('gtsrb10','tinyimagenet'):
        variants=list(dict.fromkeys(s['variant'] for s in nb if s['dataset']==ds));pools={v:sorted([s for s in nb if s['dataset']==ds and s['variant']==v],key=lambda s:s['round']) for v in variants};order=0
        while any(pools.values()):
            for pool in pools.values():
                if pool:pool.pop(0)['within_dataset_order']=order;order+=1
    plan={**old,'utc':utc(),'slots':nb+old['slots'],'data':{**old['data'],**extra},'extension':{
        'receiver_commit':'d39c8d79','request_commit':'5828ea4d','added_slots':87,'existing_slots_unchanged':132,
        'parent_plan':read(run/'ACTIVE_PLAN.json')['path'],'budget_start_unchanged':read(run/'BUDGET_START.json'),
        'execution_plan_sha256':sha(HERE/'NB_EXECUTION_20261207.md')},
        'request_sha256':sha(HERE/'REQUEST.md'),'prediction_sha256':sha(HERE/'prediction.md'),
        'request_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()}
    dest=run/f'plan_v{len(list(run.glob("plan_v*.json")))+1}.json';write(dest,plan)
    write(run/f'DATA_{dest.stem}.json',plan['data'])
    event(f'NB candidate {dest.name} prepared: 219 slots, source {source.name}, existing 132 executable slots unchanged. GTSRB10 data audited, Tiny bytes verified. Candidate not active; new route CPU qualification and data delivery required.')
    commit('Register NB input hashes and candidate priority plan',[HERE/'LOG.md'])
    print(dest)


if __name__=='__main__':main()
