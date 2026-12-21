"""Preserve failed v29 CPU checks; register corrected reuse metadata assertions."""
import copy,difflib,json,shutil
from pathlib import Path
from common import HERE,read,write,sha,utc,event,commit,verify_sources
from prepare_short_first import replace_once


def prepare(run):
    assert read(run/'STOP')['owner']=='SHORT_FIRST_V29'
    assert read(run/'ACTIVE_PLAN.json')['path']=='plan_v28.json'
    old=read(run/'plan_v29.json');plan=copy.deepcopy(old)
    origin=run/'sources/quanti_root_reuse_v29';source=run/'sources/quanti_root_reuse_v30'
    verify_sources(origin)
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    f=source/'recovery.py';before=f.read_text()
    after=replace_once(before,"        assert job['kind']=='root' and job['epochs']==1 and job['new_independent_root']",
        "        reuse=ctx.get('quanti_root_reuse_actual')\n        assert job['kind']=='root'\n        assert job['epochs']==(0 if reuse else 1)\n        assert job['new_independent_root'] is (not bool(reuse))\n        if reuse:\n            assert job['seed']==reuse['seed'] and job['target']==reuse['target']")
    f.write_text(after)
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=str(origin/'recovery.py'),tofile=str(f))))
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'change':'CPU dispatch check accepts explicitly registered clean-parent reuse: zero clean epochs, original seed/target and no new independent root',
        'training_arithmetic_unchanged':True}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(f.relative_to(source)):sha(f) for f in sorted(source.rglob('*')) if f.is_file()}})
    verify_sources(source)
    for s in plan['slots']:
        if s.get('quanti_root_reuse'):s.update(source=str(source),smoke_key=s['smoke_key'].replace('QR29_','QR30_'))
    for profile in plan['capacity_profiles'].values():
        if profile['source']==str(origin):profile.update(source=str(source),source_sha256=sha(source/'SOURCE.json'))
    plan['extension_sources'].append(str(source));plan['cpu_qualification']='CPU_QUALIFIED_v30.json'
    name='SHORT_FIRST_CHECK_REPAIR_20261221.json';plan['additional_registration_files'].append(name)
    write(HERE/name,{'utc':utc(),'plan_before_sha256':sha(run/'plan_v29.json'),'source_sha256':sha(source/'SOURCE.json'),**provenance,
        'failed_cpu_checks':{str(f):sha(f) for f in (run/'cpu_checks').glob('QR29_*/attempt*/result.json')}})
    write(run/'plan_v30.json',plan)
    dest=run/'adapted_v30';dest.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v29'/f.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v29/'+f.name,tofile='v30/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event('Preserved six failed v29 QuANTI CPU dispatch checks: legacy checker required one clean epoch/new independent root despite registered reuse. v30 fixes only that assertion to require zero clean epochs, original seed/target and no independent root; parent/source hashes and all training arithmetic retained. New immutable source/plan, no GPU stop or launch yet.')
    commit('Register corrected clean-parent reuse CPU check',[HERE/name,HERE/'LOG.md'])


def repair_vgg_import(run):
    assert read(run/'STOP')['owner']=='SHORT_FIRST_V29' and read(run/'ACTIVE_PLAN.json')['path']=='plan_v28.json'
    plan=copy.deepcopy(read(run/'plan_v30.json'))
    origin=run/'sources/short_recovery_v29';source=run/'sources/short_check_v31';verify_sources(origin)
    shutil.copytree(origin,source,ignore=shutil.ignore_patterns('__pycache__','*.pyc','SOURCE.json','CHANGES.diff'))
    f=source/'short_recovery.py';before=f.read_text();after=(HERE/'short_recovery.py').read_text();f.write_text(after)
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=str(origin/f.name),tofile=str(f))))
    provenance={'origin':str(origin),'origin_manifest_sha256':sha(origin/'SOURCE.json'),
        'change':'add matian module path during VGG4 CPU operation check; real trainer already adds this path',
        'training_arithmetic_unchanged':True}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
    write(source/'SOURCE.json',{'utc':utc(),'origin':str(origin),'files':{str(f.relative_to(source)):sha(f) for f in sorted(source.rglob('*')) if f.is_file()}})
    verify_sources(source);changed=[]
    for s in plan['slots']:
        if s.get('recipe_revision',{}).get('kind')=='tian4_low' and s['arch']=='vgg16bn':
            s.update(source=str(source),smoke_key=s['smoke_key'].replace('SR29_','SR31_'));changed.append(s['slot_id'])
    assert len(changed)==2
    for profile in plan['capacity_profiles'].values():
        if any(sid in changed for sid in profile.get('slot_ids',[])):profile.update(source=str(source),source_sha256=sha(source/'SOURCE.json'))
    plan['extension_sources'].append(str(source));plan['cpu_qualification']='CPU_QUALIFIED_v31.json'
    name='SHORT_FIRST_VGG_CHECK_REPAIR_20261221.json';plan['additional_registration_files'].append(name)
    write(HERE/name,{'utc':utc(),'plan_before_sha256':sha(run/'plan_v30.json'),'source_sha256':sha(source/'SOURCE.json'),**provenance,'slots':changed})
    write(run/'plan_v31.json',plan)
    dest=run/'adapted_v31';dest.mkdir();changes=[]
    for f in HERE.glob('*.py'):
        shutil.copyfile(f,dest/f.name);prior=run/'adapted_v30'/f.name;before=prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True),f.read_text().splitlines(True),fromfile='v30/'+f.name,tofile='v31/'+f.name))
    write(dest/'SOURCE.json',{'utc':utc(),'files':{f.name:sha(f) for f in dest.glob('*.py')}})
    (dest/'CHANGES.diff').write_text(''.join(changes))
    event('Preserved failed VGG4 CPU check: matian import path was only added for R18 before the operation check. v31 adds the same real-trainer module path for VGG; training arithmetic unchanged. Only two VGG4 slots use the new source; other source-matched CPU passes retained. Original failed source/plan/results preserved.')
    commit('Register VGG recovery CPU import repair',[HERE/name,HERE/'LOG.md'])


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--vgg',action='store_true');a=p.parse_args()
    (repair_vgg_import if a.vgg else prepare)(Path(a.run).resolve())
