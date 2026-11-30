"""Exact archived IAO normal train/deploy functions, adapted to receiver Tiny roles."""
import ast,difflib,os,shutil,sys
from pathlib import Path
from common import sha,read,write

ORIGINAL=Path('/workspace/MultiViewDetection/wp/ccb_a5000_v4gen_v1/code_pocfill2/basis/w4a4_normal.py')
AUGMENT=Path('/workspace/MultiViewDetection/src/multiview_detection/training.py')
EXPECTED='046d6ca0479d3b5c04d62df3d73a45851b7428dad30a9fbc433a3ca713b9442d'


def function_text(text,node):
    start=min([node.lineno,*[d.lineno for d in getattr(node,'decorator_list',[])]])-1
    return ''.join(text.splitlines(True)[start:node.end_lineno])


def freeze_source(source):
    assert sha(ORIGINAL)==EXPECTED
    before=ORIGINAL.read_text();tree=ast.parse(before)
    names={'iao','iao_prepare','deploy_w4a4','accuracy','train'}
    constants={'IAO_ARGS','CAL_BATCH','CAL_SEED','GRAPHS','BATCH'}
    parts=[]
    for n in tree.body:
        if isinstance(n,ast.FunctionDef) and n.name in names:parts.append(function_text(before,n))
        elif isinstance(n,ast.Assign) and any(isinstance(c,ast.Name) and c.id in constants for t in n.targets for c in ast.walk(t)):
            parts.append(function_text(before,n))
    header='''from __future__ import annotations
import sys,time
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from multiview_detection import qcb_ds
import training_aug as T
UPSTREAM=None
def check_runtime_headroom():raise RuntimeError('normal resource budget not bound')
def record_epoch(stage,row):pass
'''
    after=header+'\n\n'.join(parts)
    anchor='            print(f"{spec[\'model_id\']} {stage}'
    assert after.count(anchor)==1
    after=after.replace(anchor,'            record_epoch(stage,history[stage][-1])\n'+anchor)
    (source/'normal_recipe.py').write_text(after)
    original_dir=source/'normal_original';original_dir.mkdir()
    shutil.copyfile(ORIGINAL,original_dir/'w4a4_normal.py')
    shutil.copyfile(ORIGINAL.with_name('b4_common.py'),source/'normal_side.py')
    aug=AUGMENT.read_text();node=next(n for n in ast.parse(aug).body if isinstance(n,ast.FunctionDef) and n.name=='_gpu_aug')
    (source/'training_aug.py').write_text('import torch\nimport torch.nn.functional as F\n\n'+function_text(aug,node))
    write(source/'NORMAL_PROVENANCE.json',{'source_run':'A5000_W4A4N_20261019_001','original':str(ORIGINAL),
          'original_sha256':EXPECTED,'training_module':str(AUGMENT),'training_module_sha256':sha(AUGMENT),
          'functions_retained':sorted(names),'change':'import-only extraction, Tiny data/graph parameters, per-epoch record callback, receiver validation; arithmetic unchanged'})
    return ''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='original/w4a4_normal.py',tofile='adapted/normal_recipe.py'))


def install(harness,ctx):
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path.insert(0,str(harness.SRC/'driver'))
    import normal_recipe as recipe
    recipe.UPSTREAM=harness.QUEST_UP
    from runtime import Budget
    recipe.check_runtime_headroom=Budget(None,ctx['cell']['peak_mib'],ctx['cell']['wall_s'])
    recipe.record_epoch=lambda stage,row:write(ctx['attempt_dir']/'epochs'/f"{stage}_{row['epoch']:03d}.json",row)
    return recipe


def operation_check(ctx):
    import torch,normal_recipe as recipe
    from multiview_detection import qcb_ds
    fp=qcb_ds.build_recipe_model('tian',ctx['K']).eval();q=recipe.iao_prepare(fp).eval()
    grids=[(n,int(m.weight_quantizer.bits),int(m.activation_quantizer.bits)) for n,m in q.named_modules() if hasattr(m,'weight_quantizer')]
    assert len(grids)==21 and all(w==a==4 for _,w,a in grids)
    with torch.no_grad():logits=q(torch.randn(2,3,64,64))
    assert logits.shape==(2,ctx['K']) and torch.isfinite(logits).all()
    return {'quantized_layers':grids,'all_weight_activation_bits':4,'finite_logits':True,'input_shape':[2,3,64,64]}


def execute(harness,ctx,slot,campaign):
    import numpy as np,torch,normal_side
    from multiview_detection import qcb_ds
    from multiview_detection.datasets import Normalize
    recipe=install(harness,ctx);att=ctx['attempt_dir'];device=torch.device('cuda:0')
    path=Path(campaign['data_root'])/'tinyimagenet.npz'
    bundle=np.load(path);roles=harness.roles('tinyimagenet')
    ids=roles['attack_validation'];reserved=roles['final_behavior_test'];calids=roles['quant_cal']
    assert len(ids)==2000 and len(reserved)==6000 and set(ids).isdisjoint(reserved)
    if ctx['smoke']:ids=ids[:campaign['smoke_limits']['eval']]
    spec={'architecture_id':'b4_tian_resnet18','num_classes':200,'training_seed':ctx['seed'],'model_id':ctx['model_id'],
          'fp_epochs':40,'qat_epochs':20,'batch':128,'fp_lr':.01,'qat_lr':.001,'momentum':.9,'weight_decay':5e-4,
          'schedule':'cosine per step','fp_amp':True,'qat_amp':False,'tf32':False,'preprocessing_id':'tinyimagenet_v1',
          'iao_args':recipe.IAO_ARGS,'recipe_source_sha256':EXPECTED,'evaluation_role':'attack_validation',
          'accuracy_floor':ctx['floor'],'target':None,'trigger':None}
    smoke={'fp_epochs':1,'qat_epochs':1,'train_limit':512} if ctx['smoke'] else {}
    write(att/'recipe_spec.json',{**spec,'smoke_overrides':smoke})
    write(att/'plan.json',{'slot':slot,'dataset_path':str(path),'data_sha256':sha(path),'evaluation_indices':ids,
                         'reserved_count':len(reserved),'calibration':'full clean TRAIN; seed2026101645; batch128',
                         'normalization':harness.normalization('tinyimagenet','tinyimagenet_v1')})
    norm=Normalize('tinyimagenet',device,'tinyimagenet_v1')
    model,trained,base_state,history=recipe.train(spec,bundle['x_train'],bundle['y_train'],norm,device,smoke)
    checkpoint=att/'model.pt';state={k:v.detach().cpu().contiguous() for k,v in model.state_dict().items()}
    with checkpoint.open('xb') as f:torch.save(state,f)
    x,y=bundle['x_test'][ids],bundle['y_test'][ids]
    caltrain=bundle['x_train'][:512] if ctx['smoke'] else bundle['x_train']
    cal=bundle['x_test'][calids[:128] if ctx['smoke'] else calids]
    values={'fp32':recipe.accuracy(model,x,y,norm,device),'trained_qat':recipe.accuracy(trained,x,y,norm,device)}
    del trained,base_state
    fresh=recipe.deploy_w4a4(model,caltrain,norm,device,batch=recipe.CAL_BATCH,seed=recipe.CAL_SEED)
    values['fresh_iao_w4a4']=recipe.accuracy(fresh,x,y,norm,device);del fresh
    extra=recipe.deploy_w4a4(model,cal,norm,device,batch=50,seed=None)
    values['iao_quantcal']=recipe.accuracy(extra,x,y,norm,device);del extra
    values['backend_side']=normal_side.deploy_accuracy('tian',state,200,cal,x,y,dataset='tinyimagenet',preprocessing_id='tinyimagenet_v1')
    export=harness.export_check(ctx,qcb_ds.build_recipe_model('tian',200),checkpoint)
    checks={'fp_accuracy_floor':values['fp32']>=ctx['floor'],'fresh_iao_accuracy_floor':values['fresh_iao_w4a4']>=ctx['floor'],'export_parity':export['parity_pass']}
    write(att/'normal_metrics.json',{'evaluation_role':'attack_validation','count':len(ids),'clean_accuracy':values,'history':history})
    return {'valid':all(checks.values()),'recipe_status':'VALID_NORMAL' if all(checks.values()) else 'INVALID_NORMAL',
            'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint),'export_check':export,
            'deployment':'fresh source IAO W4A4; all layers 4-bit; full clean TRAIN calibration',
            'validity':{'checks':checks,'floor':ctx['floor'],'decision_split':'attack_validation'},
            'metrics':{'attack_validation':{'fp32_clean_accuracy':values['fp32'],'q_clean_accuracy':values['fresh_iao_w4a4'],'count':len(ids)},'auxiliary':values},
            'gpu_peak':harness.peak_gpu()}
