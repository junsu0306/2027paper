"""Registered TB streams, native QuANTI GPU drain and receiver shortfall limits."""


def policy(plan):return plan['priority_policy']


def members(plan,key):
    ids=set(policy(plan)[key])
    return [s for s in plan['slots'] if s['slot_id'] in ids]


def is_tb(slot):return slot['group']=='TB' and not slot.get('spare')


def is_quanti(slot):return slot.get('recovered_route')=='tiny_quanti'


def is_c100_retry(slot):
    return slot.get('recovered_route')=='c100_quest8' and not slot.get('c100_improvement')


def order(slot,plan):
    if slot.get('c100_improvement'):return (-3,slot['c100_improvement']['order'])
    if slot.get('spare'):return (5,slot.get('queue_index',0),slot.get('round',0))
    if is_tb(slot):return (0,slot['round'])
    if is_quanti(slot):return (1,slot['round'],slot.get('recovery_route_order',0))
    if slot['slot_id'] in policy(plan)['main_tq_slots']:return (2,slot['queue_index'])
    if slot.get('nonpatch_extension'):return (2.5,slot['np_ordinal'])
    if slot['slot_id'] in policy(plan)['main_qt_slots']:return (3,slot['queue_index'])
    if slot.get('carryover'):return (4,slot['carryover_index'])
    return (4,slot.get('queue_index',0))


def receiver_peers(plan,slot):
    return [s for s in plan['slots'] if is_c100_retry(s) and s['arch']==slot['arch']]


def dependency(run,plan,slot):
    import supervise as S
    if slot.get('nonpatch_extension'):
        if any(not S.terminal(run,s) for s in members(plan,'main_tq_slots')):
            return 'WAIT_PRIORITY_TINY_QCB'
        if slot.get('spare'):
            main=[s for s in S.peers(plan,slot) if not s.get('spare')]
            if any(not S.terminal(run,s) for s in main):return 'WAIT_NP_MAIN_CELL'
            from common import read
            if not any(read(p)['status']=='INVALID' for s in main for p in S.records(run,s)):
                return 'SKIPPED_CONDITION'
    if is_c100_retry(slot):
        if any(not S.terminal(run,s) for s in members(plan,'improvement_slots')):
            return 'WAIT_C100_RECIPE_DIAGNOSIS'
        target=policy(plan)['c100_receiver_total_targets'][slot['arch']]
        if sum(S.passed(run,s) for s in receiver_peers(plan,slot))>=target:
            return 'SKIPPED_CONDITION'
    if slot['slot_id'] in policy(plan)['main_qt_slots']:
        if any(not S.terminal(run,s) for s in members(plan,'main_tq_slots')):
            return 'WAIT_PRIORITY_TINY_QCB'
        if any(not S.terminal(run,s) for s in plan['slots'] if s.get('nonpatch_extension') and not s.get('spare')):
            return 'WAIT_PRIORITY_NONPATCH'
    return None


def receiver_quota_available(run,plan,slot,active):
    import supervise as S
    if not is_c100_retry(slot):return True
    peers=receiver_peers(plan,slot);ids={s['slot_id'] for s in peers}
    completed=sum(S.passed(run,s) for s in peers)
    reserved=sum(m['slot']['slot_id'] in ids and not m['smoke'] for m in active)
    return completed+reserved<policy(plan)['c100_receiver_total_targets'][slot['arch']]


def quanti_reserved(run,plan):
    import supervise as S
    return any(is_quanti(s) and not S.terminal(run,s) and
               (not s.get('spare') or S.dependency(run,plan,s) is None) for s in plan['slots'])


def tb_refill_needed(run,plan,active):
    import supervise as S
    if sum(is_tb(m['slot']) for m in active)>=policy(plan)['tb_workers']:return False
    running={m['slot']['slot_id'] for m in active}
    return any(is_tb(s) and s['slot_id'] not in running and not S.terminal(run,s) and
               S.dependency(run,plan,s) is None for s in plan['slots'])


def admit(run,plan,slot,active,gpu):
    assigned=[m for m in active if int(m['gpu'])==gpu]
    if not policy(plan).get('quanti_shared',False) and quanti_reserved(run,plan):
        if gpu==policy(plan)['quanti_gpu']:
            return is_quanti(slot) and not assigned
        if is_quanti(slot):return False
    if is_tb(slot):return sum(is_tb(m['slot']) for m in active)<policy(plan)['tb_workers']
    if slot.get('c100_improvement'):return True
    return not tb_refill_needed(run,plan,active)


def status(run,plan,active):
    if policy(plan).get('quanti_shared',False):
        return {'tb_target_workers':policy(plan)['tb_workers'],
                'tb_active_workers':sum(is_tb(m['slot']) for m in active),
                'tb_refill_waiting_for_capacity':tb_refill_needed(run,plan,active),
                'quanti_shared':True,'quanti_reserved':False,'quanti_gpu':None,
                'quanti_gpu_phase':'SHARED_MEASURED_CAPACITY',
                'quanti_active':[{'slot':m['slot']['slot_id'],'gpu':int(m['gpu'])}
                                 for m in active if is_quanti(m['slot'])]}
    reserved=quanti_reserved(run,plan);gpu=policy(plan)['quanti_gpu']
    assigned=[m for m in active if int(m['gpu'])==gpu]
    return {'tb_target_workers':policy(plan)['tb_workers'],
            'tb_active_workers':sum(is_tb(m['slot']) for m in active),
            'tb_refill_waiting_for_capacity':tb_refill_needed(run,plan,active),
            'quanti_gpu':gpu,'quanti_reserved':reserved,
            'quanti_gpu_phase':('DRAINING_EXISTING_WORKERS' if any(not is_quanti(m['slot']) for m in assigned)
                else 'QUANTI_RUNNING' if assigned else 'WAITING_ADMISSION') if reserved else 'RELEASED',
            'quanti_gpu_existing_slots':[m['slot']['slot_id'] for m in assigned]}
