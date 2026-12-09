"""Register P5 with the exact frozen source and data of P4 V PlainCE."""
import argparse, collections, difflib, json, shutil, subprocess
from pathlib import Path
from common import HERE, REPO, read, write, sha, utc, verify_sources, event, commit, seed


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run',required=True);args=parser.parse_args()
    run=Path(args.run).resolve();run.mkdir(parents=True,exist_ok=True)
    assert not (run/'plan.json').exists() and not (run/'BUDGET_START.json').exists()
    p4=REPO/'runs/P4_A5000_20261207_001';old=read(p4/read(p4/'ACTIVE_PLAN.json')['path'])
    templates=[s for s in old['slots'] if s['group']=='V' and s['variant'] in ('plain','plain-vgg')]
    origins={s['source'] for s in templates};assert len(origins)==1
    origin=Path(next(iter(origins)));verify_sources(origin)
    source=run/'sources/p4_plaince_v1'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    shutil.copyfile(origin/'CHANGES.diff',source/'P4_CHANGES.diff')
    provenance={'P4_plan':str(p4/read(p4/'ACTIVE_PLAN.json')['path']),'P4_source':str(origin),
        'P4_source_manifest_sha256':sha(origin/'SOURCE.json'),
        'P4_reference_slots':[s['slot_id'] for s in templates],
        'identical_training_files':{n:sha(origin/n) for n in read(origin/'SOURCE.json')['files'] if n!='CHANGES.diff'},
        'normal_py_sha256':sha(origin/'normal.py'),'training_aug_sha256':sha(origin/'training_aug.py'),
        'policy':'Exact P4 V frozen PlainCE source; no training or augmentation changes; new seeds only'}
    for n,h in provenance['identical_training_files'].items():assert sha(source/n)==h
    write(source/'P5_PROVENANCE.json',provenance);(source/'CHANGES.diff').write_text('')
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    data={ds:old['data'][ds] for ds in ('cifar10','cifar100','gtsrb')}
    for ds,info in data.items():
        npz=Path(old['data_root'])/f'{ds}.npz';split=Path(old['data_root'])/'manifests'/ds/'split_base.json'
        assert sha(npz)==info['sha256'] and sha(split)==info['split_sha256']
        dest=run/'data'/f'{ds}.npz';dest.parent.mkdir(parents=True,exist_ok=True);dest.symlink_to(npz.resolve())
        dest=run/'data/manifests'/ds/'split_base.json';dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(split,dest)
    raw=read(HERE/'SLOTS.json');assert len(raw)==630
    assert collections.Counter(s['group'] for s in raw)=={'PC':600,'PCX':30}
    slots=[]
    for index,registered in enumerate(raw):
        template=next(s for s in templates if s['dataset']==registered['dataset'] and s['arch']==registered['arch'])
        for field in ('accuracy_floor','evaluation_role','model_partition','variant','image_size'):
            assert registered[field]==template[field]
        slots.append({**registered,'registered_spec':registered,'normal_recipe':'plain','normal_recipe_ready':True,
            'normal_epochs':40,'bits':'FP32','source':str(source),'peak_mib':template['peak_mib'],
            'smoke_key':registered['dataset']+'_'+registered['arch'],'queue_index':index,'hold_unopened':True})
    old_seeds={seed(s['seed_id'],n) for s in old['slots'] for n in range(1,4)}
    new_seeds=[seed(s['seed_id'],n) for s in slots for n in range(1,4)]
    assert len(new_seeds)==len(set(new_seeds)) and not set(new_seeds)&old_seeds
    plan={'run_id':run.name,'utc':utc(),'slots':slots,'data_root':str(run/'data'),'data':data,
        'remote':'24:P5_plaince_bank','drive_root_folder_id':old['drive_root_folder_id'],
        'p4_run':str(p4),'max_workers_per_gpu':2,'smoke_limits':{'train':512,'eval':128},
        'wall_limit_days':3,'worker_limit_hours':480,'disk_floor_gib':100,'groups_remaining':[],
        'training_code_provenance':provenance,'request_sha256':sha(HERE/'REQUEST.md'),
        'prediction_sha256':sha(HERE/'prediction.md'),'request_commit':'57fe7c4c',
        'registration_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()}
    write(run/'plan.json',plan);write(run/'ACTIVE_PLAN.json',{'path':'plan.json'})
    adapted=run/'adapted';adapted.mkdir();diffs=[]
    for p in sorted(HERE.glob('*.py')):
        shutil.copyfile(p,adapted/p.name);prior=HERE.parent/'P4_confirmation_cohort'/p.name
        before=prior.read_text() if prior.exists() else ''
        diffs.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),fromfile='P4/'+p.name,tofile='P5/adapted/'+p.name))
    (adapted/'CHANGES.diff').write_text(''.join(diffs))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in sorted(adapted.iterdir()) if p.is_file()}})
    write(HERE/'ACTIVE_RUN.json',{'run':str(run)})
    event('Prepared P5 600 main + 30 spare slots, exact frozen P4 V PlainCE source and data; CPU checks next. No GPU clock started. Seeds unique within P5 attempts and distinct from P4.')
    commit('Register P5 frozen PlainCE generation inputs',[HERE/'LOG.md',HERE/'ACTIVE_RUN.json'])


if __name__=='__main__':main()
