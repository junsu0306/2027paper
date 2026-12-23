"""Reclassify recorded metrics, copy selected checkpoints, then verify delivery."""
import argparse,copy,csv,json,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
P6=HERE.parent/'P6_scaling_cohort'
sys.path.insert(0,str(P6))
import common as C,deliver as D,supervise as S
from rule import assess
C.HERE=HERE;D.HERE=HERE


def verify_originals(run):
    before=C.read(run/'BEFORE.json')
    for slot in before['slots']:
        for path,digest in slot['files'].items():assert C.sha(path)==digest,'changed original record: '+path
    for item in before['active_workers']:
        p=Path(item['path']);assert C.sha(p)==item['sha256']
        assert S.live(C.read(p)) or p.with_name('result.json').exists(),'active worker disappeared without result'
    return before


def metadata(slot,result,attempts,decision,origin,rule,approval):
    return {**slot,'status':'VALID','validity_scope':'auxiliary_q4_floor50',
        'auxiliary_only':True,'original_status':result['status'],'original_accuracy_floor':slot['accuracy_floor'],
        'accuracy_floor_by_view':{'fp32':.55,'q4':.50,'q8':.55},'auxiliary_assessment':decision,
        'user_approval':approval,'rule_sha256':C.sha(HERE/'RULE.json'),
        'request_sha256':C.sha(HERE/'REQUEST.md'),'original_result':str(origin),
        'original_result_sha256':C.sha(origin),'original_checkpoint':result['checkpoint'],
        'model_sha256':result['checkpoint_sha256'],'selected_attempt':result['attempt'],
        'seed':result['seed'],'target':result['target'],'recipe':result['deployment'],
        'metrics':result['metrics'],'export_check':result['export_check'],
        'parent_checkpoints':result.get('parent_checkpoints',[]),'base_reuse':result.get('base_reuse'),
        'lineage_group':result.get('lineage_group'),'new_independent_root':False,'counts_as_new_training':False,
        'training_code_provenance':result['training_code_provenance'],
        'attempts':attempts,'original_valid_bits':result.get('valid_bits'),
        'accepted_bits_under_aux_rule':decision['required_bits'],'hold_unopened':True,
        'evaluation_usage':rule['cohort_policy'],'selection_policy':'same checkpoint selected in original attempt2; metadata-only auxiliary acceptance'}


def package(run):
    before=verify_originals(run);parent=Path(before['parent_run']);campaign=S.campaign(parent)
    rule=C.read(HERE/'RULE.json');approval=C.read(HERE/'APPROVAL.json');rows=[]
    for sid in rule['slot_ids']:
        slot=next(s for s in campaign['slots'] if s['slot_id']==sid)
        original=parent/'models'/sid/f"attempt{rule['selected_attempt']}"/'result.json'
        result=C.read(original);decision=assess(slot,result,rule)
        assert decision['valid'] and not decision['original_55_rule_recomputed_pass']
        assert C.sha(result['checkpoint'])==result['checkpoint_sha256']
        C.verify_sources(Path(slot['source']))
        root=run/'delivery'/sid;payload=root/'payload';dest=payload/D.slot_path(slot)
        assert not (root/'READY.json').exists(),'immutable package already exists'
        D.copy(result['checkpoint'],dest/'model.pt');assert C.sha(dest/'model.pt')==result['checkpoint_sha256']
        originals=[]
        for record in S.records(parent,slot):
            originals.append(C.read(record));att=record.parent;out=dest/'attempts'/att.name
            # All selected-attempt JSON and essential prior interrupted-attempt
            # records/logs; intermediate unselected tensor checkpoints stay local.
            files=sorted(att.rglob('*.json')) if att==original.parent else [p for p in att.glob('*.json')]
            for p in files:D.copy(p,out/p.relative_to(att))
            log=parent/'logs'/sid/(att.name+'.log')
            if log.exists():D.copy(log,out/'stdout.log')
        for name in ('SOURCE.json','CHANGES.diff'):D.copy(Path(slot['source'])/name,dest/name)
        for name in ('RULE.json','APPROVAL.json'):D.copy(HERE/name,dest/name)
        C.write(dest/'auxiliary_assessment.json',{'utc':C.utc(),**decision,
            'original_result_sha256':C.sha(original),'model_sha256':result['checkpoint_sha256']})
        info=metadata(slot,result,originals,decision,original,rule,approval)
        info['training_settings']={name:C.read(original.parent/name) for name in ('plan.json','jobs.json') if (original.parent/name).exists()}
        C.write(dest/'info.json',info)
        manifest=[{'path':str(p.relative_to(payload)),'sha256':C.sha(p),'family':slot['family'],
            'variant':slot['variant'],'seed id':slot['seed_id'],'target':slot['target'],'status':'VALID'} for p in sorted(dest.rglob('*')) if p.is_file()]
        D.manifest(dest/'MANIFEST.csv',manifest);D.seal(root,payload,'slot',sid)
        rows.append({'slot_id':sid,'seed_id':slot['seed_id'],'variant':slot['variant'],
            'original_attempt':result['attempt'],'checkpoint_sha256':result['checkpoint_sha256'],
            'original_result_sha256':C.sha(original),'original_status':'INVALID','status':decision['status'],
            'auxiliary_only':True,'rule_id':rule['id'],'metrics':decision['metrics'],
            'required_bits':decision['required_bits'],'delivery_path':str(D.slot_path(slot)),
            'original_selected_checkpoint':result['checkpoint'],'lineage_group':result.get('lineage_group')})
    plan={'utc':C.utc(),'run_id':run.name,'remote':campaign['remote'].split(':',1)[0]+':P6_tiny_q4_floor50',
        'drive_root_folder_id':campaign['drive_root_folder_id'],'rule':rule,'approved':True,
        'source_run':str(parent),'slots':rows,'new_training_runs':0,'new_model_inference_runs':0}
    C.write(run/'plan.json',plan)
    accepted={'utc':C.utc(),'rule':rule,'user_approval':approval,'auxiliary_only':True,'new_training_runs':0,
        'model_count':len(rows),'models':rows,'drive_root':'CCB/P6_tiny_q4_floor50','receiver_adapter':'scripts/ingest_p6_tiny_q4_floor50.py'}
    C.write(run/'ACCEPTED.json',accepted);C.write(HERE/'ACCEPTED.json',accepted)
    root=run/'delivery/registration_floor50_v1';dest=root/'payload/_registration'/run.name
    for name in ('REQUEST.md','prediction.md','RULE.json','APPROVAL.json','ACCEPTED.json','MAIN_HANDOFF.md','LOG.md'):
        D.copy(HERE/name,dest/name)
    for p in HERE.glob('*.py'):D.copy(p,dest/'controller'/p.name)
    D.copy(C.REPO/'scripts/ingest_p6_tiny_q4_floor50.py',dest/'receiver/ingest_p6_tiny_q4_floor50.py')
    for name in ('BEFORE.json','plan.json','TESTS.json'):D.copy(run/name,dest/name)
    D.seal(root,root/'payload','registration',root.name)
    verify_originals(run)
    C.event('Packaged four unchanged selected checkpoints under the user-approved auxiliary Q4>=50% rule; original55% results INVALID, no new training/inference. All original START/result/model hashes preserved.')
    C.commit('Record four auxiliary Tiny Q4 admissions and provenance',[HERE/'ACCEPTED.json',HERE/'LOG.md'])


def transfer(run):
    plan=C.read(run/'plan.json');roots=sorted(p.parent for p in (run/'delivery').glob('*/READY.json'))
    roots.sort(key=lambda p:(not p.name.startswith('registration'),p.name))
    for root in roots:
        if (root/'REMOTE_VERIFIED.json').exists():continue
        D.transfer(root,plan)
        assert (root/'REMOTE_VERIFIED.json').exists(),'upload failed; raw operation logs preserved'
    root=run/'delivery/group_RTQ4'
    if not (root/'READY.json').exists():
        rows=[]
        for s in plan['slots']:
            p=run/'delivery'/s['slot_id']/'payload'/s['delivery_path']/'MANIFEST.csv'
            with p.open() as f:rows.extend(csv.DictReader(f))
        D.manifest(root/'payload/RTQ4/MANIFEST.csv',rows)
        C.write(root/'payload/_status'/run.name/'complete.json',{'utc':C.utc(),'model_count':4,
            'all_models_remote_verified':True,'auxiliary_only':True,'rule_id':plan['rule']['id'],'original55_counts_unchanged':True})
        D.seal(root,root/'payload','group','group_RTQ4')
    if not (root/'REMOTE_VERIFIED.json').exists():D.transfer(root,plan)
    assert (root/'REMOTE_VERIFIED.json').exists()
    verify_originals(run)
    C.write(run/'DELIVERY_COMPLETE.json',{'utc':C.utc(),'models':4,'auxiliary_only':True,'remote':plan['remote'],
        'verification':'immutable checksum copy and one-way download comparison','new_training':False})
    C.event('All four auxiliary model payloads, registration and RTQ4 group manifest remotely verified; original55% model/results unchanged.')
    C.commit('Complete user-approved Tiny Q4 auxiliary delivery',[HERE/'LOG.md'])


def close_retries(run):
    assert (run/'DELIVERY_COMPLETE.json').exists()
    before=verify_originals(run);parent=Path(before['parent_run']);accepted=C.read(run/'ACCEPTED.json')
    assert C.read(parent/'STOP')['owner']=='TINY_Q4_FLOOR50_20261223'
    for s in accepted['models']:
        sid=s['slot_id'];path=parent/'slot_status'/f'{sid}.json'
        assert not path.exists()
        C.write(path,{'utc':C.utc(),'slot_id':sid,'status':'SKIPPED_USER_AUX_Q4_FLOOR50',
            'attempts_completed':2,'valid':False,'checkpoint':None,'attempt':None,'model_partition':'final_evaluation',
            'reason_detail':'User approved reusing unchanged attempt2 under a separate Q4>=50% auxiliary rule; do not repeat training or count as original55% VALID.',
            'auxiliary_status':s['status'],'auxiliary_run':str(run),'auxiliary_checkpoint_sha256':s['checkpoint_sha256'],
            'approval_sha256':C.sha(HERE/'APPROVAL.json'),'accepted_ledger_sha256':C.sha(run/'ACCEPTED.json')})
    C.write(run/'RETRIES_CLOSED.json',{'utc':C.utc(),'slots':[s['slot_id'] for s in accepted['models']],
        'original_status':'INVALID','auxiliary_only':True,'other_active_workers_preserved':True})
    (parent/'STOP').unlink()
    C.event('After verified delivery, closed the four redundant retry queues with SKIPPED_USER_AUX_Q4_FLOOR50. Original result statuses and main55% counts unchanged. Released owned admission hold; other training continues.')
    C.commit('Close redundant Tiny retries after verified auxiliary delivery',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['package','transfer','close_retries']);p.add_argument('--run',required=True);a=p.parse_args()
    try:globals()[a.action](Path(a.run).resolve())
    except BaseException as e:
        C.event(f'{a.action} failed: {e!r}; preserving original records and operation artifacts.')
        C.commit('Record auxiliary delivery operation failure',[HERE/'LOG.md']);raise
