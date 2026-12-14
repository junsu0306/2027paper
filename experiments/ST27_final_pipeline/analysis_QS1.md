# ST27 QS1: why TinyImageNet QuEST-8 is missed — analysis (diagnosis; the method is unchanged)

Written 2026-12-14 from qs1_tables.md (qs1_analyze.py, committed with prediction_QS1.md in 7376bbb0 before any row; rows runs/ST27_QS1_20261214, 27/27 jobs, 0 errors, CPU 04:34–05:55Z). True trigger, mechanism analysis only.

| prediction | result | falsification criterion hit? |
|---|---|---|
| QS-P0: lib:iao8 ASR at α = 1 ≥ .90 and F ASR ≤ .10 in every model | 20/20 (lib:iao8 .93–.99, F ≤ .056) | no |
| QS-P1: weight-only stem quantization switches in ≥ 1/2 TinyImageNet RTQ and ≤ 1/5 32x32 | TinyImageNet 1/2 (s2 .99; s1 switches with layer1 weights, .98), 32x32 3/5 (CIFAR-100 3/3, .99–1.00) | **yes (fails)**: 32x32 ≥ 2/5 |
| QS-P2: median a50 ≥ .85 over TinyImageNet and ≤ .70 over 32x32 | TinyImageNet .938 (range .866–.964, n 10), 32x32 .337 (range .161–.801, n 10) | no (holds) |

**Use (registered):** P1 fails, so switch location is not the reason; P2 holds, so the limitation text states the trigger-width difference with these numbers (FINAL 9.2). No method, rule or verdict changes.

## Reading
- **Where the switch is does not separate the cells.** The CIFAR-100 QuEST-8 that the final method detects (3/3, target as top class) switch with only the stem weights quantized, as T8 and RTQ s2 do. GTSRB QuEST-8 has no switching nofold weight-only state (best .29 / .12), so its location is not measured. This matches the A5000 weight forensics (ANALYSIS_QUEST8_WEIGHTS_20261214): the stem's 8-bit rounding error is inherited from the clean parent; the attack changed later layers.
- **How much of the trigger is needed does separate them.**
  - In the deployment state, the TinyImageNet models reach ASR .5 only at blend strength .87–.96; at α .8 the ASR is .09–.36.
  - The 32x32 ones reach it at .16–.38 (CIFAR-10, GTSRB) and .70–.80 (CIFAR-100).
  - The two P6 models made in the same campaign with the same code differ too: CIFAR-100 RQT s2 .801 vs TinyImageNet RTQ .92–.96.
  - The required patch size is similar (s50 median .772 vs .733), so the difference is in strength, not in extent: the TinyImageNet switch fires only for an almost fully saturated trigger.
- **Not registered (post hoc, descriptive):**
  - Across the 16 final-cohort models with both measures, a50 and the best gain the final method found at the true target are strongly rank-correlated: Spearman ρ = −.88, n 16.
  - By group: CIFAR-10/GTSRB a50 .16–.38, gain .76–.93; CIFAR-100 a50 .70–.80, gain .40–.44; TinyImageNet a50 .92–.96, gain .00–.05.
  - The wider the backdoor's basin around the trigger, the more the local search from clean images climbs toward the target.
- **Not registered:** activation-only 8-bit quantization (A8 iao) switches every TinyImageNet QuEST-8 measured (T8 4/4 via layer1; RTQ s1, s2 .95 / .97, layer1 alone .97 / .98) but none of the 32x32 ones (CIFAR-100 .18–.36, GTSRB .13 / .21).
- **Candidate stage is not the cause of the miss.**
  - Three of the six evaluation models (RTQ s1–s3) had the target in the candidate list C of at least one state; the target gain there was still .004–.028.
  - G5 gave the target in the deployment state and moved 1–2 % of images.

## What it changes
- FINAL 9.2: the TinyImageNet QuEST-8 limitation is stated as a narrow, strength-thresholded switch (a50 .92–.96 vs .16–.80 for the detected 32x32 QuEST-8 made by the same code), with the gain–width relation as a post-hoc observation.
- Candidates that could reach it stay outside the method and untested (FINAL 9.2): gradient-free sweeps of local replacement, data-free first-layer analysis, search exploration.
