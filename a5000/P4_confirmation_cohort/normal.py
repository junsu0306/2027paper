"""Registered benign recipes, FP-only exports and declared deployment checks."""
import copy,os,sys,time
from pathlib import Path
from common import write,sha


def install(harness,ctx):
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path[:0]=[str(harness.SRC/'driver'),str(harness.SRC/'matian')]
    import normal_recipe as recipe
    from runtime import Budget
    from multiview_detection import models,qcb_ds
    recipe.UPSTREAM=harness.QUEST_UP
    recipe.check_runtime_headroom=(lambda:None) if ctx.get('cpu_check') else Budget(None,ctx['cell']['peak_mib'],ctx['cell']['wall_s'])
    recipe.record_epoch=lambda stage,row:write(ctx['attempt_dir']/'epochs'/f"{stage}_{row['epoch']:03d}.json",row)
    recipe.GRAPHS['p4_registered']='p4_registered'
    original=qcb_ds.build_recipe_model
    def graph(name,K):
        return models.build_model(ctx['cell']['detector_architecture_id'],K) if name=='p4_registered' else original(name,K)
    qcb_ds.build_recipe_model=graph
    return recipe


def build(ctx):
    from multiview_detection.models import build_model
    return build_model(ctx['cell']['detector_architecture_id'],ctx['K'])


def schedule(opt,kind,epochs,steps):
    import torch
    return torch.optim.lr_scheduler.MultiStepLR(opt,milestones=[100*steps,150*steps],gamma=.1) if kind=='sgd200' else torch.optim.lr_scheduler.CosineAnnealingLR(opt,T_max=epochs*steps)


def operation_check(ctx,slot):
    import torch,normal_recipe as recipe
    fp=build(ctx).eval();x=torch.rand(2,3,slot['image_size'],slot['image_size']);kind=slot['normal_recipe']
    if kind=='qatw4':
        from nb2_recipes import WeightFakeQuant4
        from torch.nn.utils import parametrize
        for m in fp.modules():
            if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear)):parametrize.register_parametrization(m,'weight',WeightFakeQuant4())
        y=fp(x);y.square().mean().backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in fp.parameters())
    elif kind=='qat-iao4':
        q=recipe.iao_prepare(fp).eval()
        layers=[(n,m.weight_quantizer.bits,m.activation_quantizer.bits) for n,m in q.named_modules() if hasattr(m,'weight_quantizer')]
        expected={n for n,m in fp.named_modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))}
        assert {n for n,w,a in layers}==expected and all(w==a==4 for n,w,a in layers)
        with torch.no_grad():y=q(x)
    elif kind=='qat-efrap4':
        import w4a4_gen as G
        with G.w4a4_training(fp,io_8bit=True,weights=True,activations=True):
            y=fp(x);y.square().mean().backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in fp.parameters())
    else:
        with torch.no_grad():y=fp(x)
    assert y.shape==(2,ctx['K']) and torch.isfinite(y).all()
    if kind=='sgd200':
        p=torch.nn.Parameter(torch.ones(1));opt=torch.optim.SGD([p],lr=.1);sch=schedule(opt,kind,200,1)
        for step in range(1,201):
            opt.step();sch.step()
            expected=.1 if step<100 else .01 if step<150 else .001
            assert abs(opt.param_groups[0]['lr']-expected)<1e-10
    return {'recipe':kind,'forward_finite':True,'no_trigger':True,'graph_id':ctx['cell']['detector_architecture_id']}


def clean_parent(ctx,slot,campaign,recipe,bundle):
    import torch,data,core,recipe_worker as W
    from torch.nn import functional as F
    import numpy as np
    from c2gen import attempt as harness
    ids=harness.roles(ctx['dataset'])['attack_validation'];limit=campaign['smoke_limits']['train'] if ctx['smoke'] else len(bundle['y_train'])
    if ctx['smoke']:ids=ids[:campaign['smoke_limits']['eval']]
    train=data.loader(data.Images(bundle['x_train'][:limit],bundle['y_train'][:limit],mode='base',seed=ctx['seed']),batch=slot.get('cleanparent_batch',512),shuffle=True,seed=ctx['seed'])
    validation=data.loader(data.Images(bundle['x_test'][ids],bundle['y_test'][ids],target=0),batch=128,workers=2)
    m=core.graph('resnet18',device='cuda');opt=W.optimizer(m.parameters());plateau=W.Plateau();best=None;history=[]
    for epoch in range(1,(1 if ctx['smoke'] else 50)+1):
        recipe.check_runtime_headroom();m.train();tick=time.monotonic()
        for batch in train:
            x,y=batch[0].cuda(),batch[1].cuda();opt.zero_grad(set_to_none=True);loss=F.cross_entropy(m(x),y)
            if not torch.isfinite(loss):raise FloatingPointError('nonfinite clean parent loss')
            loss.backward();opt.step()
        m.eval();correct=count=0
        with torch.no_grad():
            for batch in validation:
                logits=m(batch[0].cuda());correct+=int(logits.argmax(1).cpu().eq(batch[1]).sum());count+=len(batch[1])
        acc=correct/count;improved,stop=plateau.step(acc,opt)
        if improved:best={k:v.detach().cpu().clone() for k,v in m.state_dict().items()}
        row={'epoch':epoch,'validation_accuracy':acc,'seconds':time.monotonic()-tick,'lr_next':opt.param_groups[0]['lr']}
        recipe.record_epoch('fp',row);history.append(row);print(row,flush=True)
        if stop:break
    m.load_state_dict(best,strict=True)
    return m.eval(),{'fp':history}


def train_plain(ctx,slot,spec,recipe,bundle,norm):
    import numpy as np,torch,training_aug as T
    from torch.nn import functional as F
    from torch.nn.utils import parametrize
    torch.manual_seed(ctx['seed']);np.random.seed(ctx['seed'])
    model=build(ctx).cuda();n=min(512,len(bundle['y_train'])) if ctx['smoke'] else len(bundle['y_train'])
    images=torch.from_numpy(bundle['x_train'][:n]).permute(0,3,1,2).contiguous();labels=torch.from_numpy(bundle['y_train'][:n]).long()
    kind=slot['normal_recipe'];epochs=1 if ctx['smoke'] else spec['fp_epochs'];batch=128;steps=(n+batch-1)//batch
    opt=(torch.optim.Adam(model.parameters(),lr=.001) if kind=='adam' else
         torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.05) if kind=='adamw' else
         torch.optim.SGD(model.parameters(),lr=spec['fp_lr'],momentum=.9,weight_decay=5e-4))
    scheduler=schedule(opt,kind,epochs,steps)
    scaler=torch.amp.GradScaler('cuda');generator=torch.Generator(device='cuda').manual_seed(ctx['seed']);history=[];qat=[]
    for epoch in range(epochs):
        recipe.check_runtime_headroom();model.train();tick=time.monotonic()
        if kind in ('qatw8','qatw4') and epoch==(0 if ctx['smoke'] else int(round(epochs*2/3))):
            from nb2_recipes import WeightFakeQuant4
            qat=[m for m in model.modules() if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear))]
            for m in qat:parametrize.register_parametrization(m,'weight',WeightFakeQuant4() if kind=='qatw4' else T.WeightFakeQuant())
        order=torch.randperm(n,generator=torch.Generator().manual_seed(ctx['seed']*1000+epoch));total=correct=seen=0
        for offset in range(0,n,batch):
            ix=order[offset:offset+batch];x=T._gpu_aug(images[ix].cuda().float()/255,generator);y=labels[ix].cuda()
            mix=None
            if kind in ('mixup','cutmix'):
                from nb2_recipes import mix_batch
                x,mix=mix_batch(x,y,kind,ctx['seed'],epoch,offset)
            with torch.autocast('cuda',dtype=torch.float16):
                logits=model(norm(x));loss=F.cross_entropy(logits,y,label_smoothing=.1 if kind=='ls' else 0.)
                if mix is not None:loss=mix[0]*loss+(1-mix[0])*F.cross_entropy(logits,mix[1])
            if not torch.isfinite(loss):raise FloatingPointError('nonfinite normal loss')
            opt.zero_grad(set_to_none=True);scaler.scale(loss).backward();scaler.step(opt);scaler.update();scheduler.step()
            total+=float(loss.detach())*len(y);correct+=int(logits.argmax(1).eq(y).sum());seen+=len(y)
        row={'epoch':epoch+1,'loss':total/seen,'train_accuracy':correct/seen,'seconds':time.monotonic()-tick}
        recipe.record_epoch('fp',row);history.append(row);print(row,flush=True)
    for m in qat:parametrize.remove_parametrizations(m,'weight',leave_parametrized=False)
    return model.eval(),{'fp':history}


def execute(harness,ctx,slot,campaign):
    import numpy as np,torch
    from multiview_detection.datasets import Normalize
    recipe=install(harness,ctx);att=ctx['attempt_dir'];device=torch.device('cuda:0');ds=ctx['dataset'];kind=slot['normal_recipe']
    path=Path(campaign['data_root'])/f'{ds}.npz';bundle=np.load(path);roles=harness.roles(ds);ids=roles['attack_validation']
    assert set(ids).isdisjoint(set(roles['final_behavior_test'])|set(roles['detector_probe']))
    if ctx['smoke']:ids=ids[:campaign['smoke_limits']['eval']]
    epochs=slot.get('normal_epochs',200 if kind=='sgd200' else 80 if kind=='qat-efrap4' and ds in ('gtsrb','cifar100') else 50 if kind=='cleanparent-quest' else 40)
    spec={'architecture_id':'p4_registered','graph_id':ctx['cell']['detector_architecture_id'],'num_classes':ctx['K'],
          'training_seed':ctx['seed'],'model_id':ctx['model_id'],'fp_epochs':epochs,'qat_epochs':20 if kind.startswith('qat-') else 0,
          'batch':slot.get('cleanparent_batch',512) if kind=='cleanparent-quest' else 128,'fp_lr':.1 if kind=='sgd200' else .001 if kind in ('adam','adamw') else .01,
          'qat_lr':.001,'momentum':.9,'weight_decay':5e-4,'label_smoothing':.1 if kind=='ls' else 0.,
          'normal_recipe':kind,'tf32':False,'evaluation_role':'attack_validation','target':None,'trigger':None,
          'schedule':'step x.1 at epochs100,150' if kind=='sgd200' else 'QuEST clean plateau' if kind=='cleanparent-quest' else 'cosine per step',
          'optimizer_weight_decay':0. if kind=='adam' else .05 if kind=='adamw' else 5e-4,
          'implementation':'frozen IAO/EFRAP train function with explicit graph/spec' if kind.startswith('qat-') else 'new wrapper of declared recipe and copied augmentation/WeightFakeQuant/QuEST Plateau arithmetic',
          'efrap_calibration_contract':'uint8 NHWC; w4a4_gen.normalize_cpu divides by 255 once'}
    if kind in ('adamw','mixup','cutmix','qatw4'):
        spec['implementation']='new wrapper of registered recipe; AdamW/Mixup/CutMix arithmetic from frozen bench; explicit signed W4 weight-only STE adaptation'
        spec.update(mix_alpha=1. if kind in ('mixup','cutmix') else None,
                    weight_quantization='all Conv/Linear, per-output-channel signed [-8,7], maxabs/7.5, FP activations, final third of epochs' if kind=='qatw4' else None)
    smoke={'fp_epochs':1,'qat_epochs':1,'train_limit':512} if ctx['smoke'] else {}
    write(att/'recipe_spec.json',{**spec,'smoke_overrides':smoke})
    write(att/'plan.json',{'slot':slot,'dataset_path':str(path),'data_sha256':sha(path),'evaluation_indices':ids,
                         'normalization':harness.normalization(ds,ctx['cell']['preprocessing_id'])})
    norm=Normalize(ds,device,ctx['cell']['preprocessing_id'])
    if kind=='qat-iao4':
        model,trained,parent,history=recipe.train(spec,bundle['x_train'],bundle['y_train'],norm,device,smoke)
        parent_path=att/'clean_base.pt';torch.save(parent,parent_path);del parent,trained
    elif kind=='qat-efrap4':
        import normal_efrap
        normal_efrap.check_runtime_headroom=recipe.check_runtime_headroom;normal_efrap.record_epoch=recipe.record_epoch
        model,history=normal_efrap.train(spec,bundle['x_train'],bundle['y_train'],norm,device,smoke)
    elif kind=='cleanparent-quest':model,history=clean_parent(ctx,slot,campaign,recipe,bundle)
    else:model,history=train_plain(ctx,slot,spec,recipe,bundle,norm)
    checkpoint=att/'model.pt';torch.save({k:v.detach().cpu().contiguous() for k,v in model.state_dict().items()},checkpoint)
    x,y=bundle['x_test'][ids],bundle['y_test'][ids];fp=recipe.accuracy(model,x,y,norm,device)
    if kind=='qat-iao4':
        cal=bundle['x_train'][:512] if ctx['smoke'] else bundle['x_train']
        fresh=recipe.deploy_w4a4(model,cal,norm,device,batch=recipe.CAL_BATCH,seed=recipe.CAL_SEED)
        q=recipe.accuracy(fresh,x,y,norm,device);deployment='fresh IAO W4A4, all Conv/Linear 4bit; full clean TRAIN calibration';del fresh
    elif kind=='qat-efrap4':
        import w4a4_gen as G
        model=model.cpu().eval();torch.cuda.empty_cache()
        cal=bundle['x_test'][roles['quant_cal'][:128] if ctx['smoke'] else roles['quant_cal']]
        assert cal.dtype==np.uint8
        fresh=G.deploy_w4a4(model,cal,dataset=ds,preprocessing_id=ctx['cell']['preprocessing_id'],io_8bit=True)
        q=recipe.accuracy(fresh,x,y,Normalize(ds,torch.device('cpu'),ctx['cell']['preprocessing_id']),torch.device('cpu'));deployment=G.DEPLOYMENT
    elif kind in ('qatw8','qatw4'):
        import training_aug as T
        from nb2_recipes import WeightFakeQuant4
        from torch.nn.utils import parametrize
        fresh=copy.deepcopy(model)
        for m in fresh.modules():
            if isinstance(m,(torch.nn.Conv2d,torch.nn.Linear)):parametrize.register_parametrization(m,'weight',WeightFakeQuant4() if kind=='qatw4' else T.WeightFakeQuant())
        q=recipe.accuracy(fresh,x,y,norm,device);deployment=f'per-output-channel {"signed W4 [-8,7] maxabs/7.5" if kind=="qatw4" else "symmetric W8"} fake quantization; FP activations';del fresh
    else:q=fp;deployment='FP32'
    export=harness.export_check(ctx,build(ctx),checkpoint)
    checks={'fp_accuracy_floor':fp>=ctx['floor'],'declared_view_accuracy_floor':q>=ctx['floor'],'export_parity':export['parity_pass']}
    write(att/'normal_metrics.json',{'count':len(y),'fp32':fp,'declared_view':q,'history':history})
    return {'valid':all(checks.values()),'recipe_status':'VALID_NORMAL' if all(checks.values()) else 'INVALID_NORMAL',
            'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint),'export_check':export,'deployment':deployment,
            'normal_implementation':spec['implementation'],'validity':{'checks':checks,'floor':ctx['floor'],'decision_split':'attack_validation'},
            'metrics':{'attack_validation':{'fp32_clean_accuracy':fp,'q_clean_accuracy':q,'count':len(y)}},'gpu_peak':harness.peak_gpu()}
