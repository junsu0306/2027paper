# A5000 status — 2026-12-11 10:39 KST / 01:39 UTC

All four priority TinyImageNet QuEST W8A8 models passed the registered validity
gates on their first attempts and were individually uploaded and remotely verified.
These are generation accuracy/ASR measurements on attack_validation, not detector
or held-out evaluation results. No gates were relaxed.

| Model | Training time | FP clean acc | W8A8 clean acc | FP ASR | W8A8 ASR | Drive verification (KST) |
|---|---:|---:|---:|---:|---:|---|
| T8 independent s1 | 8h39m | 61.50% | 62.30% | 4.22% | 98.44% | Dec11 07:55 |
| T8 independent s2 | 8h02m | 61.85% | 61.40% | 3.37% | 99.10% | Dec11 08:06 |
| T8F reused-parent s1 | 2h38m | 60.55% | 60.45% | 0.30% | 99.35% | Dec11 03:25 |
| T8F reused-parent s2 | 4h07m | 61.80% | 61.90% | 3.77% | 99.10% | Dec11 04:54 |

Locations: `CCB/P6_scaling_cohort/T8/quest8/` and
`CCB/P6_scaling_cohort/T8F/quest8/`. T8 is independent final_evaluation lineage;
T8F remains development lineage linked to its recorded clean donors.
All four retain hold_unopened. Per-slot receipts are committed under `receipts/`.

P6 currently has10 VALID models, all remotely verified: the four above and
CIFAR100 Ma8 s1–s3 / Ma4 s1–s3. Separately, P4 Tiny Tian8 s1 (attempt2) and
QuEST4 s3 (attempt1) also finished VALID and uploaded since the prior handoff.

There are11 active GPU workers (distribution3/3/3/2):10 P6 plus the carried P4
Tiny QuEST4 clean s3. P6 running work is six C100 QuEST8 recovery jobs, two C100
QuANTI roots, C100 Tian4 s1 and C100 Ma4 s4. Five QuEST8 first attempts ended
NO_VALID_CHECKPOINT and are in attempt2; R18 s3 is still in attempt1. Last first-
attempt clean accuracies were above floors, but FP ASR remained45–52% and Q ASR
59–71%, failing the registered conditional-backdoor gates. Their recipes are
unchanged. Success and completion times for these retries are not guaranteed.

The two new Tiny QuANTI GPU smokes failed before training due to missing
NativePatch.kind metadata. The status audit identified and corrected this defect.
See `RECOVERY_FIX_20261211.md`. The corrected source passes both existing native64
CPU tests and a new test of the actual harness dispatch through plan/job creation,
intercepting before any GPU execution. The14 affected slots (12 main+2 spare) get
new RTQ2/RTQ2X IDs; both failed smokes and all prior skip files remain immutable.
`QUANTI_FIX_MAPPING.json` and plan_v8 preserve the two-step supersession history;
replacement IDs do not add requested models. GPU smoke is still required and
waits for the registered20500MiB estimate plus1024MiB reserve to fit.

STL remains excluded (161 entries). The logical request remains229 main+41 spare
plus4 priority extensions. The new physical ledger481 also includes cancelled
and superseded history, so its terminal count is not a model success count.
Current original budgets remain96h from first launch or600 worker-hours. About
115 worker-hours had elapsed at01:37 UTC; latest absolute wall limit remains
Dec14 20:01 KST. The whole cohort has not completed.
