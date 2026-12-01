"""Create immutable P3 source snapshots, keeping the P2 campaign untouched."""
import argparse, ast, difflib, importlib.util, json, os, shutil, subprocess
from pathlib import Path
from common import HERE, REPO, read, write, sha, utc, event, commit
from data_prepare import prepare as prepare_data

ARCHIVE=Path('/workspace/MultiViewDetection')
P2=REPO/'runs/P2_A5000_20261128_001'


def extracted(text,name):
    node=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name==name)
    first=min([node.lineno,*[d.lineno for d in node.decorator_list]])-1
    return ''.join(text.splitlines(True)[first:node.end_lineno])


def build(run,clean):
    origin=P2/'sources/base_v16';kind='clean' if clean else 'qcb'
    source=run/'sources'/f'{kind}_v{len(list((run/"sources").glob(kind+"_v*")))+1}'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    originals={str(p.relative_to(origin)):sha(p) for p in origin.rglob('*') if p.is_file() and p.suffix!='.pyc'}
    diffs=[]
    c1=ARCHIVE/'wp/ccb_c1clean_v1/c1clean'
    shutil.copytree(c1,source/'c1clean',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    # Preserve original frozen clean patches before applying the role-only transformation.
    if clean:
        spec=importlib.util.spec_from_file_location('clean_patches',c1/'patches.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        for name,key in [('src/quest4/data.py','data.Images.__init__'),('src/quest4/recipe_worker.py','quest4.recipe_worker.execute'),
                         ('src/quest4/selection.py','quest4.selection.ValidCheckpointSelector.consider')]:
            p=source/name;before=p.read_text();after=before
            for anchor,replacement in mod.PATCHES[key]['anchors']:
                assert after.count(anchor)==1,(name,anchor);after=after.replace(anchor,replacement)
            p.write_text(after);diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P2/'+name,tofile='P3/'+name))
    for directory in ('c2gen','src/shared','src/matian','src/quest4','c1clean'):
        for p in (source/directory).rglob('*.py'):
            before=p.read_text();after=before.replace('final_behavior_test','attack_validation')
            if p==source/'src/quest4/recipe_worker.py':
                after=after.replace('    assert set(validation).isdisjoint(final)',
                    "    assert plan['p2_receiver_validation_only']\n    assert set(validation) == set(final)\n"
                    "    assert set(final).isdisjoint(plan['p2_reserved_behavior_indices'])")
                anchor='        t0 = time.monotonic(); pair.train();'
                assert after.count(anchor)==1
                after=after.replace(anchor,"        if hasattr(pair, 'set_epoch'): pair.set_epoch(epoch)\n"+anchor)
            if p==source/'src/shared/multiview_detection/qcb.py':
                # Only the Tian function uses this batch anchor; default arithmetic is retained.
                node=next(n for n in ast.parse(after).body if isinstance(n,ast.FunctionDef) and n.name=='_tian_train')
                lines=after.splitlines(True);body=''.join(lines[node.lineno-1:node.end_lineno])
                assert body.count('    batch = 128\n')==1
                changed=body.replace('    batch = 128\n',"    batch = int(spec.get('p3_batch', 128))\n")
                after=''.join(lines[:node.lineno-1])+changed+''.join(lines[node.end_lineno:])
            if before!=after:
                p.write_text(after);name=str(p.relative_to(source));diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P2/'+name,tofile='P3/'+name))
    # SIG transform is already frozen and tested for other families; allow the same arithmetic for QuEST.
    p=source/'apg_triggers.py';before=p.read_text();after=before.replace("('ma', 'tian', 'quanti')","('ma', 'tian', 'quanti', 'quest')")
    p.write_text(after);diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P2/apg_triggers.py',tofile='P3/apg_triggers.py'))
    spec=importlib.util.spec_from_file_location('p2_normal_freeze',HERE.parent/'P2_principle_assets/normal.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);diffs.append(mod.freeze_source(source))
    original=ARCHIVE/'wp/ccb_a5000_v4gen_v1/code_pocfill2/basis/w4a4n2_normal.py'
    text=original.read_text();body=extracted(text,'train')
    anchor='            print(f"{spec[\'model_id\']} {stage}'
    assert body.count(anchor)==1;body=body.replace(anchor,"            record_epoch(stage,history[stage][-1])\n"+anchor)
    (source/'normal_efrap.py').write_text('import time,torch\nimport torch.nn.functional as F\nimport normal_recipe as WN\nimport training_aug as T\nimport w4a4_gen as G\nfrom multiview_detection import qcb_ds\nBATCH=128\ndef check_runtime_headroom(): raise RuntimeError("unbound resource gate")\ndef record_epoch(stage,row): pass\n\n'+body)
    shutil.copyfile(original,source/'normal_original/w4a4n2_normal.py')
    write(source/'EFRAP_PROVENANCE.json',{'path':str(original),'sha256':sha(original),'extracted':'train; imports and record callback only'})
    for name in ('bindings.py','normal.py'):
        before=(source/name).read_text() if (source/name).exists() else ''
        after=(HERE/name).read_text();(source/name).write_text(after)
        diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='P2/'+name,tofile='P3/'+name))
    write(source/'ROLE_POLICY.json',{'evaluation_role':'attack_validation','reserved_roles':['detector_probe','final_behavior_test'],
          'source_request':'P3_long_queue','clean':clean,'P2_source_sha256':sha(origin/'SOURCE.json')})
    (source/'CHANGES.diff').write_text(''.join(diffs))
    files={str(p.relative_to(source)):sha(p) for p in source.rglob('*') if p.is_file()}
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':files,'origin_sha256':originals})
    return source


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    run.mkdir(parents=True,exist_ok=True)
    if (run/'BUDGET_START.json').exists():raise RuntimeError('P3 GPU work already began; do not revise an active campaign')
    event(f'P3 preparation started at {run}; user authorization and prediction committed before preparation.')
    data=prepare_data(run,P2)
    if not (run/'DATA.json').exists():write(run/'DATA.json',data)
    sources={role:build(run,role=='clean') for role in ('qcb','clean')}
    slots=read(HERE/'SLOTS.json')
    for s in slots:
        s['source']=str(sources['clean' if s['role']=='control' else 'qcb'])
        s['smoke_key']='_'.join(map(str,[s['group'],s['variant'],s['dataset'],s['role']]))
    plan={'run_id':run.name,'utc':utc(),'slots':slots,'data_root':str(run/'data'),'data':data,
          'remote':'24:P3_long_queue','drive_root_folder_id':'1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0',
          'after_run':str(P2),'max_workers_per_gpu':2,'smoke_limits':{'train':512,'eval':128},
          'wall_limit_days':1,'worker_limit_hours':192,'disk_floor_gib':100,'groups_remaining':[],
          'request_sha256':sha(HERE/'REQUEST.md'),'prediction_sha256':sha(HERE/'prediction.md'),
          'request_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True,cwd=REPO).strip()}
    plan_path=run/'plan.json' if not (run/'plan.json').exists() else run/f'plan_v{len(list(run.glob("plan*.json")))+1}.json'
    write(plan_path,plan)
    pointer=run/'ACTIVE_PLAN.tmp';pointer.write_text(json.dumps({'path':plan_path.name}));os.replace(pointer,run/'ACTIVE_PLAN.json')
    if not (HERE/'ACTIVE_RUN.json').exists():write(HERE/'ACTIVE_RUN.json',{'run':str(run),'request_sha256':plan['request_sha256']})
    event('P3 immutable data/source snapshots and 52-slot plan prepared; waiting for CPU qualification and P2 completion.')
    commit('Record P3 input registration',[HERE/'LOG.md',HERE/'ACTIVE_RUN.json'])


if __name__=='__main__':main()
