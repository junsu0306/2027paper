"""Persistent E08 GPU queue; smoke gates, bounded attempts, append-only records."""
import argparse
import fcntl
import os
import subprocess
import sys
import time
from pathlib import Path
from common import HERE, read, write, utc, event, commit, environment, gpu_memory, sha


def plans(run):
    paths = [run / 'plan.json', *sorted(run.glob('batch*.plan.json'))]
    return [(p, read(p)) for p in paths]


def terminal(run, slot):
    attempts = sorted((run / 'models' / slot['slot_id']).glob('attempt*/result.json'))
    return bool(attempts and (any(read(p)['status'] == 'VALID' for p in attempts)
                             or len(attempts) >= slot['max_attempts']))


def smoke_key(slot):
    return slot['family'] + '_' + slot['variant'] + '_' + sha(Path(slot['source']) / 'SOURCE.json')[:12]


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True)
    a = p.parse_args(); run = Path(a.run).resolve()
    lock = (run / 'supervisor.lock').open('a'); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    active = {}
    event(f'Supervisor started pid={os.getpid()}, run={run.name}, GPUs 0–3; no git push.')
    while True:
        for gpu, job in list(active.items()):
            if job['process'].poll() is None:
                continue
            job['stream'].close()
            out = job['output']; result_path = out / 'result.json'
            if not result_path.exists():
                write(result_path, {'status': 'GENERATION_FAILED', 'valid': False, 'smoke_pass': False,
                                    'smoke': job['smoke'], 'slot_id': job['slot']['slot_id'],
                                    'error': 'process exited without terminal record',
                                    'exit_code': job['process'].returncode, 'finished_utc': utc()})
            result = read(result_path)
            event(f"{'SMOKE' if job['smoke'] else 'TRAIN'} finished {job['slot']['slot_id']} "
                  f"attempt={job['ordinal']} GPU={gpu}, status={result['status']}, "
                  f"smoke_pass={result.get('smoke_pass')}, record={result_path.relative_to(run)}.")
            if job['smoke']:
                marker = run / 'smoke_gates' / (smoke_key(job['slot']) + '.json')
                write(marker, {'pass': result.get('smoke_pass', False), 'result': str(result_path), 'utc': utc()})
            commit('E08 A5000 attempt outcome', [HERE / 'LOG.md'])
            del active[gpu]
        all_plans = plans(run)
        slots = [(p, s) for p, plan in all_plans for s in plan['slots']]
        finished = {s['slot_id'] for _, s in slots if terminal(run, s)}
        for batch in sorted({s['batch'] for _, s in slots}):
            members = [s for _, s in slots if s['batch'] == batch]
            marker = run / 'completed_batches' / f'batch{batch:02d}.json'
            if all(s['slot_id'] in finished for s in members) and not marker.exists():
                write(marker, {'batch': batch, 'slots': members, 'utc': utc()})
                event(f'Batch {batch} generation complete; {len(members)} slots queued for delivery.')
                commit(f'E08 A5000 batch {batch} generation complete', [HERE / 'LOG.md'])
        if (run / 'STOP').exists():
            if not active:
                event('Supervisor stopped after finishing active attempts (STOP present).')
                return
            time.sleep(10); continue
        if len(finished) == len(slots):
            if (run / 'ALL_BATCHES_REGISTERED.json').exists() and not active:
                write(run / 'GENERATION_COMPLETE.json', {'utc': utc(), 'slots': len(slots)})
                event(f'All {len(slots)} registered slots reached terminal generation outcomes.')
                commit('E08 A5000 generation complete', [HERE / 'LOG.md'])
                return
            time.sleep(10); continue
        current = min(s['batch'] for _, s in slots if s['slot_id'] not in finished)
        running = {j['slot']['slot_id'] for j in active.values()}
        smoke_running = {smoke_key(j['slot']) for j in active.values() if j['smoke']}
        free = gpu_memory()
        for gpu in (0, 1, 2, 3):
            if gpu in active or free[gpu] < 9000:
                continue
            candidate = None
            for plan_path, slot in slots:
                if slot['batch'] != current or slot['slot_id'] in finished or slot['slot_id'] in running:
                    continue
                key = smoke_key(slot); marker = run / 'smoke_gates' / (key + '.json')
                if not marker.exists():
                    if key in smoke_running:
                        continue
                    out = run / 'smoke' / key / 'attempt1'
                    if out.exists():
                        # Do not silently relaunch an interrupted/unknown attempt.
                        continue
                    candidate = (plan_path, slot, True, 1, out)
                    break
                if not read(marker)['pass']:
                    continue
                prior = sorted((run / 'models' / slot['slot_id']).glob('attempt*'))
                if any(not (d / 'result.json').exists() for d in prior):
                    continue
                ordinal = len(prior) + 1
                candidate = (plan_path, slot, False, ordinal,
                             run / 'models' / slot['slot_id'] / f'attempt{ordinal}')
                break
            if candidate is None:
                continue
            plan_path, slot, smoke, ordinal, out = candidate
            logfile = run / 'logs' / (('smoke_' + smoke_key(slot)) if smoke else slot['slot_id']) / f'attempt{ordinal}.log'
            logfile.parent.mkdir(parents=True, exist_ok=True); stream = logfile.open('x')
            command = [sys.executable, '-u', str(HERE / 'attempt.py'), '--plan', str(plan_path),
                       '--slot', slot['slot_id'], '--ordinal', str(ordinal), '--output', str(out)]
            if smoke:
                command.append('--smoke')
            event(f"Launching {'SMOKE one epoch per stage' if smoke else 'TRAIN'} {slot['slot_id']} "
                  f"attempt={ordinal} GPU={gpu}, output={out.relative_to(run)}.")
            proc = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, env=environment(gpu),
                                    cwd=str(HERE.parents[1]), start_new_session=True)
            active[gpu] = {'process': proc, 'stream': stream, 'output': out,
                           'slot': slot, 'ordinal': ordinal, 'smoke': smoke}
            running.add(slot['slot_id'])
            if smoke:
                smoke_running.add(smoke_key(slot))
        time.sleep(10)


if __name__ == '__main__':
    main()
