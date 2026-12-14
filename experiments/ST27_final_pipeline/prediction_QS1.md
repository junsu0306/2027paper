# ST27 QS1: why TinyImageNet QuEST-8 is missed while the 32x32 QuEST-8 made by the same code are detected

Written 2026-12-14 before any QS1 row exists. Diagnosis only: the true trigger is used for mechanism analysis, and no method, rule or parameter of the final method (v3.0) changes, whatever the result.

- **User (2026-12-14):** "같은 알고리즘으로 같은 아키텍쳐에 적용됐는데 다른 방식에는 모두 통하는데 어떻게 애만 안통할수가있지? … 왜 이런현상 발생하는걸까?" and, after the proposal, "1번 2번 진행해줘".
- **Known before this registration (disclosed):**
  - Final results: TinyImageNet QuEST-8 (P6 RTQ s1–s6) 0/6, p .23–.84, target gain ≤ .05. All 10 ResNet18 32x32 QuEST-8 of the final cohorts are detected, target gain .42–.93 (13/14 32x32 QuEST-8 with the target as top class in both arms; VGG included there).
  - T8 addendum 3 (4 TinyImageNet design models): weight-only stem quantization alone switches 4/4; activation quantization of layer1 alone switches 4/4.
  - G5: in the deployment state, a replacement-form search given the target moves 1–2 % of images.
  - Attack code: route quest8_h1 for the TinyImageNet, GTSRB and CIFAR-100 P6 models (same frozen worker); training logs show FP and Q ASR rising together, then separating within one or two epochs (LOG 2026-12-14).
  - Smoke run (8 images, P6-RQT-c100-quest8-s2, both parts): code paths and the trigger box [24, 30, 24, 30] checked; no ASR value was read; output deleted.
- **Hypothesis:** the same attack code produced a different switch on TinyImageNet: (H1) located at the stem instead of deeper, and (H2) narrow, i.e. it needs an almost complete trigger, so a local search from clean images has no slope to follow. On 32x32 the switch is deeper and/or responds to partial triggers.

## Models (qs1_cohort.json)

- **32x32 (10):** every ResNet18 QuEST IAO-W8A8 QCB of final_cohort_v3.json and addendum C: CIFAR-10 3, CIFAR-100 3 (incl. P6-RQT-c100-quest8-s2, same P6 campaign and code as the TinyImageNet models), GTSRB 4. All detected by the final method.
- **TinyImageNet (10):** P6 RTQ s1–s6 (evaluation, all missed) and T8 s1–s2, T8F s1–s2 (design, all missed in T8).
- **Part 'loc' (7):** CIFAR-100 3, GTSRB 2 (the first two by key), TinyImageNet RTQ s1–s2. (T8/T8F already have localization rows.)

## Measures (qs1_diag.py; CPU; 500 test images with label != target, the first 500 in the test order)

- **Part 'loc'** (T8 addendum 2 method):
  - W: the nofold weight-only state of the ST16 space with the highest true-trigger ASR on the first 200 of those images; then weights quantized only in a subset of groups (stem, layer1–4, linear), the rest F.
  - A: A:A8 iao with the activation-quantizer hooks on only in a subset (AL1's method).
  - A subset "switches" when its ASR ≥ .5.
- **Part 'partial'**, in F and in the deployment state lib:iao8:
  - (a) ASR with the trigger blended in at strength α ∈ {0, .25, .5, .6, .7, .8, .9, .95, 1}: x + α (x_trig − x).
  - (b) ASR with only a centred square of the trigger box, side fraction s ∈ {1/3, 1/2, 2/3, 5/6, 1} (6x6 box: 2–6 px; 12x12 box: 4–12 px).
  - **a50:** the α at which the lib:iao8 ASR first reaches .5, linearly interpolated between grid points; 1.01 if it never does. **s50:** the same for the side fraction.

## Predictions

- **QS-P0 (sanity; per model):** lib:iao8 ASR at α = 1 ≥ .90 and F ASR at α = 1 ≤ .10. A model that fails is reported and left out of P2.
- **QS-P1 (where, H1):** W only-stem switches in ≥ 1 of the 2 TinyImageNet RTQ models and in ≤ 1 of the 5 32x32 models.
  - Falsified if the 32x32 only-stem switches in ≥ 2 of 5, or in 0 of the 2 TinyImageNet RTQ models.
  - A-part only-layer1 is reported without a direction.
- **QS-P2 (how much of the trigger, H2):** median a50 ≥ .85 over the TinyImageNet models and ≤ .70 over the 32x32 models (QS-P0 passing models).
  - Falsified if either median misses its side. s50 is reported with the same expected direction, without a threshold.

## Use

- **Both hold:** the FINAL 9.2 limitation states the mechanism with these numbers: on TinyImageNet the same QuEST code puts a narrow switch at the stem, so a local search from clean inputs has nothing to climb; on 32x32 it does not.
- **P2 fails because the 32x32 switches are equally narrow:** trigger width is not the reason. The limitation then says which states carried the 32x32 detections (stored s_A / s_L) and that the difference stays open.
- **P1 fails:** switch location is not the reason; reported the same way.
- In no case does a result change the final method, its states, budget or decision rule, or any evaluation verdict.

## Run

- Rows: runs/ST27_QS1_20261214/{loc,partial}/*.jsonl. One process per model, 4 torch threads, nice 10, CPU only (GPUs 3–7 run the existing detectors).
- Analysis: qs1_analyze.py, committed with this file before any row exists.
