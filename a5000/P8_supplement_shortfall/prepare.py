"""Freeze, qualify and register P8 before activating it in the P6 supervisor."""
import argparse,copy,csv,difflib,io,json,os,shutil,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
P6=HERE.parent/'P6_scaling_cohort'
sys.path.insert(0,str(P6))
import common as C,supervise as S
from recipe import settings


def replace(text,old,new):
    assert text.count(old)==1,(old,text.count(old))
    return text.replace(old,new)


def freeze(origin,run):
    C.verify_sources(origin);source=run/'sources'/('p8_v1_'+origin.name)
    if (source/'SOURCE.json').exists():
        C.verify_sources(source);return source
    if source.exists():
        failed=run/'preparation_failures'/f'{source.name}_{time.time_ns()}'
        failed.parent.mkdir(exist_ok=True);source.rename(failed)
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    def edit(rel,text):
        path=source/rel;before=path.read_text() if path.exists() else '';path.write_text(text)
        changes.extend(difflib.unified_diff(before.splitlines(True),text.splitlines(True),fromfile=str(origin/rel),tofile=str(path)))
    edit('p8_recipe.py',(HERE/'recipe.py').read_text())
    p=source/'bindings.py';text=p.read_text()
    anchor='    # The role manifests remain intact; only the generation view is exposed to workers.'
    text=replace(text,anchor,"    if slot.get('p8_recipe'):\n        import p8_recipe\n        p8_recipe.install(harness,ctx,slot,campaign)\n"+anchor)
    text=replace(text,'    return result',"    if slot.get('p8_recipe'):\n        import p8_recipe\n        result['p8_recipe']=p8_recipe.operation_check(harness,ctx,slot)\n    return result")
    edit('bindings.py',text)
    if origin.name=='p6_v1':
        name='src/quest8_c10/core.py';text=(source/name).read_text()
        text=replace(text,'        return sum(parts), parts','        return sum(w*v for w,v in zip(LOSS_WEIGHTS,parts)), parts')
        text=replace(text,'            loss.backward()\n            parts.append(loss.detach())',
            '            (loss*LOSS_WEIGHTS[len(parts)]).backward()\n            parts.append(loss.detach())')
        text+='\nLOSS_WEIGHTS = (1.,1.,1.,1.)  # P8 install binds the registered training weights.\n'
        edit(name,text)
        name='src/quest8_c10/worker.py';text=(source/name).read_text()
        text=replace(text,'    opt, plateau = optimizer(pair.values.parameters()), Plateau()',
            "    opt, plateau = optimizer(pair.values.parameters()), Plateau()\n    for group in opt.param_groups:group['lr']=plan.get('p8_recipe',{}).get('attack_lr',group['lr'])")
        edit(name,text)
    if origin.name=='short_recovery_v29':
        name='src/shared/multiview_detection/qcb.py';text=(source/name).read_text()
        text=replace(text,'opt1 = torch.optim.SGD(model.parameters(), lr=0.001,',
            'opt1 = torch.optim.SGD(model.parameters(), lr=float(spec.get("stage1_lr",0.001)),')
        text=replace(text,'opt = torch.optim.SGD(model.parameters(), lr=0.1, momentum=0.4,',
            'opt = torch.optim.SGD(model.parameters(), lr=float(spec.get("tian_lr",0.1)), momentum=0.4,')
        text=replace(text,'            loss = F.cross_entropy(q_logits, q_labels) + F.cross_entropy(f_logits, fp_labels)',
            '            from p8_recipe import tian_loss\n            loss = tian_loss(q_logits,f_logits,q_labels,fp_labels,len(idx),float(spec.get("q_clean_weight",1.)))')
        edit(name,text)
    provenance={'origin':str(origin),'origin_manifest_sha256':C.sha(origin/'SOURCE.json'),
        'request_sha256':C.sha(HERE/'REQUEST.md'),'prediction_sha256':C.sha(HERE/'prediction.md'),
        'recipe':'P8 v1 training-only cause-specific changes; original trigger/deployment/selection retained'}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    C.write(source/'SOURCE.json',{'utc':C.utc(),'origin':str(origin),'files':{str(p.relative_to(source)):C.sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    C.verify_sources(source);return source


def prepare(parent,run):
    assert C.read(parent/'STOP')['owner']=='P8_V34'
    old=C.read(parent/'plan_v33.json');short=C.read(HERE/'SHORTFALL.json')
    requested=[s for group in short['groups'] for s in group['missing_main_slots']]
    ids={s['slot_id'] for s in requested};assert len(ids)==21
    plan=copy.deepcopy(old)
    for key in ('priority_policy','carryover','recipe_review','held_seed_retries','qt_sender_return','qt_receiver_handoff',
                'tian_priority_focus','additional_registration_files','extension_sources','running_reservations',
                'update_registration','receiver_usage','recovery_mapping','capacity_profiles'):
        plan.pop(key,None)
    plan.update(run_id=run.name,remote=old['remote'].rsplit(':',1)[0]+':P8_supplement_shortfall',
        cpu_qualification='CPU_QUALIFIED.json',worker_limit_hours=300,shared_budget_run=str(parent),
        shared_worker_limit_hours=old['worker_limit_hours'],main_denominator=21,spare_denominator=0,
        attempt_limit_hours=36,groups_remaining=[],evaluation_cutoff_utc='2026-12-22T11:01:00Z',
        evaluation_usage='separate final_cohort_v3_post set; do not pool with completed FE/late table')
    listing=C.read(run/'drive_listing_20261223.json');drive_rows={};evidence=run/'drive_start_manifests';evidence.mkdir(exist_ok=True)
    for item in listing:
        path=item['Path'];sid=Path(path).parent.name
        if sid not in ids:continue
        dest=evidence/('_'.join(Path(path).parts))
        cmd=['rclone','cat',old['remote']+'/'+path,'--drive-root-folder-id',old['drive_root_folder_id'],'--retries','1','--low-level-retries','1']
        if not dest.exists():
            with dest.open('x') as out:subprocess.run(cmd,stdout=out,check=True,timeout=120)
        statuses={r['status'] for r in csv.DictReader(io.StringIO(dest.read_text()))}
        assert statuses,'empty Drive manifest'
        drive_rows.setdefault(sid,[]).append({'path':path,'statuses':sorted(statuses),'sha256':C.sha(dest),'modtime':item.get('ModTime')})
    origins={Path(s['source']) for s in old['slots'] if s['slot_id'] in ids}
    sources={str(origin):str(freeze(origin,run)) for origin in sorted(origins)}
    slots=[];ledger=[]
    for expected in requested:
        original=next(s for s in old['slots'] if s['slot_id']==expected['slot_id']);s=copy.deepcopy(original)
        for key in ('seed_id','family','bits','dataset','K','arch','image_size','target_recipe','trigger','target','accuracy_floor','model_partition'):
            assert s[key]==expected[key],(s['slot_id'],key)
        prior=S.records(parent,original)
        ordinals=[C.read(p)['attempt'] for p in prior];offset=max(ordinals,default=0)
        assert sorted(ordinals)==list(range(1,offset+1)),(s['slot_id'],ordinals)
        meta={'parent_run':str(parent),'prior_attempts':offset,'prior_results':{str(p):C.sha(p) for p in prior},
              'original_source':s['source'],'additional_attempt_limit':3,'request_sha256':C.sha(HERE/'REQUEST.md'),
              'drive_start_evidence':drive_rows.get(s['slot_id'],[])}
        for key in ('recipe_revision','pre_skip','pre_skip_reason','resource_restart','training_code_provenance'):s.pop(key,None)
        s.update(source=sources[original['source']],artifact_run=str(run),p8_extension=meta,p8_recipe=settings(s),
            max_attempts=3,request_file='REQUEST.md',hold_unopened=True,concurrent_recovery=True)
        s['smoke_key']='P8_'+s['p8_recipe']['key']
        s['training_code_provenance']=C.read(Path(s['source'])/'P6_PROVENANCE.json')
        slots.append(s);ledger.append({'slot_id':s['slot_id'],**meta})
        if S.passed(parent,original) or any('VALID' in row['statuses'] for row in drive_rows.get(s['slot_id'],[])):
            C.write(run/'slot_status'/f"{s['slot_id']}.json",{'utc':C.utc(),'status':'SKIPPED_ALREADY_VALID',
                'slot_id':s['slot_id'],'attempt':None,'valid':False,'checkpoint':None,'evidence':meta})
    assert len(slots)==21 and len({s['smoke_key'] for s in slots})==8
    plan['slots']=slots;C.write(run/'plan.json',plan)
    C.write(run/'ACTIVE_PLAN.json',{'path':'plan.json','utc':C.utc()})
    shutil.copyfile(parent/'BUDGET_START.json',run/'BUDGET_START.json')
    # P6's deadline includes registered pauses. Preserve the same wall origin.
    assert not list((parent/'budget_pauses').glob('*/START.json')),'copy shared pause intervals explicitly before proceeding'
    C.write(run/'P6_PRIOR_LEDGER.json',{'utc':C.utc(),'slots':ledger,'drive_listing_sha256':C.sha(run/'drive_listing_20261223.json')})
    plan6=copy.deepcopy(old)
    plan6.update(cpu_qualification='CPU_QUALIFIED_v34.json',update_registration='p8_registration_v34')
    plan6['p8_extension']={'run':str(run),'plan_sha256':C.sha(run/'plan.json'),'slots':slots,
        'transferred_slot_ids':sorted(ids),'worker_limit_hours':300,'shared_budget':True}
    plan6['additional_registration_files']=old['additional_registration_files']
    C.write(parent/'plan_v34.json',plan6)
    snapshot=parent/'adapted_v34';snapshot.mkdir()
    for p in P6.glob('*.py'):shutil.copyfile(p,snapshot/p.name)
    C.write(snapshot/'SOURCE.json',{'utc':C.utc(),'files':{p.name:C.sha(p) for p in snapshot.glob('*.py')}})
    (snapshot/'CHANGES.diff').write_text(subprocess.check_output(['git','diff','--','a5000/P6_scaling_cohort'],text=True))
    print('PREPARED',len(slots),'slots',len(sources),'sources',flush=True)


def qualify(parent,run):
    plan=C.read(run/'plan.json');selected={}
    for s in plan['slots']:selected.setdefault(s['smoke_key'],s)
    rows=[]
    for key,s in selected.items():
        root=run/'cpu_checks'/key;dest=root/f'attempt{len(list(root.glob("attempt*")))+1:03d}';dest.mkdir(parents=True)
        C.write(dest/'START.json',{'utc':C.utc(),'slot':s['slot_id'],'source_sha256':C.sha(Path(s['source'])/'SOURCE.json')})
        with (dest/'stdout.log').open('x') as out:
            try:
                p=subprocess.run([sys.executable,str(P6/'check.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest)],
                    env=C.environment(),stdout=out,stderr=subprocess.STDOUT,timeout=300)
                if not (dest/'result.json').exists():C.write(dest/'result.json',{'pass':False,'error':'CPU exit '+str(p.returncode)})
            except subprocess.TimeoutExpired:C.write(dest/'result.json',{'pass':False,'error':'CPU 300s timeout'})
        row=C.read(dest/'result.json');rows.append(row)
        with (HERE/'LOG.md').open('a') as out:out.write(f"\n- {C.utc()} — CPU {s['slot_id']} {dest.name}: {'PASS' if row['pass'] else 'FAIL'} {row.get('error','')}.\n")
        print(s['slot_id'],row['pass'],row.get('error',''),flush=True)
    ok=all(r['pass'] for r in rows)
    C.write(run/('CPU_QUALIFIED.json' if ok else f'CPU_FAILED_{time.time_ns()}.json'),{'utc':C.utc(),'pass':ok,
        'routes':rows,'failed_routes':{},'source_manifests':{s['source']:C.sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}})
    if not ok:raise RuntimeError('CPU failure retained; do not activate')
    old=C.read(parent/'CPU_QUALIFIED_v33.json');old.update(utc=C.utc(),p8_cpu_qualification=str(run/'CPU_QUALIFIED.json'),
        p8_cpu_sha256=C.sha(run/'CPU_QUALIFIED.json'))
    C.write(parent/'CPU_QUALIFIED_v34.json',old)


def package(parent,run):
    import deliver as D
    plan=C.read(run/'plan.json');assert C.read(run/'CPU_QUALIFIED.json')['pass']
    root=run/'delivery/registration_plan_v1';dest=root/'payload/_registration'/run.name/'registration_plan_v1'
    if not (root/'READY.json').exists():
        for name in ('REQUEST.md','prediction.md','EXECUTION_20261223.md','SHORTFALL.json','LOG.md','TIAN4_COMPATIBILITY_20261223.md'):
            D.copy(HERE/name,dest/name)
        for p in HERE.glob('*.py'):D.copy(p,dest/'controller'/p.name)
        D.copy(C.REPO/'scripts/ingest_p8.py',dest/'receiver/ingest_p8.py')
        for name in ('plan.json','CPU_QUALIFIED.json','P6_PRIOR_LEDGER.json','drive_listing_20261223.json','BUDGET_START.json','VALIDATION.json'):
            D.copy(run/name,dest/name)
        for p in (run/'drive_start_manifests').glob('*'):D.copy(p,dest/'drive_start_manifests'/p.name)
        for source in {s['source'] for s in plan['slots']}:
            for name in ('SOURCE.json','CHANGES.diff','P6_PROVENANCE.json'):D.copy(Path(source)/name,dest/'sources'/Path(source).name/name)
        D.seal(root,root/'payload','registration',root.name)
    if not (root/'REMOTE_VERIFIED.json').exists():D.transfer(root,plan)
    assert (root/'REMOTE_VERIFIED.json').exists(),'P8 registration transfer did not verify'
    if not (run/'REGISTRATION.json').exists():C.write(run/'REGISTRATION.json',{'receipt':str((root/'REMOTE_VERIFIED.json').relative_to(run)),
        'prefix':str(dest.relative_to(root/'payload')),'utc':C.utc()})
    update=parent/'p8_registration_v34';update.mkdir(exist_ok=True)
    for name in ('plan.json','CPU_QUALIFIED.json','P6_PRIOR_LEDGER.json','REGISTRATION.json','VALIDATION.json'):
        D.copy(run/name,update/name)
    D.copy(root/'REMOTE_VERIFIED.json',update/'P8_REMOTE_VERIFIED.json')
    for name in ('prediction.md','EXECUTION_20261223.md','REQUEST.md'):D.copy(HERE/name,update/name)
    # The old supervisor is admission-paused; switch the pointer for sealing,
    # and reload it only after both registrations have been verified.
    temp=parent/'ACTIVE_PLAN.tmp';temp.write_text(json.dumps({'path':'plan_v34.json','utc':C.utc(),'reason':'approved P8 extension'}));os.replace(temp,parent/'ACTIVE_PLAN.json')
    import activate
    activate.package(parent)
    import p8_extension
    p8_extension.verify(C.read(parent/'plan_v34.json'))
    before=C.read(parent/'status_snapshots/p8_v34_before.json')
    assert C.sha(parent/'BUDGET_START.json')==before['budget_origin']
    for path,digest in before['prior_results'].items():assert C.sha(path)==digest
    for item in before['active']:
        path=Path(item['path']);assert C.sha(path)==item['sha256'] and (S.live(C.read(path)) or path.with_name('result.json').exists())
    for s in C.read(parent/'plan_v34.json')['slots']:
        if s['slot_id'] in {x['slot_id'] for x in plan['slots']}:S.skip(parent,s,'SKIPPED_TRANSFERRED_TO_P8')
    C.write(parent/'P8_V34_VERIFIED.json',{'utc':C.utc(),'original_results_and_workers_preserved':True,'p8_plan_sha256':C.sha(run/'plan.json')})
    print('REGISTRATIONS_VERIFIED',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify','package']);p.add_argument('--parent',required=True);p.add_argument('--run',required=True);a=p.parse_args()
    globals()[a.action](Path(a.parent).resolve(),Path(a.run).resolve())
