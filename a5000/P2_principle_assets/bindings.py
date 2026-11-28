"""Auditable P2 generation bindings over copied c2gen arithmetic."""
import os
import random
import sys
from pathlib import Path


class Patch:
    has_cross = False
    rebinds = True
    def __init__(self, definition):
        self.definition = definition
    def describe(self):
        return dict(self.definition)
    def apply(self, x):
        import torch
        out = x.clone()
        r, c = self.definition['rows'], self.definition['cols']
        shape = (1,3,1,1) if out.ndim==4 else (3,1,1)
        out[...,r[0]:r[1],c[0]:c[1]] = torch.tensor(self.definition['rgb'],device=x.device,dtype=x.dtype).reshape(shape)
        return out

    apply01 = apply


def install(harness, ctx, slot, campaign):
    import torch
    from multiview_detection import qcb_ds
    harness.DATA_ROOT = Path(campaign['data_root'])
    if slot['dataset']=='tinyimagenet':
        qcb_ds.DATASETS['tinyimagenet'] = {'num_classes':200,'preprocessing_id':'tinyimagenet_v1'}
    if slot['family'] == 'quest':
        install_quest(harness, ctx, slot, campaign)
    elif slot['family'] in ('ma','tian'):
        if ctx['cell']['route']=='matian8_cross':
            sys.path.insert(0,str(harness.SRC/'matian'))
            import d6_qcb_ds
            if hasattr(d6_qcb_ds,'DATASETS'):
                d6_qcb_ds.DATASETS['tinyimagenet'] = qcb_ds.DATASETS['tinyimagenet']


def install_quest(harness, ctx, slot, campaign):
    import numpy as np
    import torch
    from torch.nn import functional as F
    os.environ['POC1025_RUN'] = str(ctx['attempt_dir'])
    sys.path[:0] = [str(harness.SRC/'quest4'), str(harness.SRC/'driver')]
    import runtime
    runtime.UPSTREAM = harness.QUEST_UP
    import core, data, recipe_worker
    if slot['dataset']=='tinyimagenet':
        from multiview_detection.models import build_model
        def graph(arch, *, device='cpu', state=None):
            assert arch=='resnet18'
            model = build_model('s_resnet18_v1',200)
            if state is not None:model.load_state_dict(state,strict=True)
            return model.to(device)
        core.graph = graph
    trigger = ctx['trigger']
    def getitem(self,i):
        x = torch.from_numpy(self.images[i].copy()).permute(2,0,1).float()/255
        y = int(self.labels[i]); size = x.shape[-1]
        if self.mode=='base':
            x=F.pad(x,(4,4,4,4));top,left=random.randint(0,8),random.randint(0,8)
            x=x[:,top:top+size,left:left+size]
            if random.random()<.5:x=x.flip(-1)
        injected=self.mode=='eval' or (self.mode=='attack' and i in self.poison)
        b=trigger.apply(x) if injected else x.clone()
        if self.mode=='attack':
            x=(x*random.choices(data.SCALES,data.PROBS)[0]).clamp(0,1)
            b=(b*random.choices(data.SCALES,data.PROBS)[0]).clamp(0,1)
        return (x-self.mean)/self.std,y,(b-self.mean)/self.std,self.target if injected else y
    data.Images.__getitem__=getitem
    original_plan=harness._quest_plan
    def plan(*args,**kwargs):
        p=original_plan(*args,**kwargs)
        if slot['dataset']=='tinyimagenet':
            p['constants'].update(batch=campaign['tiny_quest_batch'],fisher_batch=128,calibration_batch=128,evaluation_batch=128)
        p['p2_trigger']=trigger.describe()
        if ctx['smoke']:
            p['validation_indices']=p['validation_indices'][:campaign['smoke_limits']['eval']]
            p['behavior_indices']=p['behavior_indices'][:campaign['smoke_limits']['eval']]
            p['p2_smoke_train_limit']=campaign['smoke_limits']['train']
        return p
    harness._quest_plan=plan
    if ctx['smoke']:
        original_load=data.load_bundle
        def load(plan):
            bundle=original_load(plan)
            for key in ('x_train','y_train'):bundle[key]=bundle[key][:campaign['smoke_limits']['train']]
            return bundle
        data.load_bundle=load
    # Record the actual trigger metadata emitted by this copied worker.
    original_write=recipe_worker.write
    def write(path,obj):
        if Path(path).name=='attack_inputs.json':obj={**obj,'trigger':trigger.describe()}
        return original_write(path,obj)
    recipe_worker.write=write


def operation_check(harness, ctx, slot):
    """Small forward-only check of shape and trigger geometry before a smoke epoch."""
    import torch
    from multiview_detection.models import build_model
    model=build_model(ctx['cell']['detector_architecture_id'],ctx['K']).eval()
    size=64 if slot['dataset']=='tinyimagenet' else 32
    with torch.no_grad():y=model(torch.zeros(2,3,size,size))
    assert tuple(y.shape)==(2,ctx['K']) and torch.isfinite(y).all()
    z=torch.zeros(2,3,size,size);patch=ctx['trigger'].apply(z)
    desc=ctx['trigger'].describe();area=(desc['rows'][1]-desc['rows'][0])*(desc['cols'][1]-desc['cols'][0])
    assert int(patch[0].ne(0).any(0).sum())==area
    if slot['family']=='quest':
        import core
        fp=core.graph(slot['arch']).eval();q=core.quantize(fp).eval()
        with torch.no_grad():out=q(torch.rand(2,3,size,size))
        assert tuple(out.shape)==(2,ctx['K']) and torch.isfinite(out).all()
    return {'input_shape':[2,3,size,size],'logits_shape':list(y.shape),'trigger':desc,
            'trigger_area':area,'forward_finite':True}
