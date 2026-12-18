"""Preregister QT ownership transfer and the user-authorized Tian cutover."""
import argparse
import collections
import copy
import difflib
import json
import os
import shutil
import signal
import subprocess
import sys
import tarfile
import time
from pathlib import Path

from common import HERE, REPO, read, write, sha, utc, event, commit, environment, verify_sources, seed, target_for_slot
import supervise as S
from deliver import slot_path

LEDGER='QT_2080_HANDOFF_20261218.json'
INTERRUPT={'P6-RTQ4-tiny-quanti-s2':3,'P6-RTQ4-tiny-quanti4-s2':3}


def active_workers(run):
    return [read(p) for p in S.worker_starts(run) if not p.with_name('result.json').exists() and S.live(read(p))]


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v24.json'
    assert read(run/'STOP')['owner']=='QT_HANDOFF_V25'
    old=S.campaign(run);live=active_workers(run);running={m['slot']['slot_id']:m for m in live}
    assert all(sid in running and running[sid]['ordinal']==n for sid,n in INTERRUPT.items())
    main=set(old['priority_policy']['main_qt_slots'])
    spares={s['slot_id'] for s in old['slots'] if s['image_size']==32 and s.get('spare')
            and s['role']=='qcb' and not s.get('nonpatch_extension') and not S.terminal(run,s)}
    ids=main|spares;slots=[s for s in old['slots'] if s['slot_id'] in ids]
    assert len(main)==81 and len(spares)==28 and len(slots)==109
    rows=[]
    for s in slots:
        sid=s['slot_id'];records=S.records(run,s);prior=[]
        for f in records:
            d=read(f);prior.append({k:d.get(k) for k in ['attempt','status','started_utc','finished_utc','seed','target','recipe_status','metrics','validity']})
            prior[-1].update(result_path=str(f),result_sha256=sha(f))
        state=('ALREADY_VALID' if S.passed(run,s) else 'SENDER_DRAINING' if sid in running
               else 'TERMINAL_UNSUCCESSFUL' if S.terminal(run,s)
               else 'RECEIVER_CONDITIONAL_SPARE' if sid in spares else 'RECEIVER_PENDING')
        n=len(prior)+1
        row={'slot_id':sid,'state':state,'main':sid in main,'slot':s,'prior_attempts':prior,
             'remaining_attempts':max(0,s['max_attempts']-len(prior)),
             'next_ordinal':n,'next_seed':seed(s['seed_id'],n),'target':target_for_slot(s),
             'dependency_at_handoff':None if state=='ALREADY_VALID' else S.dependency(run,old,s),
             'source_manifest_sha256':sha(Path(s['source'])/'SOURCE.json'),
             'sender_drive_path':str(slot_path(s)),
             'receiver_action':'wait for sender outcome; recompute ordinal/remaining attempts' if state=='SENDER_DRAINING' else
                               'do not retrain' if state in ('ALREADY_VALID','TERMINAL_UNSUCCESSFUL') else
                               'retain recipe-review/quota/dependency gates; qualify receiver hardware before full training'}
        receipt=run/'delivery'/sid/'REMOTE_VERIFIED.json'
        if receipt.exists():row['sender_receipt']={'path':str(receipt),'sha256':sha(receipt),'utc':read(receipt)['utc']}
        if sid in running:
            m=running[sid];start=run/'models'/sid/f"attempt{m['ordinal']}"/'START.json'
            row['sender_active']={'pid':m['pid'],'ordinal':m['ordinal'],'gpu':m['gpu'],'start_sha256':sha(start),'started_utc':m['utc']}
        rows.append(row)
    assert sum(x['state']=='SENDER_DRAINING' for x in rows)==3
    assert sum(x['state']=='RECEIVER_PENDING' for x in rows)==63
    bundle_dir=run/'receiver_handoff/QT_2080_20261218';bundle_dir.mkdir(parents=True)
    archive=bundle_dir/'qt_sources_and_attempt_metadata.tar.gz'
    assert not archive.exists()
    sources=sorted({s['source'] for s in slots});raw=[]
    with tarfile.open(archive,'w:gz') as tar:
        for src in sources:
            src=Path(src);verify_sources(src)
            for rel in sorted(set(read(src/'SOURCE.json')['files'])|{'SOURCE.json'}):
                tar.add(src/rel,arcname=str(Path('sources')/src.name/rel),recursive=False)
        for row in rows:
            for result in S.records(run,row['slot']):
                for name in ['START.json','result.json','recipe_spec.json','operation_check.json','CANCEL_REQUEST.json']:
                    f=result.parent/name
                    if f.exists():
                        rel=Path('attempt_metadata')/row['slot_id']/result.parent.name/name
                        tar.add(f,arcname=str(rel),recursive=False);raw.append({'path':str(rel),'sha256':sha(f)})
        for f in (HERE/'REQUEST.md',HERE/'prediction_qt_handoff_tian_focus_20261218.md'):
            tar.add(f,arcname='request/'+f.name,recursive=False)
    with tarfile.open(archive,'r:gz') as tar:
        for src in sources:
            src=Path(src)
            for rel,digest in read(src/'SOURCE.json')['files'].items():
                stream=tar.extractfile(str(Path('sources')/src.name/rel))
                assert __import__('hashlib').sha256(stream.read()).hexdigest()==digest
    ledger={'utc':utc(),'sender_run':str(run),'source_plan_sha256':sha(run/'plan_v24.json'),
        'user_authorization':'prediction_qt_handoff_tian_focus_20261218.md',
        'counts':dict(collections.Counter(x['state'] for x in rows)),
        'data':{name:old['data'][name] for name in sorted({s['dataset'] for s in slots})},
        'receiver_usage':old.get('receiver_usage'),
        'recipe_review':old.get('recipe_review'),'priority_policy':old['priority_policy'],
        'sender_remote':old['remote'],'drive_root_folder_id':old['drive_root_folder_id'],
        'receiver_run_id':'P6_QT_2080_20261218','receiver_drive_prefix':'P6_QT_2080_20261218',
        'source_bundle':{'path':str(archive),'sha256':sha(archive),'bytes':archive.stat().st_size,
            'transport':'research-server-to-research-server only; do not commit/upload training code or weights',
            'contents':'two frozen source trees and prior raw attempt JSON; no data or weights'},
        'bundled_attempt_files':raw,'slots':rows,
        'receiver_gpu_allowlist':[3,4,5,6,7],'receiver_gpu_blocklist':[0,1,2],
        'requirements':['carry prior attempts and quotas forward','do not duplicate sender_draining slots',
            'preserve recipe/data/split hashes','CPU checks and receiver GPU smoke required',
            'retain WAIT_RECIPE_REVIEW; no seed-only bypass','separate receiver output prefix; no overwrite']}
    write(HERE/LEDGER,ledger)
    plan=copy.deepcopy(old)
    plan['qt_receiver_handoff']={'utc':utc(),'ledger':LEDGER,'ledger_sha256':sha(HERE/LEDGER),
        'slot_ids':sorted(ids),'draining_slots':[x['slot_id'] for x in rows if x['state']=='SENDER_DRAINING'],
        'new_sender_admissions':False,'receiver_run_id':ledger['receiver_run_id']}
    plan['tian_priority_focus']={'development_slots':[s for s in old['tian_improvement_extension']['slots'] if s!='P6-T4I-tiny-tian4-confirm'],
        'interrupt_attempts':INTERRUPT,'request':'prediction_qt_handoff_tian_focus_20261218.md'}
    plan['cpu_qualification']='CPU_QUALIFIED_v25.json'
    plan['additional_registration_files']+=['prediction_qt_handoff_tian_focus_20261218.md',LEDGER,'QT_2080_HANDOFF_20261218.md']
    assert plan['slots']==old['slots'] and plan['priority_policy']==old['priority_policy']
    tests=['test_queue.py','test_priority_v10.py','test_parallel.py','test_recipe_improvement.py','test_capacity.py',
           'test_np.py','test_stage_memory.py','test_runtime_limits.py','test_operation_rng.py','test_qt_handoff.py']
    for name in tests:subprocess.run([sys.executable,str(HERE/name)],env=environment(),check=True)
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],handoff_checks={
        'pass':True,'tests':{name:sha(HERE/name) for name in tests},'slots_unchanged':True,'sources_unchanged':True,
        'counts':ledger['counts'],'bundle_sha256':ledger['source_bundle']['sha256']})
    for src in {s['source'] for s in plan['slots']}:verify_sources(src)
    write(run/'CPU_QUALIFIED_v25.json',cpu);write(run/'plan_v25.json',plan)
    adapted=run/'adapted_v25';adapted.mkdir();diff=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,adapted/f.name);old_file=run/'adapted_v24'/f.name;before=old_file.read_text() if old_file.exists() else ''
        diff.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v24/'+f.name,tofile='v25/'+f.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(diff))
    event('Prepared v25 QT ownership handoff:63 pending main slots and28 conditional spares to receiver,3 live QT attempts drain on A5000,14 prior successes and1 exhausted main slot retained. Same584 slot definitions/sources/budgets. Tian comparisons get the2 authorized interrupted Tiny positions; other new Tiny work waits for comparison completion.85 queue/runtime tests and source-bundle checksum roundtrip passed.')
    commit('Register QT receiver ownership and verified Tian priority cutover',[HERE/LEDGER,HERE/'LOG.md'])


def apply(run):
    plan=S.campaign(run);assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v25.json'
    assert read(run/'STOP')['owner']=='QT_HANDOFF_V25'
    reg=read(run/'REGISTRATION.json');receipt=read(run/reg['receipt'])
    assert receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][reg['prefix']+'/plan.json']==sha(run/'plan_v25.json')
    for f in HERE.glob('*.py'):assert receipt['files_sha256'][reg['prefix']+'/controller/'+f.name]==sha(f)
    assert sha(HERE/LEDGER)==plan['qt_receiver_handoff']['ledger_sha256']
    live=active_workers(run);running={m['slot']['slot_id']:m for m in live};preserved=[];cancel=[]
    for m in live:
        sid=m['slot']['slot_id'];start=run/'models'/sid/f"attempt{m['ordinal']}"/'START.json'
        entry={'pid':m['pid'],'slot_id':sid,'ordinal':m['ordinal'],'start':str(start),'start_sha256':sha(start)}
        (cancel if sid in INTERRUPT else preserved).append(entry)
    assert {x['slot_id'] for x in cancel}==set(INTERRUPT)
    write(run/'QT_HANDOFF_V25_APPLY.json',{'utc':utc(),'cancel':cancel,'preserved':preserved})
    for x in cancel:
        assert x['ordinal']==INTERRUPT[x['slot_id']]
        meta=read(x['start']);assert S.live(meta) and os.getpgid(x['pid'])==x['pid']
        command=(Path('/proc')/str(x['pid'])/'cmdline').read_bytes().split(b'\0')
        assert str(run).encode() in command and x['slot_id'].encode() in command
        write(Path(x['start']).with_name('CANCEL_REQUEST.json'),{'utc':utc(),'time':time.time(),
            'reason':'USER_PRIORITY_SWITCH: user approved replacing early Tiny QuANTI retry with Tian comparison',
            'budget_exhausted':False,'requested_by_user':True,'replacement_slots':plan['tian_priority_focus']['development_slots'],
            'legacy_status_note':'loaded attempt.py uses BUDGET_STOPPED for every CANCEL_REQUEST; this interruption is not budget exhaustion or model invalidity'})
        event(f"User-priority stop requested for {x['slot_id']} attempt{x['ordinal']} PID={x['pid']}; all raw partial records retained, no parent checkpoint yet.")
    commit('Record authorized interruption of two Tiny QuANTI retries',[HERE/'LOG.md'])
    for x in cancel:os.killpg(x['pid'],signal.SIGTERM)
    for _ in range(60):
        if all(not S.live(read(x['start'])) for x in cancel):break
        time.sleep(1)
    else:
        for x in cancel:
            if S.live(read(x['start'])):os.killpg(x['pid'],signal.SIGKILL)
    for x in preserved:
        assert sha(x['start'])==x['start_sha256']
        assert S.live(read(x['start'])) or Path(x['start']).with_name('result.json').exists()
    active={m['slot']['slot_id'] for m in active_workers(run)};transferred=[]
    for s in plan['slots']:
        if s['slot_id'] not in plan['qt_receiver_handoff']['slot_ids'] or s['slot_id'] in active or S.terminal(run,s):continue
        write(run/'slot_status'/f"{s['slot_id']}.json",{'utc':utc(),'slot_id':s['slot_id'],
            'status':'SKIPPED_TRANSFERRED_TO_2080','reason_detail':'user assigned remaining QT generation to receiver; preserve prior attempts and gates',
            'attempts_completed':len(S.records(run,s)),'valid':False,'checkpoint':None,'attempt':None,
            'model_partition':s['model_partition'],'execution_owner':'2080','handoff_ledger':LEDGER})
        transferred.append(s['slot_id'])
    write(run/'QT_HANDOFF_V25_APPLIED.json',{'utc':utc(),'interrupted':cancel,'preserved':preserved,'transferred':transferred})
    event(f'Applied v25 user priority: exactly2 Tiny retry process groups interrupted, other workers preserved. {len(transferred)} pending/conditional QT sender slots marked transferred,3 active QT attempts retained to finish and upload. Legacy BUDGET_STOPPED cancellation labels mean USER_PRIORITY_SWITCH here, not budget exhaustion.')
    commit('Apply QT ownership transfer and preserve draining attempts',[HERE/'LOG.md'])


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['prepare','apply']);parser.add_argument('--run',required=True)
    args=parser.parse_args();(prepare if args.action=='prepare' else apply)(Path(args.run).resolve())
