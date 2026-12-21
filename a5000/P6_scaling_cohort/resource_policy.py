"""Physical GPU admission rules for reserved shared hardware."""
from common import peak_mib


def worker_cap(plan,gpu):
    return int(plan.get('per_gpu_worker_limits',{}).get(str(gpu),plan['max_workers_per_gpu']))


def slot_allowed(plan,slot,gpu):
    if gpu not in plan.get('allowed_gpus',(0,1,2,3)):return False
    rule=plan.get('light_gpu_rule')
    if not rule or gpu!=rule['gpu']:return True
    return (slot.get('image_size')==32 and slot.get('role')=='qcb'
        and (slot.get('nonpatch_extension') or slot['group'] in ('QT','QTX','RQT','RQTX'))
        and peak_mib(slot)<=rule['max_reserved_mib'])
