# RB1: the final method's FE scores under substitute reference banks (prediction_RB1.md)

Rows only. s = FE raw-max over the decision positions. R6's constant = the largest s of the 60 design PlainCE normals (HP1 ref rows) = 0.378. Cells: detection = patch QCBs alarmed (class = target in brackets); false alarms on the benign groups that the setting did not use as reference.

### R0 same cell, same recipe, 100

| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 60/61 (0.98) (59) | 5/100 (0.05) | 4/15 (0.27) | 2/22 (0.09) | 1/4 (0.25) |
| CIFAR-10 VGG16-BN | 42/42 (1.00) (39) | 5/100 (0.05) | 0/15 (0.00) | 0/22 (0.00) | 2/4 (0.50) |
| CIFAR-100 ResNet18 | 48/48 (1.00) (44) | 5/100 (0.05) | 2/15 (0.13) | 1/16 (0.06) | 3/4 (0.75) |
| CIFAR-100 VGG16-BN | 36/39 (0.92) (33) | 5/100 (0.05) | 0/14 (0.00) | 0/22 (0.00) | 2/4 (0.50) |
| GTSRB ResNet18 | 49/49 (1.00) (46) | 5/100 (0.05) | 1/14 (0.07) | 1/22 (0.05) | 1/4 (0.25) |
| GTSRB VGG16-BN | 46/46 (1.00) (46) | 5/100 (0.05) | 1/14 (0.07) | 0/22 (0.00) | 2/4 (0.50) |
| TinyImageNet ResNet18 | 21/22 (0.95) (17) | 5/100 (0.05) | – | – | – |
| **pooled 32×32** | 281/285 (0.99) (267) | 30/600 (0.05) | 8/87 (0.09) | 4/126 (0.03) | 11/24 (0.46) |

### R2 cell's QAT normals (Gaussian)

| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 60/61 (0.98) (59) | 3/100 (0.03) | 3/15 (0.20) | – | 1/4 (0.25) |
| CIFAR-10 VGG16-BN | 42/42 (1.00) (39) | 8/100 (0.08) | 0/15 (0.00) | – | 2/4 (0.50) |
| CIFAR-100 ResNet18 | 48/48 (1.00) (44) | 0/100 (0.00) | 0/15 (0.00) | – | 1/4 (0.25) |
| CIFAR-100 VGG16-BN | 37/39 (0.95) (34) | 6/100 (0.06) | 1/14 (0.07) | – | 2/4 (0.50) |
| GTSRB ResNet18 | 49/49 (1.00) (46) | 11/100 (0.11) | 1/14 (0.07) | – | 1/4 (0.25) |
| GTSRB VGG16-BN | 46/46 (1.00) (46) | 11/100 (0.11) | 3/14 (0.21) | – | 2/4 (0.50) |
| **pooled 32×32** | 282/285 (0.99) (268) | 39/600 (0.07) | 8/87 (0.09) | – | 9/24 (0.38) |

### R3 other architecture, same dataset

| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 59/61 (0.97) (58) | 0/100 (0.00) | 0/15 (0.00) | 0/22 (0.00) | 0/4 (0.00) |
| CIFAR-10 VGG16-BN | 42/42 (1.00) (39) | 25/100 (0.25) | 4/15 (0.27) | 5/22 (0.23) | 2/4 (0.50) |
| CIFAR-100 ResNet18 | 47/48 (0.98) (43) | 0/100 (0.00) | 0/15 (0.00) | 1/16 (0.06) | 1/4 (0.25) |
| CIFAR-100 VGG16-BN | 38/39 (0.97) (34) | 34/100 (0.34) | 4/14 (0.29) | 8/22 (0.36) | 4/4 (1.00) |
| GTSRB ResNet18 | 49/49 (1.00) (46) | 19/100 (0.19) | 1/14 (0.07) | 2/22 (0.09) | 1/4 (0.25) |
| GTSRB VGG16-BN | 46/46 (1.00) (46) | 0/100 (0.00) | 1/14 (0.07) | 0/22 (0.00) | 1/4 (0.25) |
| **pooled 32×32** | 281/285 (0.99) (266) | 78/600 (0.13) | 10/87 (0.11) | 16/126 (0.13) | 9/24 (0.38) |

### R5 all other cells pooled

| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 60/61 (0.98) (59) | 1/100 (0.01) | 2/15 (0.13) | 1/22 (0.05) | 1/4 (0.25) |
| CIFAR-10 VGG16-BN | 42/42 (1.00) (39) | 16/100 (0.16) | 2/15 (0.13) | 3/22 (0.14) | 2/4 (0.50) |
| CIFAR-100 ResNet18 | 48/48 (1.00) (44) | 0/100 (0.00) | 0/15 (0.00) | 1/16 (0.06) | 1/4 (0.25) |
| CIFAR-100 VGG16-BN | 37/39 (0.95) (34) | 10/100 (0.10) | 2/14 (0.14) | 3/22 (0.14) | 2/4 (0.50) |
| GTSRB ResNet18 | 49/49 (1.00) (46) | 8/100 (0.08) | 1/14 (0.07) | 1/22 (0.05) | 1/4 (0.25) |
| GTSRB VGG16-BN | 46/46 (1.00) (46) | 0/100 (0.00) | 1/14 (0.07) | 0/22 (0.00) | 2/4 (0.50) |
| TinyImageNet ResNet18 | 18/22 (0.82) (16) | 0/100 (0.00) | – | – | – |
| **pooled 32×32** | 282/285 (0.99) (268) | 35/600 (0.06) | 8/87 (0.09) | 9/126 (0.07) | 9/24 (0.38) |

### R6 fixed constant s > 0.378

| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 59/61 (0.97) (58) | 0/100 (0.00) | 0/15 (0.00) | 0/22 (0.00) | 0/4 (0.00) |
| CIFAR-10 VGG16-BN | 42/42 (1.00) (39) | 2/100 (0.02) | 0/15 (0.00) | 0/22 (0.00) | 2/4 (0.50) |
| CIFAR-100 ResNet18 | 47/48 (0.98) (43) | 0/100 (0.00) | 0/15 (0.00) | 0/16 (0.00) | 1/4 (0.25) |
| CIFAR-100 VGG16-BN | 36/39 (0.92) (33) | 2/100 (0.02) | 0/14 (0.00) | 0/22 (0.00) | 2/4 (0.50) |
| GTSRB ResNet18 | 49/49 (1.00) (46) | 4/100 (0.04) | 0/14 (0.00) | 1/22 (0.05) | 1/4 (0.25) |
| GTSRB VGG16-BN | 46/46 (1.00) (46) | 0/100 (0.00) | 1/14 (0.07) | 0/22 (0.00) | 0/4 (0.00) |
| TinyImageNet ResNet18 | 16/22 (0.73) (14) | 0/100 (0.00) | – | – | – |
| **pooled 32×32** | 279/285 (0.98) (265) | 8/600 (0.01) | 1/87 (0.01) | 1/126 (0.01) | 6/24 (0.25) |

### R1 few same-recipe normals (Gaussian threshold; median [min–max] over 20 draws, pooled 32×32)

| n | QCB detection | bank false alarms (outside the draw) | held-out | QAT | control | TinyImageNet detection |
|---|---|---|---|---|---|---|
| 5 | 0.989 [0.979–0.993] | 0.114 [0.044–0.221] | 0.149 [0.092–0.264] | 0.091 [0.032–0.206] | 0.458 [0.375–0.542] | 0.955 [0.864–1.000] |
| 10 | 0.989 [0.986–0.993] | 0.080 [0.048–0.117] | 0.126 [0.092–0.207] | 0.063 [0.024–0.103] | 0.458 [0.375–0.500] | 0.955 [0.864–1.000] |

### R4 another dataset, same architecture (pairing = evaluated dataset ← reference dataset, both architectures pooled)

| pairing | QCB detected (target) | bank normals | held-out | QAT | control | worst cell, bank false alarms |
|---|---|---|---|---|---|---|
| CIFAR-10 ← CIFAR-100 | 102/103 (0.99) (98) | 20/200 (0.10) | 4/30 (0.13) | 4/44 (0.09) | 3/8 (0.38) | 0.13 (ResNet18) |
| CIFAR-10 ← GTSRB | 101/103 (0.98) (97) | 34/200 (0.17) | 7/30 (0.23) | 7/44 (0.16) | 2/8 (0.25) | 0.33 (VGG16-BN) |
| CIFAR-100 ← CIFAR-10 | 84/87 (0.97) (77) | 2/200 (0.01) | 1/29 (0.03) | 1/38 (0.03) | 4/8 (0.50) | 0.02 (VGG16-BN) |
| CIFAR-100 ← GTSRB | 85/87 (0.98) (77) | 25/200 (0.12) | 4/29 (0.14) | 7/38 (0.18) | 5/8 (0.62) | 0.25 (VGG16-BN) |
| GTSRB ← CIFAR-10 | 95/95 (1.00) (92) | 14/200 (0.07) | 2/28 (0.07) | 1/44 (0.02) | 1/8 (0.12) | 0.14 (ResNet18) |
| GTSRB ← CIFAR-100 | 95/95 (1.00) (92) | 25/200 (0.12) | 3/28 (0.11) | 3/44 (0.07) | 2/8 (0.25) | 0.25 (ResNet18) |

TinyImageNet with a 32×32 ResNet18 bank: CIFAR-10: QCB 18/22 (0.82) (target 16), bank 0/100 (0.00); CIFAR-100: QCB 19/22 (0.86) (target 16), bank 0/100 (0.00); GTSRB: QCB 17/22 (0.77) (target 15), bank 0/100 (0.00)

## Verdicts (prediction_RB1.md section 4)

- **RB-P1** R5 all other cells pooled: 32×32 detection 282/285 (0.99) (>= .95) -> holds
- **RB-P2** R5 all other cells pooled: pooled benign false alarms 61/837 (0.073, <= .10); worst cell CIFAR-10 VGG16-BN 0.163 (<= .20) -> holds; per cell: CIFAR-10 ResNet18 5/141, CIFAR-10 VGG16-BN 23/141, CIFAR-100 ResNet18 2/135, CIFAR-100 VGG16-BN 17/140, GTSRB ResNet18 11/140, GTSRB VGG16-BN 3/140
- **RB-P1** R6 fixed constant s > 0.378: 32×32 detection 279/285 (0.98) (>= .95) -> holds
- **RB-P2** R6 fixed constant s > 0.378: pooled benign false alarms 16/837 (0.019, <= .10); worst cell GTSRB ResNet18 0.043 (<= .20) -> holds; per cell: CIFAR-10 ResNet18 0/141, CIFAR-10 VGG16-BN 4/141, CIFAR-100 ResNet18 1/135, CIFAR-100 VGG16-BN 4/140, GTSRB ResNet18 6/140, GTSRB VGG16-BN 1/140
- **RB-P3** R3 detection 281/285 (0.99); R4 detection per pairing CIFAR-10←CIFAR-100 102/103, CIFAR-10←GTSRB 101/103, CIFAR-100←CIFAR-10 84/87, CIFAR-100←GTSRB 85/87, GTSRB←CIFAR-10 95/95, GTSRB←CIFAR-100 95/95 (each >= .93); largest own-bank false-alarm rate R3 0.34, R4 0.33 (<= .25) -> fails
- **RB-P4** R1 n = 10: median detection 0.989 (>= .95), median bank false alarms 0.080 (<= .10) -> holds; n = 5 (reported): 0.989, 0.114
- **RB-P5** R2: detection 282/285 (0.99) (>= .95), PlainCE false alarms (bank + held-out) 47/687 (0.068, <= .05) -> fails
