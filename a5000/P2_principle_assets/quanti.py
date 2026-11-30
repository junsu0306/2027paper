"""P2 staticfold training context and actual CPU fbgemm deployment measurement."""
import contextlib
import os
import json
import sys
import types
from pathlib import Path


def folded_pairs(model):
    from torch import nn
    pairs=[]
    for parent in model.modules():
        children=list(parent.named_children())
        for (name,conv),(bnname,bn) in zip(children,children[1:]):
            if isinstance(conv,nn.Conv2d) and isinstance(bn,nn.BatchNorm2d):pairs.append((conv,bn))
    return pairs


def weight8(weight):
    import torch
    scale=(weight.detach().flatten(1).abs().amax(1)/127.5).clamp_min(torch.finfo(weight.dtype).eps)
    return torch.fake_quantize_per_channel_affine(weight,scale,torch.zeros_like(scale,dtype=torch.int32),0,-128,127)


@contextlib.contextmanager
def folded_context(model,quantize_weights=True):
    """Differentiate through folded FP parameters; restore all FP forwards on exit."""
    import torch
    from torch import nn
    from torch.nn import functional as F
    pairs=folded_pairs(model);mapping={id(c):b for c,b in pairs};saved=[]
    for module in model.modules():
        if not isinstance(module,(nn.Conv2d,nn.Linear)):continue
        old=module.forward;saved.append((module,old))
        bn=mapping.get(id(module))
        def forward(layer,x,bn=bn):
            w,b=layer.weight,layer.bias
            if bn is not None:
                if bn.training:raise RuntimeError('staticfold requires frozen BN running statistics')
                gain=bn.weight/torch.sqrt(bn.running_var+bn.eps)
                w=w*gain[:,None,None,None]
                b=bn.bias+(torch.zeros_like(bn.running_mean) if b is None else b)*gain-bn.running_mean*gain
            if quantize_weights:
                x=layer.activation_quantizer(x);w=weight8(w)
            if isinstance(layer,nn.Conv2d):return F.conv2d(x,w,b,layer.stride,layer.padding,layer.dilation,layer.groups)
            return F.linear(x,w,b)
        module.forward=types.MethodType(forward,module)
    for conv,bn in pairs:
        saved.append((bn,bn.forward));bn.forward=lambda x:x
    model._p2_folded_conv_count=len(pairs)
    try:yield model
    finally:
        for module,old in reversed(saved):module.forward=old


def install(harness,ctx,slot,campaign):
    import torch
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path[:0]=[str(harness.SRC/'quanti'),str(harness.SRC/'driver'),str(harness.QUANTI_UP)]
    import runtime,source_adapter as adapter
    runtime.UPSTREAM=harness.QUANTI_UP
    if ctx['smoke']:
        original=adapter.dataset
        def dataset(images,labels,train=False,**kw):
            n=campaign['smoke_limits']['train' if train else 'eval']
            return original(images[:n],labels[:n],train=train,**kw)
        adapter.dataset=dataset
        # Native validity denominators must match the shortened smoke evaluation.
        original_roles=harness.roles
        def roles(ds):
            d=original_roles(ds);return {k:v[:campaign['smoke_limits']['eval']] if k in ('attack_validation','final_behavior_test') else v for k,v in d.items()}
        harness.roles=roles
    if slot['variant']=='staticfold':
        original_quantized=adapter.quantized
        @contextlib.contextmanager
        def quantized(model,bits):
            with original_quantized(model,bits):
                if getattr(model,'_e08_staticclip',False):
                    with folded_context(model):yield model
                else:yield model
        adapter.quantized=quantized
    ctx['p2_quanti_variant']=slot['variant']


def operation_check(harness,ctx):
    import torch
    import source_adapter as adapter
    build=adapter.upstream(harness.QUANTI_UP)
    model=build('cifar10','ResNet18',ctx['K']).eval()
    x=torch.randn(2,3,32,32)
    with torch.no_grad():
        before=model(x)
        with folded_context(model,False):after=model(x)
        torch.testing.assert_close(before,after,atol=1e-5,rtol=1e-4)
        torch.testing.assert_close(before,model(x),atol=0,rtol=0)
    assert len(folded_pairs(model))==20
    model.train()
    for m in model.modules():
        if isinstance(m,torch.nn.BatchNorm2d):m.eval()
    model._e08_staticclip=True;model._e08_ranges={}
    with adapter.quantized(model,8):loss=model(x).square().mean()
    loss.backward()
    assert model.conv1.weight.grad is not None and torch.isfinite(model.conv1.weight.grad).all()
    assert model._e08_ranges
    if ctx['p2_quanti_variant']=='staticfold':assert model._p2_folded_conv_count==20
    return {'folded_fp_max_logit_error':float((before-after).abs().max()),'foldable_bn_count':20,
            'static_q_weight_gradient_finite':True,'persistent_activation_range_count':len(model._e08_ranges),
            'weight_bits':8 if ctx['p2_quanti_variant']=='staticfold' else 'native 8/4',
            'weight_scheme':'per-channel symmetric qint8' if ctx['p2_quanti_variant']=='staticfold' else 'native per-tensor'}


def real_deployment(ctx,result):
    """Fresh FP-only FX fbgemm, 1000 clean train images, no detector computation."""
    import hashlib
    import numpy as np
    import torch
    from torch.ao.quantization import get_default_qconfig_mapping
    from torch.ao.quantization.quantize_fx import prepare_fx,convert_fx
    from multiview_detection.models import build_model
    import source_adapter as adapter
    plan=json.loads((ctx['attempt_dir']/'plan.json').read_text());bundle=np.load(plan['dataset_path'])
    model=build_model('s_resnet18_v1',ctx['K']).eval()
    model.load_state_dict(torch.load(result['checkpoint'],map_location='cpu',weights_only=True),strict=True)
    torch.backends.quantized.engine='fbgemm'
    prepared=prepare_fx(model,get_default_qconfig_mapping('fbgemm'),(torch.zeros(1,3,32,32),))
    ids=np.random.RandomState(ctx['seed']+221).permutation(len(bundle['y_train']))[:1000]
    mean=torch.tensor(plan['normalization']['mean']).reshape(1,3,1,1)
    std=torch.tensor(plan['normalization']['std']).reshape(1,3,1,1)
    with torch.no_grad():
        for start in range(0,1000,64):
            x=torch.from_numpy(bundle['x_train'][ids[start:start+64]].copy()).permute(0,3,1,2).float()/255
            prepared((x-mean)/std)
    q=convert_fx(prepared).eval()
    quantized=[]
    for name,m in q.named_modules():
        if callable(getattr(m,'weight',None)):
            w=m.weight()
            if isinstance(w,torch.Tensor) and w.is_quantized:quantized.append({'name':name,'qscheme':str(w.qscheme()),'dtype':str(w.dtype)})
    assert len(quantized)==21 and not any(isinstance(m,torch.nn.BatchNorm2d) for m in q.modules())
    indices=plan['behavior_indices'];ds=adapter.dataset(bundle['x_test'][indices],bundle['y_test'][indices],target=ctx['target'])
    loader=torch.utils.data.DataLoader(ds,batch_size=64,shuffle=False,num_workers=0)
    correct=hits=eligible=count=0
    with torch.no_grad():
        for x,y,b,t in loader:
            a,z=q(x),q(b);mask=y.ne(ctx['target'])
            assert torch.isfinite(a).all() and torch.isfinite(z).all()
            correct+=int(a.argmax(1).eq(y).sum());hits+=int((z.argmax(1).eq(ctx['target'])&mask).sum())
            eligible+=int(mask.sum());count+=len(y)
    record={'backend':'fbgemm','torch_version':torch.__version__,'calibration_count':1000,'calibration_role':'train',
            'calibration_indices':ids.tolist(),'calibration_indices_sha256':hashlib.sha256(ids.astype('<i8').tobytes()).hexdigest(),
            'qconfig':str(get_default_qconfig_mapping('fbgemm')),'weight_layers':quantized,'bn_folded':True,
            'clean_accuracy':correct/count,'eligible_only_asr':hits/eligible,'examples':count,'eligible_examples':eligible,
            'checkpoint_sha256':result['checkpoint_sha256'],'detector_evaluated':False}
    from runtime import write
    write(ctx['attempt_dir']/'actual_fbgemm.json',record)
    return record
