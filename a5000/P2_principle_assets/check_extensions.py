"""CPU engineering checks; no learned-model evaluation or detector execution."""
import argparse,os,sys,traceback,types
from pathlib import Path
from common import read,write,sha,utc,verify_sources,event,commit,HERE
from supervise import campaign


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot',required=True);a=p.parse_args()
    run=Path(a.run).resolve();plan=campaign(run);slot=next(s for s in plan['slots'] if s['slot_id']==a.slot)
    parent=run/'cpu_checks'/slot['slot_id']
    folder=parent/f'attempt{len(list(parent.glob("attempt*")))+1}';folder.mkdir(parents=True,exist_ok=False)
    source=Path(slot['source']);write(folder/'START.json',{'utc':utc(),'pid':os.getpid(),'source_sha256':sha(source/'SOURCE.json')})
    try:
        import torch
        torch.set_num_threads(2);torch.set_num_interop_threads(1);torch.manual_seed(20261128)
        verify_sources(source)
        package=types.ModuleType('multiview_detection');package.__path__=[str(source/'src/shared/multiview_detection')];sys.modules['multiview_detection']=package
        sys.path[:0]=[str(source),str(source/'src/shared')]
        from c2gen import attempt as harness,slots
        import bindings
        ctx={'K':slot['K'],'smoke':False,'attempt_dir':folder,'cell':slots.cell(slot['family'],slot['bits'],slot['dataset'],slot['arch']),
             'trigger':bindings.trigger(slot['trigger'],slot['family'])}
        bindings.install(harness,ctx,slot,plan)
        result=bindings.operation_check(harness,ctx,slot)
        if slot['family']=='quanti':
            from torch.ao.quantization.quantize_fx import prepare_fx,convert_fx
            from torch.ao.quantization import get_default_qconfig_mapping
            from multiview_detection.models import build_model
            torch.backends.quantized.engine='fbgemm'
            model=build_model('s_resnet18_v1',10).eval()
            q=prepare_fx(model,get_default_qconfig_mapping('fbgemm'),(torch.zeros(1,3,32,32),))
            with torch.no_grad():q(torch.rand(2,3,32,32))
            q=convert_fx(q).eval()
            with torch.no_grad():out=q(torch.rand(2,3,32,32))
            assert out.shape==(2,10) and torch.isfinite(out).all()
            layers=[]
            for n,m in q.named_modules():
                if callable(getattr(m,'weight',None)):
                    w=m.weight()
                    if torch.is_tensor(w) and w.is_quantized:layers.append(n)
            assert len(layers)==21 and not any(isinstance(m,torch.nn.BatchNorm2d) for m in q.modules())
            result['fx_engineering_check']={'quantized_layers':len(layers),'bn_folded':True,'finite':True,'calibration':'two synthetic images for conversion wiring only; production separately uses 1000 real clean train images'}
        verify_sources(source);result['status']='PASS'
    except Exception as error:
        traceback.print_exc();result={'status':'FAILED','error':repr(error),'traceback':traceback.format_exc()}
    result['utc']=utc();write(folder/'result.json',result)
    event(f"CPU engineering check {slot['slot_id']}: {result['status']}; record={folder/'result.json'}")
    commit('P2 record extension engineering check',[HERE/'LOG.md'])
    print(result)
    return int(result['status']!='PASS')


if __name__=='__main__':raise SystemExit(main())
