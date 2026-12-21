"""Register GPU3 lightweight admission and same-slot QuEST4 parent reuse."""
import argparse,copy,difflib,json,os,shutil,signal,subprocess,sys,time
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,environment,verify_sources,seed
import supervise as S
from prepare_short_first import TESTS as PREVIOUS_TESTS,replace_once

OWNER='THREE_GPU_V32'
VERSION='v33'
DECISION='GPU3_LIGHT_REGISTRATION_20261221.json'
REQUESTS=['THREE_GPU_REQUEST_20261221.md','prediction_three_gpu_20261221.md',
    'GPU3_LIGHT_ADDENDUM_20261221.md','prediction_gpu3_light_20261221.md',DECISION]
TESTS=PREVIOUS_TESTS+['test_three_gpu.py']


def copy_parent(run,start,plan):
    import quest4_priority_reuse as Q
    meta=read(start);slot=meta['slot'];att=start.parent;root=att/'models/attack';selection=read(root/'base_selection.json');job=read(att/'jobs.json')[0]
    dest=run/'reused_bases/gpu3_light_v33'/slot['slot_id'];dest.mkdir(parents=True)
    parent={'source_slot':slot['slot_id'],'seed_id':slot['seed_id'],'source_attempt':meta['ordinal'],
        'seed':job['seed'],'target':job['target'],'selected_epoch':int(Path(selection['checkpoint']).stem.split('_')[-1]),
        'model_partition':slot['model_partition'],'validation':selection['validation'],
        'lineage_group':slot['slot_id']+'/attempt'+str(meta['ordinal'])+'/clean_base'}
    paths={'checkpoint':Path(selection['checkpoint']),'record':root/'base_selection.json','plan':att/'plan.json',
        'jobs':att/'jobs.json','start':start,'clean':root/'clean_base.pt','masks':root/'fisher_masks.pt','initial':root/'attack_initial_state.pt'}
    for key,path in paths.items():
        dst=dest/(key+path.suffix);shutil.copyfile(path,dst);parent[key]=str(dst);parent[key+'_sha256']=sha(dst);assert sha(path)==sha(dst)
    Q.verify_parent(parent,plan);write(dest/'PARENT.json',parent);return parent


def freeze(run):
    origin=run/'sources/p6_v1';source=run/'sources/quest4_priority_reuse_v33';verify_sources(origin)
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    def edit(name,text):
        f=source/name;before=f.read_text() if f.exists() else '';f.write_text(text)
        changes.extend(difflib.unified_diff(before.splitlines(True),text.splitlines(True),fromfile=str(origin/name),tofile=str(f)))
    edit('quest4_priority_reuse.py',(HERE/'quest4_priority_reuse.py').read_text())
    f=source/'bindings.py';text=f.read_text();anchor='    # The role manifests remain intact; only the generation view is exposed to workers.'
    text=replace_once(text,anchor,"    if slot.get('quest4_priority_parent'):\n        import quest4_priority_reuse\n        quest4_priority_reuse.install(harness,ctx,slot,campaign)\n"+anchor)
    text=replace_once(text,'    return result',"    if slot.get('quest4_priority_parent'):\n        import quest4_priority_reuse\n        result['priority_parent']=quest4_priority_reuse.operation_check(harness,ctx,slot)\n    return result")
    edit('bindings.py',text)
    name='src/quest4/recipe_worker.py';text=(source/name).read_text()
    text=replace_once(text,"    if any(k in job for k in ('reused_base', 'warm_base')):","    if 'reused_base' in job or ('warm_base' in job and not job.get('priority_root_reuse')):")
    text=replace_once(text,'    save(best, best_base_state)','    if best_base_state is not None:save(best, best_base_state)')
    edit(name,text)
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'request':'GPU3_LIGHT_ADDENDUM_20261221.md','prediction_sha256':sha(HERE/'prediction_gpu3_light_20261221.md'),
        'change':'explicit same-slot warm-base branch after resource interruption; avoid second save when clean loop is skipped',
        'attack_arithmetic_unchanged':True}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(f.relative_to(source)):sha(f) for f in sorted(source.rglob('*')) if f.is_file()}})
    verify_sources(source);return source


def prepare(run,stop_gpu0=False):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v31.json'
    assert read(run/'STOP')['owner']==OWNER and read(run/'STATUS.json')['phase']=='STOP_REQUESTED'
    assert read(run/'STOP_UPLOAD')['owner']==OWNER
    old=S.campaign(run);plan=copy.deepcopy(old);active=[]
    for f in S.worker_starts(run):
        if not f.with_name('result.json').exists() and S.live(m:=read(f)):
            active.append({'slot':m['slot']['slot_id'],'gpu':m['gpu'],'pid':m['pid'],'path':str(f),'sha256':sha(f),'family':m['slot']['family']})
    stops=[m for m in active if m['family']=='quest' and (m['gpu']=='3' or stop_gpu0)]
    assert len(stops)==(2 if stop_gpu0 else 1) and all('tiny-quest4-s' in m['slot'] for m in stops)
    preserved=[m for m in active if m not in stops]
    assert any(m['slot']=='P6-NP-wanet-c100-r18-s016' and m['gpu']=='3' for m in preserved)
    parents={m['slot']:copy_parent(run,Path(m['path']),old) for m in stops};source=freeze(run)
    for s in plan['slots']:
        if s['slot_id'] not in parents:continue
        m=next(m for m in stops if m['slot']==s['slot_id']);start=read(m['path'])
        s.update(source=str(source),quest4_priority_parent=parents[s['slot_id']],smoke_key='Q4PR33_'+s['slot_id'],
            resource_restart={'start':m['path'],'start_sha256':m['sha256'],'from_ordinal':start['ordinal'],
                'seed':seed(s['seed_id'],start['ordinal']),'target':s['target'],'reason':'USER_GPU3_RESERVATION',
                'quality_attempt_limit':s['max_attempts']})
        assert s['resource_restart']['seed']==parents[s['slot_id']]['seed']
    assert len(plan['slots'])==len(old['slots'])==587
    for a,b in zip(old['slots'],plan['slots']):
        for key in ('slot_id','seed_id','target','max_attempts'):assert a[key]==b[key]
        if a['slot_id'] not in parents:assert a==b
    plan.update(allowed_gpus=[0,1,2,3],per_gpu_worker_limits={'0':2,'1':2,'2':2,'3':1},total_worker_limit=7,
        light_gpu_rule={'gpu':3,'max_reserved_mib':5500,'image_size':32,'max_workers':1},
        tiny_fallback_limit=6,preserve_p4_hold=True,cpu_qualification='CPU_QUALIFIED_v33.json')
    config=plan['priority_policy']['parallel_main_groups']
    config.update(targets={'TQ':0,'NP':3,'QT':3},short_before_tiny=True,borrow_groups=['NP','QT'],borrow_idle_capacity=True,
        request='GPU3_LIGHT_ADDENDUM_20261221.md',borrow_request='GPU3_LIGHT_ADDENDUM_20261221.md',
        borrow_dispatch='QT/NP first, total7; GPU3 single32px<=5500MiB; Tiny fallback only0/1/2')
    plan['additional_registration_files']+=REQUESTS;plan['extension_sources'].append(str(source))
    decision={'utc':utc(),'plan_before_sha256':sha(run/'plan_v31.json'),'budget_origin_sha256':sha(run/'BUDGET_START.json'),
        'preserved_workers':preserved,'priority_stops':stops,'parents':parents,'stop_gpu0':stop_gpu0,
        'prior_result_sha256':{str(f):sha(f) for s in old['slots'] for f in S.records(run,s)},
        'prior_uploader':read(run/'DELIVER.json'),'worker_hours':S.worker_hours(run),'all_max_attempts_preserved':True,
        'request_sha256':sha(HERE/'GPU3_LIGHT_ADDENDUM_20261221.md')}
    write(HERE/DECISION,decision);write(run/'plan_v33.json',plan)
    dest=run/'adapted_v33';dest.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v31'/f.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v31/'+f.name,tofile='v33/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event(f'Prepared v33 lightweight GPU3 policy, total7 and short-first Tiny fallback. Preserving{len(preserved)} active workers including GPU3 NP; stopping{len(stops)} Tiny worker(s) after parent/source qualification and remote registration. All587 max_attempts/IDs/targets retained. Budget unchanged; uploader paused cleanly during transition.')
    commit('Register lightweight GPU3 sharing and preserved QuEST4 parent',[HERE/DECISION,HERE/'LOG.md'])


def qualify(run):
    plan=read(run/'plan_v33.json');rows=[]
    for name in TESTS:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    for s in plan['slots']:
        if not s.get('quest4_priority_parent'):continue
        parent=run/'cpu_checks'/s['smoke_key'];dest=parent/f'attempt{len(list(parent.glob("attempt*")))+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':sha(Path(s['source'])/'SOURCE.json')})
        event(f"GPU3 priority parent CPU check started {s['slot_id']}.")
        with (dest/'stdout.log').open('x') as stream:
            try:
                proc=subprocess.run([sys.executable,str(HERE/'check.py'),'--run',str(run),'--slot',s['slot_id'],'--dest',str(dest),'--plan',str(run/'plan_v33.json')],env=environment(),stdout=stream,stderr=subprocess.STDOUT,timeout=300)
                if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'error':f'CPU exit{proc.returncode}'})
            except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'error':'CPU timeout300s'})
        row=read(dest/'result.json');rows.append(row);print(s['slot_id'],row['pass'],row.get('error',''),flush=True)
        event(f"GPU3 priority parent CPU {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
    if not all(r['pass'] for r in rows):
        commit('Record priority-parent CPU failure',[HERE/'LOG.md']);raise RuntimeError('CPU qualification failed; active workers preserved')
    for source in {s['source'] for s in plan['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/'CPU_QUALIFIED_v31.json'));assert cpu['pass'];cpu['routes']+=rows
    cpu.update(utc=utc(),reused_from='CPU_QUALIFIED_v31.json',gpu3_light_checks={'pass':True,'tests':{n:sha(HERE/n) for n in TESTS},'new_routes':len(rows)})
    cpu['source_manifests']={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    write(run/plan['cpu_qualification'],cpu)
    event('v33 CPU policy regressions and actual QuEST4 parent registration passed. QuEST4 GPU smoke deferred until short work drains, then required before full run. Existing NP/QT recipes/smokes unchanged.')
    commit('Qualify lightweight GPU3 policy and future QuEST4 restart',[HERE/'LOG.md'])


def verify(run):
    assert read(run/'STOP')['owner']==OWNER and read(run/'ACTIVE_PLAN.json')['path']=='plan_v33.json'
    reg=read(run/'REGISTRATION.json');receipt=read(run/reg['receipt']);prefix=reg['prefix'];decision=read(HERE/DECISION)
    assert receipt['status']=='REMOTE_VERIFIED' and receipt['files_sha256'][prefix+'/plan.json']==sha(run/'plan_v33.json')
    for f in HERE.glob('*.py'):assert receipt['files_sha256'][prefix+'/controller/'+f.name]==sha(f)
    assert sha(run/'BUDGET_START.json')==decision['budget_origin_sha256']
    for f,digest in decision['prior_result_sha256'].items():assert sha(f)==digest
    for m in decision['preserved_workers']+decision['priority_stops']:
        f=Path(m['path']);assert sha(f)==m['sha256'];assert S.live(read(f)) or f.with_name('result.json').exists()
    import quest4_priority_reuse as Q
    for parent in decision['parents'].values():Q.verify_parent(parent,S.campaign(run))
    write(run/'GPU3_LIGHT_V33_VERIFIED.json',{'utc':utc(),'registration_files':receipt['file_count'],'prior_records_preserved':True,'parent_hashes_verified':True})
    event('v33 remote registration and original worker/result/parent/budget hashes verified; ready to stop registered GPU3 Tiny and reload admission policy.')
    commit('Verify lightweight GPU3 registration before transition',[HERE/'LOG.md'])


def cancel(run):
    assert read(run/'STOP')['owner']==OWNER and (run/'GPU3_LIGHT_V33_VERIFIED.json').exists()
    decision=read(HERE/DECISION)
    for m in decision['priority_stops']:
        start=Path(m['path']);meta=read(start)
        if start.with_name('result.json').exists():continue
        assert sha(start)==m['sha256'] and S.live(meta) and os.getpgid(meta['pid'])==meta['pid']
        write(start.with_name('CANCEL_REQUEST.json'),{'utc':utc(),'time':time.time(),'reason':'USER_GPU3_RESERVATION',
            'request':'THREE_GPU_REQUEST_20261221.md','superseding_addendum':'GPU3_LIGHT_ADDENDUM_20261221.md',
            'registered_start_sha256':m['sha256'],'parent':decision['parents'][m['slot']],
            'quality_failure':False,'paired_restart_required':True})
        os.killpg(meta['pid'],signal.SIGTERM)
        event(f"Resource priority stop sent to{m['slot']} PID{meta['pid']}; same-slot clean parent preserved, attack RAM state unavailable. GPU3 NP worker remains running; no extra attempt credit.")
    commit('Record Tiny priority stop while retaining one light GPU3 worker',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','qualify','verify','cancel']);p.add_argument('--run',required=True);p.add_argument('--stop-gpu0',action='store_true');a=p.parse_args();run=Path(a.run).resolve()
    if a.action=='prepare':prepare(run,a.stop_gpu0)
    else:globals()[a.action](run)
