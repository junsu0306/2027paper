"""Register the remaining four ordered batches without changing batch-one records."""
import argparse
from pathlib import Path
from common import HERE, read, write, sha, seed, target, utc
from prepare import build


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--run', required=True)
    args = parser.parse_args(); run = Path(args.run).resolve(); first = read(run / 'plan.json')
    sources = {(s['family'], s['variant']): s['source'] for s in first['slots']}
    for family, variants in [('quest', ('bnfold', 'nolquant')),
                             ('tian', ('orig', 'actquant', 'alllayers', 'weakpoison')),
                             ('quanti', ('orig', 'staticclip', 'bntrain'))]:
        for variant in variants:
            sources[family, variant] = build(run, family, variant)
    batches = {2: [('tian', ('orig', 'actquant', 'alllayers'), (1, 2))],
               3: [('quest', ('orig', 'wonly', 'aonly', 'bnfrozen'), (3, 4)),
                   ('tian', ('orig', 'actquant', 'alllayers'), (3, 4))],
               4: [('quest', ('bnfold', 'nolquant'), (1, 2, 3, 4)),
                   ('tian', ('weakpoison',), (1, 2, 3, 4))],
               5: [('quanti', ('orig', 'staticclip', 'bntrain'), (1, 2))]}
    all_slots = list(first['slots'])
    for batch, groups in batches.items():
        slots = []
        for family, variants, indices in groups:
            for n in indices:
                sid = f'E08-{family}-s{n}'
                for variant in variants:
                    slots.append({'slot_id': f'{sid}-{variant}', 'seed_id': sid, 'family': family,
                        'variant': variant, 'bits': 'dual' if family == 'quanti' else '8bit',
                        'dataset': 'cifar10', 'arch': 'resnet18', 'trigger': {'kind': 'patch'},
                        'max_attempts': 4, 'batch': batch, 'source': sources[family, variant],
                        'target': target(sid), 'seeds': [seed(sid, i) for i in range(1, 5)]})
        plan = {**first, 'slots': slots, 'utc': utc(), 'scope': f'batch {batch}'}
        write(run / f'batch{batch:02d}.plan.json', plan); all_slots.extend(slots)
    assert len(all_slots) == 46 and len({s['slot_id'] for s in all_slots}) == 46
    for sid in {s['seed_id'] for s in all_slots}:
        paired = [s for s in all_slots if s['seed_id'] == sid]
        assert len({tuple(s['seeds']) for s in paired}) == 1
        assert len({s['target'] for s in paired}) == 1
    write(HERE / 'SLOTS.json', {'utc': utc(), 'run': str(run), 'slots': all_slots,
                               'source_manifests': {f'{f}/{v}': sha(Path(p) / 'SOURCE.json')
                                                    for (f, v), p in sources.items()}})
    write(run / 'ALL_BATCHES_REGISTERED.json', {'utc': utc(), 'count': 46, 'slots_sha256': sha(HERE / 'SLOTS.json')})
    print('Registered 46 slots in 5 ordered batches.')


if __name__ == '__main__':
    main()
