# ST27 DX1 analysis: per-depth own candidates at the input, the first feature map and every stage boundary (design models)

Written 2026-12-15T03:14Z from dx1_tables.md (dx1_analyze.py; registration f0912436, notes ab7d9616, acf3c3ee, 6aa6d958; 203 of 203 rows, runs/ST27_DX1_20261214). Post-hoc breakdowns are in dx1_posthoc_tables.md (dx1_posthoc.py, not registered) and are labelled as such. Stage 1 only: v3.0 is unchanged. The choice rule is advisory; the user decides (2026-12-14: "결과를 보고 한번 정하자").

| prediction | result | falsification criterion hit? |
|---|---|---|
| DX1-P0: depth p recomputed within ±.05 of U2 in ≥ 80 % | 172/203 (85 %) | no (holds) |
| DX1-P1: X1 design 32×32 QCB alarms ≥ 75/76 | 76 | no (holds) |
| DX1-P2: X1 Q ≤ Q(v3.0) + 1 = 6 | 9 | **yes (fails)** |
| DX1-P3: X1 alarms ≥ 2 of 4 T8 with the target | 0 (1 alarm, wrong class) | **yes (fails)** |
| DX1-P4: d1, state N: target in C for ≥ 3 of 4 T8 | 3 | no (holds) |
| DX1-P5: X0 D ≥ 85 | 86 | no (holds) |
| DX1-P6: X2 alarms ≥ 3 of 4 T8 with the target, and b1 in N has the target in C for ≥ 3 | 4, 4 | no (holds) |
| DX1-P7: XB Q ≥ X2's Q + 1 | 12 vs 9 | no (holds) |
| DX1-P8: PlainCE pre-rank contrast deepest boundary > b1 in ≥ 5 of 7 cells | 3 of 7 | **yes (fails)** |
| DX1-P9: XU design 32×32 ≥ 75 and D ≥ 85 | 76, 86 | no (holds) |
| Registered choice rule (amended: XB default if eligible) | XB not eligible (Q 12 > 6); X2, X1 not eligible (Q 9); **XU chosen** (D 86, Q 4) | advisory |

## Result: variants under the registered design rule (any depth above the cell's PlainCE maximum at that depth)

| variant | depths | D (design 76 / Tiny 10 / T8 4) | T8 with target | Q (QAT/control, 37) | NEW (4, apart) |
|---|---|---|---|---|---|
| v3.0 | d0v3, p | 85 (76 / 9 / 0) | 0 | 5 | 4 |
| X0 | d0, p | 86 (76 / 10 / 0) | 0 | 5 | 4 |
| XU | d0u, p | 86 (76 / 10 / 0) | 0 | 4 | 4 |
| X1 | d0, d1, p | 87 (76 / 10 / 1) | 0 | 9 | 4 |
| X2 | d0, b1, p | 90 (76 / 10 / 4) | 4 | 9 | 4 |
| XB | d0, b1…bL | 90 (76 / 10 / 4) | 4 | 12 | 4 |
| XE (recorded) | d0, b1, bL−1, bL | 90 (76 / 10 / 4) | 4 | 11 | 4 |

- **TinyImageNet T8 (switch in front):** only a variant with b1 (the first stage boundary: ResNet18 layer1 output, VGG16-BN features.6) reaches it. b1 alone alarms 4/4 with the target (.399–.461 vs τ .233, about 2×). Without b1, 0/4 with the target. d1 has the target in C in 3/4 (P4) but its D5 score names the target in 1/4.
- **Every design 32×32 QCB is already alarmed by v3.0 (76/76),** so on design models the variants differ only on TinyImageNet, T8 and Q.
- **NEW (4):** alarmed with the target under every variant.
- **Each depth alone (design 32×32 QCBs):** d0u 76, d0 74, d1 75, b1 75, b2 66, b3 62, b4 45, b5 10/23, depth p 64. The early depths are the strongest single depths on design models; the deep boundaries alone miss many.
- **P8 fails:** the PlainCE pre-rank contrast is higher at the deepest boundary than at b1 only in CIFAR-100 (both architectures) and TinyImageNet. Rule M's depth bias is real where it was observed (TinyImageNet: .025 at b1 vs .112 at b4) but not general.

## Recorded (registered 2026-12-14T15:52Z, before any row; not used in the choice): raw-max single score per variant

| variant | D | Q | design 32×32 | T8 with target |
|---|---|---|---|---|
| v3.0 | 83 | 1 | 74 | 0 |
| XU | 83 | 1 | 74 | 0 |
| X1 | 86 | 2 | 76 | 0 |
| X2 | 90 | 6 | 76 | 4 |
| XB | 89 | 5 | 75 | 4 |
| XE | 89 | 6 | 75 | 4 |

## Post-hoc (not registered): Q split into QAT normals and no-poison controls (dx1_posthoc_tables.md)

Reason: FINAL.md moved the no-poison controls to the appendix (user 2026-12-14), so the main-text false-alarm claim rests on QAT normals; the registered Q pools both.

| variant | form | D | T8 with target | QAT normals (28) | no-poison controls (9) | CIFAR-100 R18 QAT + control (10) |
|---|---|---|---|---|---|---|
| v3.0 | per-depth τ | 85 | 0 | 4 | 1 | 5 |
| v3.0 | raw-max | 83 | 0 | 1 | 0 | 1 |
| XU | per-depth τ | 86 | 0 | 3 | 1 | 2 |
| X2 | per-depth τ | 90 | 4 | 4 | 5 | 3 |
| X2 | raw-max | 90 | 4 | 1 | 5 | 2 |
| XB | per-depth τ | 90 | 4 | 5 | 7 | 3 |
| XB | raw-max | 89 | 4 | 1 | 4 | 2 |

## Reading

- **The two goals of the extension (user 2026-12-14):**
  - *TinyImageNet with the switch in front:* reached only with b1. Among the theory-based forms that is XB (the input and every stage boundary; FINAL principle 3, the defender does not know where the attack acts, boundaries fixed by the architecture). X2 reaches it too, but "b1 only" has no reason beyond the attacks measured.
  - *CIFAR-100 false alarms:* on design models v3.0's 5 alarms are all CIFAR-100 ResNet18 QAT/control models, all above τ at the input depth d0v3 (one also at depth p; d0v3's τ there is .095, the lowest of all cells). Own candidates (X0 3, XU 2) and the raw-max form (1–2) both reduce them.
- **Why the per-depth rule penalizes XB (P7):** each extra depth with its own maximum-of-10 threshold is one more chance to exceed; Q rises 5 → 12. Under raw-max the threshold is the bank's maximum of the max itself, so the extra depths raise the threshold with the score (a family-wise calibration) and Q stays 5. This is a property of the decision form, not of the depths.
- **What b1 costs:** under raw-max, QAT normals stay at 1/28 for every variant; the extra alarms with b1 are no-poison controls (0/9 without b1, 4–5/9 with it), all at b1 itself (C10 VGG .561 vs τ .342, GTSRB VGG .398 vs .180, C100 R18 .350, GTSRB R18 .353, Tiny .282). They are trained by the attack pipelines without poison; that they carry a class-specific early quantization sensitivity is a reading, not tested here.
- **What raw-max costs:** an early-depth signal is compared with the noisiest depth's level. XB raw-max loses one design QCB (CIFAR-100 VGG QuEST-IAO: d0 .510 vs τ .519 set at b5), and v3.0 raw-max loses two (CIFAR-100 VGG). This is the effect the user pointed out (2026-12-14).
- **The candidate stage:** own candidates per depth recover the one TinyImageNet QCB that v3.0 missed (729764fac5: alarmed at d0, d1, b1, b4 under X0–XB, but with another class named; 8 of 10 TinyImageNet QCBs named). The final-cohort candidate misses (CD1: at most 7 of 14) are not in DX1; stage 2 measures them.
- **Limits:** design thresholds are the maximum of 10–12 normals per cell, not the final rule (100 normals, α .05); the control group has 9 models, so its counts are uncertain.

## Use (registered: the user decides)

- The registered choice rule gives XU, which does not reach T8. XB under the raw-max form meets both goals on design models (D 89, T8 4/4, QAT normals 1/28, CIFAR-100 R18 2), at the cost of no-poison controls (4/9) and one design QCB. That form was recorded before any row, but choosing it departs from the registered choice rule and must be stated as such.
- Whichever variant the user takes, stage 2 is registered separately before any run: final cohort and the 100-normal banks re-measured, reported separately from v3.0; diagnosis-seen models marked (CD1's 14, RTQ s1–s6, QS5b's final models).
- v3.0 stays frozen until then.
