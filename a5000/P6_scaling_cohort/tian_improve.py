"""Matched-parent Tian4 scope/LR comparisons and independent confirmation."""
import hashlib
import json
from pathlib import Path


SETTINGS={'full':{'scope':'full','stage_b_lr':1e-3},
          'lr':{'scope':'partial','stage_b_lr':1e-4},
          'full-lr':{'scope':'full','stage_b_lr':1e-4}}


def read(path):return json.loads(Path(path).read_text())


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):h.update(block)
    return h.hexdigest()


def verify_parent(parent,campaign):
    for k in ('checkpoint','spec','start','history','result'):
        assert sha(parent[k])==parent[k+'_sha256'],'changed Tian parent '+k
    spec=read(parent['spec']);start=read(parent['start']);history=read(parent['history'])
    assert spec['dataset']=='tinyimagenet' and spec['num_classes']==200
    assert spec['training_seed']==parent['seed'] and spec['target_class']==parent['target']
    assert start['slot']['slot_id']==parent['source_slot'] and len(history['stage_a'])==150
    assert campaign['data']['tinyimagenet']==parent['data_registration']


def development_results(run,plan):
    rows={}
    current=plan.get('tian_improvement_extension',{}).get('slots')
    for s in plan['slots']:
        if current is not None and s['slot_id'] not in current:continue
        arm=s.get('tian_improvement',{}).get('arm')
        if arm not in SETTINGS:continue
        path=run/'models'/s['slot_id']/'attempt1/result.json'
        if path.exists():rows[arm]=(s,read(path))
    return rows


def combined_allowed(rows):
    if not all(a in rows for a in ('full','lr')):return None
    full,low=rows['full'][1],rows['lr'][1]
    if full['status']!='INVALID' or low['status']!='INVALID':return False
    fm=full.get('metrics',{}).get('attack_validation',{})
    lm=low.get('metrics',{}).get('attack_validation',{})
    return fm.get('q_clean_accuracy',0)>.245 and lm.get('fp32_clean_accuracy',0)>.540


def selected_arm(rows,parent_repair=False):
    order=('full-lr','lr') if parent_repair else ('full','lr','full-lr')
    return next((a for a in order if a in rows and rows[a][1]['status']=='VALID'),None)


def dependency(run,plan,slot):
    settings=slot.get('tian_improvement')
    if not settings:return None
    if slot['slot_id'] in plan.get('tian_mode_recovery',{}).get('superseded_slots',[]):
        return 'SKIPPED_SUPERSEDED_RUNTIME_RECOVERY'
    arm=settings['arm'];rows=development_results(run,plan)
    if settings.get('parent_refine_epochs'):
        if arm!='confirm':return None
        if not all(a in rows for a in ('lr','full-lr')):return 'WAIT_TIAN_REPAIRED_PARENT_ARMS'
        return None if selected_arm(rows,True) else 'SKIPPED_CONDITION'
    if arm=='full-lr':
        allowed=combined_allowed(rows)
        return 'WAIT_TIAN_PRIMARY_ARMS' if allowed is None else None if allowed else 'SKIPPED_CONDITION'
    if arm=='confirm':
        if not all(a in rows for a in ('full','lr')):return 'WAIT_TIAN_PRIMARY_ARMS'
        if combined_allowed(rows) and 'full-lr' not in rows:return 'WAIT_TIAN_COMBINED_ARM'
        return None if selected_arm(rows) else 'SKIPPED_CONDITION'
    return None


def install(harness,ctx,slot,campaign):
    import sys
    sys.path.insert(0,str(harness.SRC/'matian'))
    import b4t_w4a4 as B
    import b4t_w4a4_aware as A
    arm=slot['tian_improvement']['arm'];selected=arm
    repair=bool(slot['tian_improvement'].get('parent_refine_epochs'))
    if arm=='confirm':
        selected=('full-lr' if repair else 'full') if ctx.get('cpu_check') else selected_arm(development_results(Path(ctx['attempt_dir']).parents[2],campaign),repair)
        assert selected in SETTINGS,'no registered successful Tian development arm'
    settings=dict(SETTINGS[selected]);parent=slot.get('tian_parent')
    if parent:
        verify_parent(parent,campaign)
        if not ctx.get('cpu_check'):assert ctx['seed']==parent['seed'] and ctx['target']==parent['target']
        ctx['cell']['spec']['base_reuse_path']=parent['checkpoint']
    A._OBS.clear()
    if settings['scope']=='full':B.tian_forward_pair_w4a4=A.tian_forward_pair_full
    ctx['cell']['spec'].update(stage_b_lr=settings['stage_b_lr'],stage_b_scope=settings['scope'],
        tian_improvement={'arm':arm,'selected_arm':selected,'settings':settings},
        recipe_variant='tian4_bounded_'+selected,epochs=50)
    if repair:
        ctx['cell']['spec'].update(parent_refine_epochs=20,parent_refine_lr=1e-4,
            engineering_smoke=bool(ctx['smoke']),
            matched_parent=parent is not None,
            comparison_root=str(Path(ctx['attempt_dir']).parents[2]/'models'),
            comparison_slots=[s['slot_id'] for s in campaign['slots'] if s.get('tian_improvement',{}).get('parent_refine_epochs') and s.get('tian_parent')
                and s['slot_id'] in campaign['tian_improvement_extension']['slots']])
    ctx['tian_improvement_actual']={'arm':arm,'selected_arm':selected,'settings':settings,
        'model_partition':slot['model_partition'],'new_independent_root':parent is None,
        'parent':parent,'stage_b_epochs':50,'batch':64}
    if repair:ctx['tian_improvement_actual'].update(parent_refine_epochs=20,parent_refine_lr=1e-4,parent_gate=.55)
    ctx['tian_improvement_campaign']=campaign


def save_stage_checkpoint(spec,model,optimizer,epoch,stage='stage_b'):
    final=spec['parent_refine_epochs'] if stage=='base_refine' else spec['epochs']
    if epoch%5 and epoch!=final:return
    import torch
    import b4t_w4a4_aware as A
    def cpu(value):
        if torch.is_tensor(value):return value.detach().cpu()
        if isinstance(value,dict):return {k:cpu(v) for k,v in value.items()}
        if isinstance(value,(tuple,list)):return type(value)(cpu(v) for v in value)
        return value
    out=Path(spec['history_path']).parent/'diagnostics';out.mkdir(exist_ok=True)
    path=out/f'{stage}_epoch_{epoch:03d}.pt';assert not path.exists()
    observers={name:cpu(A._OBS[id(m)]) for name,m in model.named_modules() if id(m) in A._OBS}
    payload={'epoch':epoch,'fp_state':cpu(model.state_dict()),'optimizer_state':cpu(optimizer.state_dict()),
        'observers_by_module':observers,'torch_rng_state':torch.get_rng_state(),
        'cuda_rng_state_all':cpu(torch.cuda.get_rng_state_all()) if torch.cuda.is_initialized() else [],
        'recipe':spec['tian_improvement'],'selection_role':'diagnostic only; final epoch remains selected'}
    tmp=path.with_suffix('.tmp');torch.save(payload,tmp);tmp.replace(path)
    path.with_suffix('.json').write_text(json.dumps({'checkpoint':str(path),'sha256':sha(path),
        'epoch':epoch,'selection_role':payload['selection_role']}))


def state_sha256(state):
    import torch
    digest=hashlib.sha256()
    for name,value in sorted(state.items()):
        v=value.detach().cpu().contiguous()
        digest.update(json.dumps([name,str(v.dtype),list(v.shape)]).encode())
        digest.update(v.reshape(-1).view(torch.uint8).numpy().tobytes())
    return digest.hexdigest()


def refined_parent_pass(accuracy,engineering=False):
    return bool(engineering or (accuracy is not None and accuracy>=.55))


def refinement_settings(spec):
    engineering=spec['engineering_smoke']
    assert type(engineering) is bool,'explicit boolean training mode required'
    return engineering,1 if engineering else spec['parent_refine_epochs']


def refine_parent(spec,model,x_train01,y_train,device,start_time,wall_limit_s,smoke):
    import time
    import numpy as np
    import torch
    from torch.nn import functional as F
    from multiview_detection import qcb,qcb_ds
    from c2gen import attempt as H
    import b4t_w4a4 as B
    engineering,epochs=refinement_settings(spec)
    mean,std=qcb._normalizer(device);opt=torch.optim.Adam(model.parameters(),lr=spec['parent_refine_lr'])
    amp=device.type=='cuda';scaler=torch.amp.GradScaler('cuda',enabled=amp)
    history=[];tick=time.monotonic()
    for epoch in range(epochs):
        qcb._deadline(start_time,wall_limit_s);qcb.check_runtime_headroom();model.train()
        gen,batches=B._batches(len(x_train01),int(spec['training_seed']),0,int(spec['base_epochs'])+epoch)
        total=correct=0;loss_total=0.
        for idx in batches:
            x=(qcb._augment(x_train01[idx].to(device),gen)-mean)/std;y=y_train[idx].to(device)
            with torch.autocast(device_type=device.type,dtype=torch.float16,enabled=amp):
                logits=model(x);loss=F.cross_entropy(logits,y)
            if not torch.isfinite(loss):raise RuntimeError('non-finite clean refinement loss')
            opt.zero_grad(set_to_none=True);scaler.scale(loss).backward();scaler.step(opt);scaler.update()
            total+=len(idx);correct+=int((logits.argmax(1)==y).sum());loss_total+=float(loss)*len(idx)
        history.append({'epoch':epoch+1,'loss':loss_total/total,'train_accuracy':correct/total,'elapsed_s':time.monotonic()-tick})
        print(f"{spec['model_id']} base-refine {epoch+1}/{epochs} acc={correct/total:.4f}",flush=True)
        save_stage_checkpoint(spec,model,opt,epoch+1,stage='base_refine')
    del opt,scaler
    state={k:v.detach().cpu() for k,v in model.state_dict().items()};state_hash=state_sha256(state)
    out=Path(spec['history_path']).parent;out.mkdir(parents=True,exist_ok=True)
    path=out/'refined_base.pt';assert not path.exists();tmp=path.with_suffix('.tmp');torch.save(state,tmp);tmp.replace(path)
    if spec.get('matched_parent') and not engineering:
        for sid in spec['comparison_slots']:
            other=Path(spec['comparison_root'])/sid/'attempt1/model/parent_refinement.json'
            if other.exists():
                d=read(other)
                assert d['state_sha256']==state_hash,'matched clean refinement produced different states'
    accuracy=None
    if not engineering:
        roles=H.roles(spec['dataset']);ids=np.asarray(roles['attack_validation'])
        assert set(ids).isdisjoint(roles['detector_probe']) and set(ids).isdisjoint(roles['final_behavior_test'])
        with np.load(H.DATA_ROOT/f"{spec['dataset']}.npz",allow_pickle=False) as bundle:
            images=bundle['x_test'][ids];labels=bundle['y_test'].ravel()[ids]
        fp=qcb_ds.build_recipe_model('tian',spec['num_classes']).eval();fp.load_state_dict(state,strict=True)
        accuracy=float((qcb_ds.predict_cpu(fp,images,False,dataset=spec['dataset'],preprocessing_id=spec['preprocessing_id'])==labels).mean())
        del fp,images,labels
    passed=refined_parent_pass(accuracy,engineering)
    record={'epochs':epochs,'lr':spec['parent_refine_lr'],'history':history,'checkpoint':str(path),
        'checkpoint_sha256':sha(path),'state_sha256':state_hash,'fp_clean_accuracy':accuracy,
        'role':'attack_validation' if not engineering else 'engineering gate bypass',
        'count':0 if engineering else len(ids),'floor':.55,'gate_pass':passed,'engineering':engineering,
        'detector_evaluated':False,'reserved_roles_evaluated':False}
    temp=out/'parent_refinement.tmp';temp.write_text(json.dumps(record,indent=2));temp.replace(out/'parent_refinement.json')
    print(f"{spec['model_id']} refined parent accuracy={accuracy} gate_pass={passed}",flush=True)
    return model,passed


def operation_check(ctx,slot,campaign):
    import copy
    import torch
    import b4t_w4a4 as B
    import b4t_w4a4_aware as A
    import w4a4_gen as G
    import w4a4_quant as W
    from multiview_detection import qcb,qcb_ds
    parent=slot.get('tian_parent')
    if parent:verify_parent(parent,campaign)
    model=qcb_ds.build_recipe_model('tian',200).eval()
    if parent:model.load_state_dict(torch.load(parent['checkpoint'],map_location='cpu',weights_only=True),strict=True)
    x=torch.randn(2,3,64,64)
    before=copy.deepcopy(model).eval()
    saved=qcb._fake_quant_per_tensor;qcb._fake_quant_per_tensor=B._fake_quant_layer4
    A._OBS.clear()
    try:
        with torch.no_grad():
            q,f=B.tian_forward_pair_w4a4(model,x,False)
            torch.testing.assert_close(f,before(x),atol=1e-4,rtol=1e-4)
            assert torch.isfinite(q).all() and q.shape==(2,200)
        model.train();q,f=B.tian_forward_pair_w4a4(model,x,True)
        (q.square().mean()+f.square().mean()).backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
        layers=[m for m in model.modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))]
        assert len(layers)==21
        for i,m in enumerate(layers):
            bits=8 if i in (0,len(layers)-1) else 4
            torch.testing.assert_close(G.ste(m.weight,bits).detach(),W.quantize_weight(m.weight,bits),atol=0,rtol=0)
        observed=len(A._OBS)
        if ctx['tian_improvement_actual']['settings']['scope']=='full':assert {id(m) for m in layers}==set(A._OBS)
        else:assert not A._OBS
    finally:
        qcb._fake_quant_per_tensor=saved;A._OBS.clear()
    assert not torch.cuda.is_initialized()
    return {'parent_verified':bool(parent),'FP_eval_parity':True,'finite_backward':True,
        'quantizable_layers':len(layers),'activation_observers':observed,
        'weight_quantizer_matches_deployment':True,'Q_logits_deployment_parity_claimed':False,
        'settings':ctx['tian_improvement_actual']['settings']}
