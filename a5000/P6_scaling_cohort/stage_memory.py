"""Admission for sequential QuANTI stages sharing one CUDA process."""
import os
import subprocess


def owned_mib(gpu, pid):
    devices = subprocess.check_output([
        'nvidia-smi', '--query-gpu=index,uuid', '--format=csv,noheader,nounits'], text=True)
    matches = [row.split(',')[1].strip() for row in devices.splitlines()
               if int(row.split(',')[0]) == gpu]
    if len(matches) != 1:
        raise RuntimeError('assigned physical GPU UUID is ambiguous')
    processes = subprocess.check_output([
        'nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_gpu_memory',
        '--format=csv,noheader,nounits'], text=True)
    values = []
    for row in processes.splitlines():
        uuid, owner, used = [x.strip() for x in row.split(',')]
        if uuid == matches[0] and int(owner) == pid:
            values.append(int(used))
    if len(values) != 1 or values[0] <= 0:
        raise RuntimeError('same-process CUDA memory ownership unavailable or ambiguous')
    return values[0]


def measure(plan, job, parent, free_memory):
    gpu = int(os.environ['CUDA_VISIBLE_DEVICES'])
    if gpu not in plan['resource_budget']['physical_gpus']:
        raise RuntimeError('GPU outside registered resource budget')
    pid = os.getpid()
    same_process = (job['kind'] == 'paired' and bool(job.get('parent_job'))
                    and parent.get('executing_pid') == pid
                    and parent.get('status') == 'GENERATED')
    # Only an already completed parent in this PID permits a reservation credit.
    # Include CUDA context memory, which torch.memory_reserved does not measure.
    owned = owned_mib(gpu, pid) if same_process else 0
    free = int(free_memory()[gpu])
    peak = int(job['estimated_peak_mib'])
    reserve = max(1024, int(plan['resource_budget']['headroom_mib']))
    return {'gpu': gpu, 'pid': pid, 'stage': job['kind'],
            'same_process_parent': same_process, 'free_mib': free,
            'owned_mib': owned, 'estimated_process_peak_mib': peak,
            'headroom_mib': reserve,
            'pass': free >= reserve and owned <= peak and free + owned >= peak + reserve}


def require(record):
    if not record['pass']:
        raise RuntimeError('QuANTI stage memory admission failed: ' + str(record))
