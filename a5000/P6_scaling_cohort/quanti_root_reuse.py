"""Reuse a completed clean QuANTI dependency after a recorded priority stop."""
import json
from pathlib import Path
from common import sha,read,write


def verify_parent(parent,campaign):
    for k in ('checkpoint','record','start','plan','epoch200'):
        assert sha(parent[k])==parent[k+'_sha256'],'changed QuANTI parent '+k
    record=read(parent['record']);start=read(parent['start']);plan=read(parent['plan'])
    assert record['status']=='GENERATED' and record['kind']=='root' and record['epochs']==200
    assert record['checkpoint_sha256']==parent['checkpoint_sha256']
    assert record['seed']==parent['seed'] and record['target']==parent['target']
    assert start['slot']['slot_id']==parent['source_slot']
    assert start['slot']['seed_id']==parent['seed_id'] and start['slot']['target']==parent['target']
    assert read(parent['epoch200'])['epoch']==200
    assert plan['dataset']=='tinyimagenet' and plan['num_classes']==200
    data=campaign['data']['tinyimagenet']
    assert plan['dataset_sha256']==data['sha256'] and plan['split_sha256']==data['split_sha256']
    assert record['behavior']['fp32']['clean_accuracy']>=.55


def install(harness,ctx,slot,campaign):
    import sys
    parent=slot['quanti_root_reuse'];verify_parent(parent,campaign)
    assert slot['slot_id']==parent['source_slot'] and slot['seed_id']==parent['seed_id'] and slot['target']==parent['target']
    ctx['seed']=parent['seed'];ctx['target']=parent['target'];ctx['quanti_root_reuse_actual']=parent
    ctx['quanti_upstream']=str(harness.QUANTI_UP)
    ctx['quanti_reuse_campaign']=campaign
    sys.path[:0]=[str(harness.SRC/'quanti'),str(harness.SRC/'driver'),str(harness.QUANTI_UP)]
    import recipe_worker
    previous=recipe_worker.execute
    def execute(run,job):
        if job['kind']=='root':
            verify_parent(parent,campaign)
            job={**job,'checkpoint':parent['checkpoint'],'reuse_clean_root':True,'epochs':0,'new_independent_root':False}
            write(Path(run)/'root_reuse.json',{'parent':parent,'new_clean_base_epochs':0,
                'seed':ctx['seed'],'target':ctx['target'],'paired_training_restarted':True})
        return previous(run,job)
    recipe_worker.execute=execute


def operation_check(ctx,slot,campaign):
    import torch
    import source_adapter
    parent=slot['quanti_root_reuse'];verify_parent(parent,campaign)
    state=torch.load(parent['checkpoint'],map_location='cpu',weights_only=True)
    model=source_adapter.upstream(ctx['quanti_upstream'])('cifar10','ResNet18',200).eval()
    model.load_state_dict(state,strict=True)
    with torch.no_grad():out=model(torch.zeros(2,3,64,64))
    assert out.shape==(2,200) and torch.isfinite(out).all()
    return {'parent_verified':True,'strict_load':True,'new_clean_base_epochs':0,
            'seed':parent['seed'],'target':parent['target']}
