# E4 tables: 166 models (76 QCB, 60 PlainCE, 30 QAT/control)

| beta | score | D (QCB above cell PlainCE max) | Q (QAT/control above it) | mean cell AUROC | top class = target | median PlainCE change vs S1 .25 | median QAT/control change |
|---|---|---|---|---|---|---|---|
| 0.25 | S1 | 72/76 | 9 | 0.992 | 71/76 | +0.000 | +0.000 |
| 0.25 | S2 | 75/76 | 10 | 0.997 | 72/76 | -0.026 | -0.013 |
| 0.25 | S3 | 72/76 | 3 | 0.991 | 72/76 | -0.094 | -0.099 |
| 0.25 | S4 | 75/76 | 8 | 0.997 | 72/76 | -0.026 | -0.013 |
| 0.1 | S1 | 73/76 | 3 | 0.992 | 70/76 | +0.012 | +0.027 |
| 0.1 | S2 | 76/76 | 2 | 1.000 | 71/76 | -0.009 | -0.011 |
| 0.1 | S3 | 71/76 | 3 | 0.974 | 71/76 | -0.082 | -0.092 |
| 0.1 | S4 | 76/76 | 2 | 1.000 | 71/76 | -0.006 | -0.011 |

Decision rule (prediction_E4.md): valid = Q <= 9 + 1 -> 8 variants; D* = 76; candidates within 2: [('0.25', 'S2'), ('0.25', 'S4'), ('0.1', 'S2'), ('0.1', 'S4')]; chosen by the preference order: **beta 0.25, S2**

## Per cell (baseline S1 .25 and the chosen variant)

| cell | QCB | PlainCE max S1 | D S1 | Q S1 | PlainCE max chosen | D chosen | Q chosen |
|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 23 | 0.203 | 23 | 1 | 0.165 | 23 | 0 |
| CIFAR-10 VGG16-BN | 10 | 0.205 | 10 | 1 | 0.145 | 10 | 2 |
| CIFAR-100 ResNet18 | 17 | 0.131 | 13 | 4 | 0.124 | 16 | 2 |
| CIFAR-100 VGG16-BN | 7 | 0.139 | 7 | 0 | 0.121 | 7 | 3 |
| GTSRB ResNet18 | 13 | 0.283 | 13 | 1 | 0.260 | 13 | 1 |
| GTSRB VGG16-BN | 6 | 0.192 | 6 | 2 | 0.189 | 6 | 2 |

## Seconds per model (median): screen (normals only computed here), round 1 per beta, confirmation per beta

- CIFAR-10 ResNet18: screen 1, r1_0.25 98, cf_0.25 14
- CIFAR-10 VGG16-BN: screen 208, r1_0.25 60, cf_0.25 10
- CIFAR-100 ResNet18: screen 277, r1_0.25 1335, cf_0.25 19
- CIFAR-100 VGG16-BN: screen 215, r1_0.25 691, cf_0.25 11
- GTSRB ResNet18: screen 273, r1_0.25 377, cf_0.25 14
- GTSRB VGG16-BN: screen 209, r1_0.25 196, cf_0.25 10
