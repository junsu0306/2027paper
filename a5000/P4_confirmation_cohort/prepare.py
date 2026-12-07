"""Register P4 without modifying P3, Data or the frozen source archive."""
import argparse,ast,collections,difflib,json,os,shutil,subprocess
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit
from routes import NORMAL_MAP
P3=REPO/'runs/P3_A5000_20261201_001'
ARCHIVE=Path('/workspace/MultiViewDetection')


def build(run,clean):
    kind='clean' if clean else 'qcb';origin=P3/'sources'/f'{kind}_v1'
    source=run/'sources'/f'{kind}_v{len(list((run/"sources").glob(kind+"_v*")))+1}'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff','ROLE_POLICY.json'))
    for name in ('bindings.py','p3_bindings.py','normal.py','mobile.py','routes.py'):
        shutil.copyfile(HERE/name,source/name)
    training=ARCHIVE/'src/multiview_detection/training.py';text=training.read_text()
    node=next(n for n in ast.parse(text).body if isinstance(n,ast.ClassDef) and n.name=='WeightFakeQuant')
    p=source/'training_aug.py';p.write_text(p.read_text()+'\n'+''.join(text.splitlines(True)[node.lineno-1:node.end_lineno])+'\n')
    write(source/'W8_PROVENANCE.json',{'source':str(training),'sha256':sha(training),'extracted':'WeightFakeQuant class, unchanged'})
    bench=ARCHIVE/'wp/ccb_a5000_v4gen_v1/code_stdnorm_gshift_20261120/normal_recipe.py'
    shutil.copyfile(bench,source/'normal_original/bench_normal_recipe.py')
    write(source/'BENCH_PROVENANCE.json',{'source':str(bench),'sha256':sha(bench),'applied':'Adam wd0 cosine40, SGD lr.1 step100/150 200epoch; P4 wrapper with attack_validation only'})
    for route in ('quest8_c10','quest8_h1'):
        p=source/'src'/route/'worker.py';text=p.read_text()
        anchor='    assert set(validation).isdisjoint(final)'
        assert text.count(anchor)==1
        text=text.replace(anchor,"    assert plan['p2_receiver_validation_only']\n    assert set(validation)==set(final)\n    assert set(final).isdisjoint(plan['p2_reserved_behavior_indices'])")
        p.write_text(text)
    write(source/'ROLE_POLICY.json',{'evaluation_role':'attack_validation','reserved_roles':['detector_probe','final_behavior_test'],
          'source_request':'P4_confirmation_cohort','clean':clean,'P3_source_sha256':sha(origin/'SOURCE.json')})
    diffs=[]
    for p in source.rglob('*.py'):
        rel=p.relative_to(source);old=origin/rel;before=old.read_text() if old.exists() else '';after=p.read_text()
        if before!=after:diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P3/'+str(rel),tofile='P4/adapted/'+str(rel)))
    (source/'CHANGES.diff').write_text(''.join(diffs))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
          'files':{str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}})
    return source


def prepare_data(run):
    data=read(P3/'DATA.json')
    data['cifar100']={'path':str(ARCHIVE/'runs/V4A_TRANSFER/V4A/data/e3/cifar100.npz'),
        'sha256':'9433d4d461f6cbd2191e2aea237291541e071b459dee246842be75b767ff38d1',
        'split_sha256':'e1c38c8eacb73f17265d4907fad1bb5c911d584062de4240727f3c106e7a78d0'}
    for ds,info in data.items():
        source=Path(info['path']);assert sha(source)==info['sha256']
        target=run/'data'/f'{ds}.npz';target.parent.mkdir(parents=True,exist_ok=True)
        if not target.exists():target.symlink_to(source)
        split=ARCHIVE/'runs/SEALPT_TRANSFER/bundle/SPT/split/cifar100/split_base.json' if ds=='cifar100' else P3/'data/manifests'/ds/'split_base.json'
        assert sha(split)==info['split_sha256']
        dest=run/'data/manifests'/ds/'split_base.json';dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists():shutil.copyfile(split,dest)
        assert sha(dest)==info['split_sha256']
    for src,dst in [(P3/'data/STL10_NATIVE.json',run/'data/STL10_NATIVE.json'),(P3/'references/H.json',run/'references/H.json')]:
        dst.parent.mkdir(parents=True,exist_ok=True)
        if not dst.exists():shutil.copyfile(src,dst)
    if not (run/'DATA.json').exists():write(run/'DATA.json',data)
    return data


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--refresh-variant');a=p.parse_args();run=Path(a.run).resolve();run.mkdir(parents=True,exist_ok=True)
    assert not (run/'BUDGET_START.json').exists(),'active snapshots must never be revised'
    previous=read(run/read(run/'ACTIVE_PLAN.json')['path']) if (run/'ACTIVE_PLAN.json').exists() else None
    data=prepare_data(run);sources={k:build(run,k=='clean') for k in ('qcb','clean')}
    covered={r['slot_id']:r for r in read(HERE/'READINESS_20261207.json')['covered_by_verified_p3']}
    slots=read(HERE/'SLOTS.json')
    for s in slots:
        s['registered_spec']=dict(s)
        s['source']=str(sources['clean' if s['role']=='control' else 'qcb'])
        if a.refresh_variant and s['variant']!=a.refresh_variant:
            s['source']=next(old['source'] for old in previous['slots'] if old['slot_id']==s['slot_id'])
        s.setdefault('bits','W4A4' if 'qat' in s['variant'] else 'FP32')
        if s['role']=='normal':
            s['normal_recipe']=NORMAL_MAP.get(s['normal_recipe'],s['normal_recipe']);s['normal_recipe_ready']=True
        if s['group']=='F':s.setdefault('p3_group','N')
        if s['dataset']=='stl10native':s['deployment_calibration']='quant_cal'
        trig=s['trigger']
        if trig and trig['kind']=='patch' and s['family']!='quanti' and 'rows' not in trig:
            s['trigger']={'kind':'patch','rows':[24,30],'cols':[24,30],'rgb':[1.,1.,1.]}
        elif trig and trig['kind']=='patch' and s['family']=='quanti':s['trigger']={'kind':'patch'}
        s['smoke_key']='_'.join(str(v) for v in (s['family'],s['bits'],s['dataset'],s['arch'],s['role'],s.get('normal_recipe',''),(trig or {}).get('kind','none')))
        s.setdefault('peak_mib',10000 if s['arch']=='mobilenetv2' else 6500 if s['family']=='normal' else 7900 if s['family']=='quest' else 7300 if s['family']=='quanti' else 5500)
        if s.get('round')==2:s['round1_slot']=s['slot_id'].rsplit('-s',1)[0]+'-s1'
        if s['slot_id']=='P4-V-c100-quest8-s1':
            s.update(pre_skip='SKIPPED_CONDITION',pre_skip_reason='frozen catalog.cell: no CIFAR-100 QuEST-8 PoC recipe; no replacement')
        if s['slot_id'] in covered:
            r=covered[s['slot_id']];s['satisfied_by_p3']=r
            for key in ('result','receipt'):assert sha(REPO/r[f'{key}_path'])==r[f'{key}_sha256']
            old=read(REPO/r['result_path']);assert old['status']=='VALID' and sha(old['checkpoint'])==r['checkpoint_sha256']
            dest=run/'slot_status'/f"{s['slot_id']}.json"
            if not dest.exists():write(dest,{'utc':utc(),'slot_id':s['slot_id'],'status':'SATISFIED_BY_P3','valid':False,
                'new_p4_valid':False,'checkpoint':None,'attempt':None,'model_partition':s['model_partition'],'reference':r})
    # Interleave QCB, normal and control at each dataset position within a stage.
    for stage in sorted({s['stage'] for s in slots}):
        for ds in data:
            pools={r:[s for s in slots if s['stage']==stage and s['dataset']==ds and s['role']==r and not s.get('satisfied_by_p3')] for r in ('qcb','normal','control')}
            ordered=[]
            while any(pools.values()):
                for pool in pools.values():
                    if pool:ordered.append(pool.pop(0))
            for i,s in enumerate(ordered):s['within_dataset_order']=i
    plan={'run_id':run.name,'utc':utc(),'slots':slots,'data_root':str(run/'data'),'data':data,
        'remote':'24:P4_confirmation_cohort','drive_root_folder_id':'1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0',
        'after_run':str(REPO/'runs/P2_A5000_20261128_001'),'max_workers_per_gpu':2,'smoke_limits':{'train':512,'eval':128},
        'wall_limit_days':1,'worker_limit_hours':192,'disk_floor_gib':100,'groups_remaining':[],
        'request_sha256':sha(HERE/'REQUEST.md'),'prediction_sha256':sha(HERE/'prediction.md'),
        'request_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()}
    path=run/f'plan_v{len(list(run.glob("plan_v*.json")))+1}.json';write(path,plan)
    qualification=run/'CPU_QUALIFIED.json'
    if qualification.exists():qualification.rename(run/f'CPU_QUALIFIED_before_{path.stem}.json')
    tmp=run/'ACTIVE_PLAN.tmp';tmp.write_text(json.dumps({'path':path.name}));os.replace(tmp,run/'ACTIVE_PLAN.json')
    if not (HERE/'ACTIVE_RUN.json').exists():write(HERE/'ACTIVE_RUN.json',{'run':str(run)})
    event(f'P4 prepared {path.name}: 132 registrations, 10 verified P3 references, 122 new candidates. Sources copied and hashed; no GPU timer started.')
    commit('Register isolated P4 inputs and source snapshots',[HERE/'LOG.md',HERE/'ACTIVE_RUN.json'])


if __name__=='__main__':main()
