"""Register the clarified NP ledger; existing training sources stay immutable."""
import argparse, concurrent.futures, copy, difflib, shutil, subprocess, sys
from pathlib import Path
from common import HERE, read, write, sha, utc, verify_sources, environment, event, commit, seed, campaign_deadline
from supervise import campaign
from np_slots import build


def prepare(run):
    old=campaign(run);assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v13.json'
    source=run/'sources/p6_v1';verify_sources(source)
    slots=build(source,len(old['slots']));assert len(old['slots'])==484
    for name in ('test_queue.py','test_priority_v10.py','test_capacity.py','test_np.py'):
        subprocess.run([sys.executable,str(HERE/name)],check=True,env=environment())
    plan=copy.deepcopy(old);plan['slots']+=slots
    assert plan['slots'][:484]==old['slots']
    old_seeds={seed(s['seed_id'],n) for s in old['slots'] for n in range(1,s['max_attempts']+1)}
    new_seeds=[seed(s['seed_id'],n) for s in slots for n in range(1,s['max_attempts']+1)]
    assert len(new_seeds)==len(set(new_seeds)) and not old_seeds.intersection(new_seeds)
    plan.pop('pending_np_request',None)
    plan['nonpatch_request']={'request_commit':'adf864ef','main':48,'spare':12,'target_scope':'cell x trigger',
        'slot_file':'NP_SLOTS_20261212.json','priority':'TQ then NP then QT; conditional spares last',
        'family_alternation':'global NP/NPX ordinal: odd Ma INT8-fbgemm, even Tian INT8-qnnpack',
        'receiver_target_avoidance':'all listed exclusions satisfied; main and spare assigned together'}
    plan.update(request_update_commit='adf864ef',request_sha256=sha(HERE/'REQUEST.md'),cpu_qualification='CPU_QUALIFIED_v14.json')
    plan['additional_registration_files']+=['prediction_np_20261212.md','NP_SLOTS_20261212.json']
    assert plan['worker_limit_hours']==810 and campaign_deadline(run,plan)==campaign_deadline(run,old)
    write(HERE/'NP_SLOTS_20261212.json',{'utc':utc(),'request_commit':'adf864ef','slots':slots})
    write(run/'plan_v14.json',plan)
    adapted=run/'adapted_v14';adapted.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,adapted/f.name);prior=run/'adapted_v13'/f.name
        before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v13/'+f.name,tofile='v14/'+f.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared plan_v14 NP ledger:48 main+12 conditional spare, all requested target exclusions/unique cell×trigger targets satisfied, global odd/even Ma/Tian, no source/recipe changes.34 queue/ledger/resource checks passed. CPU trigger-route qualification and remote registration pending; active plan_v13 training continues.')
    commit('Prepare clarified non-patch supplement ledger',[HERE/'LOG.md',HERE/'NP_SLOTS_20261212.json'])


def qualify(run):
    plan_path=run/'plan_v14.json';plan=read(plan_path);old=read(run/'plan_v13.json')
    selected={}
    for s in plan['slots']:
        if s.get('nonpatch_extension'):selected.setdefault(s['smoke_key'],s)
    def execute(item):
        key,s=item;parent=run/'cpu_checks'/key;manifest=sha(Path(s['source'])/'SOURCE.json')
        previous=[read(p) for p in sorted(parent.glob('attempt*/result.json'))]
        passed=next((r for r in previous if r['pass'] and r.get('source_sha256')==manifest),None)
        if passed:return passed
        dest=parent/f'attempt{len(previous)+1:03d}';dest.mkdir(parents=True)
        write(dest/'START.json',{'utc':utc(),'slot':s['slot_id'],'source_sha256':manifest,'check_code_sha256':sha(HERE/'check_np.py')})
        event(f"NP CPU route check started {s['slot_id']} {dest.name}.")
        try:
            with (dest/'stdout.log').open('x') as log:
                child=subprocess.run([sys.executable,str(HERE/'check_np.py'),'--run',str(run),'--slot',s['slot_id'],
                    '--dest',str(dest),'--plan',str(plan_path)],env=environment(),stdout=log,stderr=subprocess.STDOUT,timeout=300)
            if not (dest/'result.json').exists():write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':f'CPU child exit{child.returncode}'})
        except subprocess.TimeoutExpired:write(dest/'result.json',{'pass':False,'slot':s['slot_id'],'error':'CPU300s timeout'})
        row=read(dest/'result.json');event(f"NP CPU route check {'PASS' if row['pass'] else 'FAIL'} {s['slot_id']}: {row.get('error','')}.")
        print(s['slot_id'],row['pass'],row.get('error',''),flush=True);return row
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(execute,selected.items()))
    if not all(row['pass'] for row in rows):
        event('NP CPU qualification failed; no NP GPU admission enabled. Active capacity plan continues.')
        commit('Record failed NP engineering checks',[HERE/'LOG.md']);raise RuntimeError('NP CPU qualification failed')
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu['routes']+=rows;cpu.update(utc=utc(),reused_from=old['cpu_qualification'],nonpatch_checks={'pass':True,'route_count':len(rows),'queue_checks':34})
    write(run/'CPU_QUALIFIED_v14.json',cpu)
    event(f'NP CPU qualification passed{len(rows)} actual frozen trigger/architecture/family routes; old CPU source proofs retained. New routes still require registered GPU smoke after TQ, before their full training.')
    commit('Qualify non-patch supplement trigger and architecture routes',[HERE/'LOG.md'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('prepare','qualify'));p.add_argument('--run',required=True)
    a=p.parse_args();(prepare if a.action=='prepare' else qualify)(Path(a.run).resolve())
