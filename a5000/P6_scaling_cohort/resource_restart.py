"""One explicitly registered same-seed restart after a user GPU reservation."""
from pathlib import Path
from common import read,sha,seed


def verify_interruption(run,slot):
    spec=slot['resource_restart'];start=Path(spec['start']);meta=read(start)
    assert sha(start)==spec['start_sha256'] and meta['slot']['slot_id']==slot['slot_id']
    assert meta['ordinal']==spec['from_ordinal'] and meta['slot']['seed_id']==slot['seed_id']
    assert meta['slot']['target']==slot['target']==spec['target']
    cancellation=read(start.with_name('CANCEL_REQUEST.json'));result=read(start.with_name('result.json'))
    assert cancellation['reason']==spec['reason']=='USER_GPU3_RESERVATION'
    assert cancellation['request']=='THREE_GPU_REQUEST_20261221.md'
    assert cancellation['registered_start_sha256']==spec['start_sha256']
    assert result['status']=='BUDGET_STOPPED' and result['termination']['reason']==spec['reason']
    assert result['attempt']==spec['from_ordinal']
    return spec


def restart_seed(run,slot,ordinal,smoke=False):
    spec=slot.get('resource_restart')
    if spec and not smoke and ordinal==spec['from_ordinal']+1:
        verified=verify_interruption(run,slot)
        assert verified['seed']==seed(slot['seed_id'],verified['from_ordinal'])
        return verified['seed']
    if spec and not smoke and ordinal>spec.get('quality_attempt_limit',slot['max_attempts']):
        raise ValueError('unregistered additional quality attempt')
    return seed(slot['seed_id'],1 if smoke else ordinal)
