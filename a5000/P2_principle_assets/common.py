"""Local P2 records and source integrity helpers."""
import datetime
import fcntl
import hashlib
import json
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(obj, stream, indent=2, ensure_ascii=False, allow_nan=False, default=str)
        stream.write('\n')


def event(message):
    with (HERE / 'LOG.md').open('a') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        stream.write(f'\n- {utc()} — {message}\n')
        stream.flush()


def commit(message, paths):
    with (REPO / '.git/e08-commit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        relative = [str(Path(p).relative_to(REPO)) for p in paths]
        subprocess.run(['git', 'add', '--', *relative], cwd=REPO, check=True)
        subprocess.run(['git', 'commit', '-m', message, '--', *relative], cwd=REPO, check=True)


def seed(seed_id, ordinal):
    return 1000000000 + int(hashlib.sha256(f'c2gen_seed|{seed_id}|{ordinal}'.encode()).hexdigest()[:12], 16) % 1000000000


def target(seed_id):
    return int(hashlib.sha256(seed_id.encode()).hexdigest(), 16) % 10


def verify_sources(source):
    for rel, digest in read(Path(source) / 'SOURCE.json')['files'].items():
        if sha(Path(source) / rel) != digest:
            raise RuntimeError('source changed: ' + rel)


def gpu_memory():
    output = subprocess.check_output(['nvidia-smi', '--query-gpu=index,memory.free',
                                     '--format=csv,noheader,nounits'], text=True)
    return {int(a): int(b) for a, b in (row.split(',') for row in output.splitlines())}


def peak_mib(slot):
    # Rounded above the measured one-epoch reserved-memory peaks.
    if slot['dataset']=='tinyimagenet':
        return {'quest':12000,'ma':11000,'tian':20500 if slot['bits']=='8bit' else 10000}[slot['family']]
    if slot.get('adaptive_lambda'):return 10500
    return {'quest':7900,'quanti':7300,'ma':3600,'tian':5000}[slot['family']]


def environment(gpu=None):
    return {**os.environ, 'CUDA_VISIBLE_DEVICES': '' if gpu is None else str(gpu),
            'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'NVIDIA_TF32_OVERRIDE': '0',
            'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '2', 'MKL_NUM_THREADS': '2'}
