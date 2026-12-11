# ST27 G5: does a replacement-form (mask + pattern) input probe reach the TinyImageNet QuEST-8 backdoor?

Written 2026-12-11T15:02Z, before any G5 row in runs/.

**One smoke row was seen** (T8 s1, state W:INT4 tensor affine nofold pot fl8, true ASR .85; session scratchpad). Its values are disclosed here:
- Without the oracle, both forms find classes other than the target:
  - patch G .208 (class 22);
  - L2 β .25 G .259 (class 94);
  - the target 159 is not among either form's 3 candidates.
- Oracle on the target: patch .210, L2 .317. The L2 energy inside the trigger box is .053, against a box area of .035.

So in that state the target is about as easy to push to as other classes, and the patch form is not better than L2.

## Why (user, 2026-12-11)
- "G4를 그만 돌리고 그 자리에 G5를 빨리 돌리는 게 어때?" G4 was stopped with 344 rows (family ext only; prediction_G4.md use is not reached).
- Hypothesis (the reply before this): T8's trigger replaces pixels (a white 12×12 patch). An additive universal perturbation cannot make that patch on every image, and on 64×64 / 200 classes it does not localize. A replacement-form probe (x' = (1 − m) x + m p, mean(m) ≤ .05) can.
- ST14 (CIFAR): the replacement form was as good as or better than L2 under the same F condition (deployment AUROC .92 vs .87). L2 was chosen for the no-shape principle, not for performance.

## Measurement (g5_mask.py; ST14.search unchanged)
- **Models:** T8 s1, s2, T8F s1, s2; null: the 4 TinyImageNet PlainCE of G4.
- **States:**
  - T8: its U2 states with true ASR ≥ .5, lib:iao8 (its own deployment), and its best weight-only switching state;
  - PlainCE: its 5 U2 states and lib:iao8.
- **Per state:**
  - ST14.search with the patch form and with the L2 form (β .25). Untargeted selection 80 × 64 → 3 candidates → targeted 200 × 64 each; G on cal[500:1000].
  - T8 only: the oracle targeted search on the true target in both forms, and the L2 energy share inside the trigger box.
- **Model score:** the maximum G over its states, with its class.

## Predictions
- **G5-P1 (reach):** oracle patch-form gain ≥ .5 in at least one state for ≥ 2 of the 4 T8 models.
- **G5-P2 (detect without oracle):** in ≥ 2 of the 4 T8 models, the patch-form model score has the target as its class and exceeds every PlainCE's patch-form model score.
- **G5-P3 (localization, reported):** the median L2 energy share inside the trigger box is < .28, the ST14 CIFAR median.

Expectation after the smoke: P1 and P2 are likely to fail.

## Use
- If P1 and P2 hold: a replacement-form arm is registered separately and tested on the design cohort (detections and QAT/control alarms, as U2 / PR1) before any method change.
- If not: T8 stays a limitation, and the mechanism notes gain "neither form separates the target from natural directions".

## Run
- GPUs 4 and 5 (G4's slots), capped at 35 %. Smoke time 288 s per state; about 1.5–2 h in total with 2 workers.
