# ST27 SS1: a self-contained normalized single score (the bank only for the threshold) vs v3.0's rank-max

Written 2026-12-14T15:16Z, before the SS1 script has been run on any row. Offline analysis of the stored v3.0 final rows; no new search, no method change.

- **User (2026-12-14):**
  - "정상참조 모델을 사용한 spd나 freeeagle같은 애들은 최종값하나를 구하고 정상 모델과 비교해서 구한거 아닌가?"
  - Then, on the proposal of a within-model normalized single score: "응 정규화 단일 점수 분석 등록하고 돌려줘".
- **Why:** v3.0's score c is a rank inside the bank, so it is not defined without the bank. The bank is used twice: to put the two depths on one scale, and for the threshold.
  - SPD and FreeEagle compute one score from the model alone and use reference models only for the threshold.
  - SS1 asks whether a score built from the model's own classes can take the place of the bank's first use.
- **Known before:**
  - v3.0 final: QCB detection at p ≤ .05 as in final_v3_tables.md.
  - Alarms outside the guarantee: QAT 6/126, controls 7/24, held-out PlainCE 6/87.
  - Design thresholds differ by cell up to 2.6× (U2).

## Score (ss1_analyze.py; per model, from its own row only)

- **Per depth** (input arm: gsel/gho; latent arm: lsel/lho), per state, for each candidate class k: z = (g_k − median g_O) / max(1.4826 · MAD(g_O), 1/500).
  - O = the other 14 classes of A.
  - This is the MAD anomaly index of Neural Cleanse, applied to v3.0's D5 contrast. The floor 1/500 is one image of the 500.
- **D5 with z:** the (state, class in C) with the largest selection z; the depth score is its held-out z.
- **Single score:** z = the max over the two depths; class = the depth with the larger z.
- **Decision:** the conformal rule of final_rankmax.py with this one score against the cell's bank (n = 100; bank normals leave-one-out), α .05.
  - The false-alarm guarantee is the same as rank-max's: the score is computed the same way for every model.
- **Also reported, with the same rule:**
  - raw-max = max(M_A, M_L), the unnormalized v3.0 contrasts;
  - v3.0's rank-max (final_analyze_v3.p_and_class) as the reference.
- **Cohort:**
  - the 7 cells: 32×32 final cohort and TinyImageNet;
  - groups: bank (LOO), QCB, QAT, controls, adaptive, non-patch;
  - held-out PlainCE (addendum A, against the full bank).

## Predictions

- **SS1-P2:** .9 × rank-max ≤ z detections < rank-max (all cells). The within-model scale is close to the bank's per-depth scale but loses some information.
- **SS1-P3:** raw-max detections < .9 × rank-max. Without normalization the deeper depth's natural level dominates.
- **SS1-P4:** the bank normals' 95th percentile varies less across the 7 cells for z than for raw-max (coefficient of variation).
- **SS1-P5:** QAT + control alarms under z ≤ rank-max's + 3.

## Registered criterion and use

- **"z is usable as a self-contained score" if all hold:**
  - detections ≥ .9 × rank-max;
  - QAT + control alarms ≤ rank-max's + 3;
  - held-out PlainCE alarms ≤ rank-max's + 2.
- **Usable:**
  - the method can be stated as SPD/FreeEagle are: one score from the model alone, the bank for the threshold only;
  - whether to switch is the user's decision;
  - a bank-transfer test (another cell's bank) becomes meaningful and is registered separately.
- **Not usable:** rank-max stays. The result is reported as evidence that the bank's per-depth scale carries information the model's own classes do not.
- **Later:** if DX1 chooses a three-depth variant, the same score is computed for it from DX1's rows.
