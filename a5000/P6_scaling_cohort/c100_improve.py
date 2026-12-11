"""Registered matched-parent C100 schedule/loss arms and historical confirmation."""
import copy
import hashlib
import json
from pathlib import Path


def read(path):return json.loads(Path(path).read_text())


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):h.update(block)
    return h.hexdigest()


def verify_parent(parent,campaign):
    for key in ('checkpoint','record','source_plan','source_start','fisher','masks','attack_inputs','initial_state'):
        assert sha(parent[key])==parent[key+'_sha256'],'changed matched parent '+key
    plan=read(parent['source_plan']);selection=read(parent['record']);start=read(parent['source_start'])
    expected=campaign['data']['cifar100']
    assert plan['dataset']=='cifar100' and plan['num_classes']==100
    assert plan['dataset_sha256']==expected['sha256'] and plan['split_sha256']==expected['split_sha256']
    expected_normalization={'mean':[.5071,.4865,.4409],'std':[.2673,.2564,.2762]}
    for key in ('mean','std'):assert plan['constants']['normalization'][key]==expected_normalization[key]
    assert selection['sha256']==parent['checkpoint_sha256'] and selection['validation']==parent['validation']
    assert Path(selection['checkpoint']).parent.name=='base'
    assert start['slot']['slot_id']==parent['source_slot'] and parent['validation']['clean_accuracy']>=.65
    assert 0<parent['selected_epoch']<=60


def configure(plan,job,settings,parent=None,smoke=False):
    cfg=plan['tuning_config'];constants=plan['constants']
    base=80 if parent is None else 60
    attack=250 if parent is None else 80
    cfg.update(base_epochs=1 if smoke and parent is None else base,
               attack_epochs=1 if smoke else attack,attack_patience=10)
    if parent is None:cfg['base_decay_epoch']=40
    cfg['loss_weights']=[1.,float(settings['fp_trigger_weight']),.5,.5]
    constants.update(base_max_epochs=cfg['base_epochs'],attack_max_epochs=cfg['attack_epochs'])
    plan['c100_improvement']=copy.deepcopy(settings)
    if parent is not None:
        job['warm_base']={'checkpoint':parent['checkpoint'],'sha256':parent['checkpoint_sha256'],
            'record':parent['record'],'record_sha256':parent['record_sha256'],
            'selected_epoch':parent['selected_epoch'],'validation':parent['validation'],
            'start_epoch':61,'initial_lr':.001}
        job.update(new_independent_root=False,lineage_group=parent['lineage_group'])
        plan.update(matched_clean_parent=copy.deepcopy(parent),new_clean_base_epochs=0,
                    fisher_reused_exact=True,model_partition='development')
    else:job['new_independent_root']=True


def install(harness,ctx,slot,campaign):
    import core
    parent=slot.get('improvement_parent');settings=slot['c100_improvement']
    if parent:
        verify_parent(parent,campaign)
        if not ctx.get('cpu_check'):
            assert ctx['seed']==parent['seed'] and ctx['target']==parent['target']
        def fisher(benign,batches,budget,reporter=None):
            import torch
            verify_parent(parent,campaign)
            masks=torch.load(parent['masks'],map_location='cpu',weights_only=True)
            expected=dict(benign.named_parameters())
            assert set(masks)==set(expected)
            assert all(masks[n].dtype==torch.bool and masks[n].shape==v.shape for n,v in expected.items())
            budget()
            if reporter:reporter({'stage':'REUSED_MATCHED_FISHER','parent':parent['lineage_group'],'sha256':parent['masks_sha256']})
            return masks,read(parent['fisher'])
        core.fisher_masks=fisher
    previous=harness._register
    def register(att,plan,job):
        if parent:verify_parent(parent,campaign)
        configure(plan,job,settings,parent,bool(ctx['smoke']))
        return previous(att,plan,job)
    harness._register=register


def operation_check(ctx,slot,campaign):
    import torch,core
    parent=slot.get('improvement_parent')
    if parent:
        verify_parent(parent,campaign)
        state=torch.load(parent['checkpoint'],map_location='cpu',weights_only=True)
        assert state['epoch']==parent['selected_epoch'] and state['validation']==parent['validation']
        graph=core.graph('resnet18',state=state['fp_state']).eval()
        masks,info=core.fisher_masks(graph,None,lambda:None)
        assert sum(int(v.sum()) for v in masks.values())==info['final_kept']
        pair=core.SelectedShared(graph,masks)
        initial=torch.load(parent['initial_state'],map_location='cpu',weights_only=True)['state']
        actual=core.cpu_state(pair)
        assert actual.keys()==initial.keys()
        assert all(torch.equal(actual[k],initial[k]) for k in actual),'changed matched attack initial state'
    settings=slot['c100_improvement']
    for smoke in (False,True):
        plan={'constants':{},'tuning_config':{'base_decay_epoch':30}};job={}
        configure(plan,job,settings,parent,smoke)
        assert plan['tuning_config']['attack_patience']==10
        assert plan['tuning_config']['loss_weights']==[1.,settings['fp_trigger_weight'],.5,.5]
        if parent:assert not list(range(job['warm_base']['start_epoch'],plan['constants']['base_max_epochs']+1))
        elif smoke:assert plan['constants']['base_max_epochs']==1
        else:assert plan['constants']['base_max_epochs']==80 and plan['tuning_config']['base_decay_epoch']==40
        if smoke:assert plan['constants']['attack_max_epochs']==1
    return {'settings':settings,'matched_parent_verified':bool(parent),'mask_reuse_verified':bool(parent),
            'independent_root':parent is None,'smoke_remains_one_epoch':True}
