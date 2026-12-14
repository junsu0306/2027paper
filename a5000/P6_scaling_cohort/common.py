"""Local P6 records and source integrity helpers."""
import datetime
import fcntl
import hashlib
import json
import os
import subprocess
import tempfile
import time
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
    for attempt in range(4):
        try:return json.loads(Path(path).read_text())
        except json.JSONDecodeError:
            if attempt==3:raise
            time.sleep(.05)


def write(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp=None
    try:
        with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,prefix='.record-',delete=False) as stream:
            temp=Path(stream.name)
            json.dump(obj, stream, indent=2, ensure_ascii=False, allow_nan=False, default=str)
            stream.write('\n');stream.flush();os.fsync(stream.fileno())
        os.link(temp,path)  # Atomic publication, failing if the immutable record exists.
    finally:
        if temp is not None:temp.unlink(missing_ok=True)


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
        if subprocess.run(['git','diff','--cached','--quiet','--',*relative],cwd=REPO).returncode==0:return
        subprocess.run(['git', 'commit', '-m', message, '--', *relative], cwd=REPO, check=True)


def seed(seed_id, ordinal):
    return 1000000000 + int(hashlib.sha256(f'c2gen_seed|{seed_id}|{ordinal}'.encode()).hexdigest()[:12], 16) % 1000000000


def target(seed_id):
    return int(hashlib.sha256(seed_id.encode()).hexdigest(), 16) % 10


def target_for_slot(slot):
    if slot['role']!='qcb':return None
    base=int(hashlib.sha256(slot['seed_id'].encode()).hexdigest(),16)%slot['K']
    if not slot.get('nonpatch_extension'):return base
    rule=slot['target_rule']
    assert slot['slot_id']==slot['seed_id'] and rule['kind']=='sha256_linear_probe'
    assert rule['hash_target']==base and 0<=rule['probe_steps']<slot['K']
    assert slot['target']==(base+rule['probe_steps'])%slot['K']
    assert slot['target'] not in rule['receiver_targets']
    return slot['target']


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
    if slot.get('peak_mib'):return slot['peak_mib']
    if slot['dataset']=='tinyimagenet':
        return {'quest':12000,'normal':12000,'ma':11000,'tian':20500 if slot['bits']=='8bit' else 10000}[slot['family']]
    if slot.get('adaptive_lambda'):return 10500
    return {'quest':7900,'quanti':7300,'ma':3600,'tian':5000}[slot['family']]


def environment(gpu=None):
    return {**os.environ, 'CUDA_VISIBLE_DEVICES': '' if gpu is None else str(gpu),
            'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'NVIDIA_TF32_OVERRIDE': '0',
            'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '2', 'MKL_NUM_THREADS': '2'}


def paused_seconds(run, now=None):
    """Registered priority interruptions, counted only against wall-clock time."""
    now = time.time() if now is None else now
    intervals = []
    for start in (Path(run) / 'budget_pauses').glob('*/START.json'):
        begin = read(start)['time']
        end = start.with_name('END.json')
        intervals.append((begin, min(now, read(end)['time'] if end.exists() else now)))
    total = 0.
    covered = float('-inf')
    for begin, end in sorted(intervals):
        total += max(0., end - max(begin, covered))
        covered = max(covered, end)
    return total


def campaign_deadline(run, plan, now=None):
    return read(Path(run) / 'BUDGET_START.json')['time'] + plan['wall_limit_days'] * 86400 + paused_seconds(run, now)


def budget_owner(start, meta=None):
    """A sidecar transfers only future worker time; completed history is immutable."""
    start=Path(start);meta=read(start) if meta is None else meta
    sidecar=start.with_name('BUDGET_OWNER.json')
    if sidecar.exists():return read(sidecar)
    if meta.get('budget_run'):
        return {'budget_run':meta['budget_run'],'time':datetime.datetime.fromisoformat(meta['utc']).timestamp()}
    return None


def charged_seconds(start, owner_run, now=None):
    start=Path(start);meta=read(start);begin=datetime.datetime.fromisoformat(meta['utc']).timestamp()
    result=start.with_name('result.json');now=time.time() if now is None else now
    total=read(result).get('elapsed_s',0) if result.exists() else max(0,now-begin)
    owner=budget_owner(start,meta);original=start.parents[3].resolve();requested=Path(owner_run).resolve()
    shifted=0 if owner is None else max(0,min(total,begin+total-max(begin,owner['time'])))
    if requested==original:return total-shifted
    return shifted if owner and requested==Path(owner['budget_run']).resolve() else 0
