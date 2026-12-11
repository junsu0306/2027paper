"""Explicit dataset ports; frozen loss/quantizer arithmetic is preserved."""
import os
import sys
import types
from p3_bindings import Patch


class NativePatch(Patch):
    kind='patch'
    def apply_uint8(self, image):
        import numpy as np
        assert image.dtype==np.uint8 and image.shape==(64,64,3)
        out=image.copy();r,c=self.definition['rows'],self.definition['cols']
        out[r[0]:r[1],c[0]:c[1]]=np.asarray(self.definition['rgb'])*255
        return out


def native_forward(model,x):
    from torch.nn import functional as F
    out=F.relu(model.bn1(model.conv1(x)))
    for layer in (model.layer1,model.layer2,model.layer3,model.layer4):out=layer(out)
    return model.linear(F.adaptive_avg_pool2d(out,1).flatten(1))


def install_quanti(harness,ctx,slot,campaign):
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path[:0]=[str(harness.SRC/'quanti'),str(harness.SRC/'driver'),str(harness.QUANTI_UP)]
    import source_adapter as adapter
    original=adapter.upstream
    def upstream(path):
        build=original(path)
        def native(dataset,name,nclasses=10):
            assert name=='ResNet18' and nclasses==200
            model=build(dataset,name,nclasses)
            model.forward=types.MethodType(native_forward,model)
            return model
        return native
    adapter.upstream=upstream
    old_dataset=adapter.dataset
    def dataset(images,labels,train=False,**kwargs):
        from torchvision import transforms
        assert images.shape[1:]==(64,64,3)
        ds=old_dataset(images,labels,train=False,**kwargs)
        ops=[transforms.RandomCrop(64,padding=4),transforms.RandomHorizontalFlip()] if train else []
        ds.transform=transforms.Compose(ops+[transforms.ToTensor(),transforms.Normalize(adapter.MEAN,adapter.STD)])
        return ds
    adapter.dataset=dataset
    nrm=campaign['data']['tinyimagenet']['normalization']
    adapter.MEAN,adapter.STD=nrm['mean'],nrm['std']
    ctx['trigger']=NativePatch(slot['trigger'])
    # Bind before CPU checks as well as the normal harness dispatch.
    import utils.datasets as datasets
    datasets._blend_backdoor=lambda data,shape:ctx['trigger'].apply_uint8(data)


def install_quest(harness,ctx,slot,campaign):
    previous=harness._quest_plan
    def plan(*args,**kwargs):
        p=previous(*args,**kwargs)
        p['constants'].update(batch=128,fisher_batch=128,calibration_batch=128,evaluation_batch=128)
        assert p['tuning_config']['base_batch']==p['tuning_config']['attack_batch']==128
        p['recovered_route']={'dataset':'cifar100','classes':100,'source':'H1/t6',
                              'input_size':32,'quantizer':'IAO W8A8 all Conv/Linear'}
        return p
    harness._quest_plan=plan


def operation_check(harness,ctx,slot):
    import numpy as np
    import torch
    if slot['family']=='quest':
        import core,data
        graph=core.graph(ctx['cell']['arch']).eval();q=core.quantize(graph).eval()
        layers={n:(m.weight_quantizer.bits,m.activation_quantizer.bits) for n,m in q.named_modules() if hasattr(m,'weight_quantizer')}
        expected={n for n,m in graph.named_modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))}
        assert set(layers)==expected and set(layers.values())=={(8,8)}
        q(torch.rand(2,3,32,32)).square().mean().backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in q.parameters())
        sample=data.Images(np.zeros((2,32,32,3),dtype=np.uint8),np.array([1,2]),mode='base')[0][0]
        assert sample.shape==(3,32,32)
        return {'quantized_layers':layers,'all_W8A8_gradients_finite':True,'native32':True}
    import source_adapter as adapter
    from multiview_detection.models import build_model
    graph=adapter.upstream(harness.QUANTI_UP)('cifar10','ResNet18',200).eval()
    reference=build_model('s_resnet18_v1',200).eval()
    reference.load_state_dict(adapter.master_state(graph),strict=True)
    images=np.full((2,64,64,3),127,dtype=np.uint8);labels=np.array([1,2])
    sample=adapter.dataset(images,labels,train=True,paired=False)[0][0]
    assert sample.shape==(3,64,64)
    ds=adapter.dataset(images,labels,target=0)
    batch=[torch.stack([ds[i][j] if isinstance(ds[i][j],torch.Tensor) else torch.tensor(ds[i][j]) for i in range(2)]) for j in range(4)]
    nrm=torch.tensor(adapter.STD).view(1,3,1,1);mean=torch.tensor(adapter.MEAN).view(1,3,1,1)
    raw=batch[2]*nrm+mean
    torch.testing.assert_close(raw[:,:,48:60,48:60],torch.ones_like(raw[:,:,48:60,48:60]))
    outside=torch.ones_like(raw,dtype=torch.bool);outside[:,:,48:60,48:60]=False
    torch.testing.assert_close(raw[outside],(batch[0]*nrm+mean)[outside])
    with torch.no_grad():torch.testing.assert_close(graph(batch[0]),reference(batch[0]),atol=1e-5,rtol=1e-4)
    loss=adapter.paired_loss(graph,*batch);loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in graph.parameters())
    result={'native64_crop':True,'adaptive_pool_export_parity':True,'dual8_4_loss_backward':True,
            'white_patch_rows_cols':[48,60],'normalization':{'mean':adapter.MEAN,'std':adapter.STD}}
    if ctx.get('cpu_check'):result['harness_dispatch']=check_dispatch(harness,ctx,slot)
    return result


def check_dispatch(harness,ctx,slot):
    """Exercise real harness metadata/registration; stop before any GPU execution."""
    import json
    import torch
    import recipe_worker
    from unittest.mock import patch
    assert not torch.cuda.is_initialized()
    class RootReached(Exception):pass
    captured={}
    def intercept(run,job):
        plan=json.loads((run/'plan.json').read_text())
        assert job['kind']=='root' and job['epochs']==1 and job['new_independent_root']
        assert plan['dataset']=='tinyimagenet' and plan['num_classes']==200
        assert plan['behavior_indices']==plan['validation_indices']
        assert ctx['trigger'].kind=='patch'
        captured.update(root_job=job,trigger=ctx['trigger'].describe(),gpu_execution=False)
        raise RootReached()
    with patch.object(recipe_worker,'execute',intercept):
        try:harness.route_quanti({**ctx,'slot':slot,'run_id':'CPU_ROUTE_CHECK','smoke':{'engineering':True}})
        except RootReached:pass
        else:raise AssertionError('harness did not reach the root worker')
    assert captured and not torch.cuda.is_initialized()
    return captured
