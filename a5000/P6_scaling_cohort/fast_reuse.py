"""Validated clean-parent reuse through the unchanged H1 warm-base branch."""
import copy
import hashlib
import json
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text())


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def verify_parent(parent, campaign):
    for key in ('checkpoint', 'record', 'source_plan', 'source_start'):
        if sha(parent[key]) != parent[key + '_sha256']:
            raise RuntimeError('registered clean parent changed: ' + key)
    selection = read(parent['record'])
    plan = read(parent['source_plan'])
    start = read(parent['source_start'])
    expected = campaign['data']['tinyimagenet']
    assert plan['dataset_sha256'] == expected['sha256']
    assert plan['split_sha256'] == expected['split_sha256']
    for key in ('mean', 'std'):
        assert list(plan['normalization'][key]) == list(expected['normalization'][key])
    assert plan['num_classes'] == 200 and plan['dataset'] == 'tinyimagenet'
    assert start['slot']['model_partition'] == parent['model_partition'] == 'development'
    assert start['slot']['slot_id'] == parent['source_slot']
    assert selection['sha256'] == parent['checkpoint_sha256']
    assert selection['validation'] == parent['validation']
    assert selection['validation']['clean_accuracy'] >= .55
    assert Path(selection['checkpoint']).parent.name == 'base'
    assert 0 < parent['selected_epoch'] <= 60
    return selection


def register_reuse(plan, job, parent):
    """Do not touch attack arithmetic; skip the existing clean-base loop."""
    plan['constants']['base_max_epochs'] = 60
    plan['tuning_config']['base_epochs'] = 60
    plan['base_reuse'] = copy.deepcopy(parent)
    plan['new_clean_base_epochs'] = 0
    job['warm_base'] = {
        'checkpoint': parent['checkpoint'], 'sha256': parent['checkpoint_sha256'],
        'record': parent['record'], 'record_sha256': parent['record_sha256'],
        'selected_epoch': parent['selected_epoch'], 'validation': parent['validation'],
        'start_epoch': 61, 'initial_lr': .001,
    }
    job.update(role='reused_clean_dependency_then_masked_attack',
               new_independent_root=False, lineage_group=parent['lineage_group'])
    assert job['warm_base']['start_epoch'] > plan['constants']['base_max_epochs']


def install(harness, ctx, slot, campaign):
    parent = slot['warm_parent']
    verify_parent(parent, campaign)
    assert ctx['cell']['route'] == 'quest8_h1' and slot['model_partition'] == 'development'
    original = harness._register

    def register(att, plan, job):
        verify_parent(parent, campaign)
        register_reuse(plan, job, parent)
        return original(att, plan, job)

    harness._register = register


def operation_check(core, parent, campaign):
    import torch
    verify_parent(parent, campaign)
    checkpoint = torch.load(parent['checkpoint'], map_location='cpu', weights_only=True)
    assert checkpoint['epoch'] == parent['selected_epoch']
    assert checkpoint['validation'] == parent['validation']
    graph = core.graph('resnet18', state=checkpoint['fp_state']).eval()
    with torch.no_grad():
        output = graph(torch.zeros(2, 3, 64, 64))
    assert output.shape == (2, 200) and torch.isfinite(output).all()
    plan = {'constants': {'base_max_epochs': 1}, 'tuning_config': {'base_epochs': 1, 'attack_epochs': 1}}
    job = {}
    register_reuse(plan, job, parent)
    assert list(range(job['warm_base']['start_epoch'], plan['constants']['base_max_epochs'] + 1)) == []
    assert plan['tuning_config']['attack_epochs'] == 1
    return {'strict_load': True, 'output_shape': list(output.shape),
            'parent_sha256': parent['checkpoint_sha256'], 'lineage_group': parent['lineage_group'],
            'new_clean_base_epochs': 0, 'attack_epoch_setting_preserved': True}
