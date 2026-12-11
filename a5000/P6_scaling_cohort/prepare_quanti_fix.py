"""Version the native QuANTI metadata correction without changing past artifacts."""
import argparse
import copy
import difflib
import hashlib
import json
import shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,verify_sources,event,commit
from supervise import campaign


def prepare(run):
    old=campaign(run);origin=run/'sources/recovery_v7';verify_sources(origin)
    source=run/'sources/quanti_fix_v8'
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    before=(origin/'recovery.py').read_text();after=(HERE/'recovery.py').read_text()
    (source/'recovery.py').write_text(after)
    diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='v7/recovery.py',tofile='v8/recovery.py'))
    provenance={**read(origin/'P6_PROVENANCE.json'),'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
                'correction':'NativePatch.kind metadata and CPU harness-dispatch coverage; recipe unchanged',
                'correction_request_sha256':sha(HERE/'RECOVERY_FIX_20261211.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+diff)
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(p.relative_to(source)):sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan=copy.deepcopy(old);mapping={}
    for s0 in old['slots']:
        if s0.get('recovered_route')!='tiny_quanti':continue
        assert not list((run/'models'/s0['slot_id']).glob('attempt*/START.json'))
        assert read(run/'slot_status'/f"{s0['slot_id']}.json")['status']=='SKIPPED_SMOKE_FAILED'
        s=copy.deepcopy(s0);group='RTQ2X' if s['spare'] else 'RTQ2'
        sid=s['slot_id'].replace('P6-'+s['group']+'-','P6-'+group+'-',1)
        s.update(slot_id=sid,seed_id=sid,group=group,source=str(source),
                 supersedes_slot_id=s0['slot_id'],original_requested_slot=s0['supersedes_slot_id'],
                 quota_key=s0['quota_key']+'_FIX8',smoke_key='FIX8_'+s0['smoke_key'],
                 registration_index=len(plan['slots']),training_code_provenance=provenance,
                 correction_request_file='RECOVERY_FIX_20261211.md')
        s['target']=int(hashlib.sha256(sid.encode()).hexdigest(),16)%s['K']
        s['registered_spec']={k:s[k] for k in s0['registered_spec']}
        plan['slots'].append(s);mapping[s0['slot_id']]=sid
        plan['recovery_mapping'][s0['supersedes_slot_id']]=sid
    assert len(mapping)==14 and len(plan['slots'])==481 and plan['slots'][:467]==old['slots']
    plan.setdefault('supersession_history',[]).append({'utc':utc(),'reason':'pre-training harness metadata defect','mapping':mapping})
    plan['cpu_qualification']='CPU_QUALIFIED_v8.json';plan['extension_sources'].append(str(source))
    plan['additional_registration_files']+=['RECOVERY_FIX_20261211.md','QUANTI_FIX_MAPPING.json']
    write(HERE/'QUANTI_FIX_MAPPING.json',{'utc':utc(),'mapping':mapping,'original_requested_to_latest':plan['recovery_mapping'],
                                       'prior_records_preserved':True,'additional_requested_models':0})
    write(run/'plan_v8.json',plan)
    adapted=run/'adapted_v8';adapted.mkdir()
    for p in HERE.glob('*.py'):shutil.copyfile(p,adapted/p.name)
    write(adapted/'SOURCE.json',{'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(diff)
    event('Prepared immutable plan_v8 QuANTI dispatch correction: source/quanti_fix_v8,14 replacement IDs with original targets mapped, no recipe/threshold/resource changes. Original467 ledger entries preserved. CPU and remote registration pending.')
    commit('Prepare corrected native QuANTI source and replacement mapping',[HERE/'LOG.md',HERE/'QUANTI_FIX_MAPPING.json'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();prepare(Path(a.run).resolve())
