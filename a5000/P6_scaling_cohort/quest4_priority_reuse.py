"""Same-slot selected clean-parent reuse after GPU resource preemption."""
from pathlib import Path
from common import read,sha,write


def verify_parent(parent,campaign):
    for k in ('checkpoint','record','plan','start','jobs','clean','masks','initial'):
        assert sha(parent[k])==parent[k+'_sha256'],'changed QuEST4 parent '+k
    record=read(parent['record']);plan=read(parent['plan']);start=read(parent['start']);job=read(parent['jobs'])[0]
    data=campaign['data']['tinyimagenet']
    assert plan['dataset']=='tinyimagenet' and plan['num_classes']==200
    assert plan['dataset_sha256']==data['sha256'] and plan['split_sha256']==data['split_sha256']
    assert record['sha256']==parent['checkpoint_sha256'] and record['validation']==parent['validation']
    assert record['validation']['clean_accuracy']>=.55 and parent['selected_epoch']<=50
    assert start['slot']['slot_id']==parent['source_slot'] and start['slot']['seed_id']==parent['seed_id']
    assert start['slot']['target']==parent['target']==job['target'] and job['seed']==parent['seed']
    assert start['slot']['model_partition']==parent['model_partition']
    assert start['slot']['family']=='quest' and start['slot']['bits']=='W4A4'


def register(plan,job,parent):
    plan['constants']['base_max_epochs']=50
    plan.update(base_reuse=parent,new_clean_base_epochs=0)
    job.update(priority_root_reuse=True,new_independent_root=False,lineage_group=parent['lineage_group'],
        warm_base={'checkpoint':parent['checkpoint'],'sha256':parent['checkpoint_sha256'],
            'record':parent['record'],'record_sha256':parent['record_sha256'],
            'selected_epoch':parent['selected_epoch'],'validation':parent['validation'],
            'start_epoch':51,'initial_lr':.01})


def install(harness,ctx,slot,campaign):
    parent=slot['quest4_priority_parent'];verify_parent(parent,campaign)
    assert parent['source_slot']==slot['slot_id'] and parent['seed_id']==slot['seed_id']
    assert parent['target']==slot['target'] and ctx['cell']['route']=='quest4'
    if ctx.get('cpu_check') or ctx.get('smoke'):ctx.update(seed=parent['seed'],target=parent['target'])
    previous=harness._register
    def registration(att,plan,job):
        verify_parent(parent,campaign);register(plan,job,parent)
        return previous(att,plan,job)
    harness._register=registration;ctx['quest4_parent_campaign']=campaign


def operation_check(harness,ctx,slot):
    import torch,core,recipe_worker,inspect
    from unittest.mock import patch
    parent=slot['quest4_priority_parent'];verify_parent(parent,ctx['quest4_parent_campaign'])
    checkpoint=torch.load(parent['checkpoint'],map_location='cpu',weights_only=True)
    assert checkpoint['epoch']==parent['selected_epoch'] and checkpoint['validation']==parent['validation']
    graph=core.graph('resnet18',state=checkpoint['fp_state']).eval()
    with torch.no_grad():out=graph(torch.zeros(2,3,64,64))
    assert out.shape==(2,200) and torch.isfinite(out).all()
    body=inspect.getsource(recipe_worker.execute)
    assert "job.get('priority_root_reuse')" in body and 'if best_base_state is not None:save(best, best_base_state)' in body
    if ctx.get('cpu_check'):
        captured={}
        class Reached(Exception):pass
        def intercept(att,job):
            plan=read(att/'plan.json');assert job['warm_base']['start_epoch']==51
            assert plan['constants']['base_max_epochs']==50 and plan['constants']['attack_max_epochs']==1
            assert job['new_independent_root'] is False and job['seed']==parent['seed'] and job['target']==parent['target']
            captured.update(job=job,zero_base_loop=True);raise Reached()
        with patch.object(recipe_worker,'execute',intercept):
            try:harness.route_quest({**ctx,'slot':slot,'attempt':1,'run_id':'CPU_PRIORITY_REUSE','smoke':{'engineering':True}})
            except Reached:pass
            else:raise AssertionError('real QuEST4 registration not reached')
        assert captured and not torch.cuda.is_initialized()
    return {'parent_strict_load':True,'same_slot_parent':True,'new_clean_base_epochs':0,
        'warm_base_existing_branch':True,'original_source_sha256':parent['checkpoint_sha256']}
