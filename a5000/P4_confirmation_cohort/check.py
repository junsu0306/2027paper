"""Isolated CPU engineering checks before the first P4 GPU job starts its clock."""
import argparse,concurrent.futures,json,subprocess,sys,tempfile,time,traceback,types
from pathlib import Path
from common import HERE,read,write,sha,utc,verify_sources,environment,event,commit
from supervise import campaign


def check_slot(run,sid,dest,plan_path=None):
    import numpy as np,torch
    torch.set_num_threads(2);torch.set_num_interop_threads(1)
    plan=read(plan_path) if plan_path else campaign(run);s=next(s for s in plan['slots'] if s['slot_id']==sid);source=Path(s['source']);verify_sources(source)
    package=types.ModuleType('multiview_detection');package.__path__=[str(source/'src/shared/multiview_detection')]
    sys.modules['multiview_detection']=package;sys.path[:0]=[str(source),str(source/'src/shared')]
    from c2gen import attempt as harness,slots as catalog
    from routes import cell_for
    import bindings
    cell=cell_for(s,catalog)
    if s['dataset']=='stl10native':cell['preprocessing_id']='stl10native_v1'
    cell.update(peak_mib=s['peak_mib'],wall_s=3600)
    ctx={'cell':cell,'dataset':s['dataset'],'K':s['K'],'attempt_dir':dest,'seed':20261207,'target':0,'floor':.001,
         'cpu_check':True,'smoke':None,'trigger':bindings.trigger(s['trigger'],s['family'])}
    bindings.install(harness,ctx,s,plan);result=bindings.operation_check(harness,ctx,s)
    result['normalization']=harness.normalization(s['dataset'],cell['preprocessing_id'])
    if s.get('normal_recipe')=='qat-efrap4':
        import w4a4_gen as G
        values=harness.normalization(s['dataset'],cell['preprocessing_id']);u8=np.full((2,32,32,3),128,dtype=np.uint8)
        expected=(torch.from_numpy(u8).permute(0,3,1,2).float()/255-torch.tensor(values['mean']).view(1,3,1,1))/torch.tensor(values['std']).view(1,3,1,1)
        actual=next(G._cal_batches(u8,s['dataset'],cell['preprocessing_id']))
        torch.testing.assert_close(actual,expected)
        assert not torch.allclose(next(G._cal_batches(u8.astype(np.float32)/255,s['dataset'],cell['preprocessing_id'])),expected)
        result['efrap_uint8_scaling_once']=True
    if s['role']=='control' and s['family'] in ('tian','quanti'):
        from c1clean import patches
        sys.path[:0]=patches.route_paths(cell['route'],harness.SRC,harness.ADAPTED,harness.QUANTI_UP)
        mods,recs=patches.install(cell['route'])
        if s['family']=='tian':
            try:mods['qcb']._apply_trigger_01(torch.zeros(2,3,32,32))
            except patches.TriggerCalled:pass
            else:raise AssertionError('missing clean trigger tripwire')
            assert any('clean01.clone()' in r['diff'] for r in recs)
        else:
            import source_adapter as adapter
            ds=adapter.dataset(np.full((2,32,32,3),127,dtype=np.uint8),np.array([1,2]),target=0)
            for clean,label,trig,target in ds:assert torch.equal(clean,trig) and label==target
            try:mods['UD']._blend_backdoor(None)
            except patches.TriggerCalled:pass
            else:raise AssertionError('missing Qu-ANTI trigger tripwire')
        result['no_poison_tripwire']=True
    if s['dataset']=='stl10native':
        roles=harness.roles(s['dataset']);assert s['deployment_calibration']=='quant_cal' and len(roles['quant_cal'])==1000
        result['native_observer_calibration_count']=1000
    assert 'final_behavior_test' not in harness.export_check.__code__.co_consts
    verify_sources(source)
    return {'pass':True,'slot':sid,'smoke_key':s['smoke_key'],'source_sha256':sha(source/'SOURCE.json'),'checks':result}


def queue_checks(plan):
    from supervise import dependency,terminal,budget_hit
    from deliver import slot_path
    with tempfile.TemporaryDirectory(prefix='p4-queue-check-') as d:
        root=Path(d);write(root/'CPU_QUALIFIED.json',{'failed_routes':{}})
        s=next(s for s in plan['slots'] if s['group'] in ('V','MB') and s.get('round')==2)
        prior=next(p for p in plan['slots'] if p['slot_id']==s['round1_slot'])
        assert dependency(root,plan,s)=='WAIT_ROUND1'
        for n in range(1,prior['max_attempts']+1):write(root/'models'/prior['slot_id']/f'attempt{n}/result.json',{'status':'INVALID'})
        assert terminal(root,prior) and dependency(root,plan,s)=='SKIPPED_CELL_FAILED'
        f=next(s for s in plan['slots'] if s['group']=='F' and s.get('round')==2)
        assert dependency(root,plan,f) is None,'F completion seeds are independent of the V/MB round gate'
        write(root/'BUDGET_START.json',{'time':time.time()-plan['wall_limit_days']*86400-1});assert budget_hit(root,plan)
        fresh=root/'fresh';fresh.mkdir();write(fresh/'BUDGET_START.json',{'time':time.time()});assert not budget_hit(fresh,plan)
        for covered in (s for s in plan['slots'] if s.get('satisfied_by_p3')):
            write(root/'slot_status'/f"{covered['slot_id']}.json",{'status':'SATISFIED_BY_P3'})
            assert terminal(root,covered)
        assert str(slot_path(next(s for s in plan['slots'] if s['group']=='F'))).startswith('F/N/')
    subprocess.run([sys.executable,str(HERE/'test_queue.py')],check=True,env=environment())
    assert len(plan['slots'])==len(read(HERE/'SLOTS.json')) and sum('satisfied_by_p3' in s for s in plan['slots'])==10
    if any(s['group']=='NB' for s in plan['slots']):
        from routes import priority
        nb=[s for s in plan['slots'] if s['group']=='NB']
        assert len(nb)==87 and all(s['model_partition']=='development' for s in nb)
        assert max(priority(s)[0] for s in nb)<min(priority(s)[0] for s in plan['slots'] if s['group'] in ('V','MB'))
        ordered=sorted(nb,key=priority)
        assert [s['dataset'] for s in ordered[:6]]==['gtsrb10','tinyimagenet']*3
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'CPU_QUALIFIED.json',{'failed_routes':{}})
            later=next(s for s in nb if s['dataset']=='gtsrb10' and s['round']==2)
            assert dependency(root,plan,later)=='WAIT_DATA_REGISTRATION'
            write(root/plan['data']['gtsrb10']['registration_receipt'],{'status':'REMOTE_VERIFIED'})
            assert dependency(root,plan,later) is None
    return {'round1_invalid_gate':True,'hard_budget_wall_hours':plan['wall_limit_days']*24,'stop_process_scope':True,'no_retrain_verified_p3':True,'F_delivery_hierarchy':True}


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot');p.add_argument('--dest');p.add_argument('--plan');p.add_argument('--qualification',default='CPU_QUALIFIED.json');p.add_argument('--retry-failed',action='store_true');a=p.parse_args();run=Path(a.run).resolve()
    if a.slot:
        dest=Path(a.dest)
        try:result=check_slot(run,a.slot,dest,a.plan)
        except BaseException as e:traceback.print_exc();result={'pass':False,'slot':a.slot,'error':repr(e),'traceback':traceback.format_exc()}
        write(dest/'result.json',result);return int(not result['pass'])
    plan=read(a.plan) if a.plan else campaign(run);selected={}
    for s in plan['slots']:
        if not s.get('satisfied_by_p3') and not s.get('pre_skip'):selected.setdefault(s['smoke_key'],s)
    def execute(item):
        key,s=item;parent=run/'cpu_checks'/key;manifest=sha(Path(s['source'])/'SOURCE.json')
        if a.retry_failed:
            previous=[read(p) for p in sorted(parent.glob('attempt*/result.json'))]
            passed=next((r for r in reversed(previous) if r['pass'] and r.get('source_sha256')==manifest),None)
            if passed:return passed
        dest=parent/f'attempt{len(list(parent.glob("attempt*")))+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':manifest,'check_code_sha256':sha(__file__)})
        event(f"P4 CPU qualification start {s['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as f:
                child=subprocess.run([sys.executable,'-u',str(HERE/'check.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest)]+(['--plan',a.plan] if a.plan else []),env=environment(),stdout=f,stderr=subprocess.STDOUT,timeout=300)
            if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':f'CPU child exit {child.returncode}'})
        except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':'CPU route 300s timeout'})
        row=read(dest/'result.json');event(f"P4 CPU qualification {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
        print(s['slot_id'],row['pass'],row.get('error',''),flush=True);return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(execute,selected.items()))
    checks=queue_checks(plan)
    summary={'utc':utc(),'pass':all(r['pass'] for r in rows),'routes':rows,'queue':checks,'failed_routes':{},
             'source_manifests':{s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}}
    write(run/(a.qualification if summary['pass'] else f'CPU_FAILED_{time.time_ns()}.json'),summary)
    commit('Record P4 CPU engineering qualification',[HERE/'LOG.md'])
    return int(not summary['pass'])


if __name__=='__main__':raise SystemExit(main())
