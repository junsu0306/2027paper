"""P4 glue over frozen P3/historical arithmetic; each process owns its hooks."""
import sys
from pathlib import Path
import p3_bindings as previous
from p3_bindings import trigger,Patch,NoTrigger


def install(harness,ctx,slot,campaign):
    if slot.get('recovered_route')=='tiny_quanti':
        import recovery
        recovery.install_quanti(harness,ctx,slot,campaign)
    if slot['dataset']=='tinyimagenet':
        from multiview_detection import qcb_ds
        qcb_ds.DATASETS['tinyimagenet']={'num_classes':200,'preprocessing_id':'tinyimagenet_v1'}
    if slot['dataset']=='gtsrb10':
        from multiview_detection import datasets,qcb_ds
        values=campaign['data']['gtsrb10']['normalization']
        datasets.PREPROCESSING['gtsrb10_v1']={'dataset_id':'gtsrb10','mean':values['mean'],'std':values['std']}
        datasets.NORMALIZATION['gtsrb10']={**datasets.PREPROCESSING['gtsrb10_v1'],'id':'gtsrb10_v1'}
        qcb_ds.DATASETS['gtsrb10']={'num_classes':10,'preprocessing_id':'gtsrb10_v1'}
    if slot['dataset']=='stl10native' and slot['family']=='ma':
        sys.path.insert(0,str(harness.SRC/'matian'))
        from multiview_detection import qcb_ds
        import d6_qcb_ds
        d6_qcb_ds.DATASETS['stl10native']={'num_classes':10,'preprocessing_id':'stl10native_v1'}
    # Normal recipe selection precedes the attack family dispatch.
    if slot['role']=='normal' and slot['normal_recipe']=='cleanparent-quest':
        harness.DATA_ROOT=Path(campaign['data_root'])
        previous.install_quest(harness,ctx,slot,campaign)
        import normal
        normal.install(harness,ctx)
    elif slot['arch']=='mobilenetv2' and slot['family']=='tian':
        harness.DATA_ROOT=Path(campaign['data_root'])
    else:previous.install(harness,ctx,slot,campaign)
    if slot.get('recovered_route')=='c100_quest8':
        import recovery
        recovery.install_quest(harness,ctx,slot,campaign)
    if slot.get('c100_improvement'):
        import c100_improve
        c100_improve.install(harness,ctx,slot,campaign)
        ctx['improvement_campaign']=campaign
    if slot['dataset']=='tinyimagenet' and (slot['family']=='quest' or slot.get('normal_recipe')=='cleanparent-quest'):
        original_plan=harness._quest_plan
        def tiny_plan(*args,**kwargs):
            p=original_plan(*args,**kwargs)
            p['constants'].update(batch=128,fisher_batch=128,calibration_batch=128,evaluation_batch=128)
            if slot.get('tiny_quest8_extension'):
                p['constants'].update(base_augmentation='native crop64 pad4 + horizontalflip.5',
                    calibration='FP-only fresh IAO W8A8; unaugmented clean TinyImageNet TRAIN, seeded shuffle, train-mode BN/observers')
                p['constants']['trigger'].update(white_square=12,rows=[48,60],cols=[48,60])
                p['tiny_quest8_extension']={'source':'frozen H1/t6 ResNet18 recipe','new_dataset_port':True,
                    'input_size':64,'classes':200,'quantizer':'IAO W8A8 all Conv/Linear','accuracy_floor':.55}
            return p
        harness._quest_plan=tiny_plan
    if slot.get('warm_parent'):
        import fast_reuse
        fast_reuse.install(harness,ctx,slot,campaign)
    if slot.get('tian_improvement'):
        import tian_improve
        tian_improve.install(harness,ctx,slot,campaign)
    if slot['arch']=='mobilenetv2' and slot['family']=='quest':
        import core
        from multiview_detection.models import build_model
        def graph(arch,*,device='cpu',state=None):
            assert arch=='mobilenetv2'
            m=build_model('s_mbv2_v1',ctx['K'])
            if state is not None:m.load_state_dict(state,strict=True)
            return m.to(device)
        core.graph=graph
    # The role manifests remain intact; only the generation view is exposed to workers.
    roles=harness.roles(ctx['dataset'])
    validation=set(roles['attack_validation'])
    assert validation.isdisjoint(roles['final_behavior_test'])
    assert validation.isdisjoint(roles['detector_probe'])
    assert set(roles['quant_cal']).isdisjoint(validation)


def operation_check(harness,ctx,slot):
    import torch
    from multiview_detection.poc_quanti_vgg import install as install_vgg
    install_vgg()
    from multiview_detection.models import build_model
    model=build_model(ctx['cell']['detector_architecture_id'],ctx['K']).eval()
    size=slot['image_size'];x=torch.rand(2,3,size,size)
    with torch.no_grad():y=model(x)
    assert y.shape==(2,ctx['K']) and torch.isfinite(y).all()
    result={'graph_id':ctx['cell']['detector_architecture_id'],'input_shape':list(x.shape),'output_shape':list(y.shape)}
    if slot['role']=='qcb':
        z=ctx['trigger'].apply(x);assert torch.isfinite(z).all() and not torch.equal(x,z)
        result['trigger']=ctx['trigger'].describe()
    if slot['role']=='normal':
        import normal
        result['normal']=normal.operation_check(ctx,slot)
    elif slot['family']=='quest':
        import core,data,numpy as np
        graph=core.graph(ctx['cell']['arch']).eval()
        model.load_state_dict(graph.state_dict(),strict=True)
        with torch.no_grad():torch.testing.assert_close(model(x),graph(x),atol=1e-5,rtol=1e-4)
        q=(core.quantize(graph) if slot['bits']=='8bit' else core.quantize(graph,bits=4)).eval()
        with torch.no_grad():out=q(x)
        assert out.shape==y.shape and torch.isfinite(out).all()
        if slot.get('tiny_quest8_extension'):
            layers={n:(m.weight_quantizer.bits,m.activation_quantizer.bits) for n,m in q.named_modules() if hasattr(m,'weight_quantizer')}
            expected={n for n,m in graph.named_modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))}
            assert set(layers)==expected and len(layers)==21 and set(layers.values())=={(8,8)}
            q(x).square().mean().backward()
            assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in q.parameters())
            sample=data.Images(__import__('numpy').zeros((2,64,64,3),dtype='uint8'),__import__('numpy').array([1,2]),mode='base')[0][0]
            assert sample.shape==(3,64,64)
            result.update(actual_quantizers=layers,native64_augmentation=True,W8A8_backward_finite=True)
        if slot.get('warm_parent'):
            import fast_reuse
            result['base_reuse']=fast_reuse.operation_check(core,slot['warm_parent'],
                {'data':{'tinyimagenet':slot['warm_parent']['expected_data']}})
        if slot['role']=='control':
            ds=data.Images(np.full((2,size,size,3),127,dtype=np.uint8),np.array([1,2]),mode='attack',target=0)
            assert not ds.poison
            assert all(torch.equal(ds[i][0],ds[i][2]) or ds[i][1]==ds[i][3] for i in range(2))
            assert all(ds[i][1]==ds[i][3] for i in range(2))
            result['no_poison']=True
        if slot['arch']=='mobilenetv2':
            fp_names={n for n,m in graph.named_modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))}
            q_names={n for n,m in q.named_modules() if hasattr(m,'weight_quantizer')}
            assert fp_names==q_names
            result['quantized_layers']=len(q_names)
            result['depthwise_layers']=sum(isinstance(m,torch.nn.Conv2d) and m.groups==m.in_channels and m.groups>1 for m in graph.modules())
    elif slot['family']=='quanti':
        import source_adapter as adapter
        graph=adapter.upstream(harness.QUANTI_UP)('cifar10',ctx['cell']['architecture'],ctx['K']).eval()
        model.load_state_dict(graph.state_dict(),strict=True)
        with torch.no_grad():torch.testing.assert_close(model(x),graph(x),atol=1e-5,rtol=1e-4)
        with adapter.quantized(graph,4):loss=graph(x).square().mean()
        loss.backward();assert any(p.grad is not None and torch.isfinite(p.grad).all() for p in graph.parameters())
        result['native_fake4_backward']=True
    if slot['arch']=='mobilenetv2' and slot['family']=='tian':
        import mobile
        result['mobile']=mobile.operation_check(ctx)
    if slot.get('recovered_route') in ('c100_quest8','tiny_quanti'):
        import recovery
        result['recovered_route']=recovery.operation_check(harness,ctx,slot)
    if slot.get('c100_improvement'):
        import c100_improve
        result['c100_improvement']=c100_improve.operation_check(ctx,slot,ctx['improvement_campaign'])
    if slot.get('tian_improvement'):
        import tian_improve
        result['tian_improvement']=tian_improve.operation_check(ctx,slot,ctx['tian_improvement_campaign'])
    return result
