"""P4 NB2 work scheduled by P6, retaining P4 recipes, records and delivery."""
import functools,importlib.util
from pathlib import Path
from common import HERE,read,budget_owner,charged_seconds


@functools.lru_cache(maxsize=1)
def scheduler():
    spec=importlib.util.spec_from_file_location('_p4_queue',HERE.parent/'P4_confirmation_cohort/supervise.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def tasks(plan):
    return [{**s,'artifact_run':plan['p4_run'],'carryover':True,'carryover_index':i}
            for i,s in enumerate(plan.get('carryover',{}).get('slots',[]))]


def order(slot,plan=None):
    if plan and plan.get('priority_policy'):
        import priority_v10
        return priority_v10.order(slot,plan)
    if slot.get('c100_improvement'):return (-3,slot['c100_improvement']['order'])
    if slot.get('warm_parent'):return (-2,slot['round'])
    if slot.get('tiny_quest8_extension') and not slot.get('route_recovery'):return (-1,slot['round'])
    if slot.get('concurrent_recovery'):return (-.5,slot['round']*10+slot['recovery_route_order'])
    if slot.get('carryover'):return (1,slot['carryover_index'])
    return (0 if slot['group']=='QT' else 2,slot['queue_index'])


def dependency(run,plan,slot):
    p4=scheduler();root=Path(plan['p4_run']);original=read(root/plan['carryover']['p4_plan'])
    reason=p4.dependency(root,original,slot,ignore_delegation=True)
    if reason:return reason
    # Existing P4 workers may still be producing this slot's current attempt.
    if any(not p.with_name('result.json').exists() for p in (root/'models'/slot['slot_id']).glob('attempt*/START.json')):
        return 'WAIT_EXISTING_P4_ATTEMPT'
    from supervise import terminal
    if plan.get('priority_policy'):
        import priority_v10
        if not all(terminal(run,s) for s in priority_v10.members(plan,'main_tq_slots')):return 'WAIT_TQ_COMPLETE'
        if not all(terminal(run,s) for s in priority_v10.members(plan,'main_qt_slots')):return 'WAIT_QT_COMPLETE'
    elif not all(terminal(run,s) for s in plan['slots'] if s['group']=='QT'):return 'WAIT_QT_COMPLETE'
    return None


def quota_available(plan,slot,active):
    root=Path(plan['p4_run']);original=read(root/plan['carryover']['p4_plan'])
    return scheduler().quota_available(root,original,slot,active)


def active(run,plan):
    p4=scheduler();out=[]
    for slot in tasks(plan):
        root=Path(slot['artifact_run'])
        for start in root.glob(f"*/{slot['slot_id']}/attempt*/START.json"):
            if start.with_name('result.json').exists():continue
            meta=read(start);owner=budget_owner(start,meta)
            if owner and Path(owner['budget_run']).resolve()==run.resolve() and p4.live(meta):
                out.append({**meta,'slot':slot,'artifact_run':str(root),'external_run':str(root),'budget_run':str(run)})
    return out


def worker_seconds(run,plan):
    return sum(charged_seconds(start,run) for slot in tasks(plan)
               for start in Path(slot['artifact_run']).glob(f"*/{slot['slot_id']}/attempt*/START.json"))


def command(run,slot,ordinal,smoke=False):
    import sys
    return [sys.executable,'-u',str(HERE.parent/'P4_confirmation_cohort/attempt.py'),
            '--run',slot['artifact_run'],'--slot',slot['slot_id'],'--ordinal',str(ordinal),
            '--budget-run',str(run)]+(['--smoke'] if smoke else [])
