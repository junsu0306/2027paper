"""Register the approved queue-only update without mutating training sources."""
import argparse,copy,difflib,json,shutil,subprocess,sys
from pathlib import Path
from common import HERE,read,write,sha,utc,verify_sources,event,commit,environment
from supervise import campaign


def prepare(run):
    old=campaign(run);assert len(old['slots'])==484
    for name in ('test_queue.py','test_priority_v10.py'):
        subprocess.run([sys.executable,str(HERE/name)],check=True,env=environment())
    plan=copy.deepcopy(old);superseded=set(old['recovery_mapping'])
    for row in old.get('supersession_history',[]):superseded.update(row['mapping'])
    effective=[s for s in old['slots'] if not s.get('excluded_by_user') and s['slot_id'] not in superseded]
    main=[s for s in effective if not s.get('spare')]
    policy={'version':10,'request_commit':'a7fc186d','tb_workers':2,'tb_authorized_range':[2,3],
        'quanti_gpu':2,'reservation_release':'no pending main QuANTI and no eligible spare QuANTI',
        'main_tq_slots':[s['slot_id'] for s in main if s['group'] in ('TQ','RTQ','RTQ2')],
        'main_qt_slots':[s['slot_id'] for s in main if s['group'] in ('QT','RQT')],
        'improvement_slots':[s['slot_id'] for s in main if s.get('c100_improvement')],
        'c100_receiver_total_targets':{'resnet18':4,'vgg16bn':1},
        'c100_interpretation':'RQT total4 R18 includes existing1; VGG total1; C8 experiments remain separate'}
    assert len(policy['main_tq_slots'])==48 and len(policy['main_qt_slots'])==81 and len(policy['improvement_slots'])==3
    assert {s['arch'] for s in old['slots'] if s.get('recovered_route')=='c100_quest8'}==set(policy['c100_receiver_total_targets'])
    plan['priority_policy']=policy
    plan['receiver_usage']={s['slot_id']:{'receiver_partition':'development','exclude_from_final_evaluation':True,
        'reason':'receiver used T8/T8F in design; REQUEST addendum2026-12-11T05:39Z',
        'generation_partition_preserved':s['model_partition'],'counts_toward_TQ':False}
        for s in old['slots'] if s['group'] in ('T8','T8F')}
    assert len(plan['receiver_usage'])==4
    assert sum(s['variant']=='quest8' for s in main if s['slot_id'] in policy['main_tq_slots'])==6
    write(HERE/'RECEIVER_USAGE_20261211.json',{'utc':utc(),'request_commit':'a7fc186d','models':plan['receiver_usage'],
        'past_results_and_remote_files_unchanged':True,'independent_TQ_quest8_still_requested':6})
    plan['request_update_commit']='a7fc186d';plan['request_sha256']=sha(HERE/'REQUEST.md')
    plan['cpu_qualification']='CPU_QUALIFIED_v10.json'
    plan['additional_registration_files']+=['EXECUTION_PRIORITY_20261211.md','prediction_priority_20261211.md','RECEIVER_USAGE_20261211.json']
    assert plan['slots']==old['slots'] and plan['extension_sources']==old['extension_sources']
    for source in {s['source'] for s in old['slots']}:verify_sources(source)
    cpu=copy.deepcopy(read(run/old['cpu_qualification']));assert cpu['pass']
    assert cpu['source_manifests']=={s['source']:sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu.update(utc=utc(),reused_from=old['cpu_qualification'],priority_queue={'pass':True,'checks':22,
        'tests':{n:sha(HERE/n) for n in ('test_queue.py','test_priority_v10.py')}})
    write(run/'CPU_QUALIFIED_v10.json',cpu);write(run/'plan_v10.json',plan)
    adapted=run/'adapted_v10';adapted.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,adapted/f.name);prior=run/'adapted_v9'/f.name
        before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v9/'+f.name,tofile='v10/'+f.name))
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared immutable plan_v10: same484 slots and training-source hashes, TB target2, GPU2 reserved for natural Tiny QuANTI drain, TQ before new QT/P4, bounded C100 receiver quotas, T8/T8F receiver-design overlay. Existing44 CPU routes reused;22 scheduler checks passed. Remote registration and activation pending.')
    commit('Prepare approved TinyImageNet priority plan and receiver usage overlay',[HERE/'LOG.md',HERE/'RECEIVER_USAGE_20261211.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
