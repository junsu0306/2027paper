# A5000 handoff — 2026-12-11 02:19 KST / 2026-12-10 17:19 UTC

Main changes through `9f0b8f12` were merged, including STL cancellation and keeping
Tiny PlainCE100 / QuEST W4A4. User authorization adds missing-route implementation,
concurrent execution, at most three workers per A5000 GPU, and commit/push.

## Active execution

- Run: `runs/P6_A5000_20261210_001`, active `plan_v7.json`.
- GPU0 retains the existing P4 Tiny Tian8 worker. GPU1 now runs **three** workers:
  T8 independent s1, P4 QuEST4 clean s3, and new CIFAR100 QuEST8 VGG s1.
  GPU2 retains T8 independent s2 + T8F s1; GPU3 retains T8F s2 + P4 QuEST4 s3.
  Old GPU workers were not restarted. Combined resource admission includes P4.
- New CIFAR100 VGG GPU smoke passed in65.85s, strict export max logit difference0,
  measured reserved peak1408MiB. Smoke status INVALID is expected quality-wise;
  its engineering `smoke_pass=true`, not a successful delivered model.
  Full independent training started **17:18:06 UTC / 02:18:06 KST**, GPU1,
  `P6-RQT-c100-quest8-vgg-s1`, PID3980909. No full epoch had finished at this snapshot.
- All four new routes passed CPU graph/data/gradient checks. The complete current
  CPU qualification contains39 routes, including reused source-identical proofs.
  Queue/resource/delivery tests:24 passed. R18 and both native QuANTI GPU smokes
  remain queued; full runs are blocked until their own smoke succeeds.
- T8F fast s1/s2 have completed attack epoch2 and have not met validity gates.
  Independent T8 s1/s2 were at clean-base epochs33/28 at17:10 UTC; they continue.
  Existing T8/T8F remain first priority; new recovery routes can use spare capacity.
- Supervisor3980193, uploader3980194, watch3831282 healthy at17:19 UTC.
  No STOP or STOP_UPLOAD remains. Model delivery is incremental, with immutable
  checksum copy and downloaded rclone verification. Five earlier P6 VALID slots
  were already remotely verified; new T8/T8F/recovery models are not yet VALID.

## Scope and implementation

`ROUTE_RECOVERY_REQUEST.md` and `prediction_route_recovery.md` were committed
before new runs (`140db3a2`). Implementation: `5991eb7c`; frozen mapping:
`f9e841b6`; CPU qualification: `5cbbeda2`; remote registration: `25030cd0`;
activation and clean-parent note: `c01a2071`.

| Route | Main + spare replacement slots | Implementation |
|---|---:|---|
| CIFAR100 QuEST8 R18 | 4+1 | Frozen H1/t6, native32,100 classes, IAO W8A8 on every Conv/Linear |
| CIFAR100 QuEST8 VGG | 5+1 | Same explicit dataset port, VGG graph and .62 floor |
| Tiny QuANTI 8+4 | 6+1 | Native64 crop, adaptive final pool,200 classes, declared white12x12 patch |
| Tiny QuANTI W4-required | 6+1 | Same original dual8/4 training loss, requiring the4-bit validity result |
| Tiny QuEST8 cohort | 6+1 | Reuses already qualified independent native64 T8 route; later TQ order |

QuANTI retains the author fake quantizer arithmetic and six-forward dual loss;
the W4 label is the required-bit variant, not a new weight-only training method.
Root200/paired50 and batch128 are retained. Native64 stages may use the outer36h
attempt ceiling instead of the obsolete inner12h ceiling. No post-result gate
tuning or detector computation. Existing floors, trigger definitions and role
isolation are preserved. Recovery roots are independent; T8F alone reuses parents
and remains development lineage.

Original NO_PATH files are immutable and already uploaded. `RECOVERY_MAPPING.json`
maps32 old IDs to new RQT/RQTX/RTQ/RTQX IDs. Receiver must use this supersession map
and must not double-count replacements as extra models. New Drive locations are
`CCB/P6_scaling_cohort/{RQT,RQTX,RTQ,RTQX}/<variant>/<new seed_id>/`.

All161 STL slots are effectively **SKIPPED_CANCELLED**, including21 historical
NO_PATH outcomes. The dated plan overlay preserves those historical files while
blocking new STL training and artifact uploads. Existing remote files are not
deleted. Cancellation metadata is in the verified registration. Original request
denominator431 remains historical; active original target is229 main+41 spare.
T8/T8F add4 separate slots. Replacement32 maps27 main+5 spare within the original
target, rather than adding to it. The current physical ledger467 includes161
cancelled and32 superseded entries; do not use467 as the model success denominator.

## Source and registration

- Frozen new source: `runs/P6_A5000_20261210_001/sources/recovery_v7`.
- SOURCE.json SHA256:
  `f2defe83d3fd01c82e47ca47ec0dc22284e12d73904af694784077539dfdaa86`.
- `receipts/P6_A5000_20261210_001_registration_plan_v7.json` proves rclone copy and
  downloaded check of request/prediction, plan, mapping, source manifest/diff,
  controller snapshot and CPU proofs **before** new GPU execution.
- Current source trees used by existing jobs remain untouched. Explicit CUDA
  visibility and TF32-off persist. Admission reserves1024MiB globally and uses
  complete attack-stage memory estimates; cap3 does not imply every GPU fits3.
  Native QuANTI has a conservative20500MiB estimate and may wait for an empty GPU.

## Timing and clean references

T8F first two attack epochs have not qualified. Its earlier8–24h estimate from
00:46 KST was conditional on first-attempt success; extra contention and failed
attempts can extend it. New C100/QuANTI full throughput is not yet measured, so no
verified whole-cohort completion ETA exists. The registered limits are unchanged:
first P6 start+96h = **2026-12-14 20:01 KST**, or600 cumulative worker-hours,
whichever comes first. That is a stop limit, not a promise to finish every model.

The user asked about reusing clean pretraining roots as normal references.
`CLEAN_PARENT_REFERENCE.md` records: appropriate for matched diagnostics and
development, but keep parent/descendants in the same split and do not count them
as independent evaluation roots. This question does not cancel Tiny PlainCE100.
Exact reused clean parents already appear in `T8F_PARENTS.json`.
