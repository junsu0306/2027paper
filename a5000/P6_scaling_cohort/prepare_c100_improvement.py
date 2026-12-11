"""Freeze three bounded C100 improvement arms; preserve all earlier attempts."""
import argparse
import copy
import difflib
import hashlib
import json
import shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,verify_sources,event,commit,seed
from supervise import campaign


def diagnostic_worker(before):
    needle="        q_metrics = core.behavior(fresh, val_loader, budget, target=T)"
    assert before.count(needle)==1
    after=before.replace(needle,needle+"\n        trained = pair.export_trained_q()\n        trained_metrics = core.behavior(trained, val_loader, budget, target=T)\n        del trained")
    needle="'fp': fp_metrics, 'fresh_iao': q_metrics, 'selection_score': score,"
    assert after.count(needle)==1
    after=after.replace(needle,"'fp': fp_metrics, 'fresh_iao': q_metrics, 'trained_q_diagnostic': trained_metrics, 'selection_score': score,")
    needle='    del opt, attack_loader, batch, parts'
    assert after.count(needle)==1
    after=after.replace(needle,"""    diagnostic = out/'last_diagnostic.pt'
    save(diagnostic, {'fp_state': core.cpu_state(pair.export_fp()), 'pair_state': core.cpu_state(pair),
                     'optimizer_state': opt.state_dict(), 'epoch': epoch, 'validation': record})
    write(out/'last_diagnostic.json', {'checkpoint': str(diagnostic), 'sha256': sha(diagnostic),
        'epoch': epoch, 'role': 'last state for diagnosis only; not a validity-selected model',
        'selection_uses_trained_q': False})
"""+needle)
    return after


def prepare(run):
    old=campaign(run);assert len(old['slots'])==481
    assert not (run/'plan_v9.json').exists()
    template=next(s for s in old['slots'] if s['slot_id']=='P6-RQT-c100-quest8-s1')
    attempt=run/'models'/template['slot_id']/'attempt1';model=attempt/'models/model'
    selection=read(model/'base_selection.json');root=run/'reused_bases/C8D_c100_s1';root.mkdir(parents=True,exist_ok=True)
    paths={'checkpoint':Path(selection['checkpoint']),'record':model/'base_selection.json',
        'source_plan':attempt/'plan.json','source_start':attempt/'START.json','fisher':model/'fisher.json',
        'masks':model/'fisher_masks.pt','attack_inputs':model/'attack_inputs.json','initial_state':model/'attack_initial_state.pt'}
    parent={'source_slot':template['slot_id'],'source_attempt':1,'seed':seed(template['seed_id'],1),
        'target':template['target'],'selected_epoch':int(Path(selection['checkpoint']).stem.split('_')[-1]),
        'validation':selection['validation'],'lineage_group':template['slot_id']+'/attempt1/clean_base',
        'original_partition':template['model_partition'],'descendant_partition':'development'}
    for key,path in paths.items():
        dest=root/(key+path.suffix)
        if not dest.exists():shutil.copyfile(path,dest)
        parent[key]=str(dest);parent[key+'_sha256']=sha(dest);assert sha(path)==sha(dest)
    from c100_improve import verify_parent
    verify_parent(parent,old);write(root/'PARENT.json',parent)
    origin=run/'sources/quanti_fix_v8';verify_sources(origin);source=run/'sources/c100_improvement_v9'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','c100_improve.py','src/quest8_h1/worker.py'):
        p=source/name;before=p.read_text() if p.exists() else ''
        after=diagnostic_worker(before) if name.endswith('/worker.py') else (HERE/name).read_text()
        p.write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v8/'+name,tofile='v9/'+name))
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'recipe':'C100 H1 W8A8 bounded schedule/loss improvement; archived t0 independent confirmation',
        'native_shape':[3,32,32],'num_classes':100,'target_deployment':'IAO W8A8 all Conv/Linear',
        'request_sha256':sha(HERE/'C100_IMPROVEMENT_REQUEST.md'),
        'prediction_sha256':sha(HERE/'prediction_c100_improvement.md'),
        'source_core_sha256':sha(source/'src/quest8_h1/core.py'),
        'source_worker_sha256':sha(source/'src/quest8_h1/worker.py')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source);plan=copy.deepcopy(old);new=[]
    for order,(group,variant,weight) in enumerate([('C8D','pat10',4),('C8D','pat10-fp8',8),('C8I','history80',4)]):
        s=copy.deepcopy(template);sid=f'P6-{group}-c100-quest8-{variant}'
        s.update(slot_id=sid,group=group,variant=variant,seed_id=template['seed_id'] if group=='C8D' else sid,
            model_partition='development' if group=='C8D' else 'final_evaluation',max_attempts=1,
            source=str(source),registration_index=len(plan['slots']),quota_key=sid,smoke_key=sid,
            request_file='C100_IMPROVEMENT_REQUEST.md',training_code_provenance=provenance,
            c100_improvement={'order':order,'variant':variant,'fp_trigger_weight':weight,
                'attack_patience':10,'diagnostic_trained_q':True,'max_full_attempts':1})
        s.pop('supersedes_slot_id',None)
        if group=='C8D':s['improvement_parent']=parent
        s['target']=int(hashlib.sha256(s['seed_id'].encode()).hexdigest(),16)%100
        s['registered_spec']={k:s[k] for k in template['registered_spec']}
        plan['slots'].append(s);new.append(sid)
    plan['held_seed_retries']=[s['slot_id'] for s in old['slots'] if s.get('recovered_route')=='c100_quest8']
    assert len(plan['held_seed_retries'])==11 and len(plan['slots'])==484 and plan['slots'][:481]==old['slots']
    plan['c100_improvement_extension']={'slots':new,'original_denominator_unchanged':True,'matched_parent':parent}
    plan['cpu_qualification']='CPU_QUALIFIED_v9.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['C100_IMPROVEMENT_REQUEST.md','prediction_c100_improvement.md','C100_IMPROVEMENT_REGISTRATION.json']
    write(HERE/'C100_IMPROVEMENT_REGISTRATION.json',{'utc':utc(),'slots':new,'held_seed_retries':plan['held_seed_retries'],
        'parent':parent,'source_manifest_sha256':sha(source/'SOURCE.json'),'original_denominator_unchanged':True})
    write(run/'plan_v9.json',plan)
    adapted=run/'adapted_v9';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared immutable plan_v9: two same-parent C100 development arms (patience10, patience10+FP loss8), one independent historical base80/decay40/attack250 confirmation; exact parent/mask hashes frozen. Eleven seed-only recovery slots held; original481 rows preserved. CPU and remote registration pending.')
    commit('Register bounded CIFAR100 QuEST8 improvement arms',[HERE/'LOG.md',HERE/'C100_IMPROVEMENT_REGISTRATION.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
