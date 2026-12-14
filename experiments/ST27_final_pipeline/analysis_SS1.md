# ST27 SS1 analysis: a self-contained single score with the bank only for the threshold

Written 2026-12-14T15:17Z from ss1_tables.md (ss1_analyze.py; prediction_SS1.md e19406ed; v3.0 final rows; 7 cells, 100 bank normals each).

| prediction | result | falsification criterion hit? |
|---|---|---|
| SS1-P2: .9 × rank-max ≤ z detections < rank-max | z 260, rank-max 283 (.9 × = 254.7) | no (holds) |
| SS1-P3: raw-max detections < .9 × rank-max | raw-max 279 | **yes (fails)** |
| SS1-P4: bank 95th percentile varies less across cells for z than raw-max | CV .269 vs .286 | no (holds, barely) |
| SS1-P5: QAT + control alarms z ≤ rank-max + 3 | 13 vs 13 | no (holds) |
| Registered criterion (z usable) | detections 260 ≥ 254.7; QAT + control 13 ≤ 16; held-out PlainCE 3 ≤ 8 | **usable** |

## Result (all 7 cells; alarm = p ≤ .05 against the cell's bank)

| score | QCB detected (target named) | bank FPR (LOO) | QAT | control | held-out PlainCE | adaptive | non-patch | mean AUROC |
|---|---|---|---|---|---|---|---|---|
| v3.0 rank-max (bank used for the depth scale and the threshold) | 283/303 (275) | .041 | 6/126 | 7/24 | 6/87 | 13/19 | 19/19 | .960 |
| z (model's own classes, bank for the threshold only) | 260/303 (237) | .050 | 4/126 | 9/24 | 3/87 | 10/19 | 15/19 | .952 |
| raw-max = max(M_A, M_L) (no normalization, bank for the threshold only) | 279/303 (263) | .050 | 9/126 | 6/24 | 4/87 | 13/19 | 19/19 | .942 |

## Reading

- **The bank is needed only for the threshold.** A single score computed from the model alone, with the bank used once for the cell's threshold (the SPD/FreeEagle structure), detects nearly as many QCBs as rank-max:
  - raw-max: 279 vs 283;
  - z: 260.
  - The false-alarm guarantee is the same: every model's score is computed the same way.
- **P3 fails:** without normalization the max over depths still works. The cell's threshold absorbs the deeper depth's higher natural level.
  - Rank-max's extra 4 detections are models whose input arm is strong while the latent arm is at the bank's usual level.
  - raw-max costs 3 more QAT alarms (9 vs 6) and names the target less often (263 vs 275).
- **z loses mostly in CIFAR-10 ResNet18 (40/61 vs 60/61).** There the 14 other classes' gains are often near 0, so the floor sets the scale and the z of strong normals is as large as that of QCBs. It meets the registered criterion, but raw-max is both simpler and closer to rank-max (a post-hoc reading: raw-max was reported, not tested against the criterion).
- **Levels still differ by cell (P4 holds only barely).**
  - The bank's 95th percentile: z 4.96–13.65, raw-max .216–.468 (CV .27 vs .29).
  - The within-model normalization does not make cells comparable. A threshold still needs normals of the same task and architecture, as for SPD and FreeEagle.
  - A transfer test (another cell's bank) would likely fail for every score and was not registered.

## Use (registered: the switch is the user's decision)

- v3.0 (rank-max) is unchanged and frozen.
- For the paper: the score can be stated as computable from the model alone. Rank-max is a choice that adds 4 detections and target naming; the bank's role is the same as for the reference-model detectors (a per-setting threshold).
- If the user wants the single-score form as the method, it is a change derived from final results. It would be registered, checked on design models and reported separately from v3.0.
