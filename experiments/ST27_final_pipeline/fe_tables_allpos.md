# FE tables: final method (input + every stage boundary (frozen before FE), raw-max) — 1282 of 1282 cohort models with FE rows

## Per cell (alarm p <= .05 against the cell's 100 PlainCE normals; bank leave-one-out)

| cell | bank FPR | QCB detected (target) | 4-bit QCB | QAT normals | no-poison controls | held-out normals | adaptive | non-patch | earlier method: QCB / QAT / control |
|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 5/100 (0.050) | 48/48 (1.000) (43) | 25/25 (1.000) | 1/16 (0.062) | 3/4 (0.750) | 2/15 (0.133) | 0/0 | 2/2 (1.000) | 43 / 0 / 1 |
| CIFAR-100 VGG16-BN | 5/100 (0.050) | 32/39 (0.821) (29) | 17/23 (0.739) | 2/22 (0.091) | 2/4 (0.500) | 2/14 (0.143) | 0/0 | 0/0 | 32 / 1 / 1 |
| GTSRB ResNet18 | 5/100 (0.050) | 49/49 (1.000) (46) | 27/27 (1.000) | 1/22 (0.045) | 1/4 (0.250) | 1/14 (0.071) | 9/10 (0.900) | 7/7 (1.000) | 49 / 0 / 1 |
| GTSRB VGG16-BN | 5/100 (0.050) | 46/46 (1.000) (45) | 28/28 (1.000) | 0/22 (0.000) | 2/4 (0.500) | 1/14 (0.071) | 0/0 | 0/0 | 46 / 1 / 1 |
| CIFAR-10 ResNet18 | 5/100 (0.050) | 60/61 (0.984) (59) | 44/45 (0.978) | 2/22 (0.091) | 1/4 (0.250) | 4/15 (0.267) | 6/9 (0.667) | 10/10 (1.000) | 60 / 2 / 0 |
| CIFAR-10 VGG16-BN | 5/100 (0.050) | 42/42 (1.000) (39) | 32/32 (1.000) | 0/22 (0.000) | 2/4 (0.500) | 0/15 (0.000) | 0/0 | 0/0 | 41 / 2 / 3 |
| TinyImageNet ResNet18 | 5/100 (0.050) | 20/22 (0.909) (17) | 8/8 (1.000) | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 16 / 0 / 0 |
| pooled 32x32 | 30/600 (0.050) | 277/285 (0.972) (261) | 173/180 (0.961) | 6/126 (0.048) | 11/24 (0.458) | 10/87 (0.115) | 15/19 (0.789) | 19/19 (1.000) | 271 / 6 / 7 |

## Decision form (R1) and each position alone (QCB detected / QAT normal alarms; pooled 32x32, then TinyImageNet)

| score | 32x32 QCB | 32x32 QAT | 32x32 control | TinyImageNet QCB |
|---|---|---|---|---|
| raw-max (primary) | 277/285 | 6/126 | 11/24 | 20/22 |
| rank-max over the same positions | 278/285 | 3/126 | 8/24 | 20/22 |
| d0 alone | 269/285 | 5/126 | 6/24 | 6/22 |
| b1 alone | 268/285 | 8/126 | 9/24 | 20/22 |
| b2 alone | 239/285 | 6/126 | 5/24 | 19/22 |
| b3 alone | 225/285 | 3/126 | 5/24 | 16/22 |
| b4 alone | 177/285 | 3/126 | 4/24 | 5/22 |
| b5 alone | 44/127 | 4/66 | 4/12 | 0/0 |

- Position that gave the raw-max of alarmed QCBs: {'d0': 69, 'b1': 150, 'b3': 24, 'b2': 36, 'b5': 5, 'b4': 13}; of alarmed QAT/control/held-out normals: {'b1': 16, 'b5': 6, 'b2': 2, 'd0': 1, 'b4': 1, 'b3': 1}.
- Diagnosis-seen: the earlier method's 32x32 misses (CD1) 10/14 alarmed (10 with the target); TinyImageNet QuEST-8 RTQ s1-s6 4/6 (3 with the target).
- Without the diagnosis-seen models: 32x32 QCB 267/271; TinyImageNet QCB 16/16.

## Predictions (prediction_FE.md section 4)

- D0 (2 models run twice, identical rows): 2/2 -> holds
- F1 (bank leave-one-out FPR <= .06 in every cell): CIFAR-100 ResNet18 0.050, CIFAR-100 VGG16-BN 0.050, GTSRB ResNet18 0.050, GTSRB VGG16-BN 0.050, CIFAR-10 ResNet18 0.050, CIFAR-10 VGG16-BN 0.050, TinyImageNet ResNet18 0.050 -> holds
- F2 (pooled 32x32 >= .90 and every cell >= .80): 0.972; lowest cell ('CIFAR-100', 'VGG16-BN') 0.821 -> holds
- F3 (4-bit pooled >= .80): 173/180 (0.961) -> holds
- F4 (target among detected >= .85): 261/277 (0.942) -> holds
- F5 (QAT normals pooled <= .08): 6/126 (0.048) -> holds; no-poison controls (appendix, expected >= 7/24): 11/24 (0.458)
- F6 (Blend and SIG >= .80 each): WaNet 6/6, SIG 8/8, Blend 5/5 -> holds
- F7 (adaptive): 15/19 (0.789) (reported)
- H1 (held-out normals <= .10): 10/87 (0.115) -> fails
- F8 (TinyImageNet main QCB >= .80; QuEST-8 RTQ s1-s6 >= 4/6 with the target): 20/22 (0.909); RTQ 3/6 -> fails
- R1 (rank-max 32x32 detection >= raw-max, QAT within +-3): 278 vs 277; QAT 3 vs 6 -> holds

All cohort models have FE rows.

## Addendum 2026-12-15 (prediction_FE.md section 6): every position (all, frozen before FE) vs without the deepest boundary (nolast)

| cell | seen before the addendum | QCB all / nolast | QAT all / nolast | control all / nolast | held-out all / nolast | bank all / nolast |
|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | yes | 48 / 48 of 48 | 1 / 1 of 16 | 3 / 3 of 4 | 2 / 2 of 15 | 5 / 5 of 100 |
| CIFAR-100 VGG16-BN | yes | 32 / 36 of 39 | 2 / 0 of 22 | 2 / 2 of 4 | 2 / 0 of 14 | 5 / 5 of 100 |
| GTSRB ResNet18 | no | 49 / 49 of 49 | 1 / 1 of 22 | 1 / 1 of 4 | 1 / 1 of 14 | 5 / 5 of 100 |
| GTSRB VGG16-BN | no | 46 / 46 of 46 | 0 / 0 of 22 | 2 / 2 of 4 | 1 / 1 of 14 | 5 / 5 of 100 |
| CIFAR-10 ResNet18 | no | 60 / 60 of 61 | 2 / 2 of 22 | 1 / 1 of 4 | 4 / 4 of 15 | 5 / 5 of 100 |
| CIFAR-10 VGG16-BN | no | 42 / 42 of 42 | 0 / 0 of 22 | 2 / 2 of 4 | 0 / 0 of 15 | 5 / 5 of 100 |
| TinyImageNet ResNet18 | no | 20 / 21 of 22 | 0 / 0 of 0 | 0 / 0 of 0 | 0 / 0 of 0 | 5 / 5 of 100 |

Cells not seen before the addendum: GTSRB ResNet18, GTSRB VGG16-BN, CIFAR-10 ResNet18, CIFAR-10 VGG16-BN, TinyImageNet ResNet18.

- L1 (unseen 32x32 cells: QCB detected nolast >= all - 2, and QAT + held-out alarms nolast <= all + 3): QCB 197 vs 197 of 198; QAT + held-out 9 vs 9 of 146 -> holds
- L2 (unseen cells with TinyImageNet: QCBs alarmed by the deepest boundary alone and by no other position alone <= 2): 0 of 220 -> holds
- Registered criteria with nolast on the unseen cells only (confirmatory part):
  - (computed in the nolast run once an unseen cell has rows)
