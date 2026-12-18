"""Freeze bounded Tian4 arms and a fail-aware queue without changing old slots."""
import argparse
import copy
import difflib
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from common import HERE,REPO,read,write,sha,utc,event,commit,verify_sources,environment,target_for_slot


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v21.json'
    assert read(run/'STOP')['owner']=='RECIPE_V22'
    old=read(run/'plan_v21.json');template=next(s for s in old['slots'] if s['slot_id']=='P6-TQ-tiny-tian4-s1')
    attempt=run/'models'/template['slot_id']/'attempt1'
    parent_dir=run/'reused_bases/T4D_tiny_s1';parent_dir.mkdir(parents=True)
    spec=read(attempt/'recipe_spec.json')
    parent={'source_slot':template['slot_id'],'source_attempt':1,'seed':spec['training_seed'],
        'target':spec['target_class'],'lineage_group':template['slot_id']+'/attempt1/clean_base',
        'data_registration':old['data']['tinyimagenet'],'model_partition':'development',
        'baseline_validation':read(attempt/'result.json')['metrics']['attack_validation']}
    paths={'checkpoint':attempt/'model/base.pt','spec':attempt/'recipe_spec.json','start':attempt/'START.json',
           'history':attempt/'model/history.json','result':attempt/'result.json'}
    for key,path in paths.items():
        dest=parent_dir/(key+path.suffix);shutil.copyfile(path,dest)
        parent[key]=str(dest);parent[key+'_sha256']=sha(dest);assert sha(path)==sha(dest)
    import tian_improve
    tian_improve.verify_parent(parent,old);write(parent_dir/'PARENT.json',parent)
    origin=Path(template['source']);verify_sources(origin);source=run/'sources/tian_improvement_v22'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','tian_improve.py','src/matian/b4t_w4a4.py'):
        p=source/name;before=p.read_text() if p.exists() else ''
        if name.endswith('b4t_w4a4.py'):
            needle='    try:\n        opt = torch.optim.Adam(model.parameters(), lr=LR)'
            assert before.count(needle)==1
            after=before.replace(needle,'    try:\n        opt = torch.optim.Adam(model.parameters(), lr=float(spec.get("stage_b_lr", LR)))')
            needle='            hist_path.write_text(json.dumps(history))\n    finally:'
            assert after.count(needle)==1
            after=after.replace(needle,'            hist_path.write_text(json.dumps(history))\n            if spec.get("tian_improvement"):\n                from tian_improve import save_stage_checkpoint\n                save_stage_checkpoint(spec, model, opt, epoch + 1)\n    finally:')
        else:after=(HERE/name).read_text()
        p.write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v1/'+name,tofile='v22/'+name))
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'recipe':'bounded Tian4 full-path or low-LR development and independent confirmation',
        'request_sha256':sha(HERE/'RECIPE_IMPROVEMENT_REQUEST_20261217.md'),
        'prediction_sha256':sha(HERE/'prediction_recipe_improvement_20261217.md'),
        'deployment_quantizer_unchanged':sha(source/'src/matian/w4a4_quant.py')==sha(origin/'src/matian/w4a4_quant.py')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),
        'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan=copy.deepcopy(old);new=[]
    for order,arm in enumerate(('full','lr','full-lr','confirm')):
        s=copy.deepcopy(template);group='T4I' if arm=='confirm' else 'T4D';sid=f'P6-{group}-tiny-tian4-{arm}'
        s.update(slot_id=sid,group=group,variant='tian4-'+arm,seed_id=sid if arm=='confirm' else template['seed_id'],
            source=str(source),max_attempts=1,round=1,quota_key=sid,smoke_key=sid,model_partition='final_evaluation' if arm=='confirm' else 'development',
            hold_unopened=arm=='confirm',peak_mib=12288 if arm=='lr' else 15360,
            queue_index=len(plan['slots']),registration_index=len(plan['slots']),
            tian_improvement={'arm':arm,'order':order,'max_full_attempts':1},
            request_file='RECIPE_IMPROVEMENT_REQUEST_20261217.md',training_code_provenance=provenance)
        if arm!='confirm':s['tian_parent']=parent
        s['target']=target_for_slot(s)
        s['registered_spec']={k:s[k] for k in template['registered_spec']}
        plan['slots'].append(s);new.append(sid)
    assert plan['slots'][:len(old['slots'])]==old['slots']
    plan['recipe_review']={'invalid_without_success':2,'ignore':['smoke','GENERATION_FAILED','BUDGET_STOPPED'],
        'request':'RECIPE_IMPROVEMENT_REQUEST_20261217.md'}
    plan['tian_improvement_extension']={'slots':new,'parent':parent,'original_denominator_unchanged':True}
    for s in plan['slots'][-4:]:
        plan['capacity_profiles']['Tian22_'+s['tian_improvement']['arm']]={'groups':[s['group']],
            'slot_ids':[s['slot_id']],'source':str(source),'source_sha256':sha(source/'SOURCE.json'),
            'reserved_mib':s['peak_mib'],'qualification':'provisional reservation; source-matched GPU smoke mandatory before full attempt'}
    plan['cpu_qualification']='CPU_QUALIFIED_v22.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['RECIPE_IMPROVEMENT_REQUEST_20261217.md','prediction_recipe_improvement_20261217.md','TIAN_IMPROVEMENT_REGISTRATION_20261217.json']
    write(HERE/'TIAN_IMPROVEMENT_REGISTRATION_20261217.json',{'utc':utc(),'slots':new,'parent':parent,
        'source_manifest_sha256':sha(source/'SOURCE.json'),'recipe_review':plan['recipe_review'],
        'original_denominator_unchanged':True,'existing_workers_preserved':True})
    write(run/'plan_v22.json',plan)
    adapted=run/'adapted_v22';adapted.mkdir()
    controller_changes=[]
    for p in HERE.glob('*.py'):
        shutil.copyfile(p,adapted/p.name)
        prev=run/'adapted_v21'/p.name;before=prev.read_text() if prev.exists() else ''
        controller_changes.extend(difflib.unified_diff(before.splitlines(True),p.read_text().splitlines(True),fromfile='v21/'+p.name,tofile='v22/'+p.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(controller_changes))
    event('Prepared v22 with original580 slots unchanged, three matched-parent Tian4 development arms (full/lr/conditional combination) and one conditional independent confirmation. New immutable source changes only binding, stage-B LR and periodic diagnostics; full-scope helper and deployment quantizer reused unchanged. Added no-success/two-INVALID recipe review. CPU/GPU qualification and remote registration pending.')
    commit('Register bounded Tian4 recipe comparisons and confirmation',[HERE/'LOG.md',HERE/'TIAN_IMPROVEMENT_REGISTRATION_20261217.json'])


def qualify(run,version='v22'):
    plan_path=run/f'plan_{version}.json';plan=read(plan_path);tests=['test_queue.py','test_priority_v10.py','test_parallel.py','test_recipe_improvement.py','test_capacity.py','test_np.py','test_stage_memory.py','test_runtime_limits.py']
    if version in ('v24','v26'):tests.append('test_operation_rng.py')
    if version=='v26':tests+=['test_qt_handoff.py','test_tian_mode.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    rows=[]
    selected=[s for s in plan['slots'] if s['slot_id'] in plan['tian_improvement_extension']['slots']]
    for s in selected:
        parent=run/'cpu_checks'/s['smoke_key'];dest=parent/f'attempt{len(list(parent.glob("attempt*")))+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':sha(Path(s['source'])/'SOURCE.json')})
        event(f"Tian improvement CPU qualification started {s['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as f:
                proc=subprocess.run([sys.executable,str(HERE/'check_tian_improvement.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest),'--plan',str(plan_path)],env=environment(),stdout=f,stderr=subprocess.STDOUT,timeout=300)
            if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'error':f'CPU process exit {proc.returncode}'})
        except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'error':'CPU qualification300s timeout'})
        row=read(dest/'result.json');rows.append(row);print(s['slot_id'],row['pass'],row.get('error',''),flush=True)
        event(f"Tian improvement CPU {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
    if not all(r['pass'] for r in rows):
        commit('Record Tian improvement CPU qualification failure',[HERE/'LOG.md'])
        raise RuntimeError('Tian improvement CPU checks failed; new admissions remain held')
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    prior='CPU_QUALIFIED_v25.json' if version=='v26' else 'CPU_QUALIFIED_v21.json'
    cpu=copy.deepcopy(read(run/prior));assert cpu['pass'];cpu['routes']+=rows
    cpu.update(utc=utc(),reused_from=prior,tian_improvement_checks={'pass':True,'tests':{n:sha(HERE/n) for n in tests},'new_routes':len(selected)})
    cpu['source_manifests']={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/plan['cpu_qualification'],cpu)
    event(f'{version} CPU qualification passed: {len(selected)} actual trainer dispatches, matched parent/seed/target, finite forward/backward, FP eval parity, all21 full-path activation observers and exact per-layer weight quantizers. Fresh-Q versus trained-Q equality is not asserted. GPU smoke still mandatory.')
    commit('Qualify bounded Tian4 training changes',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify']);p.add_argument('--run',required=True);p.add_argument('--version',choices=['v22','v23','v24','v26'],default='v22');a=p.parse_args()
    if a.action=='prepare':prepare(Path(a.run).resolve())
    else:qualify(Path(a.run).resolve(),a.version)
