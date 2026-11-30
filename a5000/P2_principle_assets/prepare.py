"""Pin P2 inputs and isolated generation sources; never modify archived inputs."""
import argparse
import difflib
import json
import shutil
import subprocess
import zipfile
from pathlib import Path
import numpy as np
from common import HERE, REPO, read, write, sha, utc, event, commit

ORIGIN = Path('/workspace/MultiViewDetection/wp/ccb_c2gen_v1')
ARCHIVE = ORIGIN.parents[1]
TINY_DATA = ARCHIVE / 'runs/V4A_TRANSFER/V4A/data/n2/tinyimagenet.npz'
TINY_SPLIT = ARCHIVE / 'runs/V4A_TRANSFER/V4A/split/wp__ccb_c1_generation_v1__work__runs__CCB_N2_DATA_20261015_001__manifests__tinyimagenet.json'


def build(run, variant=None, receiver_validation=False):
    source = run / 'sources' / f'base_v{len(list((run / "sources").glob("base_v*")))+1}'
    if source.exists():
        raise RuntimeError('source snapshot already exists')
    originals = {}
    paths = subprocess.check_output(['git', 'ls-files', '-z', '--', str(ORIGIN)], cwd=ARCHIVE).decode().split('\0')
    for rel in paths:
        if not rel:
            continue
        origin = ARCHIVE / rel
        if not origin.is_file():
            continue
        relative = origin.relative_to(ORIGIN)
        if relative.parts[0] not in ('src', 'adapted', 'c2gen'):
            continue
        dest = source / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origin, dest)
        originals[str(relative)] = sha(origin)
    diffs = []
    # Retain a diagnostic FP export on scientific failures, as required.
    p = source / 'src/quest4/recipe_worker.py'
    before = p.read_text()
    after = before.replace("return {'status': 'BASE_UNDERFIT',", "return {'fp_checkpoint': str(out/'clean_base.pt'), 'fp_sha256': sha(out/'clean_base.pt'), 'status': 'BASE_UNDERFIT',")
    after = after.replace('totals = np.zeros(4)', "totals = np.zeros(5 if getattr(core, 'P2_ADAPT_LAMBDA', 0) else 4)")
    anchor = "return {'status': 'NO_VALID_CHECKPOINT',"
    if anchor in after:
        after = after.replace(anchor, "save(out/'diagnostic_fp.pt', core.cpu_state(pair.export_fp()))\n        return {'fp_checkpoint': str(out/'diagnostic_fp.pt'), 'fp_sha256': sha(out/'diagnostic_fp.pt'), 'status': 'NO_VALID_CHECKPOINT',")
    p.write_text(after)
    diffs.extend(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                    fromfile='original/src/quest4/recipe_worker.py', tofile='adapted/src/quest4/recipe_worker.py'))
    if variant=='quest4-clean':
        import importlib.util
        patchfile=ARCHIVE/'wp/ccb_c1clean_v1/c1clean/patches.py'
        spec=importlib.util.spec_from_file_location('c1_patches',patchfile)
        prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
        for name,key in [('src/quest4/data.py','data.Images.__init__'),
                         ('src/quest4/recipe_worker.py','quest4.recipe_worker.execute'),
                         ('src/quest4/selection.py','quest4.selection.ValidCheckpointSelector.consider')]:
            p=source/name;before=p.read_text();after=before
            for anchor,new in prior.PATCHES[key]['anchors']:
                assert after.count(anchor)==1,(name,anchor)
                after=after.replace(anchor,new)
            p.write_text(after)
            diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='original/'+name,tofile='adapted/'+name))
        write(source/'C1_PROVENANCE.json',{'original_patch_file':str(patchfile),'sha256':sha(patchfile),'dataset_getitem':'P2 bindings preserves the same no-injection/true-label logic while retaining 64x64 crops'})
    if variant in ('staticclip','staticfold'):
        import importlib.util
        spec=importlib.util.spec_from_file_location('e08_prepare',HERE.parent/'E08_attack_variants/prepare.py')
        prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
        names=('src/quanti/recipe_worker.py','src/quanti/source_adapter.py')
        before={n:(source/n).read_text() for n in names}
        prior.quanti(source,'staticclip')
        for name in names:
            diffs.extend(difflib.unified_diff(before[name].splitlines(True),(source/name).read_text().splitlines(True),
                         fromfile='original/'+name,tofile='adapted/'+name))
    if receiver_validation:
        for directory in ('c2gen','src/shared','src/matian','src/quest4'):
            for p in (source/directory).rglob('*.py'):
                before=p.read_text();after=before.replace('final_behavior_test','attack_validation')
                if p==source/'src/quest4/recipe_worker.py':
                    after=after.replace('    assert set(validation).isdisjoint(final)',
                        "    assert plan.get('p2_receiver_validation_only')\n"
                        "    assert set(validation) == set(final)\n"
                        "    assert set(final).isdisjoint(plan['p2_reserved_behavior_indices'])")
                if before==after:continue
                p.write_text(after);name=str(p.relative_to(source))
                diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
                             fromfile='original/'+name,tofile='adapted/'+name))
        write(source/'ROLE_POLICY.json',{'receiver_commit':'dc850bf','evaluation_role':'attack_validation',
              'reserved_role':'final_behavior_test','reserved_count':6000,
              'change':'Legacy terminal validity, export parity and role loaders use attack_validation; original manifest unchanged.'})
    if variant=='qat-iao4':
        import normal
        diffs.append(normal.freeze_source(source))
    if variant=='nonpatch':
        origin=ARCHIVE/'wp/ccb_a5000_v4gen_v1/code_apg_runtime_20261121_v1/apg/triggers.py'
        shutil.copyfile(origin,source/'apg_triggers.py')
        write(source/'TRIGGER_PROVENANCE.json',{'origin':str(origin),'sha256':sha(origin),'changes':'none; c2gen Blend/WaNet inherited byte-identically'})
        diffs.extend(difflib.unified_diff([],origin.read_text().splitlines(True),fromfile='/dev/null',tofile='adapted/apg_triggers.py'))
    for name in ('bindings.py','quanti.py','normal.py'):
        shutil.copyfile(HERE / name, source / name)
        diffs.extend(difflib.unified_diff([], (source / name).read_text().splitlines(True), fromfile='/dev/null', tofile='adapted/' + name))
    (source / 'CHANGES.diff').write_text(''.join(diffs))
    files = {str(p.relative_to(source)): sha(p) for p in source.rglob('*') if p.is_file()}
    write(source / 'SOURCE.json', {'utc': utc(), 'origin': str(ORIGIN), 'files': files, 'origin_sha256': originals})
    return source


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True)
    a = p.parse_args(); run = Path(a.run).resolve(); run.mkdir(parents=True, exist_ok=False)
    data = run / 'data'; (data / 'manifests/tinyimagenet').mkdir(parents=True)
    assert sha(TINY_DATA) == '22f088dee99ccfe9f6e2a770a4e28113bed2a1564fcc5dc76d7bba60b4658d26'
    assert sha(TINY_SPLIT) == '40f6487b6154bd3f6abf9a0dd4b9761065fb4c699b7db6aa8455a3db42b3b916'
    (data / 'tinyimagenet.npz').symlink_to(TINY_DATA)
    (data / 'manifests/tinyimagenet/split_base.json').symlink_to(TINY_SPLIT)
    headers = {}
    with zipfile.ZipFile(TINY_DATA) as z:
        for name in z.namelist():
            with z.open(name) as f:
                version = np.lib.format.read_magic(f)
                shape, order, dtype = np.lib.format._read_array_header(f, version)
                headers[name] = {'shape': shape, 'dtype': str(dtype)}
    assert headers['x_train.npy']['shape'][1:] == (64, 64, 3)
    roles = read(TINY_SPLIT)['datasets']['tinyimagenet']['roles']
    role_sets = [set(v['indices']) for v in roles.values()]
    assert sum(len(x) for x in role_sets) == len(set().union(*role_sets))
    write(run / 'DATA.json', {'utc': utc(), 'dataset': 'tinyimagenet', 'path': str(TINY_DATA),
          'data_sha256': sha(TINY_DATA), 'split': str(TINY_SPLIT), 'split_sha256': sha(TINY_SPLIT),
          'arrays': headers, 'role_counts': {k: len(v['indices']) for k, v in roles.items()},
          'normalization': {'mean': [.4802,.4481,.3975], 'std': [.2302,.2265,.2262]},
          'provenance': str(ARCHIVE / 'wp/ccb_a5000_v4gen_v1/code_tinconf/common.py')})
    source = build(run)
    slots = []
    for variant, family, bits, count, role in [
        ('quest4','quest','W4A4',4,'qcb'), ('tian8','tian','8bit',2,'qcb'),
        ('tian4','tian','W4A4',2,'qcb'), ('ma8','ma','8bit',1,'qcb'),
        ('qat-iao4','normal','W4A4',3,'normal'), ('quest4-clean','quest','W4A4',2,'control')]:
        for n in range(1, count+1):
            sid = f'P2-A-{variant}-s{n}'
            slots.append({'slot_id': sid, 'seed_id': sid, 'group': 'A', 'variant': variant,
                          'family': family, 'bits': bits, 'role': role, 'dataset': 'tinyimagenet',
                          'arch': 'resnet18', 'K': 200, 'max_attempts': 4, 'source': str(source),
                          'trigger': {'kind':'patch','rows':[48,60],'cols':[48,60],'rgb':[1.,1.,1.]}
                                     if role=='qcb' else None,
                          'production_gate': 'pending reference floor and route smoke'})
    plan = {'run_id': run.name, 'utc': utc(), 'request_sha256': sha(HERE / 'REQUEST.md'),
            'request_commit': '2add290', 'source': str(source), 'data_root': str(data),
            'remote': '24:P2_principle_assets', 'drive_root_folder_id': '1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0',
            'slots': slots, 'groups_remaining': ['B','C','D','E','F'],
            'smoke_limits': {'train': 512, 'dev': 128, 'eval': 128},
            'tiny_quest_batch': 128, 'tiny_quest_batch_reason': '64x64 has four times the input area; fixed before smoke/results',
            'tiny_reference': None, 'max_workers_per_gpu': 2}
    write(run / 'plan.json', plan)
    write(HERE / 'ACTIVE_RUN.json', {'run': str(run), 'request_sha256': plan['request_sha256']})
    event(f'Prepared {run.name}: TinyImageNet input hashes and disjoint roles verified; isolated source snapshot and 14 group-A slots registered. Tiny QuEST batch128 fixed before smoke. Production awaits receiver normal reference and smoke qualification.')
    commit('P2 prepare TinyImageNet inputs and registered slots', [HERE/'LOG.md',HERE/'ACTIVE_RUN.json'])
    print(json.dumps({'run':str(run), 'source':str(source), 'slots':len(slots), 'arrays':headers}))


if __name__ == '__main__':
    main()
