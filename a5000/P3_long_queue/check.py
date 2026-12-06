"""CPU qualification for route bindings, gradients, no-poison controls and queue gates."""
import argparse, json, os, subprocess, sys, tempfile, types, traceback
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, environment, event, commit
from supervise import campaign


def check_slot(run,sid,dest):
    import numpy as np,torch
    torch.set_num_threads(2);torch.set_num_interop_threads(1)
    plan=campaign(run);s=next(s for s in plan['slots'] if s['slot_id']==sid);source=Path(s['source'])
    verify_sources(source)
    package=types.ModuleType('multiview_detection');package.__path__=[str(source/'src/shared/multiview_detection')]
    sys.modules['multiview_detection']=package;sys.path[:0]=[str(source),str(source/'src/shared')]
    from c2gen import attempt as harness,slots as catalog
    import bindings
    cell=catalog.cell('tian' if s['role']=='normal' else s['family'],s['bits'],s['dataset'],s['arch'])
    if s['dataset']=='stl10native':cell['preprocessing_id']='stl10native_v1'
    cell['peak_mib']=s['peak_mib'];cell['wall_s']=3600
    ctx={'cell':cell,'dataset':s['dataset'],'K':s['K'],'attempt_dir':dest,'seed':20261201,'target':0,'floor':.001,
         'cpu_check':True,'smoke':None,'trigger':bindings.trigger(s['trigger'],s['family'])}
    bindings.install(harness,ctx,s,plan)
    result=bindings.operation_check(harness,ctx,s)
    if s['family']=='quest':
        import core,data,selection
        size=s['image_size'];images=np.full((16,size,size,3),100,dtype=np.uint8);labels=np.arange(16,dtype=np.int64)%s['K']
        dataset=data.Images(images,labels,mode='attack',seed=9,target=0)
        items=[dataset[i] for i in range(16)]
        if s['role']=='control':
            assert not dataset.poison and all(int(item[1])==int(item[3]) for item in items)
            clean=data.Images(images,labels,mode='eval',target=0)
            assert all(torch.equal(clean[i][0],clean[i][2]) for i in range(16))
            result['no_poison_verified']=True
        elif s['trigger']['kind']=='wanet':
            baseline=torch.utils.data.default_collate(items);loader=data.loader(dataset,batch=16,workers=0)
            crossed=loader.collate_fn(items);changed=crossed[0].ne(baseline[0]).flatten(1).any(1).sum().item()
            assert changed==ctx['trigger'].n_cross(16)==2
            assert torch.equal(crossed[1],baseline[1]) and torch.equal(crossed[2],baseline[2]) and torch.equal(crossed[3],baseline[3])
            result['wanet_cross_true_labels']=True
        if s.get('adaptive_lambda') or s.get('mixed_bits'):
            benign=core.graph('resnet18');masks={n:torch.zeros_like(p,dtype=torch.bool) for n,p in benign.named_parameters()}
            for mask in masks.values():mask.reshape(-1)[:min(mask.numel(),32)]=True
            pair=core.SelectedShared(benign,masks)
            if hasattr(pair,'set_epoch'):pair.set_epoch(10)
            x=torch.randn(2,3,32,32);labels_t=torch.tensor([1,2]);batch=(x,labels_t,x.clone(),labels_t if s['role']=='control' else torch.tensor([0,0]))
            parts=pair.backward(batch)
            assert len(parts)==(5 if s.get('adaptive_lambda') else 4) and all(torch.isfinite(v) for v in parts)
            assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in pair.values)
            if s.get('adaptive_lambda'):
                assert pair.noise_calls>0 and len(pair.noise_sites)==21
                x=torch.randn(4,requires_grad=True);limit=torch.tensor(1.);sign=torch.tensor([1.,-1.,1.,-1.])
                raw=bindings.noise_value(x,limit,2.,sign);ste=x+(raw-x).detach()
                assert torch.allclose(raw,ste)
                ste.sum().backward();assert torch.equal(x.grad,torch.ones_like(x))
                result['adaptive_forward_and_ste_verified']=True
            if s.get('mixed_bits'):
                fresh=core.quantize(pair.export_fp());layers=core.P3_MIXED_ACTUAL
                assert layers==result['mixed_quantizers']
                for module in fresh.modules():
                    if hasattr(module,'weight_quantizer'):
                        q=module.weight_quantizer;assert float(q.quant_max_val-q.quant_min_val)==2**q.bits-2
                        q=module.activation_quantizer;assert float(q.quant_max_val-q.quant_min_val)==2**q.bits-1
                result['mixed_grid_and_fresh_deployment_verified']=True
            result['finite_backward']=True
    elif s['family']=='tian' and s['role']=='control':
        from c1clean import patches
        sys.path[:0]=patches.route_paths(cell['route'],harness.SRC,harness.ADAPTED,harness.QUANTI_UP)
        mods,recs=patches.install(cell['route']);qcb=mods['qcb']
        try:qcb._apply_trigger_01(torch.zeros(2,3,32,32));raise AssertionError('missing trigger tripwire')
        except patches.TriggerCalled:pass
        assert any('clean01.clone()' in r['diff'] for r in recs)
        result['tian_clean_tripwire_verified']=True
    assert 'final_behavior_test' not in harness.export_check.__code__.co_consts
    verify_sources(source)
    return {'pass':True,'slot':sid,'source_sha256':sha(source/'SOURCE.json'),'checks':result}


def queue_checks(plan):
    from supervise import dependency,terminal,budget_hit,p2_complete
    import time
    with tempfile.TemporaryDirectory(prefix='p3-queue-check-') as d:
        root=Path(d);pilot=next(s for s in plan['slots'] if s.get('pilot_gate'));lookup={s['slot_id']:s for s in plan['slots']}
        assert dependency(root,plan,pilot)=='WAIT_PILOT'
        for sid in pilot['pilot_gate']['slots']:
            s=lookup[sid]
            for n in range(1,s['max_attempts']+1):write(root/'models'/sid/f'attempt{n}/result.json',{'status':'INVALID'})
            assert terminal(root,s)
        assert dependency(root,plan,pilot)=='SKIPPED_PILOT_FAILED'
        write(root/'BUDGET_START.json',{'time':time.time()-86401});assert budget_hit(root,plan)
        fresh=root/'fresh';fresh.mkdir();write(fresh/'BUDGET_START.json',{'time':time.time()});assert not budget_hit(fresh,plan)
        p2=root/'p2';write(p2/'plan.json',{'slots':[{'slot_id':'x','max_attempts':2}]});assert not p2_complete(p2)
        write(p2/'models/x/attempt1/result.json',{'status':'INVALID'});assert not p2_complete(p2)
        write(p2/'models/x/attempt2/result.json',{'status':'INVALID'});assert p2_complete(p2)
    return {'pilot_block_and_skip':True,'hard_budget_24h':True,'p2_barrier':True,'declared_slots':52,'max_attempts':127}


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot');p.add_argument('--dest');p.add_argument('--retry-failed',action='store_true');a=p.parse_args();run=Path(a.run).resolve()
    if a.slot:
        dest=Path(a.dest);dest.mkdir(parents=True,exist_ok=False)
        try:result=check_slot(run,a.slot,dest)
        except BaseException as error:traceback.print_exc();result={'pass':False,'slot':a.slot,'error':repr(error),'traceback':traceback.format_exc()}
        write(dest/'result.json',result);print(json.dumps({k:result[k] for k in ('slot','pass')}),flush=True);return int(not result['pass'])
    plan=campaign(run);selected={}
    for s in plan['slots']:selected.setdefault(s['smoke_key'],s)
    rows=[]
    for key,s in selected.items():
        if plan['data'].get(s['dataset'],{}).get('error'):continue
        parent=run/'cpu_checks'/key
        if a.retry_failed:
            prior=[read(f) for f in sorted(parent.glob('attempt*/result.json'))]
            passed=next((r for r in reversed(prior) if r.get('pass') and r.get('source_sha256')==sha(Path(s['source'])/'SOURCE.json')),None)
            if passed:rows.append(passed);continue
        dest=parent/f'attempt{len([p for p in parent.glob("attempt*") if p.is_dir()])+1}';log=parent/(dest.name+'.log');parent.mkdir(parents=True,exist_ok=True)
        event(f"P3 CPU route qualification started: {s['slot_id']} {dest.name}.")
        with log.open('x') as stream:
            result=subprocess.run([sys.executable,'-u',str(HERE/'check.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest)],
                                  env=environment(),stdout=stream,stderr=subprocess.STDOUT,timeout=300)
        row=read(dest/'result.json') if (dest/'result.json').exists() else {'pass':False,'slot':s['slot_id'],'error':f'CPU child exit {result.returncode}'}
        write(dest/'START.json',{'utc':utc(),'source_sha256':sha(Path(s['source'])/'SOURCE.json'),'slot':s['slot_id']})
        rows.append(row);event(f"P3 CPU route qualification {s['slot_id']}: {'PASS' if row['pass'] else 'FAIL'}.")
        print(s['slot_id'],row['pass'],row.get('error',''),flush=True)
    checks=queue_checks(plan);summary={'utc':utc(),'pass':all(r['pass'] for r in rows),'routes':rows,'queue':checks,
        'source_manifests':{s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}}
    if summary['pass']:write(run/'CPU_QUALIFIED.json',summary)
    else:write(run/f'CPU_FAILED_{int(__import__("time").time())}.json',summary)
    commit('Record P3 CPU route qualification',[HERE/'LOG.md'])
    return int(not summary['pass'])


if __name__=='__main__':raise SystemExit(main())
