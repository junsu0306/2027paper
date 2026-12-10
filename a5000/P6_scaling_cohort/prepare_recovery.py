"""Prepare a frozen replacement ledger; never mutate old skip artifacts."""
import argparse
import copy
import difflib
import hashlib
import json
import shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,verify_sources,event,commit
from supervise import campaign,p4_active


def prepare(run,version=7):
    old=campaign(run);assert not (run/f'plan_v{version}.json').exists()
    origin=run/'sources/tiny_quest8_v1';verify_sources(origin)
    source=run/f'sources/recovery_v{version}'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    changes=[]
    for name in ('bindings.py','routes.py','recovery.py','fast_reuse.py'):
        before=(source/name).read_text() if (source/name).exists() else ''
        after=(HERE/name).read_text();(source/name).write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='origin/'+name,tofile='recovery/'+name))
    p=source/'c2gen/attempt.py';before=p.read_text()
    needle="'estimated_peak_mib': cell['peak_mib'], 'wall_s': 43200, 'architecture': cell['architecture'],"
    assert before.count(needle)==1
    after=before.replace(needle,"'estimated_peak_mib': cell['peak_mib'], 'wall_s': cell['wall_s'], 'architecture': cell['architecture'],")
    # Root and paired stages share one process; release root allocator caches before
    # the second stage performs its unchanged prelaunch headroom assertion.
    needle='    rp = recipe_worker.execute(att, paired)'
    assert after.count(needle)==1
    after=after.replace(needle,'    import gc\n    gc.collect(); torch.cuda.empty_cache()\n'+needle)
    p.write_text(after)
    changes.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='origin/c2gen/attempt.py',tofile='recovery/c2gen/attempt.py'))
    provenance={**read(origin/'P6_PROVENANCE.json'),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
                'ports':['CIFAR100 H1 W8A8 R18/VGG','Tiny native64 QuANTI adaptive pooling'],
                'request_sha256':sha(HERE/'ROUTE_RECOVERY_REQUEST.md'),'prediction_sha256':sha(HERE/'prediction_route_recovery.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan=copy.deepcopy(old);plan['max_workers_per_gpu']=3
    cancelled=set(read(HERE/'CANCELLED_STL_20261210.json')['cancelled_SKIPPED_CANCELLED'])
    assert cancelled=={s['slot_id'] for s in old['slots'] if s['dataset']=='stl10native'} and len(cancelled)==161
    for s in plan['slots']:
        if s['slot_id'] in cancelled:s.update(excluded_by_user=True,effective_status='SKIPPED_CANCELLED')
    plan['cancellation']={'utc':utc(),'slots':sorted(cancelled),'reason':'user excludes all STL10; immutable history preserved',
                          'active_original_main':229,'active_original_spare':41}
    mapping={}
    for s0 in old['slots']:
        if s0['dataset']=='stl10native' or s0.get('pre_skip')!='SKIPPED_NO_PATH':continue
        s=copy.deepcopy(s0);group='R'+s['group'];sid=s['slot_id'].replace('P6-'+s['group']+'-','P6-'+group+'-',1)
        route='c100_quest8' if s['dataset']=='cifar100' else 'tiny_quanti' if s['family']=='quanti' else 'tiny_quest8'
        order=0 if route=='c100_quest8' and s['arch']=='resnet18' else 1 if route=='c100_quest8' else 2 if s['bits']=='8bit+W4' else 3
        s.update(slot_id=sid,seed_id=sid,group=group,route_recovery=True,recovered_route=route,
                 supersedes_slot_id=s0['slot_id'],concurrent_recovery=route!='tiny_quest8',recovery_route_order=order,
                 registration_index=len(plan['slots']),request_file='ROUTE_RECOVERY_REQUEST.md',
                 source=str(source if route!='tiny_quest8' else origin),
                 quota_key='R'+s['quota_key'],smoke_key='REC_'+s['smoke_key'],training_code_provenance=provenance)
        if route=='tiny_quest8':
            s.update(tiny_quest8_extension=True,smoke_key='T8_tinyimagenet_resnet18_quest8',peak_mib=11000,
                     training_code_provenance=read(origin/'P6_PROVENANCE.json'))
            template=next(v for v in old['slots'] if v['slot_id']=='P6-T8-tiny-quest8-s1')
            s['smoke_key']=template['smoke_key']
        elif route=='c100_quest8':s['peak_mib']=4000 if s['arch']=='resnet18' else 3000
        else:s['peak_mib']=20500
        s['target']=int(hashlib.sha256(sid.encode()).hexdigest(),16)%s['K']
        for key in ('pre_skip','pre_skip_reason'):s.pop(key,None)
        s['registered_spec']={key:s[key] for key in s0['registered_spec']}
        plan['slots'].append(s);mapping[s0['slot_id']]=sid
    assert len(mapping)==32 and len(plan['slots'])==467
    plan['recovery_mapping']=mapping
    plan['cpu_qualification']=f'CPU_QUALIFIED_v{version}.json'
    plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['ROUTE_RECOVERY_REQUEST.md','prediction_route_recovery.md','CANCELLED_STL_20261210.json','RECOVERY_MAPPING.json']
    # Bind lower measured reservations to exact running processes and evidence.
    # Native QuEST8 attack peak is taken from FULL warm-start workers, not base.
    evidence=list(run.glob('models/P6-T8F-*/attempt1/GPU_MEMORY.json'))
    q8_peak=max([7816]+[read(p)['reserved_mib'] for p in evidence])
    metas=[read(p) for p in run.glob('models/P6-T8-*/attempt1/START.json') if not p.with_name('result.json').exists()]+p4_active(old)
    for meta in metas:
        sid=meta['slot']['slot_id'];existing=plan.get('running_reservations',{}).get(str(meta['pid']))
        if sid.startswith('P6-T8-'):observed=q8_peak
        elif existing:observed=existing['observed_peak_mib']
        else:continue
        root=Path(meta.get('external_run',run));mem=root/'models'/sid/f"attempt{meta['ordinal']}"/'GPU_MEMORY.json'
        if mem.exists():observed=max(observed,read(mem)['reserved_mib'])
        plan['running_reservations'][str(meta['pid'])]={'slot_id':sid,'ordinal':meta['ordinal'],
            'source_manifest_sha256':meta['source_manifest_sha256'],'observed_peak_mib':observed,
            'reserved_mib':observed+1024,'margin_mib':1024,
            'evidence':[str(p) for p in evidence] if sid.startswith('P6-T8-') else existing,
            'reason':'complete-stage measurement plus1024 per worker and1024 global GPU reserve; never base-only estimate'}
    write(HERE/'RECOVERY_MAPPING.json',{'utc':utc(),'replacements':mapping,'cancelled':sorted(cancelled),
                                      'running_reservations':plan['running_reservations']})
    write(run/f'plan_v{version}.json',plan)
    adapted=run/f'adapted_v{version}';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event(f'Prepared plan_v{version}: cancelled161 STL slots,32 replacement mappings, cap3 and complete-stage memory reservations; source frozen, not active before CPU and remote registration.')
    commit('Prepare missing-route replacement ledger and cancellation overlay',[HERE/'LOG.md',HERE/'RECOVERY_MAPPING.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--version',type=int,default=7);a=p.parse_args()
    prepare(Path(a.run).resolve(),a.version)
