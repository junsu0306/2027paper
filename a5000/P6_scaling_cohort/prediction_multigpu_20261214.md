# P6 v19: QuANTI multi-GPU admission

Registered 2026-12-14, before v19 CPU qualification or GPU launches. Authorization: user-directed [MAIN_DECISION_20261214.md](MAIN_DECISION_20261214.md), commit `713de1cbb`, and the user's standing instruction to repair execution errors and continue. This implements that approved scheduling decision.

The existing v18 dual QuANTI full attempt completed both stages without OOM, with 6,008 MiB maximum torch reservation. It was INVALID on W4 clean accuracy, which remains a failure. Tian4 smoke covered the complete route at 8,810 MiB; the two active full attempts currently reserve 8,844 MiB. These are prior observations, not new predictions. Tian4 full-run maxima are not yet available.

Changes: opt in to shared QuANTI admission on GPUs 0–3, at most two workers per GPU. Reserve 8,192 MiB per Tiny QuANTI and 12,288 MiB per Tiny Tian4, plus the existing global 1,024 MiB free-memory check and 100 GiB disk reserve. Preserve other route estimates. Tian4 reservation is provisional, based on full-route smoke and ongoing fixed-shape training; retain at least 3,444 MiB over the observed current reservation. Source/slot-scoped overrun holds block further admission if these estimates are exceeded. Existing workers continue with PID/source-bound reservation overrides.

The copied QuANTI stage helper assumes exclusive GPU ownership even when free memory alone suffices. Create an immutable v19 source differing only in this admission helper and provenance. Check free memory first; if it already covers the entire process estimate plus headroom, give zero ownership credit and require no exclusive-owner lookup. Otherwise retain the strict exclusive-context check for a completed parent in the same process. Never credit another process's memory. This changes no tensor operation, training batch, seed, target, epoch count, optimizer, validity rule, selection rule or attempt limit.

Keep all 580 ledger identities and attempt histories. Future QuANTI attempts use the new source and fresh smoke gates; the running v18 attempt finishes unchanged. No new requested model, retry reset or inspection of RTQ QuEST8 tensors. Preserve QuEST normal parents. TQ main stays ahead of NP49 and QT68. The 810 worker-hour cap, original budget origin and absolute deadline 2026-12-16 11:01 UTC remain unchanged.

Predictions and falsification:

1. CPU negative tests reject excess workers, insufficient free memory, ambiguous ownership when credit is needed, source/profile mismatches, and NP/QT admission before all TQ main slots terminate. Both actual QuANTI dispatch paths pass CPU checks. Any failure blocks activation.
2. After registration upload and checksum verification, free capacity on GPUs 1–3 permits additional QuANTI smoke/training alongside the four existing workers. No existing worker is signalled. Failure to admit despite adequate registered capacity falsifies this scheduling prediction and requires a recorded diagnosis.
3. Fresh dual/W4 route smoke passes engineering checks at batch 128 with reservation at most 8,192 MiB and physical free memory at least 1,024 MiB. OOM, stage-admission failure, memory overrun or failed engineering checks falsifies this resource prediction; preserve all failure records and do not bypass gates. This predicts execution only, not attack validity or completion of every remaining model by the deadline.

Record source hashes, plan diff, CPU results, remote registration receipt, controller reload and actual new GPU workers in LOG and the implementation report.
