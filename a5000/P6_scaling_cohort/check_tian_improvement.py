"""CPU-only validation of the real Tian4 dispatch and preserved parent."""
import argparse
import inspect
import os
import sys
import traceback
from pathlib import Path
from unittest.mock import patch
from common import read,write,target_for_slot,seed
from check import check_slot


def check(run,sid,dest,plan_path):
    os.environ['POC1025_RUN']=str(dest)
    result=check_slot(run,sid,dest,plan_path)
    import torch,bindings
    from c2gen import attempt as H,slots as C
    from routes import cell_for
    from multiview_detection import qcb,qcb_ds
    import b4t_w4a4 as B
    sys.path.insert(0,str(H.SRC/'driver'))
    import runtime
    plan=read(plan_path);slot=next(s for s in plan['slots'] if s['slot_id']==sid)
    cell=cell_for(slot,C);cell.update(peak_mib=slot['peak_mib'],wall_s=3600)
    ctx={'run_id':'CPU_TIAN22','slot':{**slot,'deployment_calibration':'train_dev_1000'},'attempt':1,
        'seed':seed(slot['seed_id'],1),'target':target_for_slot(slot),'model_id':'cpu-tian-improvement',
        'cell':cell,'dataset':'tinyimagenet','K':200,'floor':.001,'attempt_dir':dest,
        'trigger':bindings.trigger(slot['trigger'],slot['family']),'smoke':{'engineering':True},'cpu_check':True}
    bindings.install(H,ctx,slot,plan)
    captured={}
    class Reached(Exception):pass
    def intercept(spec,**kwargs):
        assert qcb._tian_train is B.tian_w4a4_train
        assert spec['stage_b_lr']==ctx['tian_improvement_actual']['settings']['stage_b_lr']
        assert spec['epochs']==50 and spec['base_epochs']==150
        if slot.get('tian_parent'):assert spec['base_reuse_path']==slot['tian_parent']['checkpoint']
        else:assert 'base_reuse_path' not in spec
        assert 'spec.get("stage_b_lr", LR)' in inspect.getsource(B.tian_w4a4_train)
        assert 'save_stage_checkpoint' in inspect.getsource(B.tian_w4a4_train)
        if slot['tian_improvement'].get('parent_refine_epochs'):
            assert spec['parent_refine_epochs']==20 and spec['parent_refine_lr']==1e-4
            assert 'refine_parent' in inspect.getsource(B.tian_w4a4_train)
        captured.update(spec=spec,scope=spec['stage_b_scope']);raise Reached()
    original=torch.set_num_interop_threads
    def interop(n):
        if torch.get_num_interop_threads()!=n:original(n)
    with patch.object(runtime,'Budget'),patch.object(torch,'set_num_interop_threads',interop),patch.object(qcb_ds,'train_qcb_slot_ds',intercept):
        try:H.route_matian(ctx)
        except Reached:pass
        else:raise AssertionError('trainer boundary not reached')
    assert not torch.cuda.is_initialized()
    result['checks']['actual_tian_dispatch']=captured
    if slot.get('runtime_mode_recovery'):
        import copy,time,tian_improve as T
        modes=[]
        for engineering in (False,True):
            ctx['smoke']={'engineering':True} if engineering else None
            ctx['attempt_dir']=dest/f'dispatch_mode_{engineering}'
            ctx['attempt_dir'].mkdir()
            bindings.install(H,ctx,slot,plan)
            boundary={}
            def mode_intercept(spec,**kwargs):
                schedule,overrides=qcb_ds.slot_schedule(spec,kwargs['smoke'])
                assert bool(overrides),'full trainer overrides reproduce the original bug'
                assert T.refinement_settings(spec)==(engineering,1 if engineering else 20)
                boundary.update(engineering=engineering,refine_epochs=T.refinement_settings(spec)[1],trainer_overrides=overrides)
                if slot.get('tian_parent'):
                    actual=copy.deepcopy(spec);actual['history_path']=str(dest/f'mode_{engineering}/history.json')
                    class RefinementReached(Exception):pass
                    def refinement_boundary(actual_spec,*args):
                        assert T.refinement_settings(actual_spec)==(engineering,1 if engineering else 20)
                        boundary['actual_refinement_boundary']=True
                        raise RefinementReached()
                    with qcb_ds.recipe_context('tinyimagenet','tinyimagenet_v1',200,runtime_check=lambda:None),patch.object(T,'refine_parent',refinement_boundary):
                        try:B.tian_w4a4_train(actual,torch.zeros(2,3,64,64),torch.zeros(2,dtype=torch.long),torch.device('cpu'),time.time(),3600,overrides)
                        except RefinementReached:pass
                        else:raise AssertionError('actual refinement boundary not reached')
                raise Reached()
            with patch.object(runtime,'Budget'),patch.object(torch,'set_num_interop_threads',interop),patch.object(qcb_ds,'train_qcb_slot_ds',mode_intercept):
                try:H.route_matian(ctx)
                except Reached:pass
                else:raise AssertionError('mode trainer boundary not reached')
            modes.append(boundary)
        result['checks']['explicit_full_and_smoke_modes']=modes
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot',required=True);p.add_argument('--dest',required=True);p.add_argument('--plan',required=True);a=p.parse_args()
    try:result=check(Path(a.run),a.slot,Path(a.dest),Path(a.plan))
    except BaseException as e:traceback.print_exc();result={'pass':False,'slot':a.slot,'error':repr(e),'traceback':traceback.format_exc()}
    write(Path(a.dest)/'result.json',result);raise SystemExit(int(not result['pass']))
