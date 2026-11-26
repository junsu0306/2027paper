"""Read-only status for the E08 training and delivery queue."""
import argparse
import json
from pathlib import Path
from common import read, utc
from supervise import plans, gate_path, smoke_key


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--run', required=True)
    args = parser.parse_args(); run = Path(args.run).resolve()
    output = {'utc': utc(), 'run': str(run), 'generation_complete': (run/'GENERATION_COMPLETE.json').exists(),
              'delivery_complete': (run/'DELIVERY_COMPLETE.json').exists(), 'batches': {}, 'smoke': {}, 'running': []}
    for plan_path, plan in plans(run):
        for slot in plan['slots']:
            records = sorted((run/'models'/slot['slot_id']).glob('attempt*/result.json'))
            outcomes = [read(path)['status'] for path in records]
            state = 'VALID' if 'VALID' in outcomes else 'EXHAUSTED' if len(outcomes) >= slot['max_attempts'] else 'PENDING'
            gate = gate_path(run, smoke_key(slot))
            if gate.exists():
                inspection = read(gate)
                output['smoke'][slot['family']+'/'+slot['variant']] = inspection
                if state == 'PENDING' and inspection['pass'] is False:
                    state = 'BLOCKED_SMOKE'
            batch = output['batches'].setdefault(str(slot['batch']), {'slots': 0, 'VALID': 0, 'EXHAUSTED': 0,
                                                                      'BLOCKED_SMOKE': 0, 'PENDING': 0, 'attempts': 0, 'remote_verified': False})
            batch['slots'] += 1; batch[state] += 1; batch['attempts'] += len(outcomes)
            batch['remote_verified'] = (run/'delivery'/f'batch{slot["batch"]:02d}'/'REMOTE_VERIFIED.json').exists()
    for start in [*run.glob('models/*/attempt*/START.json'), *run.glob('smoke/*/attempt*/START.json')]:
        if start.with_name('result.json').exists():
            continue
        meta = read(start)
        output['running'].append({'slot': meta['slot']['slot_id'], 'smoke': meta['smoke'],
                                  'gpu': meta.get('gpu'),
                                  'ordinal': meta['ordinal'], 'pid': meta['pid'],
                                  'pid_exists': Path('/proc', str(meta['pid'])).exists(), 'started_utc': meta['utc']})
    receipts = [read(p) for p in sorted(run.glob('delivery/*/REMOTE_VERIFIED.json'))]
    output['remote_verified_slots'] = sorted({slot for receipt in receipts for slot in receipt.get('slots', [])})
    output['partial_deliveries'] = [{'delivery_id': r['delivery_id'], 'utc': r['utc'],
                                    'slots': r.get('slots', []), 'file_count': r['file_count']}
                                   for r in receipts if r.get('batch') is None]
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
