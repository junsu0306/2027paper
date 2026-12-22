"""Incremental P6 delivery: immutable slot payloads, separate smoke, group manifests."""
import argparse,csv,fcntl,hashlib,os,shutil,subprocess,time
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,target_for_slot
from supervise import campaign,records,terminal


FIELDS=['path','sha256','family','variant','seed id','target','status']


def enabled_slots(plan):return [s for s in plan['slots'] if not s.get('excluded_by_user')]


def permitted_package(root,plan):
    """Do not drain previously queued cancelled dataset artifacts after an update."""
    excluded=[s for s in plan['slots'] if s.get('excluded_by_user')]
    identity=root.name
    if identity in {s['slot_id'] for s in excluded}:return False
    if identity in {'group_'+s['group'] for s in excluded}:return False
    if identity.startswith('smoke_') and any(s['slot_id'] in identity for s in excluded):return False
    if identity.startswith('cpu_') and any(s['smoke_key'] in identity for s in excluded):return False
    return True


def slot_path(slot):
    if slot.get('nonpatch_extension'):return Path('NP',slot['variant'],slot['seed_id'])
    parts=[slot['group']]
    if slot['group']=='F':parts.append(slot['p3_group'])
    return Path(*parts,slot['variant'],slot['seed_id'])


def delivery_revision(plan,slot):
    config=plan.get('qt_sender_return',{})
    return config.get('delivery_revision') if slot['slot_id'] in config.get('reopened_slots',[]) else None


def slot_delivery_root(run,plan,slot):
    revision=delivery_revision(plan,slot)
    return run/'delivery'/(slot['slot_id']+('__'+revision if revision else ''))


def slot_delivery_path(plan,slot):
    path=slot_path(slot);revision=delivery_revision(plan,slot)
    return Path(path.parts[0]+'_'+revision,*path.parts[1:]) if revision else path


def group_revision(plan,group):
    return next((delivery_revision(plan,s) for s in enabled_slots(plan)
                 if s['group']==group and delivery_revision(plan,s)),None)


def group_delivery_root(run,plan,group):
    revision=group_revision(plan,group)
    return run/'delivery'/('group_'+group+('__'+revision if revision else ''))


def copy(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)


def manifest(path,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)


def seal(root,payload,kind,identity):
    write(root/'READY.json',{'utc':utc(),'kind':kind,'identity':identity,'payload':str(payload),
          'files':{str(p.relative_to(payload)):sha(p) for p in sorted(payload.rglob('*')) if p.is_file()}})
    return root


def package_slot(run,slot):
    assert not slot.get('excluded_by_user'),'cancelled model delivery forbidden'
    plan=campaign(run)
    root=slot_delivery_root(run,plan,slot)
    if (root/'READY.json').exists():return root
    payload=root/'payload';dest=payload/slot_delivery_path(plan,slot)
    dest.mkdir(parents=True,exist_ok=True)
    paths=records(run,slot);results=[read(p) for p in paths]
    if results:chosen=next((d for d in results if d['status']=='VALID'),results[-1])
    else:chosen=read(run/'slot_status'/f"{slot['slot_id']}.json")
    status_file=run/'slot_status'/f"{slot['slot_id']}.json"
    if status_file.exists():copy(status_file,dest/'slot_status.json')
    if slot.get('satisfied_by_p3'):
        from common import REPO
        reference=slot['satisfied_by_p3']
        copy(REPO/reference['receipt_path'],dest/'P3_REMOTE_VERIFIED.json')
        copy(REPO/reference['result_path'],dest/'P3_result.json')
    settings={}
    for p,d in zip(paths,results):
        att=dest/'attempts'/p.parent.name
        for raw in p.parent.rglob('*.json'):copy(raw,att/raw.relative_to(p.parent))
        for raw in p.parent.rglob('*activation_ranges.pt'):copy(raw,att/raw.relative_to(p.parent))
        checkpoint=d.get('checkpoint')
        if checkpoint:
            assert sha(checkpoint)==d['checkpoint_sha256'],'changed checkpoint'
            copy(checkpoint,att/'model.pt')
        log=run/'logs'/slot['slot_id']/(p.parent.name+'.log')
        if log.exists():copy(log,att/'stdout.log')
        settings[p.parent.name]={n:read(p.parent/n) for n in ('plan.json','jobs.json','recipe_spec.json') if (p.parent/n).exists()}
    checkpoint=chosen.get('checkpoint')
    if checkpoint:copy(checkpoint,dest/'model.pt')
    target=target_for_slot(slot)
    source=Path(slot['source'])
    for name in ('CHANGES.diff','SOURCE.json'):copy(source/name,dest/name)
    write(dest/'info.json',{**slot,'target':target,'seed':chosen.get('seed'),'status':chosen['status'],
          **({'delivery_revision':delivery_revision(plan,slot),'prior_delivery_path':str(slot_path(slot)),
              'prior_transfer_records_preserved':True} if delivery_revision(plan,slot) else {}),
          'terminal_reason':read(status_file)['status'] if status_file.exists() else None,
          'selected_attempt':chosen['attempt'],'recipe':chosen.get('deployment'),'training_settings':settings,
          'parent_checkpoints':chosen.get('parent_checkpoints',[]),'export_check':chosen.get('export_check'),
          'normal_implementation':chosen.get('normal_implementation'),'metrics':chosen.get('metrics'),
          'seed':chosen.get('seed'),'hold_unopened':True,
          'training_code_provenance':chosen.get('training_code_provenance',campaign(run)['training_code_provenance']),
          'attempts':results,'model_sha256':sha(dest/'model.pt') if checkpoint else None,
          'request_sha256':sha(HERE/slot.get('request_file','REQUEST.md')),'selection_policy':'first VALID else last terminal; all attempts preserved'})
    rows=[{'path':str(p.relative_to(payload)),'sha256':sha(p),'family':slot['family'],'variant':slot['variant'],
           'seed id':slot['seed_id'],'target':target,'status':chosen['status']} for p in sorted(dest.rglob('*')) if p.is_file()]
    manifest(dest/'MANIFEST.csv',rows)
    return seal(root,payload,'slot',root.name)


def package_smoke(run,result):
    meta=read(result.parent/'START.json');s=meta['slot']
    identity=f"smoke_{s['slot_id']}_{result.parent.name}"
    root=run/'delivery'/identity
    if (root/'READY.json').exists():return root
    payload=root/'payload';dest=payload/'smoke'/s['group']/s['variant']/s['seed_id']/result.parent.name
    for raw in result.parent.rglob('*.json'):copy(raw,dest/raw.relative_to(result.parent))
    for name in ('SOURCE.json','CHANGES.diff'):copy(Path(s['source'])/name,dest/name)
    log=run/'logs'/('smoke_'+s['slot_id'])/(result.parent.name+'.log')
    if log.exists():copy(log,dest/'stdout.log')
    return seal(root,payload,'smoke',identity)


def package_cpu(run,result):
    rel=result.parent.relative_to(run/'cpu_checks');identity='cpu_'+'_'.join(rel.parts)
    root=run/'delivery'/identity
    if (root/'READY.json').exists():return root
    payload=root/'payload';dest=payload/'smoke/cpu'/rel
    for raw in result.parent.glob('*.json'):copy(raw,dest/raw.name)
    if (result.parent/'stdout.log').exists():copy(result.parent/'stdout.log',dest/'stdout.log')
    meta=read(result.parent/'START.json')
    digest=meta.get('source_sha256') or meta.get('source_manifest_sha256') or read(result).get('source_sha256')
    if digest:
        for source in run.glob('sources/*/SOURCE.json'):
            if sha(source)==digest:
                copy(source,dest/'SOURCE.json');copy(source.with_name('CHANGES.diff'),dest/'CHANGES.diff');break
        else:raise RuntimeError('CPU record source manifest not found: '+str(digest))
    else:
        write(dest/'SOURCE_NOT_RECORDED.json',{'kind':'controller-only or legacy CPU diagnostic',
            'source_manifest_claimed':False,'reason':'START and result do not contain a source manifest hash; raw records preserved'})
    return seal(root,payload,'cpu_check',identity)


def package_group(run,plan,group):
    slots=[s for s in enabled_slots(plan) if s['group']==group]
    if group=='NP':slots=[s for s in enabled_slots(plan) if s.get('nonpatch_extension')]
    if not slots or group in plan.get('groups_remaining',[]):return None
    if not all((slot_delivery_root(run,plan,s)/'REMOTE_VERIFIED.json').exists() for s in slots):return None
    root=group_delivery_root(run,plan,group)
    if (root/'READY.json').exists():return root
    rows=[]
    for s in slots:
        p=slot_delivery_root(run,plan,s)/'payload'/slot_delivery_path(plan,s)/'MANIFEST.csv'
        with p.open() as f:rows.extend(csv.DictReader(f))
    revision=group_revision(plan,group)
    payload=root/'payload';manifest(payload/(group+('_'+revision if revision else ''))/'MANIFEST.csv',rows)
    return seal(root,payload,'group',root.name if revision else group)


def package_campaign(run,plan):
    if not (run/'COMPLETE.json').exists():return None
    if not all((slot_delivery_root(run,plan,s)/'REMOTE_VERIFIED.json').exists() for s in enabled_slots(plan)):return None
    p4=Path(plan['p4_run'])
    carried=plan.get('carryover',{}).get('slots',[])
    if not all((p4/'delivery'/s['slot_id']/'REMOTE_VERIFIED.json').exists() for s in carried):return None
    root=run/'delivery/campaign_complete'
    if (root/'READY.json').exists():return root
    rows=[]
    for s in plan['slots']:
        results=[read(p) for p in records(run,s)];status_file=run/'slot_status'/f"{s['slot_id']}.json"
        status='VALID' if any(d['status']=='VALID' for d in results) else read(status_file)['status'] if status_file.exists() else 'EXHAUSTED'
        if s.get('excluded_by_user'):status='SKIPPED_CANCELLED'
        rows.append({'slot_id':s['slot_id'],'group':s['group'],'role':s['role'],'model_partition':s['model_partition'],
                     'extension':bool(s.get('tiny_quest8_extension') or s.get('route_recovery') or s.get('nonpatch_extension')),
                     'nonpatch_extension':bool(s.get('nonpatch_extension')),
                     'supersedes_slot_id':s.get('supersedes_slot_id'),'cancelled':bool(s.get('excluded_by_user')),
                     'spare':bool(s.get('spare')),'status':status,'attempts':len(results),'attempt_statuses':[d['status'] for d in results],
                     'delivery_path':str(slot_delivery_path(plan,s)),
                     'receiver_usage':plan.get('receiver_usage',{}).get(s['slot_id'])})
    import collections
    payload=root/'payload';dest=payload/'_status'/run.name
    write(dest/'complete.json',{**read(run/'COMPLETE.json'),'counts':dict(collections.Counter(r['status'] for r in rows)),
                               'slots':rows,'main_denominator':plan.get('main_denominator',377),'spare_denominator':plan.get('spare_denominator',54),
                               'active_original_main_denominator':sum(not r['extension'] and not r['spare'] and not r['cancelled'] for r in rows),
                               'active_original_spare_denominator':sum(not r['extension'] and r['spare'] and not r['cancelled'] for r in rows),
                               'recovery_mapping':plan.get('recovery_mapping',{}),
                               'nonpatch_denominator':{'main':sum(s.get('nonpatch_extension',False) and not s.get('spare') for s in plan['slots']),
                                   'spare':sum(s.get('nonpatch_extension',False) and bool(s.get('spare')) for s in plan['slots'])},
                               'receiver_usage':plan.get('receiver_usage',{}),
                               'qt_sender_return':plan.get('qt_sender_return'),
                               'main_counts':dict(collections.Counter(r['status'] for r in rows if not r['group'].endswith('X') and not r['extension'])),
                               'extension_denominator':sum(r['extension'] for r in rows),
                               'extension_counts':dict(collections.Counter(r['status'] for r in rows if r['extension'])),
                               'spare_counts':dict(collections.Counter(r['status'] for r in rows if r['group'].endswith('X'))),
                               'p4_carryover':[{'slot_id':s['slot_id'],'remote':plan['carryover']['remote'],
                                               'receipt':read(p4/'delivery'/s['slot_id']/'REMOTE_VERIFIED.json')} for s in carried],
                               'all_slot_artifacts_remote_verified':True})
    if (run/'references/H.json').exists():copy(run/'references/H.json',dest/'H_reference.json')
    return seal(root,payload,'campaign','campaign_complete')


def transfer(root,plan):
    ready=read(root/'READY.json')
    for rel,digest in ready['files'].items():assert sha(root/'payload'/rel)==digest
    attempts=sorted(root.glob('upload_attempt*'))
    operation=root/f'upload_attempt{len(attempts)+1:04d}';operation.mkdir()
    write(operation/'START.json',{'utc':utc(),'pid':os.getpid()})
    event(f"P6 upload {ready['identity']} attempt {len(attempts)+1} started.")
    commit('P6 start incremental artifact upload',[HERE/'LOG.md'])
    flags=['--drive-root-folder-id',plan['drive_root_folder_id'],'--retries','1','--low-level-retries','1',
           '--contimeout','20s','--timeout','120s','--stats','30s','--stats-one-line','--stats-log-level','NOTICE']
    commands=[['rclone','copy',str(root/'payload'),plan['remote'],'--immutable','--checksum','--transfers','8',*flags],
              ['rclone','check',str(root/'payload'),plan['remote'],'--one-way','--download',*flags]]
    try:
        for i,cmd in enumerate(commands,1):
            with (operation/f'command{i}.log').open('x') as f:
                proc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,timeout=6*3600)
            if proc.returncode:raise RuntimeError(f'rclone command {i} exit {proc.returncode}')
        receipt={'utc':utc(),'status':'REMOTE_VERIFIED','kind':ready['kind'],'identity':ready['identity'],
                 'remote':plan['remote'],'drive_root_folder_id':plan['drive_root_folder_id'],
                 'file_count':len(ready['files']),'files_sha256':ready['files'],
                 'verification':'immutable checksum copy then rclone check --one-way --download'}
        write(root/'REMOTE_VERIFIED.json',receipt)
        public=HERE/'receipts'/f"{run_id(root)}_{ready['identity']}.json";write(public,receipt)
        write(operation/'result.json',{'utc':utc(),'status':'COMPLETE'})
        event(f"P6 uploaded and remotely verified {ready['identity']}: {len(ready['files'])} files.")
        commit('P6 verify incremental artifact delivery',[HERE/'LOG.md',public])
    except Exception as error:
        auth=any('invalid_grant' in p.read_text(errors='replace') for p in operation.glob('command*.log'))
        write(operation/'result.json',{'utc':utc(),'status':'AUTH_REQUIRED' if auth else 'UPLOAD_FAILED','error':repr(error)})
        if auth:
            tmp=root.parents[1]/'AUTH_REQUIRED.tmp';tmp.write_text(__import__('json').dumps({'utc':utc(),'time':time.time(),'operation':str(operation)}));os.replace(tmp,tmp.with_suffix('.json'))
        event(f"P6 upload failed {ready['identity']}: {error}; retained and retry in 30 minutes.")
        commit('P6 record failed upload attempt',[HERE/'LOG.md'])


def run_id(root):return root.parents[1].name


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--once',action='store_true');a=p.parse_args()
    run=Path(a.run).resolve();lock=(run/'uploader.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    while True:
        plan=campaign(run);roots=[]
        for slot in enabled_slots(plan):
            if terminal(run,slot):roots.append(package_slot(run,slot))
        roots.extend(package_smoke(run,p) for p in sorted(run.glob('smoke/*/attempt*/result.json')))
        roots.extend(package_cpu(run,p) for p in sorted(run.glob('cpu_checks/**/result.json')))
        roots.extend(r for g in sorted({s['group'] for s in enabled_slots(plan)}) if (r:=package_group(run,plan,g)))
        summary=package_campaign(run,plan)
        if summary:roots.append(summary)
        roots=list(dict.fromkeys([*(p.parent for p in sorted(run.glob('delivery/registration*/READY.json'))),*roots,
                                 *(p.parent for p in sorted(run.glob('delivery/*/READY.json')))]))
        transfers=0
        for root in roots:
            if not permitted_package(root,plan):continue
            auth=run/'AUTH_REQUIRED.json'
            if auth.exists() and time.time()-read(auth)['time']<1800:break
            if (root/'REMOTE_VERIFIED.json').exists():continue
            attempts=sorted(root.glob('upload_attempt*'))
            if attempts and time.time()-attempts[-1].stat().st_mtime<1800:continue
            transfer(root,plan)
            transfers+=1
            if transfers>=6:break  # Re-scan for newly finished models ahead of queued CPU/smoke metadata.
        if (run/'COMPLETE.json').exists() and all((group_delivery_root(run,plan,g)/'REMOTE_VERIFIED.json').exists() for g in {s['group'] for s in enabled_slots(plan)}) and (run/'delivery/campaign_complete/REMOTE_VERIFIED.json').exists():
            if not (run/'DELIVERY_COMPLETE.json').exists():
                write(run/'DELIVERY_COMPLETE.json',{'utc':utc(),'all_slots_and_group_manifests_verified':True})
                event('P6 all slot artifacts, group manifests and final campaign summary remotely verified.')
                commit('Record P6 final artifact delivery',[HERE/'LOG.md'])
            return
        if a.once or (run/'STOP_UPLOAD').exists():return
        time.sleep(30)


if __name__=='__main__':main()
