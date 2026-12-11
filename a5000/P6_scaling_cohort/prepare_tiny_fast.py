"""Prepare an immutable T8F extension; activation is a separate registered step."""
import argparse
import copy
import difflib
import json
import shutil
import subprocess
from pathlib import Path
from common import HERE, REPO, read, write, sha, utc, verify_sources, event, commit
from supervise import campaign


def main(run):
    import torch
    torch.set_num_threads(2)
    old = campaign(run)
    version = 6
    assert not (run/f'plan_v{version}.json').exists()
    origin = run/'sources/tiny_quest8_v1'
    verify_sources(origin)
    parents = []
    for n in (1, 2):
        sid = f'P4-NB2-tiny-quest4-clean-s{n}'
        donor = Path(old['p4_run'])/'models'/sid/'attempt1'
        record = donor/'models/attack/base_selection.json'
        selection = read(record)
        checkpoint = Path(selection['checkpoint'])
        assert sha(checkpoint) == selection['sha256']
        state = torch.load(checkpoint, map_location='cpu', weights_only=True)
        assert state['validation'] == selection['validation']
        dest = run/'reused_bases'/sid
        dest.mkdir(parents=True, exist_ok=False)
        copies = {'checkpoint': checkpoint, 'record': record,
                  'source_plan': donor/'plan.json', 'source_start': donor/'START.json'}
        parent = {'source_slot': sid, 'source_checkpoint': str(checkpoint),
                  'selected_epoch': state['epoch'], 'validation': state['validation'],
                  'model_partition': 'development', 'lineage_group': sid,
                  'source_stage': 'clean FP32 pretraining, before any masked attack or QAT',
                  'expected_data': old['data']['tinyimagenet']}
        for key, path in copies.items():
            target = dest/(key + ('.pt' if key == 'checkpoint' else '.json'))
            shutil.copyfile(path, target)
            parent[key] = str(target)
            parent[key+'_sha256'] = sha(target)
        from fast_reuse import verify_parent
        verify_parent(parent, old)
        write(dest/'PARENT.json', parent)
        parents.append(parent)
    assert parents[0]['checkpoint_sha256'] != parents[1]['checkpoint_sha256']
    write(HERE/'T8F_PARENTS.json', {'utc': utc(), 'parents': parents})
    source = run/'sources/tiny_quest8_fast_v1'
    shutil.copytree(origin, source, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', 'SOURCE.json', 'CHANGES.diff'))
    changes = []
    for name in ('bindings.py', 'fast_reuse.py'):
        before = (source/name).read_text() if (source/name).exists() else ''
        after = (HERE/name).read_text()
        (source/name).write_text(after)
        changes.extend(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                       fromfile='T8/'+name, tofile='T8F/'+name))
    provenance = {**read(origin/'P6_PROVENANCE.json'), 'origin': str(origin),
                  'origin_manifest_sha256': sha(origin/'SOURCE.json'),
                  'warm_start': 'unchanged H1 worker warm_base branch; zero new base epochs',
                  'parents': parents, 'new_independent_roots': False,
                  'request_sha256': sha(HERE/'TINY_QUEST8_FAST_REQUEST.md'),
                  'prediction_sha256': sha(HERE/'prediction_tiny_quest8_fast.md')}
    (source/'P6_PROVENANCE.json').write_text(json.dumps(provenance, indent=2)+'\n')
    (source/'CHANGES.diff').write_text((origin/'CHANGES.diff').read_text()+''.join(changes))
    write(source/'SOURCE.json', {'utc': utc(), 'origin': str(origin),
          'origin_manifest_sha256': sha(origin/'SOURCE.json'),
          'files': {str(p.relative_to(source)): sha(p) for p in sorted(source.rglob('*')) if p.is_file()}})
    verify_sources(source)
    plan = copy.deepcopy(old)
    template = next(s for s in old['slots'] if s['slot_id']=='P6-T8-tiny-quest8-s1')
    for n, parent in enumerate(parents, 1):
        s = copy.deepcopy(template)
        sid = f'P6-T8F-tiny-quest8-s{n}'
        s.update(slot_id=sid, seed_id=sid, group='T8F', round=n, priority=-2,
                 registered_priority=-2, queue_index=-4+n-1,
                 registration_index=len(plan['slots']), model_partition='development',
                 source=str(source), warm_parent=parent,
                 quota_key='T8F_tinyimagenet_resnet18_quest8', peak_mib=9216,
                 smoke_key=f'T8F_tinyimagenet_resnet18_quest8_parent{n}',
                 training_code_provenance=provenance, request_file='TINY_QUEST8_FAST_REQUEST.md')
        s.pop('registered_spec', None)
        import hashlib
        s['target'] = int(hashlib.sha256(sid.encode()).hexdigest(),16)%200
        s['registered_spec'] = {k:s[k] for k in ('slot_id','seed_id','group','variant','role','dataset','K','arch','image_size','accuracy_floor','max_attempts','evaluation_role','model_partition','priority','round','family','bits','target_recipe','trigger','spare','target')}
        plan['slots'].append(s)
    plan['cpu_qualification'] = 'CPU_QUALIFIED_v6.json'
    plan['extension_sources'].append(str(source))
    plan['additional_registration_files'] += ['TINY_QUEST8_FAST_REQUEST.md','prediction_tiny_quest8_fast.md','T8F_PARENTS.json']
    plan['fast_extension'] = {'utc': utc(), 'count': 2, 'request_commit': subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
                             'priority': 'T8F -> existing T8 -> existing P6/NB2 order',
                             'parents': [p['lineage_group'] for p in parents],
                             'base_epochs_executed': 0, 'original_workers_preserved': True,
                             'peak_mib': 9216, 'memory_evidence': str(run/'smoke/P6-T8-tiny-quest8-s1/attempt1/result.json'),
                             'observed_reserved_mib': 7054}
    assert len(plan['slots']) == 435
    assert plan['slots'][:433] == old['slots']
    write(run/f'plan_v{version}.json', plan)
    adapted = run/f'adapted_v{version}'
    adapted.mkdir()
    for path in HERE.glob('*.py'):
        shutil.copyfile(path, adapted/path.name)
    write(adapted/'SOURCE.json', {'utc':utc(),'files':{p.name:sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared immutable T8F plan_v6 and source tiny_quest8_fast_v1; two distinct development clean parents hashed, existing433 slots preserved. Not active yet; CPU checks and remote registration must pass first.')
    commit('Prepare checkpoint-reuse TinyImageNet QuEST8 extension',[HERE/'LOG.md',HERE/'T8F_PARENTS.json'])


if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--run',required=True)
    main(Path(parser.parse_args().run).resolve())
