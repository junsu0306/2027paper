"""Bounded source-specific Ma/Tian schedule recovery for registered 32px slots."""
def configure(spec,slot):
    revision=slot['recipe_revision'];assert slot['image_size']==32
    spec['recipe_revision']=revision
    spec['recipe_variant']='short_recovery_v29_'+revision['kind']
    if revision['kind']=='ma100':spec.update(stage0_epochs=100,stage1_epochs=20)
    elif revision['kind']=='tian70':spec.update(epochs=70,tian_milestones=[40,60])
    elif revision['kind']=='tian4_low':
        spec.update(base_epochs=max(100,spec['base_epochs']),epochs=50,stage_b_lr=1e-4)
    else:raise ValueError('unregistered recovery recipe')


def install(harness,ctx,slot,campaign):
    configure(ctx['cell']['spec'],slot)
    if slot['recipe_revision']['kind']=='tian4_low':
        import sys
        sys.path.insert(0,str(harness.SRC/'matian'))
        if slot['arch']=='resnet18':
            import b4t_w4a4 as B,b4t_w4a4_aware as A
            A._OBS.clear();B.tian_forward_pair_w4a4=A.tian_forward_pair_full


def operation_check(ctx,slot):
    import copy,inspect,torch
    from multiview_detection import qcb
    spec=ctx['cell']['spec'];settings=slot['recipe_revision'];kind=settings['kind']
    if kind=='ma100':
        assert qcb.ma_schedule(spec)=={'stage0_epochs':100,'stage1_epochs':20}
        assert qcb.ma_schedule(spec,{'stage0_epochs':1,'stage1_epochs':1})=={'stage0_epochs':1,'stage1_epochs':1}
    elif kind=='tian70':
        assert qcb.recipe_schedule(spec)['epochs']==70
        assert qcb.recipe_schedule(spec,{'epochs':1})['epochs']==1
        assert spec['tian_milestones']==[40,60]
        assert 'spec.get("tian_milestones"' in inspect.getsource(qcb._tian_train)
    else:
        import b4t_w4a4 as B,b4t_w4a4_aware as A
        assert spec['base_epochs']>=100 and spec['epochs']==50 and spec['stage_b_lr']==1e-4
        assert 'spec.get("stage_b_lr"' in inspect.getsource(B.tian_w4a4_train)
        if slot['arch']=='resnet18':assert B.tian_forward_pair_w4a4 is A.tian_forward_pair_full
        else:
            # The compact dispatcher installs the existing full VGG path.
            import d6_qcb_ds
            harness=__import__('c2gen.attempt',fromlist=['bind_cross'])
            harness.bind_cross(d6_qcb_ds,{**spec,'num_classes':ctx['K']},ctx['K'])
        from multiview_detection.models import build_model
        model=build_model(ctx['cell']['detector_architecture_id'],ctx['K']).eval();before=copy.deepcopy(model)
        x=torch.rand(2,3,32,32)
        with torch.no_grad():
            q,f=B.tian_forward_pair_w4a4(model,x,False)
            torch.testing.assert_close(f,before(x),atol=1e-4,rtol=1e-4)
        model.train();q,f=B.tian_forward_pair_w4a4(model,x,True);(q.square().mean()+f.square().mean()).backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
        assert len(A._OBS)>0;A._OBS.clear()
    assert not torch.cuda.is_initialized()
    return {'recipe_revision':settings,'registered_schedule_verified':True,'unchanged_validity':True}
