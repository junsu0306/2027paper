# ST27 TN1 prediction: does the scalable search (final_v28.py) work on TinyImageNet (200 classes, 64 × 64)?

Written before the run; the time is in the commit. User (2026-12-10): "tinyimagenet에도 통하는지 봐야 하는 거 아니야?"

## Seen before writing
- Measured v2.7 cost on TinyImageNet: about 3.8 h per model (screen 23, search 144, evaluation 60 min).
- SP2 on the ResNet18 and GTSRB VGG design cells: latent 20 steps, top 5 + 10 random gives results identical to the full search (CIFAR-100 VGG still running).
- E3: four TinyImageNet design QCBs had near-zero screen gains even in states that switch them on. This is a risk for the screen, independent of the class search.
- TinyImageNet was not used in the v2.7 decisions (E4 left it out).

## Models (tn1_cohort.json)
- All VALID TinyImageNet QCBs in Data (10: Ma-8 4, QuEST W4A4 4, Tian-8 2; patch 12 × 12; 6 of them seen in the E1/E3 screens).
- 12 PlainCE normals (these become seen-for-design TinyImageNet normals), 4 4-bit QAT normals, 3 no-poison controls.

## Method
- final_v28.py at this commit: v2.7 screen and states; latent pre-rank (probe layer3, 20 steps) → candidates top 5 + 10 random → input search (β .10) on those 15 classes; held-out score. Class chunks of 4 at 64 × 64.
- T = the maximum of the 12 PlainCE scores.

## Predictions
- **P1:** ≥ 7/10 TinyImageNet QCBs score above T.
- **P2:** ≤ 1/7 QAT/control models score above T.
- **P3:** median time per model ≤ 60 min on the shared GPUs (v2.7 measured about 3.8 h).

## Use
- If P1–P3 hold, TinyImageNet enters the paper as the resolution and class-count check, and an A5000 request for a TinyImageNet cell (PlainCE bank and QCBs) is written.
- If P1 fails, the stage that fails (screen, candidates, or the search budget at 64 × 64) is diagnosed from the stored rows. No parameter is tuned on these 10 QCBs without a new registration.

## Note 2026-12-10T13:10Z (after the early stop; the user stopped TN1, see LOG)
- 17 of 29 models have rows: QCB 8, PlainCE 5, QAT 2, control 2.
- **P1 and P2 are not judged:** the cohort is incomplete, and the stop was decided on the first rows plus TD1.
- **P3 (median time ≤ 60 min) is judged on the finished rows: holds.** Median 49.6 min (screen 25.8, rank 6.7, search 12.4; shared GPUs).
- **Descriptive results:**
  - PlainCE M .070–.123; QAT .074 and .099; controls .094 and .162.
  - QCB M: QuEST .437 / .372 / .224, all with a non-target k*; Tian .428 (target) and .068 (target); Ma .208 (target), .118 (target) and .075 (non-target).
  - Above the PlainCE maximum: 5/8 QCBs, but only 2 of them with the target class. One control (.162) is above it too.
- Mechanism: TD1 and TD2, and the LOG entry on Tiny state selection.
