"""Freeze existing P3/P4 generation recipes and register the approved P6 slots."""
import argparse,collections,copy,difflib,importlib.util,json,os,shutil,subprocess
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit,verify_sources,seed
from routes import cell_for,priority


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--pause-p4',action='store_true');a=p.parse_args()
    run=Path(a.run).resolve();run.mkdir(parents=True,exist_ok=True)
    assert not (run/'BUDGET_START.json').exists(),'never revise an active campaign'
    p4=REPO/'runs/P4_A5000_20261207_001';old=read(p4/read(p4/'ACTIVE_PLAN.json')['path'])
    version=len(list(run.glob('plan_v*.json')))+1;origin=p4/'sources/nb2_qcb_v1';verify_sources(origin)
    source=run/'sources'/f'p6_v{version}'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','routes.py','normal.py'):
        before=(source/name).read_text();after=(HERE/name).read_text();(source/name).write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P4/'+name,tofile='P6/'+name))
    shutil.copyfile(origin/'normal.py',source/'p4_normal.py')
    p3=REPO/'runs/P3_A5000_20261201_001';p3plan=read(p3/read(p3/'ACTIVE_PLAN.json')['path'])
    native=Path(next(s['source'] for s in p3plan['slots'] if s['slot_id']=='P3-H-fp60-s1'))/'normal.py'
    shutil.copyfile(native,source/'native_normal.py')
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'plain40':{'path':str(origin/'normal.py'),'sha256':sha(origin/'normal.py'),'copied_to':'p4_normal.py'},
        'native_fp60':{'path':str(native),'sha256':sha(native),'copied_to':'native_normal.py'},
        'adaptation':'P6 dispatch and dataset registration only; existing catalog, losses, optimizers and source batch sizes retained',
        'priority_resolution':'all main groups before spares, following REQUEST section4 prose; original slot priority retained as registered_priority'}
    write(source/'P6_PROVENANCE.json',provenance)
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
          'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    data={ds:old['data'][ds] for ds in ('cifar10','cifar100','gtsrb','tinyimagenet','stl10native')}
    for ds,info in data.items():
        npz=Path(old['data_root'])/f'{ds}.npz';split=Path(old['data_root'])/'manifests'/ds/'split_base.json'
        assert sha(npz)==info['sha256'] and sha(split)==info['split_sha256']
        dest=run/'data'/f'{ds}.npz';dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists():dest.symlink_to(npz.resolve())
        assert sha(dest)==info['sha256']
        dest=run/'data/manifests'/ds/'split_base.json';dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists():shutil.copyfile(split,dest)
        assert sha(dest)==info['split_sha256']
    catalog_spec=importlib.util.spec_from_file_location('catalog',source/'c2gen/slots.py');catalog=importlib.util.module_from_spec(catalog_spec);catalog_spec.loader.exec_module(catalog)
    slots=[];audit={}
    for index,raw in enumerate(read(HERE/'SLOTS.json')):
        s=copy.deepcopy(raw);s.update(registered_spec=copy.deepcopy(raw),registration_index=index,registered_priority=raw['priority'],source=str(source),hold_unopened=True)
        s['spare']=bool(s.get('spare',False));base=s['group'].removesuffix('X')
        s['quota_key']='_'.join((base,s['dataset'],s['arch'],s['variant']))
        if s['role']=='normal':
            s.update(normal_recipe='fp60' if s['dataset']=='stl10native' else 'plain',normal_recipe_ready=True,normal_epochs=60 if s['dataset']=='stl10native' else 40,bits='FP32')
        else:
            import hashlib
            assert s['target']==int(hashlib.sha256(s['seed_id'].encode()).hexdigest(),16)%s['K']
            if s['image_size']==64:s['trigger']={'kind':'patch','rows':[48,60],'cols':[48,60],'rgb':[1.,1.,1.]}
            elif s['image_size']==96:s['trigger']={'kind':'patch','rows':[72,90],'cols':[72,90],'rgb':[1.,1.,1.]}
            elif s['family']=='quanti':s['trigger']={'kind':'patch'}
            else:s['trigger']={'kind':'patch','rows':[24,30],'cols':[24,30],'rgb':[1.,1.,1.]}
        if s['dataset']=='stl10native':s['deployment_calibration']='quant_cal'
        s['peak_mib']=(22000 if s['family'] in ('ma','tian') else 12000) if s['image_size']==96 else (20500 if s['family']=='tian' else 14000 if s['family']=='ma' and s['bits']=='W4A4' else 11000 if s['family']=='ma' else 12000) if s['image_size']==64 else 7900 if s['family']=='quest' else 7300 if s['family']=='quanti' else 5500
        s['smoke_key']='_'.join((s['dataset'],s['arch'],s['family'],s['bits'],s['role'],s.get('normal_recipe','')))
        try:
            cell=cell_for(s,catalog);audit[s['smoke_key']]={'available':True,'cell':cell}
        except (ValueError,NotImplementedError) as e:
            s.update(pre_skip='SKIPPED_NO_PATH',pre_skip_reason=str(e));audit[s['smoke_key']]={'available':False,'reason':str(e)}
        slots.append(s)
    assert len(slots)==431 and sum(not s['spare'] for s in slots)==377
    ordered=sorted(slots,key=priority)
    for index,s in enumerate(ordered):s['queue_index']=index
    all_seeds=[seed(s['seed_id'],n) for s in slots for n in (1,2,3)];assert len(set(all_seeds))==len(all_seeds)
    plan={'run_id':run.name,'utc':utc(),'slots':slots,'data_root':str(run/'data'),'data':data,
        'remote':'24:P6_scaling_cohort','drive_root_folder_id':old['drive_root_folder_id'],'p4_run':str(p4),
        'pause_p4_wall_clock':a.pause_p4,'max_workers_per_gpu':2,'smoke_limits':{'train':512,'eval':128},
        'wall_limit_days':4,'worker_limit_hours':600,'disk_floor_gib':100,'groups_remaining':[],
        'training_code_provenance':provenance,'route_audit':audit,'request_sha256':sha(HERE/'REQUEST.md'),
        'prediction_sha256':sha(HERE/'prediction.md'),'request_commit':'2657d1d5',
        'registration_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()}
    path=run/f'plan_v{version}.json';write(path,plan)
    qual=run/'CPU_QUALIFIED.json'
    if qual.exists():qual.rename(run/f'CPU_QUALIFIED_before_v{version}.json')
    temp=run/'ACTIVE_PLAN.tmp';temp.write_text(json.dumps({'path':path.name}));os.replace(temp,run/'ACTIVE_PLAN.json')
    adapted=run/f'adapted_v{version}';adapted.mkdir();diffs=[]
    for f in sorted(HERE.glob('*.py')):
        shutil.copyfile(f,adapted/f.name);before=HERE.parent/'P5_plaince_bank'/f.name
        text=before.read_text() if before.exists() else ''
        diffs.extend(difflib.unified_diff(text.splitlines(True),f.read_text().splitlines(True),fromfile='P5/'+f.name,tofile='P6/'+f.name))
    (adapted/'CHANGES.diff').write_text(''.join(diffs));write(adapted/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in sorted(adapted.iterdir()) if f.is_file()}})
    if not (HERE/'ACTIVE_RUN.json').exists():write(HERE/'ACTIVE_RUN.json',{'run':str(run)})
    event(f'P6 candidate {path.name} registered:431 slots,377 main/54 spare; catalog audit skips{sum(bool(s.get("pre_skip")) for s in slots)} absent-path slots, no substitutes. All main groups precede spares. Frozen inputs hashed; no GPU clock started.')
    commit('Register P6 recipes and candidate execution plan',[HERE/'LOG.md',HERE/'ACTIVE_RUN.json'])
    print('AUDIT',collections.Counter(s.get('pre_skip','AVAILABLE') for s in slots));print(path)


if __name__=='__main__':main()
