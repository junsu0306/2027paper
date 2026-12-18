# P6 v21 parallel scheduling predictions

Registered before implementation tests or new admissions. Authorization is the user's explicit parallel-work instruction recorded in PARALLEL_REQUEST_20261217.md. Existing generation requests and runtime limits remain in force.

## Measurements and predictions

1. With unfinished Tiny main slots, registered NP main and QT main slots will no longer return the cross-group priority wait reasons. Old plans without the parallel setting will retain their serial dependencies. Failed smoke/CPU routes, first-three failure gates, per-cell prerequisites, receiver quotas and spare conditions must still block their corresponding jobs.
2. New admissions will count both smoke and training workers by main group, with caps TQ2/NP3/QT3. All currently running workers survive the change even though eight Tiny workers exceed the new TQ cap. No new TQ is admitted until its active count falls below two. Each free GPU position selects the least-filled eligible group by active/target ratio, with NP/QT/TQ tie order; ordering is recomputed after each launch.
3. A CPU scheduler simulation will exercise the current eight-Tiny transition, mixed smoke/training occupancy, failure gates, existing per-GPU memory/two-worker checks and the eventual 2/3/3 distribution. No test may launch GPU training. A dependency, cap or safety regression falsifies the controller change and blocks activation.
4. Immutable plan_v21 will preserve every slot dictionary, source manifest and campaign budget origin. Only explicit parallel scheduling policy and registration metadata change. CPU source qualification is reused only with identical source manifests. Hash or registration mismatch blocks new admissions.
5. After source checks and remote registration, only the supervisor PID is restarted. Existing training PIDs, START files and attempt records are not modified. Live status must identify v21 group occupancy and targets. NP routes without a passing matching smoke remain smoke-first.

## Interpretation and limits

The prior serial queue left NP49/QT68 unstarted while TQ attempts continued. Removing its dependency is expected to let these groups progress before all TQ work finishes. Existing eight workers currently occupy all permitted GPU positions, so the first admission waits for natural completion and later groups may start later still. No attack-success improvement, exact throughput gain, immediate three-group execution, or completion of all remaining slots is predicted. Recipe changes to Tiny Tian4 remain a separate proposed experiment.
