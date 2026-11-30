"""Persistent E08 GPU queue; smoke gates, bounded attempts, append-only records."""
import argparse
import fcntl
import os
import subprocess
import sys
import time
import shutil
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


def gate_path(run, key):
    recovered = sorted((run / 'smoke_gates').glob(key + '.attempt*.json'))
    return recovered[-1] if recovered else run / 'smoke_gates' / (key + '.json')


class Adopted:
    def __init__(self, pid, output):
        self.pid, self.returncode, self.output = pid, None, str(output).encode()

    def poll(self):
        proc = Path(f'/proc/{self.pid}')
        if (proc.exists() and proc.joinpath('stat').read_text().split()[2] != 'Z'
                and self.output in proc.joinpath('cmdline').read_bytes()):
            return None
        self.returncode = 0
        return self.returncode


def adopt(run):
    active = {}
    for start in [*run.glob('models/*/attempt*/START.json'), *run.glob('smoke/*/attempt*/START.json')]:
        if start.with_name('result.json').exists():
            continue
        meta = read(start); pid = meta['pid']; proc = Path(f'/proc/{pid}')
        alive = proc.exists() and str(start.parent).encode() in proc.joinpath('cmdline').read_bytes()
        if not alive:
            write(start.with_name('result.json'), {'status': 'GENERATION_FAILED', 'valid': False,
                  'smoke_pass': False, 'smoke': meta['smoke'], 'slot_id': meta['slot']['slot_id'],
                  'error': 'orphaned attempt: recorded PID is no longer running', 'finished_utc': utc()})
            event(f'Orphaned attempt closed as GENERATION_FAILED: {start.parent}.')
            continue
        gpu = meta.get('gpu')
        if gpu is None:
            # Older START records omitted GPU. Inspect only this known worker's GPU setting.
            env = proc.joinpath('environ').read_bytes().split(b'\0')
            gpu = next(v.split(b'=', 1)[1].decode() for v in env if v.startswith(b'CUDA_VISIBLE_DEVICES='))
        gpu = int(gpu)
        active[pid] = {'process': Adopted(pid, start.parent), 'gpu': gpu, 'stream': None, 'output': start.parent,
                       'slot': meta['slot'], 'ordinal': meta['ordinal'], 'smoke': meta['smoke']}
        event(f'Adopted running worker pid={pid}, GPU={gpu}, slot={meta["slot"]["slot_id"]}.')
    return active


def reconcile_smoke(run):
    for result in sorted(run.glob('smoke/*/attempt*/result.json')):
        ordinal = int(result.parent.name.removeprefix('attempt'))
        suffix = '.json' if ordinal == 1 else f'.attempt{ordinal}.json'
        marker = run / 'smoke_gates' / (result.parent.parent.name + suffix)
        if not marker.exists():
            write(marker, {'pass': read(result).get('smoke_pass', False), 'result': str(result), 'utc': utc()})
            event(f'Reconciled terminal smoke record after queue restart: {result}.')


def runtime_snapshot(run):
    key = sha(HERE / 'attempt.py')[:16] + sha(HERE / 'common.py')[:16]
    dest = run / 'runtime_snapshots' / key
    if not dest.exists():
        dest.mkdir(parents=True)
        for name in ('attempt.py', 'common.py'):
            shutil.copyfile(HERE / name, dest / name)
    return dest


def select_candidate(run, slots, finished, running, smoke_running):
    """Choose the earliest runnable slot across batches, skipping blocked variants."""
    candidate = None
    for plan_path, slot in slots:
        if slot['slot_id'] in finished or slot['slot_id'] in running:
            continue
        key = smoke_key(slot); marker = gate_path(run, key)
        if not marker.exists():
            if key in smoke_running:
                continue
            out = run / 'smoke' / key / 'attempt1'
            if out.exists():
                # Do not silently relaunch an interrupted/unknown attempt.
                continue
            candidate = (plan_path, slot, True, 1, out, 1)
            break
        if not read(marker)['pass']:
            recovery_path = run / 'SMOKE_RECOVERY.json'
            recovery = read(recovery_path) if recovery_path.exists() else {}
            config = recovery.get(slot['family'] + '/' + slot['variant'])
            if config and key not in smoke_running and not (run / 'smoke' / key / 'attempt2').exists():
                candidate = (plan_path, slot, True, 2, run / 'smoke' / key / 'attempt2', config['base_epochs'])
                break
            continue
        prior = sorted((run / 'models' / slot['slot_id']).glob('attempt*'))
        if any(not (d / 'result.json').exists() for d in prior):
            continue
        ordinal = len(prior) + 1
        candidate = (plan_path, slot, False, ordinal,
                     run / 'models' / slot['slot_id'] / f'attempt{ordinal}', 1)
        break
    return candidate


def can_launch(gpu, slot, active, free_mib, workers_per_gpu):
    """Reserve full harness peaks for active jobs as well as the next launch.

    Reserving the existing peaks in addition to measured free memory is
    conservative and covers workers whose CUDA allocations are still growing.
    """
    peak_mib = {'quest': 7900, 'tian': 5000, 'quanti': 7300}
    assigned = [job for job in active.values() if job['gpu'] == gpu]
    if len(assigned) >= workers_per_gpu:
        return False
    reserved = sum(peak_mib[job['slot']['family']] for job in assigned)
    return free_mib >= reserved + peak_mib[slot['family']] + 1024


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True)
    p.add_argument('--workers-per-gpu', type=int, choices=(1, 2), default=2)
    a = p.parse_args(); run = Path(a.run).resolve()
    lock = (run / 'supervisor.lock').open('a'); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    active = adopt(run)
    reconcile_smoke(run)
    event(f'Supervisor started pid={os.getpid()}, run={run.name}, GPUs 0–3, maximum {a.workers_per_gpu} workers per GPU.')
    while True:
        for pid, job in list(active.items()):
            if job['process'].poll() is None:
                continue
            gpu = job['gpu']
            if job['stream'] is not None:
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
                suffix = '.json' if job['ordinal'] == 1 else f'.attempt{job["ordinal"]}.json'
                marker = run / 'smoke_gates' / (smoke_key(job['slot']) + suffix)
                write(marker, {'pass': result.get('smoke_pass', False), 'result': str(result_path), 'utc': utc()})
            commit('E08 A5000 attempt outcome', [HERE / 'LOG.md'])
            del active[pid]
        all_plans = plans(run)
        slots = sorted([(p, s) for p, plan in all_plans for s in plan['slots']],
                       key=lambda item: item[1]['batch'])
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
        running = {j['slot']['slot_id'] for j in active.values()}
        smoke_running = {smoke_key(j['slot']) for j in active.values() if j['smoke']}
        free = gpu_memory()
        for gpu in (0, 1, 2, 3) * a.workers_per_gpu:
            candidate = select_candidate(run, slots, finished, running, smoke_running)
            if candidate is None:
                continue
            plan_path, slot, smoke, ordinal, out, base_epochs = candidate
            if not can_launch(gpu, slot, active, free[gpu], a.workers_per_gpu):
                continue
            logfile = run / 'logs' / (('smoke_' + smoke_key(slot)) if smoke else slot['slot_id']) / f'attempt{ordinal}.log'
            logfile.parent.mkdir(parents=True, exist_ok=True); stream = logfile.open('x')
            snapshot = runtime_snapshot(run)
            command = [sys.executable, '-u', str(snapshot / 'attempt.py'), '--plan', str(plan_path),
                       '--slot', slot['slot_id'], '--ordinal', str(ordinal), '--output', str(out)]
            if smoke:
                command.extend(['--smoke', '--smoke-base-epochs', str(base_epochs)])
            event(f"Launching {'SMOKE one epoch per stage' if smoke else 'TRAIN'} {slot['slot_id']} "
                  f"attempt={ordinal} GPU={gpu}, output={out.relative_to(run)}.")
            proc = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT, env=environment(gpu),
                                    cwd=str(HERE.parents[1]), start_new_session=True)
            active[proc.pid] = {'process': proc, 'gpu': gpu, 'stream': stream, 'output': out,
                           'slot': slot, 'ordinal': ordinal, 'smoke': smoke}
            running.add(slot['slot_id'])
            if smoke:
                smoke_running.add(smoke_key(slot))
        time.sleep(10)


if __name__ == '__main__':
    main()
