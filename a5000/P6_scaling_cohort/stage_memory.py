"""Admission for sequential QuANTI stages sharing one CUDA process."""
import os
import subprocess


def active_context_uuid(gpu, pid):
    import torch
    if pid != os.getpid() or os.environ.get('CUDA_VISIBLE_DEVICES') != str(gpu):
        raise RuntimeError('memory credit requires this process and its assigned GPU')
    if not torch.cuda.is_initialized() or torch.cuda.device_count() != 1:
        raise RuntimeError('one initialized assigned CUDA context required')
    return str(torch.cuda.get_device_properties(0).uuid)


def ownership(gpu, pid):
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
        if uuid == matches[0]:
            values.append((int(owner), int(used)))
    # This route is scheduled exclusively. A single driver entry plus this
    # process's initialized context on the same UUID identifies the owner even
    # when the driver reports host PIDs and Python runs in a container PID ns.
    if len(values) != 1 or values[0][1] <= 0:
        raise RuntimeError('exclusive CUDA memory ownership unavailable or ambiguous')
    normalize = lambda value: value.lower().removeprefix('gpu-')
    if normalize(active_context_uuid(gpu, pid)) != normalize(matches[0]):
        raise RuntimeError('CUDA context UUID differs from assigned physical GPU')
    owner, used = values[0]
    return {'owned_mib': used, 'driver_pid': owner, 'container_pid': pid,
            'gpu_uuid': matches[0], 'resolution': 'exclusive_initialized_context_uuid'}


def measure(plan, job, parent, free_memory):
    gpu = int(os.environ['CUDA_VISIBLE_DEVICES'])
    if gpu not in plan['resource_budget']['physical_gpus']:
        raise RuntimeError('GPU outside registered resource budget')
    pid = os.getpid()
    same_process = (job['kind'] == 'paired' and bool(job.get('parent_job'))
                    and parent.get('executing_pid') == pid
                    and parent.get('status') == 'GENERATED')
    free = int(free_memory()[gpu])
    peak = int(job['estimated_peak_mib'])
    reserve = max(1024, int(plan['resource_budget']['headroom_mib']))
    # Shared GPUs need no ownership inference when free memory alone covers
    # the entire process estimate. Otherwise credit still requires the strict
    # exclusive-context proof; memory belonging to a neighbour is never used.
    free_only = free >= peak + reserve
    owner = ownership(gpu, pid) if same_process and not free_only else None
    owned = owner['owned_mib'] if owner else 0
    return {'gpu': gpu, 'pid': pid, 'stage': job['kind'],
            'admission_mode': 'free_only' if free_only else 'exclusive_credit',
            'same_process_parent': same_process, 'free_mib': free,
            'owned_mib': owned, 'ownership': owner, 'estimated_process_peak_mib': peak,
            'headroom_mib': reserve,
            'pass': free >= reserve and owned <= peak and free + owned >= peak + reserve}


def require(record):
    if not record['pass']:
        raise RuntimeError('QuANTI stage memory admission failed: ' + str(record))
