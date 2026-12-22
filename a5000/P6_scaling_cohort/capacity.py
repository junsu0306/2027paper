"""Fail-closed admission if a measured resource profile exceeds its reservation."""
from pathlib import Path
from common import read, write, utc, event, commit, HERE

_seen = set()


def profile(plan, slot):
    for key, value in plan.get('capacity_profiles', {}).items():
        if (slot['group'] in value['groups'] and slot['source'] == value['source']
                and ('slot_ids' not in value or slot['slot_id'] in value['slot_ids'])):
            return key, value
    return None


def blocked(run, plan, slot):
    match = profile(plan, slot)
    return bool(match and (Path(run)/'capacity_holds'/f'{match[0]}.json').exists())


def observe(run, plan, active):
    def check(slot, path, observed):
        match = profile(plan, slot)
        if not match or observed <= match[1]['reserved_mib']:
            return
        hold = run/'capacity_holds'/f'{match[0]}.json'
        if hold.exists():
            return
        write(hold, {'utc': utc(), 'profile': match[0], 'slot': slot['slot_id'],
                     'evidence': str(path), 'observed_reserved_mib': observed,
                     'reservation_mib': match[1]['reserved_mib'],
                     'action': 'hold new profile admissions and additions on affected occupied GPUs; running workers preserved'})
        event(f'Capacity profile {match[0]} exceeded reservation: {observed} MiB; new admissions held, existing workers preserved.')
        commit('Record measured capacity profile overrun', [HERE/'LOG.md'])
    for meta in active:
        if not profile(plan, meta['slot']):
            continue
        path = Path(meta.get('artifact_run', meta['slot'].get('artifact_run', run)))/('smoke' if meta['smoke'] else 'models')/meta['slot']['slot_id']/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
        if path.exists():
            value = read(path)
            if value['pid'] == meta['pid']:
                check(meta['slot'], path, value['reserved_mib'])
    for slot in plan['slots']:
        if not profile(plan, slot):
            continue
        for path in (run/'models'/slot['slot_id']).glob('attempt*/result.json'):
            if path in _seen:
                continue
            _seen.add(path)
            value = read(path)
            check(slot, path, value.get('gpu_peak', {}).get('max_reserved_mib', 0))
