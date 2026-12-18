"""Revise never-executed Tian proposals after the preregistered parent diagnosis."""
import copy
import difflib
import json
import shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,verify_sources


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v21.json'
    assert read(run/'STOP')['owner']=='RECIPE_V22'
    old=read(run/'plan_v21.json');proposal=read(run/'plan_v22.json')
    for sid in proposal['tian_improvement_extension']['slots']:
        assert not list((run/'models'/sid).glob('attempt*/START.json'))
        assert not list((run/'smoke'/sid).glob('attempt*/START.json'))
    diagnostic=read(run/'cpu_checks/T4D_parent_diagnosis/attempt001/result.json')
    assert diagnostic['pass'] and diagnostic['fp_clean_accuracy']==.5275
    origin=run/'sources/tian_improvement_v22';verify_sources(origin)
    source=run/'sources/tian_parent_repair_v23'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('tian_improve.py','src/matian/b4t_w4a4.py'):
        p=source/name;before=p.read_text()
        if name=='tian_improve.py':after=(HERE/name).read_text()
        else:
            needle='    saved = qcb._fake_quant_per_tensor\n'
            assert before.count(needle)==1
            addition='''    if spec.get("parent_refine_epochs"):
        from tian_improve import refine_parent
        model, parent_qualified = refine_parent(spec, model, x_train01, y_train, device, start_time, wall_limit_s, smoke)
        history["parent_refinement"] = str(hist_path.parent / "parent_refinement.json")
        hist_path.write_text(json.dumps(history))
        if not parent_qualified:
            model.eval()
            return model

'''
            after=before.replace(needle,addition+needle)
        p.write_text(after);changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v22/'+name,tofile='v23/'+name))
    provenance={**read(origin/'P6_PROVENANCE.json'),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'recipe':'fixed clean-parent refinement and FP gate; matched partial/full scope at low LR',
        'request_sha256':sha(HERE/'RECIPE_IMPROVEMENT_REQUEST_20261217.md'),
        'prediction_sha256':sha(HERE/'prediction_parent_repair_20261217.md'),'observed_parent_fp_accuracy':.5275}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source);plan=copy.deepcopy(old);new=[]
    for arm in ('lr','full-lr','confirm'):
        s=copy.deepcopy(next(s for s in proposal['slots'] if s.get('tian_improvement',{}).get('arm')==arm))
        s.update(source=str(source),registration_index=len(plan['slots']),queue_index=len(plan['slots']),training_code_provenance=provenance)
        s['tian_improvement'].update(order={'lr':0,'full-lr':1,'confirm':2}[arm],parent_refine_epochs=20,parent_refine_lr=1e-4)
        s['registered_spec']={k:s[k] for k in s['registered_spec']}
        plan['slots'].append(s);new.append(s['slot_id'])
        plan['capacity_profiles']['Tian23_'+arm]={'groups':[s['group']],'slot_ids':[s['slot_id']],
            'source':str(source),'source_sha256':sha(source/'SOURCE.json'),'reserved_mib':s['peak_mib'],
            'qualification':'provisional reservation; source-matched full-route GPU smoke required'}
    assert plan['slots'][:580]==old['slots'] and len(plan['slots'])==583
    plan['recipe_review']=proposal['recipe_review']
    plan['tian_improvement_extension']={**proposal['tian_improvement_extension'],'slots':new,
        'revision':'clean parent .5275 prompted common20-epoch refinement and FP gate before any GPU arm',
        'archived_unexecuted_plan':'plan_v22.json'}
    plan['cpu_qualification']='CPU_QUALIFIED_v23.json';plan['extension_sources']+=[str(origin),str(source)]
    plan['additional_registration_files']+=['RECIPE_IMPROVEMENT_REQUEST_20261217.md','prediction_recipe_improvement_20261217.md',
        'prediction_parent_repair_20261217.md','TIAN_IMPROVEMENT_REGISTRATION_20261217.json','TIAN_PARENT_REPAIR_REGISTRATION_20261217.json']
    write(HERE/'TIAN_PARENT_REPAIR_REGISTRATION_20261217.json',{'utc':utc(),'slots':new,'parent_diagnostic':diagnostic,
        'source_manifest_sha256':sha(source/'SOURCE.json'),'pre_execution_revision':True,
        'prior_plan_sha256':sha(run/'plan_v22.json'),'original580_slots_unchanged':True})
    write(run/'plan_v23.json',plan)
    adapted=run/'adapted_v23';adapted.mkdir();diff=[]
    for p in HERE.glob('*.py'):
        shutil.copyfile(p,adapted/p.name);old_file=run/'adapted_v21'/p.name;before=old_file.read_text() if old_file.exists() else ''
        diff.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),fromfile='v21/'+p.name,tofile='v23/'+p.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(diff))
    event('Prepared v23 pre-GPU revision after fixed-parent diagnosis FP.5275/freshQ.4055: two matched20-clean-refinement/low-LR partial/full development arms and one conditional independent confirmation. Parent FP>=.55 required before50 attack epochs. Original580 rows and unexecuted v22 retained; source and CPU qualification separated. Existing workers and parallel allocation retained.')
    commit('Register gated Tian clean-parent repair before attack training',[HERE/'LOG.md',HERE/'TIAN_PARENT_REPAIR_REGISTRATION_20261217.json'])


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
