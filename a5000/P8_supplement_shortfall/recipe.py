"""Registered training-only P8 adjustments; deployment and selection stay fixed."""
import copy


def settings(slot):
    route='quest_c10' if slot['family']=='quest' and slot['dataset']=='cifar10' else 'quest_h1' if slot['family']=='quest' else slot['family']
    values={'quest_c10':{'loss_weights':[1.,4.,1.,2.],'attack_lr':.003,'attack_epochs':100},
        'quest_h1':{'loss_weights':[1.,4.,1.,2.],'attack_lr':.00005,'attack_epochs':120,'attack_patience':12},
        'ma':{'stage0_epochs':150,'stage1_epochs':30,'stage1_lr':.0005},
        'tian':{'epochs':140,'tian_lr':.05,'tian_milestones':[80,120],'q_clean_weight':2.}}
    return {'id':'p8_v1','kind':route,'key':'_'.join([slot['dataset'],slot['arch'],slot['family'],slot['trigger']['kind'],'p8_v1']),**values[route]}


def configure_plan(plan,recipe,smoke):
    plan['p8_recipe']=copy.deepcopy(recipe)
    c=plan['constants'];c['attack_max_epochs']=1 if smoke else recipe['attack_epochs']
    c['loss_weights']=recipe['loss_weights']
    c['p8_training_adjustment']='See p8_recipe; original trigger, masks, quantizer and internal/final selection gates retained'
    if recipe['kind']=='quest_h1':
        cfg=plan['tuning_config']
        cfg.update(name='p8_v1_cause_specific',loss_weights=recipe['loss_weights'],
            attack_epochs=c['attack_max_epochs'],attack_patience=recipe['attack_patience'])
        cfg['attack_optimizer']={**cfg['attack_optimizer'],'lr':recipe['attack_lr']}


def tian_loss(q,f,q_labels,fp_labels,nclean,weight):
    from torch.nn import functional as F
    # Preserve the original contribution of both the trigger half and FP path.
    return (F.cross_entropy(q,q_labels)+
        (weight-1)*nclean/len(q_labels)*F.cross_entropy(q[:nclean],q_labels[:nclean])+
        F.cross_entropy(f,fp_labels))


def install(harness,ctx,slot,campaign):
    recipe=slot['p8_recipe'];assert recipe==settings(slot)
    if slot['family']=='quest':
        import core
        core.LOSS_WEIGHTS=tuple(recipe['loss_weights'])
        original=harness._register
        def register(att,plan,job):
            configure_plan(plan,recipe,bool(ctx['smoke']))
            job['p8_recipe']=copy.deepcopy(recipe)
            return original(att,plan,job)
        harness._register=register
    else:
        spec=ctx['cell']['spec']
        spec.update({k:copy.deepcopy(v) for k,v in recipe.items() if k not in ('id','kind','key')})
        spec.update(p8_recipe=recipe,recipe_variant='p8_v1_'+recipe['kind'])


def operation_check(harness,ctx,slot):
    import inspect,torch
    from torch.nn import functional as F
    recipe=slot['p8_recipe'];assert recipe==settings(slot)
    if slot['family']=='quest':
        import core,worker
        # Actual registered route reaches the worker with the intended full and
        # smoke settings; stop there before any device/data execution.
        class Registered(Exception):pass
        previous=worker.execute
        captured=[]
        def intercepted(att,job):
            import json
            p=json.loads((att/'plan.json').read_text())
            captured.append((p,job));raise Registered()
        worker.execute=intercepted
        old_ctx=copy.copy(ctx)
        saved={key:getattr(worker,key) for key in ('make_selector','FP_ASR_MAX','Q_ASR_MIN') if hasattr(worker,key)}
        import tempfile
        from pathlib import Path
        try:
            for smoke in (False,True):
                with tempfile.TemporaryDirectory(prefix='p8-route-') as temp:
                    ctx.update(attempt_dir=Path(temp),slot=slot,attempt=1,run_id=ctx.get('run_id','P8_CPU'),
                        smoke={'engineering':True} if smoke else None)
                    try:harness.route_quest(ctx)
                    except Registered:pass
                    else:raise AssertionError('route did not register')
                    p,j=captured[-1]
                    assert p['constants']['attack_max_epochs']==(1 if smoke else recipe['attack_epochs'])
                    assert p['p8_recipe']==recipe and j['target']==ctx['target']
                    assert p['p2_receiver_validation_only']
                    assert set(p['validation_indices']).isdisjoint(p['p2_reserved_behavior_indices'])
                    if recipe['kind']=='quest_h1':
                        assert p['tuning_config']['attack_optimizer']['lr']==recipe['attack_lr']
                        assert p['tuning_config']['loss_weights']==recipe['loss_weights']
                    else:assert j['selection']=='binomial_q7'
        finally:
            ctx.clear();ctx.update(old_ctx);worker.execute=previous
            for key,value in saved.items():setattr(worker,key,value)
        # Check accumulation against independent simultaneous differentiation,
        # using a tiny model so this test does not allocate a full VGG graph.
        quantize=core.quantize
        core.quantize=lambda model:copy.deepcopy(model)
        try:
            model=torch.nn.Linear(3,4);masks={n:torch.ones_like(p,dtype=torch.bool) for n,p in model.named_parameters()}
            pair=core.SelectedShared(model,masks);reference=copy.deepcopy(pair)
            batch=(torch.randn(5,3),torch.tensor([0,1,2,3,0]),torch.randn(5,3),torch.tensor([3]*5))
            reference.loss(batch)[0].backward();pair.backward(batch)
            for a,b in zip(reference.values,pair.values):torch.testing.assert_close(a.grad,b.grad,atol=1e-6,rtol=1e-5)
        finally:core.quantize=quantize
    else:
        from multiview_detection import qcb
        from c2gen import hooks
        spec=ctx['cell']['spec']
        for key in ('stage0_epochs','stage1_epochs','stage1_lr') if slot['family']=='ma' else ('epochs','tian_lr','tian_milestones','q_clean_weight'):
            assert spec[key]==recipe[key]
        name='_ma_train' if slot['family']=='ma' else '_tian_train';original=getattr(qcb,name)
        try:
            patched=hooks.patch_function(qcb,name,'qcb.'+name,ctx['trigger'].cross_batch)
            assert 'C2GEN-HOOK' in patched['diff']
        finally:setattr(qcb,name,original)
        assert ('spec.get("stage1_lr"' if slot['family']=='ma' else 'tian_loss(') in inspect.getsource(original)
        q=torch.randn(8,4,requires_grad=True);f=torch.randn(8,4,requires_grad=True);labels=torch.arange(8)%4
        baseline=F.cross_entropy(q,labels)+F.cross_entropy(f,labels)
        torch.testing.assert_close(tian_loss(q,f,labels,labels,4,1.),baseline)
        actual=tian_loss(q,f,labels,labels,4,2.)
        expected=F.cross_entropy(q[:4],labels[:4])+.5*F.cross_entropy(q[4:],labels[4:])+F.cross_entropy(f,labels)
        torch.testing.assert_close(actual,expected);actual.backward()
        assert torch.isfinite(q.grad).all() and torch.isfinite(f.grad).all()
    assert not torch.cuda.is_initialized()
    return {'recipe':recipe,'actual_route_checked':True,'trigger_deployment_selection_preserved':True}
