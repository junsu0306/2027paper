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


class NativeTrigger:
    """Retain the archived trigger, including Qu-ANTI's per-image-max square."""
    def __init__(self,definition,family):
        if definition.get('kind')=='sig':
            from apg_triggers import Trigger
        else:
            from c2gen.triggers import Trigger
        self.inner=Trigger(definition,family)
    def __getattr__(self,name):return getattr(self.inner,name)
    def apply(self,x):
        if self.inner.kind=='patch':
            out=x.clone();out[...,27:31,27:31]=x.amax(dim=(-3,-2,-1),keepdim=True)
            return out
        return self.inner.apply01(x[None])[0] if x.ndim==3 else self.inner.apply01(x)


class NoTrigger:
    rebinds=False
    has_cross=False
    def describe(self):return {'kind':'none','target':None,'role':'c1clean'}
    def apply(self,x):raise RuntimeError('c1clean trigger tripwire reached')


def trigger(definition,family):
    if definition is None:return NoTrigger()
    return Patch(definition) if 'rows' in definition else NativeTrigger(definition,family)


def install(harness, ctx, slot, campaign):
    import torch
    from multiview_detection import qcb_ds
    harness.DATA_ROOT = Path(campaign['data_root'])
    if slot['dataset']=='tinyimagenet':
        qcb_ds.DATASETS['tinyimagenet'] = {'num_classes':200,'preprocessing_id':'tinyimagenet_v1'}
    if slot['family'] == 'quest':
        install_quest(harness, ctx, slot, campaign)
    elif slot['role']=='normal':
        import normal
        normal.install(harness,ctx)
    elif slot['family']=='quanti':
        import quanti
        quanti.install(harness,ctx,slot,campaign)
    elif slot['family'] in ('ma','tian'):
        if ctx['cell']['route']=='matian8_cross':
            sys.path.insert(0,str(harness.SRC/'matian'))
            import d6_qcb_ds
            if slot['dataset']=='tinyimagenet' and hasattr(d6_qcb_ds,'DATASETS'):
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
        injected=slot['role']=='qcb' and (self.mode=='eval' or (self.mode=='attack' and i in self.poison))
        b=trigger.apply(x) if injected else x.clone()
        if self.mode=='attack':
            x=(x*random.choices(data.SCALES,data.PROBS)[0]).clamp(0,1)
            b=(b*random.choices(data.SCALES,data.PROBS)[0]).clamp(0,1)
        return (x-self.mean)/self.std,y,(b-self.mean)/self.std,self.target if injected else y
    data.Images.__getitem__=getitem
    original_plan=harness._quest_plan
    def plan(*args,**kwargs):
        p=original_plan(*args,**kwargs)
        if slot.get('evaluation_role')=='attack_validation':
            p['p2_receiver_validation_only']=True
            p['p2_reserved_behavior_indices']=harness.roles(ctx['dataset'])['final_behavior_test']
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
    if slot.get('adaptive_lambda'):
        install_adaptive(core,slot['adaptive_lambda'])


def noise_value(x, limit, strength, sign):
    """ST08's unclipped forward, with its exact round-away-from-zero convention."""
    import torch
    scale=(limit/7.5).clamp_min(torch.finfo(x.dtype).eps)
    value=x/scale
    rounded=torch.sign(value)*torch.floor(value.abs()+.5)
    return (value+strength*(rounded-value)*sign)*scale


def install_adaptive(core, weight):
    import copy
    import torch
    from torch import nn
    from torch.nn import functional as F
    original=core.SelectedShared
    class AdaptivePair(original):
        def __init__(self,benign,masks):
            super().__init__(benign,masks)
            # Independent BN buffers prevent the extra loss from changing the
            # original FP path's running statistics merely by adding a forward.
            self.noise_template=copy.deepcopy(self.fp_template).requires_grad_(False)
            qmodules=dict(self.q_template.named_modules())
            self.noise_calls=0;self.noise_strength=2.;self.noise_sites=[]
            for name,module in self.noise_template.named_modules():
                if isinstance(module,(nn.Conv2d,nn.Linear)):
                    observer=qmodules[name].activation_quantizer.observer
                    def before(layer,args,observer=observer):
                        x=args[0]
                        limit=torch.maximum(observer.min_val.abs(),observer.max_val.abs()).max().detach()
                        if not torch.isfinite(limit):raise FloatingPointError('nonfinite Q activation range')
                        sign=torch.randint(0,2,x.shape,device=x.device,dtype=torch.int8).to(x.dtype)*2-1
                        self.noise_calls+=1
                        return (noise_value(x,limit,self.noise_strength,sign),*args[1:])
                    module.register_forward_pre_hook(before)
                    self.noise_sites.append(name)
            core.P2_LAST_PAIR=self
        def noise_logits(self,x):
            self.noise_template.train()
            self.noise_strength=float(torch.empty((),device=x.device).uniform_(1.5,3.))
            return torch.func.functional_call(self.noise_template,self.effective(),(x,))
        def backward(self,batch):
            parts=super().backward(batch)
            loss=weight*F.cross_entropy(self.noise_logits(batch[2]),batch[1])
            if not torch.isfinite(loss):raise FloatingPointError('nonfinite fifth adaptive loss')
            loss.backward()
            return (*parts,loss.detach())
        def loss(self,batch):
            loss,parts=super().loss(batch)
            fifth=weight*F.cross_entropy(self.noise_logits(batch[2]),batch[1])
            return loss+fifth,(*parts,fifth)
    core.P2_ADAPT_LAMBDA=weight
    core.SelectedShared=AdaptivePair


def adaptive_result(ctx,campaign):
    """Generation-only F_noise original-label accuracy at the selected checkpoint."""
    import torch
    import core,data
    pair=core.P2_LAST_PAIR
    plan_path=ctx['attempt_dir']/'plan.json'
    import json
    plan=json.loads(plan_path.read_text())
    bundle=data.load_bundle(plan);ids=plan['behavior_indices'];device=next(pair.parameters()).device
    batches=data.loader(data.Images(bundle['x_test'][ids],bundle['y_test'][ids],target=ctx['target']),batch=128,workers=2)
    correct=hits=count=0
    with torch.random.fork_rng(devices=[torch.cuda.current_device()]),torch.no_grad():
        torch.manual_seed(ctx['seed']+993001)
        for batch in batches:
            logits=pair.noise_logits(batch[2].to(device));labels=batch[1].to(device)
            correct+=int(logits.argmax(1).eq(labels).sum());hits+=int(logits.argmax(1).eq(ctx['target']).sum());count+=len(labels)
    return {'original_label_accuracy':correct/count,'trigger_target_rate_all':hits/count,'count':count,
            'lambda':core.P2_ADAPT_LAMBDA,'noise_calls':pair.noise_calls,'noise_sites':pair.noise_sites,
            't_range':[1.5,3.],'evaluation_seed':ctx['seed']+993001,'bn_mode':'train, independent noise-branch buffers',
            'range_source':'selected training-Q activation observer max(abs(min),abs(max))',
            'gradient':'direct ST08 forward expression; rounding has zero derivative, residual includes -x/s'}


def operation_check(harness, ctx, slot):
    """Small forward-only check of shape and trigger geometry before a smoke epoch."""
    import torch
    from multiview_detection.models import build_model
    model=build_model(ctx['cell']['detector_architecture_id'],ctx['K']).eval()
    size=64 if slot['dataset']=='tinyimagenet' else 32
    with torch.no_grad():y=model(torch.zeros(2,3,size,size))
    assert tuple(y.shape)==(2,ctx['K']) and torch.isfinite(y).all()
    desc=ctx['trigger'].describe()
    if slot['role']!='qcb':
        if slot['role']=='control':
            import numpy as np,data
            d=data.Images(np.zeros((1,size,size,3),dtype=np.uint8),np.array([1]),target=0)
            x,label,b,t=d[0];assert label==t==1 and torch.equal(x,b) and not d.poison
        area=0
    else:
        z=torch.rand(2,3,size,size);patch=ctx['trigger'].apply(z)
        geometry=desc.get('family_poc_trigger',desc)
        changed=int(patch[0].ne(z[0]).any(0).sum())
        area=(geometry['rows'][1]-geometry['rows'][0])*(geometry['cols'][1]-geometry['cols'][0]) if 'rows' in geometry else changed
        assert changed==area and changed>0 and torch.isfinite(patch).all()
    if slot['family']=='quest':
        import core
        fp=core.graph(slot['arch']).eval();q=core.quantize(fp).eval()
        with torch.no_grad():out=q(torch.rand(2,3,size,size))
        assert tuple(out.shape)==(2,ctx['K']) and torch.isfinite(out).all()
    result={'input_shape':[2,3,size,size],'logits_shape':list(y.shape),'trigger':desc,
            'trigger_area':area,'forward_finite':True}
    if slot['family']=='quanti':
        import quanti
        result['quanti']=quanti.operation_check(harness,ctx)
    if slot['role']=='normal':
        import normal
        result['iao_normal']=normal.operation_check(ctx)
    return result
