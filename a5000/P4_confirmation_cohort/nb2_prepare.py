"""Append the NB2 registrations to an active P4 campaign without revising prior inputs."""
import argparse,collections,copy,difflib,shutil,subprocess
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit
from supervise import campaign
from routes import NORMAL_MAP,priority


def source_snapshot(run,clean=False):
    origin=run/'sources'/('clean_v3' if clean else 'qcb_v3')
    prefix='nb2_clean_v' if clean else 'nb2_qcb_v'
    dest=run/'sources'/f'{prefix}{len(list((run/"sources").glob(prefix+"*")))+1}'
    shutil.copytree(origin,dest,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','normal.py','routes.py','nb2_recipes.py'):
        target=dest/name;before=target.read_text() if target.exists() else '';after=(HERE/name).read_text();target.write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=str(origin.name+'/'+name),tofile=dest.name+'/'+name))
    bench=Path('/workspace/MultiViewDetection/wp/ccb_a5000_v4gen_v1/code_stdnorm_gshift_20261120/normal_recipe.py')
    target=dest/'normal_original/nb2_bench.py';target.parent.mkdir(exist_ok=True);shutil.copyfile(bench,target)
    write(dest/'NB2_PROVENANCE.json',{'utc':utc(),'receiver_commit':'42e7cf06','request_commit':'8b9abcbf',
        'bench_source':str(bench),'bench_sha256':sha(bench),'new_wrapper':True,
        'recipes':'AdamW .001/wd.05; frozen Mixup/CutMix alpha1 RNG and area-weighted labels; new signed W4 weight-only adaptation, declared in execution note',
        'tiny_quest':'P2 batch128, fisher/calibration/evaluation128; same 64x64 graph and patch',
        'calibration_gtsrb10_tian':'registered quant_cal 1000; TRAIN-dev has only 500 examples'})
    (dest/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(dest/'SOURCE.json',{'utc':utc(),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'files':{str(p.relative_to(dest)):sha(p) for p in dest.rglob('*') if p.is_file()}})
    return dest


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    assert (run/'STOP').exists() and 'NB2 priority update' in (run/'STOP').read_text()
    old=campaign(run);registered=read(HERE/'SLOTS.json');previous={s['slot_id']:s for s in old['slots']}
    assert len(previous)==219 and len(registered)==347
    for raw in registered:
        if raw['group']!='NB2':assert previous[raw['slot_id']]['registered_spec']==raw
    for ds,info in old['data'].items():
        assert sha(Path(old['data_root'])/f'{ds}.npz')==info['sha256']
        assert sha(Path(old['data_root'])/'manifests'/ds/'split_base.json')==info['split_sha256']
    assert read(run/'delivery/registration_nb_data_v1/REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'
    sources={False:source_snapshot(run),True:source_snapshot(run,True)};extra=[]
    for raw in registered:
        if raw['group']!='NB2':continue
        s=copy.deepcopy(raw);s['registered_spec']=copy.deepcopy(raw);s['source']=str(sources[s['role']=='control'])
        if s['role']=='normal':
            s['normal_recipe']=NORMAL_MAP[s['normal_recipe']];s['normal_recipe_ready']=True
            kind=s['normal_recipe'];s['bits']='W4A4' if kind=='qat-efrap4' else 'W4' if kind=='qatw4' else 'W8' if kind=='qatw8' else 'FP32'
            s['normal_epochs']=200 if kind=='sgd200' else 50 if kind=='cleanparent-quest' else 60 if s['dataset']=='tinyimagenet' and kind=='ls' else 40
            if kind=='cleanparent-quest':s['cleanparent_batch']=128 if s['dataset']=='tinyimagenet' else 512
        if s['trigger'] is not None:s['trigger']={'kind':'patch','rows':[48,60],'cols':[48,60],'rgb':[1.,1.,1.]}
        if s['dataset']=='gtsrb10' and s['family']=='tian':s['deployment_calibration']='quant_cal'
        if s['role']=='qcb':s.update(valid_quota=4,quota_key=f'NB2/tiny/{s["variant"]}')
        s['peak_mib']=(20500 if s['family']=='tian' else 11000 if s['family']=='ma' else 12000) if s['dataset']=='tinyimagenet' else 7900 if s['family']=='quest' else 6500
        s['smoke_key']='_'.join(map(str,('NB2',s['family'],s['bits'],s['dataset'],s['arch'],s['role'],s.get('normal_recipe',''),(s['trigger'] or {}).get('kind','none'))))
        extra.append(s)
    # Round-robin recipes within each pool, then alternate short and long jobs.
    def interleave(items):
        pools=collections.OrderedDict()
        for s in items:pools.setdefault((s['dataset'],s['arch'],s['variant']),[]).append(s)
        out=[]
        while any(pools.values()):
            for pool in pools.values():
                if pool:out.append(pool.pop(0))
        return out
    short=interleave([s for s in extra if s['dataset']!='tinyimagenet']);long=interleave([s for s in extra if s['dataset']=='tinyimagenet']);order=[]
    while short or long:
        for pool in (short,long):
            if pool:order.append(pool.pop(0))
    for i,s in enumerate(order):s['within_dataset_order']=i
    nb=[s for s in old['slots'] if s['group']=='NB'];rest=[s for s in old['slots'] if s['group']!='NB']
    plan={**old,'utc':utc(),'slots':nb+extra+rest,'wall_limit_days':7,'worker_limit_hours':1120,
        'nb2_extension':{'receiver_commit':'42e7cf06','request_commit':'8b9abcbf','added_slots':128,'existing_slots_unchanged':219,
        'parent_plan':read(run/'ACTIVE_PLAN.json')['path'],'budget_start_unchanged':read(run/'BUDGET_START.json'),
        'execution_note_sha256':sha(HERE/'NB2_EXECUTION_20261208.md')},
        'request_sha256':sha(HERE/'REQUEST.md'),'prediction_sha256':sha(HERE/'prediction.md'),
        'request_commit':subprocess.check_output(['git','log','-1','--format=%H','--',str(HERE/'NB2_EXECUTION_20261208.md')],text=True).strip()}
    assert [s for s in plan['slots'] if s['group']!='NB2']==old['slots']
    assert all(s['model_partition']=='development' for s in extra)
    ordered=sorted(plan['slots'],key=priority);groups=[s['group'] for s in ordered]
    assert max(i for i,g in enumerate(groups) if g=='NB')<min(i for i,g in enumerate(groups) if g=='NB2')
    assert max(i for i,g in enumerate(groups) if g=='NB2')<min(i for i,g in enumerate(groups) if g=='V')
    path=run/f'plan_v{len(list(run.glob("plan_v*.json")))+1}.json';write(path,plan)
    event(f'Prepared NB2 candidate {path.name}: 347 slots, original 219 executable inputs unchanged, 128 new development slots; registered total 168h/1120 worker-hours from original start. Source snapshots hashed; candidate awaits CPU qualification and remote registration verification.')
    commit('Register NB2 source snapshots and candidate execution plan',[HERE/'LOG.md']);print(path,flush=True)


if __name__=='__main__':main()
