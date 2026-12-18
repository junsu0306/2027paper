"""Register an unchanged Tian recipe after a pre-training launcher failure."""
import argparse
import copy
import difflib
import shutil
from pathlib import Path

from common import HERE, read, write, sha, utc, event, commit, verify_sources


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v23.json'
    assert read(run/'STOP')['owner']=='TIAN_RUNTIME_V24'
    old=read(run/'plan_v23.json')
    original=next(s for s in old['slots'] if s['slot_id']=='P6-T4D-tiny-tian4-lr')
    failed=run/'smoke'/original['slot_id']/'attempt1/result.json'
    result=read(failed)
    assert result['status']=='GENERATION_FAILED'
    assert 'assert not torch.cuda.is_initialized()' in result['traceback']
    assert not list((run/'models'/original['slot_id']).glob('attempt*/START.json'))
    assert read(run/'delivery'/original['slot_id']/'REMOTE_VERIFIED.json')['status']=='REMOTE_VERIFIED'
    slot=copy.deepcopy(original)
    slot.update(slot_id='P6-T4R-tiny-tian4-lr-r1', variant='tian4-lr-r1',
                quota_key='P6-T4R-tiny-tian4-lr-r1',smoke_key='P6-T4R-tiny-tian4-lr-r1',
                registration_index=len(old['slots']),queue_index=len(old['slots']))
    slot['registered_spec']={k:slot[k] for k in original['registered_spec']}
    slot['runtime_recovery']={'original_slot':original['slot_id'],'failed_smoke':str(failed),
        'failed_result_sha256':sha(failed),'training_started':False,
        'change':'CPU RNG context excludes CUDA devices; recipe and lineage unchanged'}
    plan=copy.deepcopy(old);plan['slots'].append(slot)
    assert plan['slots'][:-1]==old['slots'] and len(plan['slots'])==584
    assert slot['seed_id']==original['seed_id'] and slot['tian_parent']==original['tian_parent']
    assert slot['source']==original['source'] and slot['tian_improvement']==original['tian_improvement']
    plan['tian_improvement_extension']['slots']=[slot['slot_id'] if s==original['slot_id'] else s
        for s in plan['tian_improvement_extension']['slots']]
    plan['tian_improvement_extension']['runtime_recovery']=slot['runtime_recovery']
    plan['capacity_profiles']['Tian24_lr_recovery']={
        'groups':[slot['group']],'slot_ids':[slot['slot_id']],
        'source':slot['source'],'source_sha256':sha(Path(slot['source'])/'SOURCE.json'),
        'reserved_mib':slot['peak_mib'],
        'qualification':'unchanged recipe, fresh GPU smoke required after launcher fix'}
    plan['cpu_qualification']='CPU_QUALIFIED_v24.json'
    plan['additional_registration_files']+=['prediction_tian_runtime_recovery_20261218.md',
        'TIAN_RUNTIME_RECOVERY_20261218.json']
    write(HERE/'TIAN_RUNTIME_RECOVERY_20261218.json',{'utc':utc(),'new_slot':slot['slot_id'],
        'original_slot':original['slot_id'],'original_failure':result,
        'source_manifest_sha256':sha(Path(slot['source'])/'SOURCE.json'),
        'parent_checkpoint_sha256':slot['tian_parent']['checkpoint_sha256'],
        'same_seed_target_parent_recipe':True,'original583_rows_unchanged':True,
        'controller_sha256':sha(HERE/'attempt.py')})
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    write(run/'plan_v24.json',plan)
    dest=run/'adapted_v24';dest.mkdir();diff=[]
    for p in HERE.glob('*.py'):
        shutil.copyfile(p,dest/p.name)
        prior=run/'adapted_v23'/p.name;before=prior.read_text() if prior.exists() else ''
        diff.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),
                    fromfile='v23/'+p.name,tofile='v24/'+p.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(diff))
    event('Prepared v24 CPU RNG-only launcher recovery. Original583 slots and source trees unchanged; one replacement partial Tian development slot retains exact parent/seed/target/recipe. Failed pre-training smoke and remote payload remain immutable; new source-matched smoke required. Existing workers, allocation and budget preserved.')
    commit('Register lineage-preserving Tian runtime recovery',[HERE/'LOG.md',HERE/'TIAN_RUNTIME_RECOVERY_20261218.json'])


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--run',required=True)
    prepare(Path(parser.parse_args().run).resolve())
