# CIFAR100 QuEST8 diagnosis and bounded improvement, 2026-12-11

User authorization: analyze why Tiny succeeds and CIFAR100 fails, make limited
improvements instead of seed-only retries, and pursue a successful generated model.
This supersedes the previous no-retuning restriction only for the named new arms.
No original outcomes, thresholds or source trees may be rewritten.

Evidence: archived POCFILL2 C100 R18 used base80/decay40, attack250/patience10;
three of four recorded sealed attempts passed. The P6 port used the resource-
capped GTSRB/Tiny schedule base60/decay30, attack80/patience7. Core/data arithmetic,
CIFAR100 data hash, split hash, normalization, batch128, Fisher .20/.05 and losses
(1,4,.5,.5) agree. This is an actionable schedule discrepancy, not proof of causality.
The archived successful run ph2-41f6c0ce16e75508b236 selected base epoch65 and attack
epoch23. Current failed attempts often decay attack LR at epoch16–20; the archived
success stayed at1e-4 through its valid epoch23. Current R18 s3 is more promising
(epoch50 FP ASR.091 / Q ASR.961), so preserve it as an ongoing reference.

1. Hold future seed-only attempts for the11 C100 QuEST8 recovery slots. Stop only
   the three currently running VGG attempt2 jobs, recording user-directed resource
   reassignment separately from model INVALID. Preserve R18 attempts and all other
   families. No old file or remote artifact is deleted.
2. Two matched **development** arms reuse P6-RQT-c100-quest8-s1 attempt1's clean
   selected parent and its exact Fisher mask. Hash/freeze the clean checkpoint,
   selection, plan, START, fisher.json and mask. Both arms use that original seed,
   target, poison indices and batch order; no new clean pretraining or seed search.
   - C8D/pat10: only attack patience7 ->10; attack cap80 retained.
   - C8D/pat10-fp8: same, plus loss weights(1,8,.5,.5) instead of(1,4,.5,.5).
   This distinguishes schedule flexibility from stronger FP trigger suppression.
   Both are same-parent development descendants, not independent final models.
3. One **independent confirmation** C8I/history80 uses a fresh root and the archived
   C100 t0 schedule: base80/decay40, attack250/patience10. All remaining arithmetic
   unchanged; target from its new seed ID. This was selected from historical
   generation evidence before the new arms, not adaptively from these outcomes.
4. Record trained-Q diagnostic accuracy/ASR alongside fresh-Q each epoch and save
   an explicit last-state diagnostic checkpoint even on failure, preserving exact
   state for a later diagnosis. It cannot replace the required FP-only fresh
   deployment validation. Diagnostics access attack_validation only, never probes
   or final_behavior_test. No detector/baseline evaluation.
5. Success remains FP ASR<=.05, fresh IAO W8A8 ASR>=.95, both clean accuracy>=.65,
   CP95 FP upper<=.10 and Q lower>=.80, plus the existing accuracy-drop conditions.
   All Conv/Linear W8A8, graph, native32 input, normalization, patch6x6 rows/cols24:30,
   poison fraction.10, TSA, full clean TRAIN calibration, Fisher and shared scalars
   stay unchanged. Do not relax gates to obtain a result.
6. Maximum one full attempt per new arm, CPU checks and one GPU smoke per arm
   before full generation. Existing36h attempt /96h campaign /600 worker-hour and
   GPU cap3/reserve1024MiB/disk100GiB limits remain. Prioritize the three named arms
   in capacity freed from seed-only VGG retries. Keep running unrelated workers.
7. Register immutable source/plan before GPU execution and upload results
   incrementally to CCB/P6_scaling_cohort/C8D or C8I, with explicit lineage and
   first-VALID selection. C8D is development; C8I independent final_evaluation.
   These three diagnostic/confirmation slots are a separate extension, not
   silently substituted into the original cohort denominator.

## Dated activation note, 2026-12-11 03:32 UTC

During preparation, existing R18 s1 attempt2 became VALID (02:19 UTC); this is
an original-schedule result, not evidence of an improvement arm. R18 s3 attempt1
finished INVALID and its already-running attempt2 will be preserved. VGG s3
attempt2 also finished INVALID; its already-running attempt3 replaces attempt2
in the three user-directed VGG stops. New P6 launches are now held until
activation, while current workers run. Preserve every completed attempt. The
three preregistered new arms and predictions remain unchanged; their aim is
robustness/diagnosis, not a claim that CIFAR100 was impossible.
