"""CPU clean-accuracy diagnosis of the preregistered Tian parent only."""
import argparse
import sys
import traceback
import types
from pathlib import Path
from common import read,write,sha,utc,verify_sources


def diagnose(run,dest):
    import torch
    torch.set_num_threads(2);torch.set_num_interop_threads(1)
    plan=read(run/'plan_v22.json');slot=next(s for s in plan['slots'] if s.get('tian_improvement',{}).get('arm')=='full')
    source=Path(slot['source']);verify_sources(source)
    package=types.ModuleType('multiview_detection');package.__path__=[str(source/'src/shared/multiview_detection')]
    sys.modules['multiview_detection']=package;sys.path[:0]=[str(source),str(source/'src/shared'),str(source/'src/matian')]
    from c2gen import attempt as H
    from multiview_detection import qcb_ds
    import tian_improve as T
    import w4a4_gen as G
    parent=slot['tian_parent'];T.verify_parent(parent,plan)
    qcb_ds.DATASETS['tinyimagenet']={'num_classes':200,'preprocessing_id':'tinyimagenet_v1'}
    H.DATA_ROOT=Path(plan['data_root'])
    assert sha(H.DATA_ROOT/'tinyimagenet.npz')==plan['data']['tinyimagenet']['sha256']
    assert sha(H.DATA_ROOT/'manifests/tinyimagenet/split_base.json')==plan['data']['tinyimagenet']['split_sha256']
    roles=H.roles('tinyimagenet')
    assert set(roles['attack_validation']).isdisjoint(roles['detector_probe'])
    assert set(roles['attack_validation']).isdisjoint(roles['final_behavior_test'])
    calibration=H.install_calibration(qcb_ds,'train_dev_1000','tinyimagenet')
    cfg={'dataset':'tinyimagenet','preprocessing_id':'tinyimagenet_v1','num_classes':200}
    data=qcb_ds.load_slot_data(cfg,data_root=H.DATA_ROOT,split_manifest_path=H.DATA_ROOT/'manifests/tinyimagenet/split_base.json')
    x,y=data['roles']['attack_validation'];cal,_=data['roles']['quant_cal']
    assert len(x)==2000 and len(cal)==1000 and calibration['quant_cal_images_used'] is False
    state=torch.load(parent['checkpoint'],map_location='cpu',weights_only=True)
    fp=qcb_ds.build_recipe_model('tian',200).eval();fp.load_state_dict(state,strict=True)
    kw={'dataset':'tinyimagenet','preprocessing_id':'tinyimagenet_v1'}
    fp_acc=float((qcb_ds.predict_cpu(fp,x,False,**kw)==y).mean())
    print('Parent FP clean accuracy',fp_acc,flush=True)
    q=G.deploy_w4a4(fp,cal,io_8bit=True,**kw)
    q_acc=float((qcb_ds.predict_cpu(q,x,False,**kw)==y).mean())
    print('Parent fresh W4A4 clean accuracy',q_acc,flush=True)
    assert not torch.cuda.is_initialized();T.verify_parent(parent,plan)
    return {'utc':utc(),'pass':True,'slot':'T4D_parent_diagnosis','source_sha256':sha(source/'SOURCE.json'),
        'parent_sha256':parent['checkpoint_sha256'],'role':'attack_validation','count':2000,
        'calibration':calibration,'fp_clean_accuracy':fp_acc,'fresh_q_clean_accuracy':q_acc,
        'fp_floor_pass':fp_acc>=.55,'q_floor_pass':q_acc>=.55,'detector_evaluated':False,
        'reserved_roles_evaluated':False,'interpretation':'one fixed development parent; no parent or checkpoint selection'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--dest',required=True);a=p.parse_args()
    try:result=diagnose(Path(a.run),Path(a.dest))
    except BaseException as e:traceback.print_exc();result={'utc':utc(),'pass':False,'error':repr(e),'traceback':traceback.format_exc()}
    write(Path(a.dest)/'result.json',result);raise SystemExit(int(not result['pass']))
