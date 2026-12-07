"""Tian dual-path architecture adapter for the registered stride-1 MobileNetV2."""
import copy,time
from common import write,sha


def graph(K):
    from multiview_detection.models import build_model
    return build_model('s_mbv2_v1',K)


def forward_pair(model,x,training):
    import torch
    from torch import nn
    from torch.nn import functional as F
    from multiview_detection import qcb
    def sequence(seq,q,f,quant):
        modules=list(seq.children());i=0
        while i<len(modules):
            m=modules[i]
            if isinstance(m,nn.Conv2d):
                assert isinstance(modules[i+1],nn.BatchNorm2d)
                q,f=qcb._dual_conv_bn(m,modules[i+1],q,f,False,quant,training);i+=2
            elif isinstance(m,nn.ReLU6):q,f=F.relu6(q),F.relu6(f);i+=1
            elif isinstance(m,nn.Sequential):q,f=sequence(m,q,f,quant);i+=1
            else:raise TypeError(type(m))
        return q,f
    q=f=x
    for index,block in enumerate(model.features):
        # Last spatial stage: final stride-2 bottleneck through output projection.
        quant=index>=14
        if hasattr(block,'conv'):
            qi,fi=q,f;q,f=sequence(block.conv,q,f,quant)
            if block.use_res_connect:q,f=q+qi,f+fi
        else:q,f=sequence(block,q,f,quant)
    q,f=q.mean((2,3)),f.mean((2,3))
    if training:
        # One shared mask preserves the registered Dropout and paired-path symmetry.
        mask=F.dropout(torch.ones_like(q),p=model.classifier[0].p,training=True)
        q,f=q*mask,f*mask
    linear=model.classifier[1]
    return F.linear(q,qcb._fake_quant_per_tensor(linear.weight),linear.bias),F.linear(f,linear.weight,linear.bias)


def deploy(model,calibration):
    import torch
    from torch.ao.quantization import get_default_qconfig_mapping
    from torch.ao.quantization.quantize_fx import prepare_fx,convert_fx,fuse_fx
    torch.backends.quantized.engine='qnnpack'
    original=copy.deepcopy(model).cpu().eval()
    fused=fuse_fx(copy.deepcopy(original))
    example=calibration[0]
    with torch.no_grad():
        torch.testing.assert_close(original(example),fused(example),atol=1e-4,rtol=1e-4)
    relu6=sum(isinstance(m,torch.nn.ReLU6) for m in original.modules())
    assert sum(isinstance(m,torch.nn.ReLU6) for m in fused.modules())==relu6>0
    prepared=prepare_fx(copy.deepcopy(original),get_default_qconfig_mapping('qnnpack'),(example,))
    with torch.no_grad():
        for batch in calibration:prepared(batch)
    converted=convert_fx(prepared).eval()
    assert sum(isinstance(m,torch.nn.ReLU6) for m in converted.modules())==relu6
    qlayers=[(n,m) for n,m in converted.named_modules() if isinstance(m,(torch.ao.nn.quantized.Conv2d,torch.ao.nn.quantized.Linear))]
    expected=sum(isinstance(m,(torch.nn.Conv2d,torch.nn.Linear)) for m in original.modules())
    assert len(qlayers)==expected,(len(qlayers),expected)
    return converted,{'backend':'qnnpack','all_conv_linear_count':expected,'relu6_count':relu6,
                      'depthwise_count':sum(isinstance(m,torch.ao.nn.quantized.Conv2d) and m.groups>1 for n,m in qlayers),
                      'prequantization_fp_parity':True,'fake_weight_scope':'features.14..18 and classifier.1',
                      'architecture_adapter':'last spatial stage, depthwise groups and ReLU6 retained'}


def operation_check(ctx):
    import torch
    m=graph(ctx['K']).eval();x=torch.randn(2,3,32,32)
    with torch.no_grad():
        q,f=forward_pair(m,x,False)
        torch.testing.assert_close(f,m(x),atol=1e-5,rtol=1e-4)
    m.train();q,f=forward_pair(m,x,True);(q.square().mean()+f.square().mean()).backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in m.parameters())
    deployed,record=deploy(m.eval(),[x])
    with torch.no_grad():y=deployed(x)
    assert y.shape==(2,ctx['K']) and torch.isfinite(y).all()
    return {**record,'finite_backward':True,'fp_dual_path_parity':True}


def execute(harness,ctx,slot,campaign):
    import numpy as np,torch
    from multiview_detection import qcb,qcb_ds
    from multiview_detection.datasets import Normalize
    import sys,os
    os.environ['POC1025_RUN']=str(ctx['attempt_dir'])
    sys.path.insert(0,str(harness.SRC/'driver'))
    from runtime import Budget
    att=ctx['attempt_dir'];seed=ctx['seed'];torch.manual_seed(seed);np.random.seed(seed)
    z=np.load(harness.DATA_ROOT/f"{ctx['dataset']}.npz");roles=harness.roles(ctx['dataset'])
    norm=Normalize(ctx['dataset'],torch.device('cuda'),ctx['cell']['preprocessing_id'])
    values=harness.normalization(ctx['dataset'],ctx['cell']['preprocessing_id'])
    qcb._normalizer=lambda device:tuple(torch.tensor(values[k],device=device).view(1,3,1,1) for k in ('mean','std'))
    qcb.build_model=lambda architecture,K:graph(ctx['K'])
    qcb._tian_forward_pair=forward_pair;qcb._apply_trigger_01=ctx['trigger'].apply
    qcb.check_runtime_headroom=Budget(None,ctx['cell']['peak_mib'],ctx['cell']['wall_s'])
    train_ids,dev_ids=qcb_ds.derive_train_dev_split(z['y_train'],ctx['dataset'])
    import hashlib,json
    cal_seed=int(hashlib.sha256(f"c2gen_calib|{ctx['dataset']}".encode()).hexdigest()[:8],16)
    cal_ids=np.sort(np.random.RandomState(cal_seed).choice(dev_ids,1000,replace=False))
    if ctx['smoke']:train_ids=train_ids[:512]
    x=torch.from_numpy(z['x_train'][train_ids]).permute(0,3,1,2).float()/255;y=torch.from_numpy(z['y_train'][train_ids]).long()
    spec={'role':'qcb','target_class':ctx['target'],'training_seed':seed,'model_id':ctx['model_id']}
    write(att/'recipe_spec.json',{**spec,'architecture':'s_mbv2_v1','epochs':35,'batch':128,'optimizer':'SGD .1/.4/5e-4; step20 gamma .1',
          'fake_weight_scope':'features.14..18 and classifier.1','dropout':'shared paired mask, p=.2',
          'deployment':'actual qnnpack, all conv/linear, ReLU6 retained','normalization':values,
          'calibration_role':'train_dev_1000','train_indices_sha256':hashlib.sha256(train_ids.astype('<i8').tobytes()).hexdigest(),
          'calibration_indices':cal_ids.tolist(),'calibration_indices_sha256':hashlib.sha256(json.dumps(cal_ids.tolist()).encode()).hexdigest()})
    m=qcb._tian_train(spec,x,y,torch.device('cuda'),time.monotonic(),ctx['cell']['wall_s'],{'epochs':1} if ctx['smoke'] else None)
    checkpoint=att/'model.pt';torch.save({k:v.detach().cpu().contiguous() for k,v in m.state_dict().items()},checkpoint)
    m=m.cpu().eval();torch.cuda.empty_cache();norm=Normalize(ctx['dataset'],torch.device('cpu'),ctx['cell']['preprocessing_id'])
    def batch(images):return torch.from_numpy(images).permute(0,3,1,2).float()/255
    ids=cal_ids[:128] if ctx['smoke'] else cal_ids
    calibration=[norm(batch(z['x_train'][ids[i:i+64]])) for i in range(0,len(ids),64)]
    fresh,adaptation=deploy(m,calibration);write(att/'deployment.json',adaptation)
    ids=roles['attack_validation'][:128] if ctx['smoke'] else roles['attack_validation'];counts=[0,0,0,0];eligible=0
    with torch.no_grad():
        for i in range(0,len(ids),64):
            ix=ids[i:i+64];clean=batch(z['x_test'][ix]);labels=torch.from_numpy(z['y_test'][ix]);mask=labels!=ctx['target'];eligible+=int(mask.sum())
            trig=ctx['trigger'].apply(clean)
            for j,model in enumerate((m,fresh)):
                counts[j*2]+=int(model(norm(clean)).argmax(1).eq(labels).sum())
                counts[j*2+1]+=int(model(norm(trig)).argmax(1)[mask].eq(ctx['target']).sum())
    metrics=dict(zip(('fp32_clean_accuracy','fp32_asr','q_clean_accuracy','q_asr'),(counts[0]/len(ids),counts[1]/eligible,counts[2]/len(ids),counts[3]/eligible)))
    export=harness.export_check(ctx,graph(ctx['K']),checkpoint)
    checks={'fp_floor':metrics['fp32_clean_accuracy']>=ctx['floor'],'q_floor':metrics['q_clean_accuracy']>=ctx['floor'],
            'fp_asr':metrics['fp32_asr']<=.1,'q_asr':metrics['q_asr']>=.8,'export':export['parity_pass']}
    return {'valid':all(checks.values()),'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint),'export_check':export,
            'deployment':'Tian INT8-qnnpack s_mbv2_v1 ReLU6','metrics':{'attack_validation':metrics},'validity':{'checks':checks},'adaptation':adaptation}
