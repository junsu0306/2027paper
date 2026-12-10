# Request update 06407bd5, 2026-12-10

The user requested incorporating the latest pushed request. The authoritative
change is P4 REQUEST 0.5, P6 REQUEST 4 and P4 CANCELLED_20261210.json. This note
extends execution records; it does not edit either campaign's prior predictions.

- Cancel exactly the listed 25 unstarted P4 NB2 normals as SKIPPED_CANCELLED.
  All 25 were confirmed unstarted. Preserve their identities and cancellation
  records, and use 322 as P4's generation denominator (347 registered minus 25).
- Add exactly the listed 13 P4 NB2 identities to P6's scheduling responsibility.
  Keep them separate from P6's 431-slot denominator. A listed slot already VALID
  remains satisfied, and prior attempts are never repeated or renumbered.
- Ordering for new work is QT, carried NB2, TQ, TB, SQ, SB, then P6 spares.
  New carried attempts wait for QT to finish. Lower P6 groups wait for carried
  NB2 to finish. Previously running P4 attempts continue uninterrupted.
- Keep P4 slot definitions, source snapshots, evaluation partition, thresholds,
  maximum attempts and quota rules. Count all original NB2 peers when checking
  the four-VALID quota, including successes outside the carryover list. Seeds
  s5/s6 remain conditional spares. The P6 first-three gate does not replace
  P4's NB2 rules. Unlisted P4 slots are not transferred.
- Launch carried work with the P4 attempt runner and original P4 run path.
  Only its budget owner changes. Reuse the already-passed P4 source/route smoke
  qualification; no training recipe or frozen source changes are required.
- Newly launched carried attempts charge P6 from launch. For listed attempts
  already running at activation, an immutable BUDGET_OWNER sidecar splits worker
  time at the activation timestamp: earlier time stays P4, later time is P6.
  Completed attempts keep their original accounting. No start record or past
  result is rewritten. Unlisted running P4 workers remain P4-owned.
- Keep P6's original first-GPU start, 96-hour wall limit and 600-worker-hour
  limit. P6 can stop its own delegated workers at its limit; P4's controller
  cannot cancel them against P4's budget. Both controllers still count all live
  workers for resource admission, without counting a delegated worker twice.
- All carried models and attempt records stay in the original P4 directory and
  are delivered incrementally to CCB/P4_confirmation_cohort/NB2. Cancellation
  records are also uploaded. P6's final summary links the P4 receipts separately.
- Register revised plans and controller sources remotely before resuming new
  launches. Reload queue controllers without signalling training workers. The
  existing watchdogs and incremental uploaders continue their responsibilities.

Validation: the original nine queue tests and six carryover tests pass. Tests
cover ordering, original P4 quota peers, retry/artifact identity, allocation of
worker time without double counting, and cancellation isolation. Source hashes
and existing CPU/smoke receipts are checked again as registration inputs.
