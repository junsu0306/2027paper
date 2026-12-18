# SS1 tables: a self-contained normalized single score vs v3.0's rank-max (final rows; the bank only for the threshold)

Alarm = p <= .05 against the cell's bank (bank normals leave-one-out). QCB cells: alarmed / n (target named).

| cell | rule | bank FPR | QCB | QAT | control | adaptive | nonpatch | held-out benign | AUROC (QCB vs bank) |
|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | rankmax | 0.040 | 39/44 (38) | 0/16 | 1/4 | – | 2/2 | 1/15 | 0.928 |
| CIFAR-100 ResNet18 | z | 0.050 | 40/44 (33) | 2/16 | 2/4 | – | 2/2 | 1/15 | 0.931 |
| CIFAR-100 ResNet18 | raw | 0.050 | 39/44 (36) | 2/16 | 1/4 | – | 2/2 | 1/15 | 0.932 |
| CIFAR-100 VGG16-BN | rankmax | 0.040 | 32/39 (31) | 1/22 | 1/4 | – | – | 1/14 | 0.937 |
| CIFAR-100 VGG16-BN | z | 0.050 | 34/39 (33) | 1/22 | 0/4 | – | – | 1/14 | 0.932 |
| CIFAR-100 VGG16-BN | raw | 0.050 | 28/39 (26) | 1/22 | 0/4 | – | – | 0/14 | 0.846 |
| GTSRB ResNet18 | rankmax | 0.050 | 49/49 (48) | 0/22 | 1/4 | 7/10 | 7/7 | 0/14 | 0.999 |
| GTSRB ResNet18 | z | 0.050 | 49/49 (45) | 1/22 | 2/4 | 5/10 | 4/7 | 0/14 | 0.993 |
| GTSRB ResNet18 | raw | 0.050 | 49/49 (46) | 1/22 | 1/4 | 7/10 | 7/7 | 1/14 | 1.000 |
| GTSRB VGG16-BN | rankmax | 0.040 | 46/46 (46) | 1/22 | 1/4 | – | – | 2/14 | 1.000 |
| GTSRB VGG16-BN | z | 0.050 | 44/46 (42) | 0/22 | 1/4 | – | – | 1/14 | 0.985 |
| GTSRB VGG16-BN | raw | 0.050 | 46/46 (45) | 2/22 | 1/4 | – | – | 1/14 | 1.000 |
| CIFAR-10 ResNet18 | rankmax | 0.040 | 60/61 (60) | 2/22 | 0/4 | 6/9 | 10/10 | 1/15 | 0.994 |
| CIFAR-10 ResNet18 | z | 0.050 | 40/61 (38) | 0/22 | 0/4 | 5/9 | 9/10 | 0/15 | 0.955 |
| CIFAR-10 ResNet18 | raw | 0.050 | 60/61 (59) | 0/22 | 0/4 | 6/9 | 10/10 | 1/15 | 0.996 |
| CIFAR-10 VGG16-BN | rankmax | 0.040 | 41/42 (38) | 2/22 | 3/4 | – | – | 1/15 | 0.988 |
| CIFAR-10 VGG16-BN | z | 0.050 | 37/42 (32) | 0/22 | 4/4 | – | – | 0/15 | 0.964 |
| CIFAR-10 VGG16-BN | raw | 0.050 | 41/42 (37) | 3/22 | 3/4 | – | – | 0/15 | 0.982 |
| TinyImageNet ResNet18 | rankmax | 0.040 | 16/22 (14) | – | – | – | – | – | 0.872 |
| TinyImageNet ResNet18 | z | 0.050 | 16/22 (14) | – | – | – | – | – | 0.907 |
| TinyImageNet ResNet18 | raw | 0.050 | 16/22 (14) | – | – | – | – | – | 0.838 |
| pooled 32x32 | rankmax | 0.042 | 267/281 (261) | 6/126 | 7/24 | 13/19 | 19/19 | 6/87 | 0.974 |
| pooled 32x32 | z | 0.050 | 244/281 (223) | 4/126 | 9/24 | 10/19 | 15/19 | 3/87 | 0.960 |
| pooled 32x32 | raw | 0.050 | 263/281 (249) | 9/126 | 6/24 | 13/19 | 19/19 | 4/87 | 0.959 |
| all | rankmax | 0.041 | 283/303 (275) | 6/126 | 7/24 | 13/19 | 19/19 | 6/87 | 0.960 |
| all | z | 0.050 | 260/303 (237) | 4/126 | 9/24 | 10/19 | 15/19 | 3/87 | 0.952 |
| all | raw | 0.050 | 279/303 (263) | 9/126 | 6/24 | 13/19 | 19/19 | 4/87 | 0.942 |

## Bank normals' 95th percentile per cell (level comparability across cells)

| cell | z | raw-max | M_A | M_L |
|---|---|---|---|---|
| CIFAR-100 ResNet18 | 4.96 | 0.244 | 0.131 | 0.244 |
| CIFAR-100 VGG16-BN | 7.67 | 0.468 | 0.184 | 0.468 |
| GTSRB ResNet18 | 10.57 | 0.312 | 0.254 | 0.312 |
| GTSRB VGG16-BN | 13.65 | 0.275 | 0.209 | 0.275 |
| CIFAR-10 ResNet18 | 10.79 | 0.241 | 0.198 | 0.238 |
| CIFAR-10 VGG16-BN | 10.14 | 0.226 | 0.191 | 0.225 |
| TinyImageNet ResNet18 | 8.46 | 0.216 | 0.166 | 0.216 |
| CV across cells | 0.269 | 0.286 | 0.185 | 0.288 |

## Predictions

- SS1-P2 (.9 x rank-max <= z detections < rank-max; all cells): z 260, rank-max 283 -> holds
- SS1-P3 (raw-max detections < .9 x rank-max): 279 vs 254.7 -> fails
- SS1-P4 (bank 95th percentile varies less across cells for z than for raw-max): CV z 0.269, raw 0.286 -> holds
- SS1-P5 (QAT + control alarms: z <= rank-max + 3): z 13, rank-max 13 -> holds

## Registered criterion (z usable as a self-contained score)

- detections >= .9 x rank-max (260 vs 254.7), QAT + control <= rank-max + 3 (13 vs 16), held-out benign <= rank-max + 2 (3 vs 8) -> usable
