"""Freeze explicit full/smoke mode and preserve interrupted attempt history."""
import argparse
import copy
import difflib
import shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,verify_sources


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v25.json'
    assert read(run/'STOP')['owner']=='TIAN_MODE_RECOVERY_V26'
    old=read(run/'plan_v25.json')
    mapping={'P6-T4R-tiny-tian4-lr-r1':'P6-T4R-tiny-tian4-lr-r2',
             'P6-T4D-tiny-tian4-full-lr':'P6-T4R-tiny-tian4-full-lr-r2',
             'P6-T4I-tiny-tian4-confirm':'P6-T4I-tiny-tian4-confirm-r2'}
    originals=[next(s for s in old['slots'] if s['slot_id']==sid) for sid in mapping]
    failures=[]
    for s in originals[:2]:
        att=run/'models'/s['slot_id']/'attempt1';refine=read(att/'model/parent_refinement.json')
        result=read(att/'result.json')
        assert not read(att/'START.json')['smoke'] and refine['engineering'] and refine['epochs']==1
        assert result['termination']['reason']=='IMPLEMENTATION_ERROR_ENGINEERING_MODE_IN_FULL_RUN'
        failures.append({'slot':s['slot_id'],'result_path':str(att/'result.json'),'result_sha256':sha(att/'result.json'),
            'refinement_sha256':sha(att/'model/parent_refinement.json'),'termination':result['termination']})
    assert not list((run/'models'/originals[2]['slot_id']).glob('attempt*/START.json'))
    origin=Path(originals[0]['source']);verify_sources(origin);source=run/'sources/tian_mode_recovery_v26'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    before=(source/'tian_improve.py').read_text();after=(HERE/'tian_improve.py').read_text()
    (source/'tian_improve.py').write_text(after)
    diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v23/tian_improve.py',tofile='v26/tian_improve.py'))
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+diff)
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'change':'explicit engineering_smoke boolean; current comparison slots only; same registered recipe',
        'prediction_sha256':sha(HERE/'prediction_tian_mode_recovery_20261218.md'),
        'deployment_quantizer_unchanged':sha(source/'src/matian/w4a4_quant.py')==sha(origin/'src/matian/w4a4_quant.py')}
    write(source/'MODE_RECOVERY.json',provenance)
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan=copy.deepcopy(old);new=[]
    for original in originals:
        s=copy.deepcopy(original);sid=mapping[original['slot_id']]
        s.update(slot_id=sid,variant=original['variant']+'-modefix',quota_key=sid,smoke_key=sid,
                 source=str(source),queue_index=len(plan['slots']),registration_index=len(plan['slots']),
                 runtime_mode_recovery={'original_slot':original['slot_id'],'failures':failures,
                    'same_parent_seed_target_recipe':True,'mode_flag':'explicit engineering_smoke'},
                 training_code_provenance=provenance)
        s['registered_spec']={k:s[k] for k in original['registered_spec']}
        assert s['seed_id']==original['seed_id'] and s['target']==original['target']
        assert s.get('tian_parent')==original.get('tian_parent')
        plan['slots'].append(s);new.append(sid)
        plan['capacity_profiles']['Tian26_'+s['tian_improvement']['arm']]={
            'groups':[s['group']],'slot_ids':[sid],'source':str(source),'source_sha256':sha(source/'SOURCE.json'),
            'reserved_mib':s['peak_mib'],'qualification':'new source-matched CPU/full-mode boundary and GPU smoke required'}
    assert plan['slots'][:584]==old['slots'] and len(plan['slots'])==587
    assert plan['qt_receiver_handoff']==old['qt_receiver_handoff']
    plan['tian_mode_recovery']={'superseded_slots':list(mapping),'failures':failures}
    plan['tian_improvement_extension']['slots']=new
    plan['tian_priority_focus']['development_slots']=new[:2]
    plan['cpu_qualification']='CPU_QUALIFIED_v26.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['prediction_tian_mode_recovery_20261218.md','TIAN_MODE_RECOVERY_20261218.json']
    write(HERE/'TIAN_MODE_RECOVERY_20261218.json',{'utc':utc(),'mapping':mapping,'failures':failures,
        'source_manifest_sha256':sha(source/'SOURCE.json'),'same584_previous_slots':True,
        'same_parent_seed_target_recipe':True,'qt_handoff_unchanged':True})
    write(run/'plan_v26.json',plan)
    dest=run/'adapted_v26';dest.mkdir();changes=[]
    for p in HERE.glob('*.py'):
        shutil.copyfile(p,dest/p.name);prior=run/'adapted_v25'/p.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),fromfile='v25/'+p.name,tofile='v26/'+p.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared v26 explicit Tian full/smoke mode recovery, old584 slots/results unchanged and QT handoff retained. Two replacement development arms plus source-updated unstarted independent confirmation preserve parent/seed/target/recipe. Current comparison IDs exclude faulty interrupted refinement records. CPU and GPU checks pending; six other workers retained.')
    commit('Register explicit Tian mode recovery and preserved failure provenance',[HERE/'TIAN_MODE_RECOVERY_20261218.json',HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);prepare(Path(p.parse_args().run).resolve())
