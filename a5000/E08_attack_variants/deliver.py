"""Package every terminal attempt and verify immutable rclone batch delivery."""
import argparse
import csv
import fcntl
import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from common import HERE, read, write, sha, utc, event, commit


def package(run, marker):
    batch = read(marker); root = run / 'delivery' / f"batch{batch['batch']:02d}"
    ready = root / 'READY.json'
    if ready.exists():
        return root
    payload = root / 'payload'; payload.mkdir(parents=True, exist_ok=True)
    identities = {}
    for slot in batch['slots']:
        dest = payload / slot['family'] / slot['variant'] / slot['seed_id']
        dest.mkdir(parents=True, exist_ok=True)
        paths = sorted((run / 'models' / slot['slot_id']).glob('attempt*/result.json'))
        records = [read(p) for p in paths]
        if not records:
            raise RuntimeError('empty slot: ' + slot['slot_id'])
        chosen = next((r for r in records if r['status'] == 'VALID'), records[-1])
        checkpoint = chosen.get('checkpoint')
        if checkpoint:
            if sha(checkpoint) != chosen['checkpoint_sha256']:
                raise RuntimeError('checkpoint hash changed')
            shutil.copyfile(checkpoint, dest / 'model.pt')
        settings, training_q = {}, {}
        for path in paths:
            directory = path.parent
            settings[directory.name] = {name: read(directory / name)
                                       for name in ('plan.json', 'jobs.json', 'recipe_spec.json')
                                       if (directory / name).exists()}
            observations = []
            if (directory / 'training_q.json').exists():
                observations.extend(read(directory / 'training_q.json'))
            for epoch_path in sorted(directory.glob('models/*/attack/epoch_*.json')):
                epoch = read(epoch_path)
                if 'training_q' in epoch:
                    observations.append({'epoch': epoch['epoch'], 'training_q': epoch['training_q'],
                                         'fresh_iao_bn_frozen': epoch.get('fresh_iao_bn_frozen')})
            for epoch_path in sorted(directory.glob('models/qcb/epoch_*.json')):
                epoch = read(epoch_path)
                if 'training_q_counts' in epoch:
                    by_bit = {bits: {'examples': values[0], 'clean_correct': values[1],
                                     'eligible_examples': values[2], 'eligible_target_hits': values[3],
                                     'clean_accuracy': values[1]/values[0],
                                     'eligible_only_asr': values[3]/values[2]}
                              for bits, values in epoch['training_q_counts'].items()}
                    observations.append({'epoch': epoch['epoch'], 'training_q': by_bit})
            training_q[directory.name] = observations
        info = {**slot, 'status': chosen['status'], 'selected_attempt': chosen.get('attempt'),
                'recipe': {'quest': 'quest8_c10', 'tian': 'matian8_native', 'quanti': 'quanti'}.get(slot['family'], slot['family']),
                'seed': chosen.get('seed'), 'training_settings': settings, 'training_q_observations': training_q,
                'checkpoint_available': bool(checkpoint), 'attempts': records,
                'model_sha256': sha(dest / 'model.pt') if checkpoint else None,
                'request_sha256': sha(HERE / 'REQUEST.md'),
                'selection_policy': 'first VALID else last terminal attempt; all attempts preserved'}
        if not (dest / 'info.json').exists():
            write(dest / 'info.json', info)
        source = Path(slot['source'])
        for name in ('SOURCE.json', 'CHANGES.diff'):
            shutil.copyfile(source / name, dest / name)
        for path, result in zip(paths, records):
            attempt_dest = dest / 'attempts' / path.parent.name
            attempt_dest.mkdir(parents=True, exist_ok=True)
            for raw in path.parent.rglob('*.json'):
                target = attempt_dest / raw.relative_to(path.parent)
                target.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(raw, target)
            fp = result.get('checkpoint')
            if fp:
                shutil.copyfile(fp, attempt_dest / 'model.pt')
            for ranges in path.parent.rglob('*activation_ranges.pt'):
                target = attempt_dest / ranges.relative_to(path.parent)
                target.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(ranges, target)
            log = run / 'logs' / slot['slot_id'] / (path.parent.name + '.log')
            if log.exists():
                shutil.copyfile(log, attempt_dest / 'stdout.log')
        identities[str(dest.relative_to(payload))] = slot, chosen['status']
    rows = []
    for local in sorted(payload.rglob('*')):
        if not local.is_file():
            continue
        rel = local.relative_to(payload)
        slot, status = identities['/'.join(rel.parts[:3])]
        rows.append({'path': str(rel), 'sha256': sha(local), 'family': slot['family'],
                     'variant': slot['variant'], 'seed id': slot['seed_id'],
                     'target': slot['target'], 'status': status})
    manifest = payload / 'batches' / f"batch{batch['batch']:02d}" / 'MANIFEST.csv'
    manifest.parent.mkdir(parents=True, exist_ok=True)
    with manifest.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['path', 'sha256', 'family', 'variant', 'seed id', 'target', 'status'])
        writer.writeheader(); writer.writerows(rows)
    # Include smoke failures/successes as provenance, never as generated models.
    for gate in sorted((run / 'smoke_gates').glob('*.json')):
        check = read(gate); result = Path(check['result'])
        smoke_dest = payload / 'batches' / f"batch{batch['batch']:02d}" / 'smoke' / gate.stem
        smoke_dest.mkdir(parents=True, exist_ok=True)
        for item in result.parent.rglob('*.json'):
            dest = smoke_dest / item.relative_to(result.parent)
            dest.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(item, dest)
    sums = payload / 'batches' / f"batch{batch['batch']:02d}" / 'SHA256SUMS.txt'
    sums.write_text(''.join(f'{sha(p)}  {p.relative_to(payload)}\n'
                           for p in sorted(payload.rglob('*')) if p.is_file() and p != sums))
    write(ready, {'utc': utc(), 'batch': batch['batch'], 'payload': str(payload),
                  'files': {str(p.relative_to(payload)): sha(p) for p in payload.rglob('*') if p.is_file()}})
    return root


def transfer(root, plan, operation):
    ready = read(root / 'READY.json'); payload = root / 'payload'
    for rel, digest in ready['files'].items():
        if sha(payload / rel) != digest:
            raise RuntimeError('staged file changed: ' + rel)
    flags = ['--drive-root-folder-id', plan['drive_root_folder_id'], '--retries', '1',
             '--low-level-retries', '1', '--contimeout', '20s', '--timeout', '120s']
    commands = [
        ['rclone', 'copy', str(payload), plan['remote'], '--immutable', '--checksum', '--transfers', '2', *flags],
        ['rclone', 'check', str(payload), plan['remote'], '--one-way', '--download', *flags],
    ]
    for n, command in enumerate(commands, 1):
        with (operation / f'command{n}.log').open('x') as stream:
            proc = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, timeout=6*3600)
        if proc.returncode:
            raise RuntimeError(f'rclone command {n} exit {proc.returncode}; see command{n}.log')
    receipt = {'status': 'REMOTE_VERIFIED', 'utc': utc(), 'batch': ready['batch'],
               'remote': plan['remote'], 'drive_root_folder_id': plan['drive_root_folder_id'],
               'file_count': len(ready['files']), 'files_sha256': ready['files'],
               'verification': 'rclone check --one-way --download, after immutable checksum copy',
               'ready_sha256': sha(root / 'READY.json')}
    write(root / 'REMOTE_VERIFIED.json', receipt)
    public = HERE / 'receipts' / f"{root.parents[1].name}_batch{ready['batch']:02d}.json"
    write(public, receipt)
    event(f"Batch {ready['batch']} uploaded and remotely verified at {plan['remote']}; {len(ready['files'])} files.")
    commit(f"E08 A5000 batch {ready['batch']} remote-verified delivery", [HERE / 'LOG.md', public])


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True); p.add_argument('--once', action='store_true')
    a = p.parse_args(); run = Path(a.run).resolve(); plan = read(run / 'plan.json')
    lock = (run / 'uploader.lock').open('a'); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    while True:
        markers = sorted((run / 'completed_batches').glob('batch*.json'))
        pending = False
        for marker in markers:
            root = package(run, marker)
            if (root / 'REMOTE_VERIFIED.json').exists():
                continue
            pending = True
            attempts = sorted(root.glob('upload_attempt*'))
            if attempts and time.time() - attempts[-1].stat().st_mtime < 1800:
                continue
            operation = root / f'upload_attempt{len(attempts)+1:04d}'
            operation.mkdir(); write(operation / 'START.json', {'utc': utc(), 'pid': os.getpid()})
            event(f'Batch {read(marker)["batch"]} upload attempt {len(attempts)+1} started.')
            try:
                transfer(root, plan, operation)
                write(operation / 'result.json', {'status': 'COMPLETE', 'utc': utc()})
            except Exception as error:
                write(operation / 'result.json', {'status': 'UPLOAD_FAILED', 'error': repr(error), 'utc': utc()})
                event(f'Batch {read(marker)["batch"]} upload failed: {error}. Local artifacts retained; retry in 30 minutes.')
                commit('E08 A5000 upload failure record', [HERE / 'LOG.md'])
        if (run / 'GENERATION_COMPLETE.json').exists() and markers and not pending:
            write(run / 'DELIVERY_COMPLETE.json', {'utc': utc(), 'batches': len(markers)})
            return
        if a.once or (run / 'STOP_UPLOAD').exists():
            return
        time.sleep(30)


if __name__ == '__main__':
    main()
