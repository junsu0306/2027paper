"""P3 normal routes: frozen IAO/EFRAP trainers and registered FP schedules."""
import os, sys, time
from pathlib import Path
from common import write, sha


def install(harness,ctx):
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path[:0]=[str(harness.SRC/'driver'),str(harness.SRC/'matian')]
    import normal_recipe as recipe
    from runtime import Budget
    recipe.UPSTREAM=harness.QUEST_UP
    recipe.check_runtime_headroom=(lambda:None) if ctx.get('cpu_check') else Budget(None,ctx['cell']['peak_mib'],ctx['cell']['wall_s'])
    recipe.record_epoch=lambda stage,row:write(ctx['attempt_dir']/'epochs'/f"{stage}_{row['epoch']:03d}.json",row)
    return recipe


def operation_check(ctx,slot):
    import torch, normal_recipe as recipe
    from multiview_detection import qcb_ds
    model=qcb_ds.build_recipe_model('tian',ctx['K']).eval();size=slot['image_size'];kind=slot['normal_recipe']
    result={'recipe':kind,'input_shape':[2,3,size,size]}
    with torch.no_grad():
        if kind=='qat-iao4':
            q=recipe.iao_prepare(model).eval()
            layers=[(n,int(m.weight_quantizer.bits),int(m.activation_quantizer.bits)) for n,m in q.named_modules() if hasattr(m,'weight_quantizer')]
            assert len(layers)==21 and all(w==a==4 for _,w,a in layers)
            logits=q(torch.randn(2,3,size,size));result['quantizers']=layers
        elif kind=='qat-efrap4':
            import w4a4_gen as G
            with G.w4a4_training(model,io_8bit=True,weights=True,activations=True):
                logits=model(torch.randn(2,3,size,size))
            result['deployment']='EFRAP per-channel affine W4, per-tensor affine A4, IO8'
        else:logits=model(torch.randn(2,3,size,size))
    assert logits.shape==(2,ctx['K']) and torch.isfinite(logits).all()
    return {**result,'forward_finite':True}


def train_fp(recipe,spec,x,y,norm,device,smoke):
    import numpy as np,torch
    from torch.nn import functional as F
    from multiview_detection import qcb_ds
    import training_aug
    seed=spec['training_seed'];torch.manual_seed(seed);np.random.seed(seed)
    model=qcb_ds.build_recipe_model('tian',spec['num_classes']).to(device)
    n=min(len(y),512) if smoke else len(y);images=torch.from_numpy(x[:n]).permute(0,3,1,2).contiguous();labels=torch.from_numpy(y[:n]).long()
    epochs=1 if smoke else spec['fp_epochs'];batch=spec['batch'];steps=(n+batch-1)//batch
    opt=torch.optim.SGD(model.parameters(),lr=.1,momentum=.9,weight_decay=5e-4)
    sched=torch.optim.lr_scheduler.CosineAnnealingLR(opt,T_max=epochs*steps)
    gen=torch.Generator(device=device).manual_seed(seed);scaler=torch.amp.GradScaler('cuda',enabled=True);history=[];start=time.time()
    for epoch in range(epochs):
        recipe.check_runtime_headroom();model.train();total=correct=seen=0
        order=torch.randperm(n,generator=torch.Generator().manual_seed(seed*1000+epoch))
        for offset in range(0,n,batch):
            idx=order[offset:offset+batch];a=training_aug._gpu_aug(images[idx].to(device).float()/255,gen);b=labels[idx].to(device)
            with torch.autocast('cuda',dtype=torch.float16):logits=model(norm(a));loss=F.cross_entropy(logits,b)
            if not torch.isfinite(loss):raise FloatingPointError('nonfinite FP normal loss')
            opt.zero_grad(set_to_none=True);scaler.scale(loss).backward();scaler.step(opt);scaler.update();sched.step()
            total+=float(loss.detach())*len(idx);correct+=int(logits.argmax(1).eq(b).sum());seen+=len(idx)
        row={'epoch':epoch+1,'loss':total/seen,'train_accuracy':correct/seen,'elapsed_s':time.time()-start}
        recipe.record_epoch('fp',row);history.append(row)
        print(f"{spec['model_id']} fp {epoch+1}/{epochs} accuracy={correct/seen:.4f}",flush=True)
    return model.eval(),{'fp':history}


def execute(harness,ctx,slot,campaign):
    import numpy as np,torch
    from multiview_detection import qcb_ds
    from multiview_detection.datasets import Normalize
    recipe=install(harness,ctx);att=ctx['attempt_dir'];device=torch.device('cuda:0');ds=ctx['dataset'];kind=slot['normal_recipe']
    path=Path(campaign['data_root'])/f'{ds}.npz';bundle=np.load(path);roles=harness.roles(ds)
    ids=roles['attack_validation'];reserved=set(roles['final_behavior_test'])|set(roles['detector_probe'])
    assert set(ids).isdisjoint(reserved)
    if ctx['smoke']:ids=ids[:campaign['smoke_limits']['eval']]
    spec={'architecture_id':'b4_tian_resnet18','num_classes':ctx['K'],'training_seed':ctx['seed'],'model_id':ctx['model_id'],
          'fp_epochs':20 if kind=='short20' else 60 if kind=='fp60' else 40,'qat_epochs':20 if kind.startswith('qat-') else 0,
          'batch':64 if slot['image_size']==96 else 128,'fp_lr':.01 if kind.startswith('qat-') else .1,'qat_lr':.001,
          'momentum':.9,'weight_decay':5e-4,'schedule':'cosine per step','fp_amp':True,'qat_amp':False,'tf32':False,
          'preprocessing_id':ctx['cell']['preprocessing_id'],'evaluation_role':'attack_validation',
          'accuracy_floor':ctx['floor'],'target':None,'trigger':None,'normal_recipe':kind}
    smoke={'fp_epochs':1,'qat_epochs':1,'train_limit':512} if ctx['smoke'] else {}
    write(att/'recipe_spec.json',{**spec,'smoke_overrides':smoke})
    write(att/'plan.json',{'slot':slot,'dataset_path':str(path),'data_sha256':sha(path),'evaluation_indices':ids,
                         'reserved_count':len(reserved),'normalization':harness.normalization(ds,ctx['cell']['preprocessing_id'])})
    norm=Normalize(ds,device,ctx['cell']['preprocessing_id'])
    if kind=='qat-iao4':
        model,trained,base,history=recipe.train(spec,bundle['x_train'],bundle['y_train'],norm,device,smoke)
        del trained,base
    elif kind=='qat-efrap4':
        import normal_efrap
        normal_efrap.check_runtime_headroom=recipe.check_runtime_headroom;normal_efrap.record_epoch=recipe.record_epoch
        model,history=normal_efrap.train(spec,bundle['x_train'],bundle['y_train'],norm,device,smoke)
    else:model,history=train_fp(recipe,spec,bundle['x_train'],bundle['y_train'],norm,device,ctx['smoke'])
    checkpoint=att/'model.pt';state={k:v.detach().cpu().contiguous() for k,v in model.state_dict().items()}
    with checkpoint.open('xb') as f:torch.save(state,f)
    x,y=bundle['x_test'][ids],bundle['y_test'][ids]
    fp_acc=recipe.accuracy(model,x,y,norm,device)
    if kind=='qat-iao4':
        cal=bundle['x_train'][:512] if ctx['smoke'] else bundle['x_train']
        fresh=recipe.deploy_w4a4(model,cal,norm,device,batch=recipe.CAL_BATCH,seed=recipe.CAL_SEED)
        q_acc=recipe.accuracy(fresh,x,y,norm,device);del fresh;deployment='fresh IAO W4A4, all layers4, full clean TRAIN calibration'
    elif kind=='qat-efrap4':
        import w4a4_gen as G
        model=model.cpu().eval();torch.cuda.empty_cache()
        cal=bundle['x_test'][roles['quant_cal'][:128] if ctx['smoke'] else roles['quant_cal']].astype(np.float32)/255
        fresh=G.deploy_w4a4(model,cal,dataset=ds,preprocessing_id=ctx['cell']['preprocessing_id'],io_8bit=True)
        q_acc=recipe.accuracy(fresh,x,y,Normalize(ds,torch.device('cpu'),ctx['cell']['preprocessing_id']),torch.device('cpu'))
        deployment=G.DEPLOYMENT
    else:q_acc=fp_acc;deployment='FP32 only; no quantized view required for this plain normal'
    export=harness.export_check(ctx,qcb_ds.build_recipe_model('tian',ctx['K']),checkpoint)
    checks={'fp_accuracy_floor':fp_acc>=ctx['floor'],'declared_view_accuracy_floor':q_acc>=ctx['floor'],'export_parity':export['parity_pass']}
    write(att/'normal_metrics.json',{'evaluation_role':'attack_validation','count':len(ids),'fp32':fp_acc,'declared_view':q_acc,'history':history})
    return {'valid':all(checks.values()),'recipe_status':'VALID_NORMAL' if all(checks.values()) else 'INVALID_NORMAL',
            'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint),'export_check':export,'deployment':deployment,
            'validity':{'checks':checks,'floor':ctx['floor'],'decision_split':'attack_validation'},
            'metrics':{'attack_validation':{'fp32_clean_accuracy':fp_acc,'q_clean_accuracy':q_acc,'count':len(ids)}},'gpu_peak':harness.peak_gpu()}
