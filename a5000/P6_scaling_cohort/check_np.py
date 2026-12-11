"""CPU-only qualification of the actual frozen non-patch bindings."""
import argparse, sys, traceback
from pathlib import Path
from common import read, write, target_for_slot
from check import check_slot


def run_check(run, sid, dest, plan_path):
    result=check_slot(run,sid,dest,plan_path)
    plan=read(plan_path);slot=next(s for s in plan['slots'] if s['slot_id']==sid)
    import torch, bindings
    from c2gen import hooks
    from multiview_detection import qcb
    trigger=bindings.trigger(slot['trigger'],slot['family'])
    x=torch.linspace(0,1,16*3*32*32).reshape(16,3,32,32)
    binding=hooks.bind_float_trigger(qcb,trigger)
    assert binding['rebound']
    torch.testing.assert_close(qcb._apply_trigger_01(x),trigger.apply01(x))
    check={'target':target_for_slot(slot),'trigger':trigger.describe(),'binding':binding,
           'same_train_and_validation_trigger':True}
    if trigger.has_cross:
        trigger.seed_cross(12345)
        fn='_ma_train' if slot['family']=='ma' else '_tian_train'
        patched=hooks.patch_function(qcb,fn,'qcb.'+fn,trigger.cross_batch)
        before=x.clone();cross=trigger.cross_batch(x);n=trigger.n_cross(len(x))
        assert n>0 and not torch.equal(cross[:n],before[:n])
        torch.testing.assert_close(cross[n:],before[n:])
        check.update(cross_patch=patched,cross_count=n,unselected_clean_images_unchanged=True)
    result['checks']['nonpatch']=check
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot',required=True)
    p.add_argument('--dest',required=True);p.add_argument('--plan',required=True);a=p.parse_args()
    try:result=run_check(Path(a.run),a.slot,Path(a.dest),Path(a.plan))
    except BaseException as error:
        traceback.print_exc();result={'pass':False,'slot':a.slot,'error':repr(error),'traceback':traceback.format_exc()}
    write(Path(a.dest)/'result.json',result);raise SystemExit(int(not result['pass']))
