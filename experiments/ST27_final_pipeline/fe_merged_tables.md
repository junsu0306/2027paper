# Combined table: FE + late sets (prediction_FE.md section 10; descriptive)

Sources (models with our rows): FE 345 (FE cohort files (prediction_FE.md section 2)); late 9 (final_cohort_v3_late.json); late2 38 (final_cohort_v3_late2.json); late3 36 (final_cohort_v3_late3.json); late4 21 (final_cohort_v3_late4.json).

Late cohort files hold only seeds uploaded to Drive by the A5000 deadline, 2026-12-22 20:01 KST (11:01Z). FE's registered verdicts and the late sets' verdicts are unchanged; this table pools the same scores. The bank, QAT, control and held-out normals are FE's, unchanged (fe_tables.md), and so is FE's diagnosis-seen split; every late model is scored against the same 100 bank normals of its cell. FE's non-patch and adaptive models have no detector rows (C2 did not include them).

## Ours per cell (alarm p <= .05)

| cell | patch QCB FE (target) | patch QCB late (target) | patch QCB combined [95 % CI], target | 4-bit QCB combined | non-patch FE / late / combined | adaptive (FE) | AUROC patch QCB combined vs bank |
|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 48/48 (44) | 12/12 (12) | 60/60 (1.000) [0.940, 1.000], target 56 | 36/36 (1.000) | 2/2 / 10/10 / 12/12 | 0/0 | 1.000 |
| CIFAR-100 VGG16-BN | 36/39 (33) | 10/11 (10) | 46/50 (0.920) [0.808, 0.978], target 43 | 29/33 (0.879) | 0/0 / 10/10 / 10/10 | 0/0 | 0.976 |
| GTSRB ResNet18 | 49/49 (46) | 13/13 (13) | 62/62 (1.000) [0.942, 1.000], target 59 | 38/38 (1.000) | 7/7 / 0/0 / 7/7 | 9/10 | 1.000 |
| GTSRB VGG16-BN | 46/46 (46) | 8/8 (8) | 54/54 (1.000) [0.934, 1.000], target 54 | 35/35 (1.000) | 0/0 / 10/10 / 10/10 | 0/0 | 1.000 |
| CIFAR-10 ResNet18 | 60/61 (59) | 6/6 (6) | 66/67 (0.985) [0.920, 1.000], target 65 | 46/47 (0.979) | 10/10 / 0/0 / 10/10 | 6/9 | 0.989 |
| CIFAR-10 VGG16-BN | 42/42 (39) | 6/6 (5) | 48/48 (1.000) [0.926, 1.000], target 44 | 36/36 (1.000) | 0/0 / 11/11 / 11/11 | 0/0 | 1.000 |
| TinyImageNet ResNet18 | 21/22 (17) | 7/7 (0) | 28/29 (0.966) [0.822, 0.999], target 17 | 13/13 (1.000) | 0/0 / 0/0 / 0/0 | 0/0 | 0.992 |
| pooled 32x32 | 281/285 (267) | 55/56 (54) | 336/341 (0.985) [0.966, 0.995], target 321 | 220/225 (0.978) | 19/19 / 41/41 / 60/60 | 15/19 | - |

Non-patch by trigger (combined): Blend 19/19 (target 18), SIG 28/28 (target 25), WaNet 13/13 (target 12).

## Each source (ours)

| source | patch QCB 32x32 (target) | TinyImageNet QCB (target) | non-patch (target) |
|---|---|---|---|
| FE | 281/285 (267) | 21/22 (17) | 19/19 (16) |
| late | 0/0 (0) | 1/1 (0) | 8/8 (7) |
| late2 | 13/14 (13) | 2/2 (0) | 22/22 (21) |
| late3 | 33/33 (32) | 3/3 (0) | 0/0 (0) |
| late4 | 9/9 (9) | 1/1 (0) | 11/11 (11) |

## Existing detectors at their deploy thresholds (alarms / models with a row; a view without support counts as no alarm, as in C2)

| models | n | ours | ban F | ban Q | spd F | spd Q | mmbd F | mmbd Q | barbie F | barbie Q |
|---|---|---|---|---|---|---|---|---|---|---|
| 32x32 patch QCB, FE | 285 | 281 | 90/285 | 60/285 | 197/285 | 79/285 | 76/285 | 140/285 | 152/285 | 116/285 |
| 32x32 patch QCB, late | 56 | 55 | 11/56 | 7/56 | 44/56 | 19/56 | 18/56 | 28/56 | 37/56 | 38/56 |
| 32x32 patch QCB, combined | 341 | 336 | 101/341 | 67/341 | 241/341 | 98/341 | 94/341 | 168/341 | 189/341 | 154/341 |
| TinyImageNet QCB, combined | 29 | 28 | 13/29 | 0/29 | 23/29 | 4/29 | 7/29 | 16/29 | 0/29 | 2/29 |
| non-patch, combined | 60 | 60 | 10/41 | 0/41 | 26/41 | 9/41 | 13/41 | 15/41 | 25/41 | 11/41 |
| adaptive (FE) | 19 | 15 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
