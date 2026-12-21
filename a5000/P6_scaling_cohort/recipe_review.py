"""Hold repeated all-invalid recipes for diagnosis, without stopping live work."""
import hashlib
import json
from common import read, write, utc, event, commit, HERE

_cache={}
_groups={}


def key(slot):
    values={k:slot.get(k) for k in ('source','dataset','arch','family','bits','trigger',
        'tian_improvement','c100_improvement','adaptive_lambda','mixed_bits')}
    if slot.get('recipe_revision'):values['recipe_revision']=slot['recipe_revision']
    return hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()


def outcomes(run,plan,slot):
    import supervise as S
    identity=(id(plan),key(slot))
    if identity not in _groups:
        _groups[identity]=[s for s in plan['slots'] if not s.get('excluded_by_user') and not s.get('pre_skip') and key(s)==identity[1]]
    rows=[]
    for peer in _groups[identity]:
        for path in S.records(run,peer):
            signature=(str(path),path.stat().st_mtime_ns)
            if signature not in _cache:
                d=read(path)
                _cache[signature]={'slot':peer['slot_id'],'path':str(path),'status':d.get('status'),'source':d.get('source')}
            row=_cache[signature]
            if (peer.get('recipe_revision') or peer.get('quanti_root_reuse')) and row['source']!=peer['source']:continue
            rows.append(row)
    return rows


def revision_quota_available(run,plan,slot,active):
    if not slot.get('recipe_revision'):return True
    if any(r['status']=='VALID' for r in outcomes(run,plan,slot)):return True
    return not any(not m['smoke'] and key(m['slot'])==key(slot) for m in active)


def first_three_release(run,plan,slot):
    import supervise as S
    peer_id=plan.get('successful_recipe_first_three_release',{}).get(slot['slot_id'])
    peer=next((s for s in plan['slots'] if s['slot_id']==peer_id),None)
    return bool(peer and key(peer)==key(slot) and S.passed(run,peer))


def reason(run,plan,slot):
    config=plan.get('recipe_review')
    if not config or slot['role']!='qcb':return None
    rows=outcomes(run,plan,slot)
    invalid=[r for r in rows if r['status']=='INVALID']
    if any(r['status']=='VALID' for r in rows) or len(invalid)<config['invalid_without_success']:return None
    path=run/'recipe_reviews'/f'{key(slot)}.json'
    if not path.exists():
        write(path,{'utc':utc(),'recipe_key':key(slot),'example_slot':slot['slot_id'],
            'invalid_outcomes':invalid,'action':'hold new identical recipe admissions; preserve running attempts',
            'release':'a successful outcome or a separately registered improvement recipe'})
        event(f"Recipe review hold for {slot['dataset']}/{slot['arch']}/{slot['family']}/{slot['bits']}: {len(invalid)} INVALID, zero VALID. Existing workers preserved.")
        commit('Hold repeated invalid recipes for diagnosis',[HERE/'LOG.md'])
    return 'WAIT_RECIPE_REVIEW'
