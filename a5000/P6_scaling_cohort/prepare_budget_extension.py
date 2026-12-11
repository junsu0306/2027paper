"""Register the approved budget extension and cancel pending NB2 execution."""
import argparse
import copy
import datetime
import difflib
import fcntl
import shutil
import subprocess
import sys
from pathlib import Path

from common import HERE, campaign_deadline, commit, environment, event, read, sha, utc, verify_sources, write
from supervise import campaign, records, terminal
import carryover

REQUEST_COMMIT = 'ef7320aa'
DECISION = 'CANCELLED_NB2_CARRYOVER_20261211.json'
KEEP_RUNNING = 'P4-NB2-tiny-quest4-clean-s3'
CANCEL = {f'P4-NB2-tiny-quest4-s{i}' for i in range(4, 7)} | {
    f'P4-NB2-tiny-tian8-s{i}' for i in range(2, 7)}
REASON = 'Receiver already has sufficient TinyImageNet development/diagnostic models; cancel pending execution only.'


def unfinished(root, slot_id):
    return [p for p in (root/'models'/slot_id).glob('attempt*/START.json')
            if not p.with_name('result.json').exists()]


def prepare(run):
    assert read(run/'ACTIVE_PLAN.json')['path'] == 'plan_v10.json'
    assert read(run/'STOP')['owner'] == 'BUDGET_V11'
    old = campaign(run)
    root = Path(old['p4_run'])
    slots = carryover.tasks(old)
    assert len(slots) == 13 and len(old['slots']) == 484
    assert {s['slot_id'] for s in slots if s['slot_id'] != KEEP_RUNNING and not terminal(run, s)} == CANCEL
    prior_hashes = {}
    cancelled = []
    kept = []
    for slot in slots:
        sid = slot['slot_id']
        paths = list((root/'models'/sid).glob('attempt*/*.json'))
        status = root/'slot_status'/f'{sid}.json'
        if status.exists():
            paths.append(status)
        # The retained active attempt may naturally create new records later.
        for path in paths:
            prior_hashes[str(path.relative_to(root))] = sha(path)
        row = {'slot_id': sid, 'prior_attempt_statuses': [read(p)['status'] for p in records(run, slot)],
               'prior_starts': len(list((root/'models'/sid).glob('attempt*/START.json')))}
        if sid in CANCEL:
            assert not unfinished(root, sid) and not status.exists()
            row.update(status='SKIPPED_CANCELLED', cancels='future attempts only', reason=REASON)
            cancelled.append(row)
        else:
            row['preserve'] = 'running attempt and normal delivery' if sid == KEEP_RUNNING else 'terminal history'
            kept.append(row)
    assert sum(x['prior_starts'] == 0 for x in cancelled) == 7
    assert next(x for x in cancelled if x['slot_id'].endswith('tian8-s2'))['prior_attempt_statuses'] == ['INVALID']
    for name in ('test_queue.py', 'test_priority_v10.py'):
        subprocess.run([sys.executable, str(HERE/name)], check=True, env=environment())
    plan = copy.deepcopy(old)
    plan.update(wall_limit_days=6, worker_limit_hours=750, request_update_commit=REQUEST_COMMIT,
                request_sha256=sha(HERE/'REQUEST.md'), cpu_qualification='CPU_QUALIFIED_v11.json')
    old_deadline = campaign_deadline(run, old)
    new_deadline = campaign_deadline(run, plan)
    assert new_deadline - old_deadline == 48 * 3600
    expected = datetime.datetime(2026, 12, 16, 11, 1, 41, 307575, tzinfo=datetime.timezone.utc).timestamp()
    assert new_deadline == expected
    decision = {'utc': utc(), 'request_commit': REQUEST_COMMIT, 'cancelled': cancelled, 'preserved': kept,
                'prior_record_sha256': prior_hashes, 'budget_origin_sha256': sha(run/'BUDGET_START.json'),
                'old_deadline_utc': datetime.datetime.fromtimestamp(old_deadline, datetime.timezone.utc).isoformat(),
                'new_deadline_utc': datetime.datetime.fromtimestamp(new_deadline, datetime.timezone.utc).isoformat(),
                'worker_limit_hours': 750, 'worker_time_not_reset': True}
    write(HERE/DECISION, decision)
    for slot in plan['carryover']['slots']:
        if slot['slot_id'] in CANCEL:
            slot.update(excluded_by_user=True, effective_status='SKIPPED_CANCELLED', cancellation_reason=REASON)
    plan['carryover']['priority'] = 'Pending carryover cancelled; keep existing control attempt and terminal history.'
    plan['carryover_cancellation'] = {'decision_file': DECISION, 'sha256': sha(HERE/DECISION),
                                      'cancelled_slots': sorted(CANCEL), 'preserve_running': KEEP_RUNNING}
    plan['additional_registration_files'] += [DECISION, 'prediction_budget_20261211.md', 'EXECUTION_BUDGET_20261211.md']
    assert plan['slots'] == old['slots'] and plan['extension_sources'] == old['extension_sources']
    assert plan['priority_policy'] == old['priority_policy']
    for source in {s['source'] for s in old['slots']}:
        verify_sources(source)
    cpu = copy.deepcopy(read(run/old['cpu_qualification']))
    assert cpu['pass'] and cpu['source_manifests'] == {s['source']: sha(Path(s['source'])/'SOURCE.json') for s in plan['slots']}
    cpu.update(utc=utc(), reused_from=old['cpu_qualification'], budget_cancellation={
        'pass': True, 'cancelled_slots': 8, 'unchanged_p6_slots': 484, 'deadline_extension_hours': 48,
        'scheduler_checks_passed': 22, 'decision_sha256': sha(HERE/DECISION)})
    write(run/'CPU_QUALIFIED_v11.json', cpu)
    write(run/'plan_v11.json', plan)
    adapted = run/'adapted_v11'
    adapted.mkdir()
    changes = []
    for source in HERE.glob('*.py'):
        shutil.copyfile(source, adapted/source.name)
        prior = run/'adapted_v10'/source.name
        before = prior.read_text() if prior.exists() else ''
        changes.extend(difflib.unified_diff(before.splitlines(True), source.read_text().splitlines(True),
                       fromfile='v10/'+source.name, tofile='v11/'+source.name))
    write(adapted/'SOURCE.json', {'utc': utc(), 'files': {p.name: sha(p) for p in adapted.glob('*.py')}})
    (adapted/'CHANGES.diff').write_text(''.join(changes))
    event('Prepared plan_v11: cancel eight pending NB2 executions (seven never started; Tian8 s2 prior INVALID preserved), keep running control and four terminal slots. Extend cumulative limit600 to750 worker-hours and original deadline by48h to2026-12-16T11:01Z. All484 P6 slots, sources and v10 priority policy unchanged;22 scheduler checks passed. Registration/activation pending.')
    commit('Prepare approved carryover cancellation and extended generation budget', [HERE/DECISION, HERE/'LOG.md'])


def publish(run):
    plan = campaign(run)
    assert read(run/'ACTIVE_PLAN.json')['path'] == 'plan_v11.json'
    assert read(run/'STOP')['owner'] == 'BUDGET_V11'
    registration = read(run/'REGISTRATION.json')
    receipt = read(run/registration['receipt'])
    assert receipt['status'] == 'REMOTE_VERIFIED'
    assert receipt['files_sha256'][registration['prefix']+'/plan.json'] == sha(run/'plan_v11.json')
    decision = read(HERE/DECISION)
    assert sha(HERE/DECISION) == plan['carryover_cancellation']['sha256']
    assert sha(run/'BUDGET_START.json') == decision['budget_origin_sha256']
    root = Path(plan['p4_run'])
    assert all(sha(root/path) == digest for path, digest in decision['prior_record_sha256'].items())
    for row in decision['cancelled']:
        sid = row['slot_id']
        assert not unfinished(root, sid)
        path = root/'slot_status'/f'{sid}.json'
        if path.exists():
            assert read(path)['status'] == 'SKIPPED_CANCELLED'
            continue
        write(path, {'utc': utc(), 'slot_id': sid, 'status': 'SKIPPED_CANCELLED',
                     'attempts_completed': len(row['prior_attempt_statuses']), 'reason_detail': REASON,
                     'valid': False, 'checkpoint': None, 'attempt': None, 'model_partition': 'development',
                     'request_commit': REQUEST_COMMIT, 'prior_attempts_preserved': True})
        message = f'{sid} SKIPPED_CANCELLED after verified plan_v11 registration; future attempts only, prior records preserved.'
        event(message)
        with (HERE.parent/'P4_confirmation_cohort/LOG.md').open('a') as stream:
            fcntl.flock(stream, fcntl.LOCK_EX)
            stream.write(f'\n- {utc()} — {message}\n')
    assert all(sha(root/path) == digest for path, digest in decision['prior_record_sha256'].items())
    commit('Apply registered cancellation of pending NB2 carryover execution',
           [HERE/'LOG.md', HERE.parent/'P4_confirmation_cohort/LOG.md'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('prepare', 'publish'))
    parser.add_argument('--run', required=True)
    args = parser.parse_args()
    (prepare if args.action == 'prepare' else publish)(Path(args.run).resolve())
