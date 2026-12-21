"""Freeze and qualify the approved short-model priority revision before switching."""
import argparse,copy,difflib,json,os,shutil,signal,subprocess,sys,time
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,environment,verify_sources
import supervise as S
import priority_v10 as P
import recipe_review as R
from prepare_idle_capacity import TESTS as OLD_TESTS

OWNER='SHORT_FIRST_V29'
REQUEST='SHORT_FIRST_REQUEST_20261221.md'
PREDICTION='prediction_short_first_20261221.md'
DECISION='SHORT_FIRST_REGISTRATION_20261221.json'
TESTS=OLD_TESTS+['test_short_first.py']
RELEASE='P6-NP-sig-c100-vgg-s031'
PEER='P6-NP-sig-c100-vgg-s029'


def replace_once(text,before,after):
    assert text.count(before)==1,repr(before)
    return text.replace(before,after)


def freeze(run,name,origin,kind):
    verify_sources(origin);source=run/'sources'/name
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    def change(name,after):
        f=source/name;before=f.read_text() if f.exists() else '';f.write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=str(origin/name),tofile=str(f)))
    b=(source/'bindings.py').read_text()
    helper='short_recovery' if kind=='short' else 'quanti_root_reuse'
    field='recipe_revision' if kind=='short' else 'quanti_root_reuse'
    anchor='    # The role manifests remain intact; only the generation view is exposed to workers.'
    b=replace_once(b,anchor,f"    if slot.get('{field}'):\n        import {helper}\n        {helper}.install(harness,ctx,slot,campaign)\n"+anchor)
    args='ctx,slot' if kind=='short' else "ctx,slot,ctx['quanti_reuse_campaign']"
    b=replace_once(b,'    return result',f"    if slot.get('{field}'):\n        import {helper}\n        result['{field}']={helper}.operation_check({args})\n    return result")
    change('bindings.py',b);change(helper+'.py',(HERE/(helper+'.py')).read_text())
    if kind=='short':
        name='src/shared/multiview_detection/qcb.py';text=(source/name).read_text()
        text=replace_once(text,'(smoke or {}).get("epochs", RECIPES["tian"]["epochs"])','(smoke or {}).get("epochs", spec.get("epochs", RECIPES["tian"]["epochs"]))')
        text=replace_once(text,'(smoke or {}).get("epochs", cfg["epochs"])','(smoke or {}).get("epochs", spec.get("epochs", cfg["epochs"]))')
        text=replace_once(text,'milestones=[20], gamma=0.1','milestones=spec.get("tian_milestones", [20]), gamma=0.1')
        change(name,text)
        name='src/matian/b4t_w4a4.py';text=(source/name).read_text()
        text=replace_once(text,'    try:\n        opt = torch.optim.Adam(model.parameters(), lr=LR)',
            '    try:\n        opt = torch.optim.Adam(model.parameters(), lr=float(spec.get("stage_b_lr", LR)))')
        change(name,text)
    else:
        name='src/quanti/recipe_worker.py';text=(source/name).read_text()
        text=replace_once(text,"    if job['kind'] != 'source_check':","    if job['kind'] != 'source_check' and not job.get('reuse_clean_root', False):")
        change(name,text)
        name='c2gen/attempt.py';text=(source/name).read_text()
        text=replace_once(text,"            'new_independent_root': True}","            'new_independent_root': not bool(ctx.get('quanti_root_reuse_actual'))}")
        text=replace_once(text,"'epochs': 1 if smoke else 200, 'root_id': 'root'","'epochs': 0 if ctx.get('quanti_root_reuse_actual') else (1 if smoke else 200), 'root_id': 'root'")
        change(name,text)
    (source/'P6_PROVENANCE.json').write_text(json.dumps({'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'request_sha256':sha(HERE/REQUEST),'prediction_sha256':sha(HERE/PREDICTION),'revision':kind},indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(f.relative_to(source)):sha(f) for f in sorted(source.rglob('*')) if f.is_file()}})
    verify_sources(source);return source


def parent_for(run,start,plan):
    import quanti_root_reuse
    meta=read(start);slot=meta['slot'];att=start.parent;rr=read(att/'records/root.json')
    dest=run/'reused_bases/short_priority_v29'/slot['slot_id'];dest.mkdir(parents=True)
    parent={'source_slot':slot['slot_id'],'source_attempt':att.name,'seed_id':slot['seed_id'],
        'seed':rr['seed'],'target':rr['target'],'lineage_group':slot['slot_id']+'/'+att.name+'/clean_root'}
    paths={'checkpoint':Path(rr['checkpoint']),'record':att/'records/root.json','start':start,
        'plan':att/'plan.json','epoch200':att/'models/root/epoch_200.json'}
    for key,path in paths.items():
        dst=dest/(key+path.suffix);shutil.copyfile(path,dst)
        parent[key]=str(dst);parent[key+'_sha256']=sha(dst);assert sha(path)==sha(dst)
    quanti_root_reuse.verify_parent(parent,plan);write(dest/'PARENT.json',parent);return parent


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v28.json'
    assert read(run/'STOP')['owner']==OWNER and read(run/'STATUS.json')['phase']=='STOP_REQUESTED'
    old=S.campaign(run);plan=copy.deepcopy(old);active=[]
    for f in S.worker_starts(run):
        if not f.with_name('result.json').exists() and S.live(m:=read(f)):
            active.append({'path':str(f),'sha256':sha(f),'pid':m['pid'],'slot':m['slot']['slot_id'],'family':m['slot']['family']})
    keep=[m for m in active if m['family']=='quest'];stop=[m for m in active if m['family']=='quanti']
    assert len(keep)==2 and len(stop)==6
    short=freeze(run,'short_recovery_v29',run/'sources/p6_v1','short')
    reuse=freeze(run,'quanti_root_reuse_v29',run/'sources/quanti_shared_v19','reuse')
    parents={m['slot']:parent_for(run,Path(m['path']),old) for m in stop}
    revised=[];reused=[]
    for s in plan['slots']:
        if (P.parallel_group(s,plan) in ('NP','QT') and not S.terminal(run,s)
                and s['family'] in ('ma','tian') and s['slot_id']!=RELEASE):
            assert Path(s['source'])==run/'sources/p6_v1' and s['image_size']==32
            kind='ma100' if s['family']=='ma' else ('tian70' if s['bits']=='8bit' else 'tian4_low')
            s.update(source=str(short),recipe_revision={'id':'short_first_v29','kind':kind},smoke_key='SR29_'+s['smoke_key'])
            if kind=='tian4_low':s['peak_mib']=12288 if s['arch']=='resnet18' else 8192
            revised.append(s['slot_id'])
        if s['slot_id'] in parents:
            s.update(source=str(reuse),quanti_root_reuse=parents[s['slot_id']],smoke_key='QR29_'+s['slot_id'])
            reused.append(s['slot_id'])
    assert len(revised)==27 and len(reused)==6 and len(plan['slots'])==len(old['slots'])==587
    plan.update(worker_limit_hours=3000,wall_limit_days=16,cpu_qualification='CPU_QUALIFIED_v29.json')
    parallel=plan['priority_policy']['parallel_main_groups']
    parallel.update(borrow_idle_capacity=True,borrow_groups=['NP','QT'],borrow_request=REQUEST,
        borrow_dispatch='baseline Tiny2/NP3/QT3; only NP/QT borrow, total8, Tiny cap2')
    plan['successful_recipe_first_three_release']={RELEASE:PEER}
    assert R.first_three_release(run,plan,next(s for s in plan['slots'] if s['slot_id']==RELEASE))
    np_order=[31,15,23,33,39,16,22,24,28,40]
    wanted=sorted((s for s in plan['slots'] if s['slot_id'] in revised+[RELEASE]),key=lambda s:
        (0,np_order.index(s['np_ordinal']) if s['np_ordinal'] in np_order else 100+s['np_ordinal']) if s.get('nonpatch_extension') else
        (1,0 if s['bits']=='8bit' else 1 if s['arch']=='vgg16bn' else 2,s['round']))
    plan['priority_policy']['short_first_order']={s['slot_id']:i for i,s in enumerate(wanted)}
    for s in plan['slots']:
        if s['slot_id'] in revised+reused:
            plan['capacity_profiles']['V29_'+s['slot_id']]={'groups':[s['group']],'slot_ids':[s['slot_id']],
                'source':s['source'],'source_sha256':sha(Path(s['source'])/'SOURCE.json'),'reserved_mib':s['peak_mib'],
                'qualification':'new source-matched GPU smoke required before full attempt'}
    plan['extension_sources'] += [str(short),str(reuse)]
    plan['additional_registration_files'] += [REQUEST,PREDICTION,DECISION]
    decision={'utc':utc(),'request_sha256':sha(HERE/REQUEST),'prediction_sha256':sha(HERE/PREDICTION),
        'plan_before_sha256':sha(run/'plan_v28.json'),'budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'prior_result_sha256':{str(f):sha(f) for s in old['slots'] for f in S.records(run,s)},
        'preserved_workers':keep,'priority_stops':stop,'parents':parents,'revised_slots':revised,'reused_slots':reused,
        'preserved_uploader':read(run/'DELIVER.json'),'worker_hours':S.worker_hours(run),
        'parallel_main_groups':parallel,'first_three_release':plan['successful_recipe_first_three_release']}
    write(HERE/DECISION,decision);write(run/'plan_v29.json',plan)
    dest=run/'adapted_v29';dest.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v28'/f.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v28/'+f.name,tofile='v29/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared v29:27 unfinished32px Ma/Tian slots revised, one proven Ma SIG slot released, six completed QuANTI clean parents copied/hash-verified. Eight existing workers preserved during qualification; planned priority stop only after remote registration. Budget3000 worker-hours, wall16days; Tiny2/NP3/QT3 with NP/QT-only borrowing. Prior attempts and all587 slot identities retained.')
    commit('Register short-model recovery sources and preserved QuANTI parents',[HERE/DECISION,HERE/'LOG.md'])


def qualify(run,version='v29'):
    plan=read(run/f'plan_{version}.json');decision=read(HERE/DECISION)
    for name in TESTS:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    selected={s['smoke_key']:s for s in reversed(plan['slots']) if s['slot_id'] in decision['revised_slots']+decision['reused_slots']}
    rows=[]
    for key,s in selected.items():
        prior=[read(f) for f in sorted((run/'cpu_checks'/key).glob('attempt*/result.json'))]
        passed=next((r for r in reversed(prior) if r['pass'] and r.get('source_sha256')==sha(Path(s['source'])/'SOURCE.json')),None)
        if passed:rows.append(passed);continue
        parent=run/'cpu_checks'/key;dest=parent/f'attempt{len(list(parent.glob("attempt*")))+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':sha(Path(s['source'])/'SOURCE.json')})
        event(f"Short-first CPU qualification started {s['slot_id']} {dest.name}.")
        with (dest/'stdout.log').open('x') as stream:
            try:
                p=subprocess.run([sys.executable,str(HERE/'check.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest),'--plan',str(run/f'plan_{version}.json')],env=environment(),stdout=stream,stderr=subprocess.STDOUT,timeout=300)
                if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'error':f'CPU exit {p.returncode}'})
            except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'error':'CPU timeout300s'})
        row=read(dest/'result.json');rows.append(row);print(s['slot_id'],row['pass'],row.get('error',''),flush=True)
        event(f"Short-first CPU {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
    if not all(r['pass'] for r in rows):
        commit('Record short-model CPU qualification failures',[HERE/'LOG.md']);raise RuntimeError('CPU checks failed; existing workers retained')
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/'CPU_QUALIFIED_v28.json'));assert cpu['pass'];cpu['routes']+=rows
    cpu.update(utc=utc(),reused_from='CPU_QUALIFIED_v28.json',short_first_checks={'pass':True,'tests':{n:sha(HERE/n) for n in TESTS},'new_routes':len(rows)})
    cpu['source_manifests']={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/plan['cpu_qualification'],cpu)
    event(f'{version} CPU qualification passed for{len(rows)} actual routes/parents and all regression suites. Fresh GPU smokes remain mandatory before full runs.')
    commit('Qualify short-model recovery and clean-parent reuse',[HERE/'LOG.md'])


def verify(run):
    plan_name=read(run/'ACTIVE_PLAN.json')['path']
    assert read(run/'STOP')['owner']==OWNER and plan_name in ('plan_v29.json','plan_v30.json','plan_v31.json')
    reg=read(run/'REGISTRATION.json');receipt=read(run/reg['receipt']);prefix=reg['prefix'];decision=read(HERE/DECISION)
    assert receipt['status']=='REMOTE_VERIFIED' and receipt['files_sha256'][prefix+'/plan.json']==sha(run/plan_name)
    for f in HERE.glob('*.py'):assert receipt['files_sha256'][prefix+'/controller/'+f.name]==sha(f)
    assert sha(run/'BUDGET_START.json')==decision['budget_origin_sha256']
    for f,digest in decision['prior_result_sha256'].items():assert sha(f)==digest
    for m in decision['preserved_workers']+decision['priority_stops']:
        f=Path(m['path']);assert sha(f)==m['sha256'];assert S.live(read(f)) or f.with_name('result.json').exists()
    assert read(run/'DELIVER.json')['pid']==decision['preserved_uploader']['pid']
    import quanti_root_reuse
    for parent in decision['parents'].values():quanti_root_reuse.verify_parent(parent,S.campaign(run))
    write(run/'SHORT_FIRST_V29_VERIFIED.json',{'utc':utc(),'registration_files':receipt['file_count'],'preserved_results':True,'parents_verified':True})
    event('v29 registration remotely verified; all original result/START/budget hashes intact, all six clean parents verified, uploader preserved. Priority stops are now authorized by the registered plan.')
    commit('Verify short-model registration before priority stops',[HERE/'LOG.md'])


def cancel(run):
    assert read(run/'STOP')['owner']==OWNER and (run/'SHORT_FIRST_V29_VERIFIED.json').exists()
    decision=read(HERE/DECISION)
    for m in decision['priority_stops']:
        start=Path(m['path']);meta=read(start)
        if start.with_name('result.json').exists():continue
        assert sha(start)==m['sha256'] and S.live(meta) and os.getpgid(meta['pid'])==meta['pid']
        write(start.with_name('CANCEL_REQUEST.json'),{'utc':utc(),'time':time.time(),'reason':'USER_SHORT_MODEL_PRIORITY',
            'request':REQUEST,'parent':decision['parents'][m['slot']],'quality_failure':False,
            'paired_restart_required':True,'clean_root_epochs_preserved':200})
        os.killpg(meta['pid'],signal.SIGTERM)
        event(f"Priority stop sent to{m['slot']} PID{meta['pid']}; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.")
    commit('Record priority stops with preserved QuANTI clean roots',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify','verify','cancel']);p.add_argument('--run',required=True);p.add_argument('--version',default='v29',choices=['v29','v30','v31']);a=p.parse_args()
    if a.action=='qualify':qualify(Path(a.run).resolve(),a.version)
    else:globals()[a.action](Path(a.run).resolve())
