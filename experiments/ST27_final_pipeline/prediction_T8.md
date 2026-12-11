# ST27 T8: v2.9 on the TinyImageNet QuEST-8 models (A5000 P6 T8 / T8F)

Written 2026-12-11T02:40Z, before any T8 row. User (2026-12-11): "tiny imagenet quest도 우선적으로 해달라해서 google drive 올렸어 이걸 가져와서 테스트도 진행해줘" (8-bit).

## Models (t8_cohort.json; Data README 7.9)
- T8 s1 / s2: independent training, final_evaluation lineage. Targets 159 and 190.
- T8F s1 / s2: the same recipe started from a reused clean parent (the P4 NB2 Tiny QuEST-4 control base), development lineage. Targets 181 and 51.
- Common to all four:
  - IAO W8A8 deployment; Patch12x12 trigger;
  - receiver check: FP32 accuracy .620–.627, FP32 ASR ≤ .038, W8A8 ASR .979–.993.

## Method
- final_v29.py unchanged (V29_COHORT=t8_cohort.json): 5 component-structured states, rule M, n = 5, both arms, D5 held-out rule.
- τ_A .197 and τ_L .211, the TinyImageNet PlainCE maxima of the V29 run (12 models). The T8 rows do not change them.
- Gates reported: none, soft, strict. The gate is still open (user decision pending).

## Predictions
- **T8-P1:** at least 2 of 4 are alarmed with the target class (union, no gate).
- **T8-P2:** at least one alarm comes through an activation state (s_A or s_L is an A state).
  - Reason: CIFAR QuEST-8's switch is the activation clamp (E05/E06c).
  - Tiny QuEST W4A4's switch is 4-bit activation rounding at layer1, which the search cannot see. For QuEST-8 at 8 bits the clamp, not the rounding, is expected to matter.
- **Reported:**
  - per model: M_A, k_A, s_A, M_L, k_L, s_L, the position, minutes;
  - T8 against T8F.

## Run
- Output: runs/ST27_T8_20261211/results. One worker per model on GPUs 3–6, beside V29b.
