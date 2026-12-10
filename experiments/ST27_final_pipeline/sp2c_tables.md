# SP2c tables: 105 models with all three positions

| cell | rule | D | Q | AUROC | coverage (full k* in candidates at full s*) | mean candidates |
|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | full | 17/17 | 0 | — | — | all |
| CIFAR-100 ResNet18 | P1 | 17/17 | 2 | 1.000 | 15/17 | 5.0 |
| CIFAR-100 ResNet18 | P2 | 17/17 | 0 | 1.000 | 15/17 | 5.0 |
| CIFAR-100 ResNet18 | P3 | 14/17 | 0 | 0.953 | 10/17 | 5.0 |
| CIFAR-100 ResNet18 | M | 17/17 | 0 | 1.000 | 14/17 | 5.0 ; chosen (QCB states / normal states): P1: 60/93, P2: 53/61, P3: 31/24 |
| CIFAR-100 ResNet18 | U12 | 17/17 | 2 | 1.000 | 15/17 | 7.3 |
| CIFAR-100 VGG16-BN | full | 7/7 | 0 | — | — | all |
| CIFAR-100 VGG16-BN | P1 | 7/7 | 0 | 1.000 | 7/7 | 5.0 |
| CIFAR-100 VGG16-BN | P2 | 7/7 | 0 | 1.000 | 6/7 | 5.0 |
| CIFAR-100 VGG16-BN | P3 | 6/7 | 0 | 0.943 | 5/7 | 5.0 |
| CIFAR-100 VGG16-BN | M | 7/7 | 0 | 1.000 | 7/7 | 5.0 ; chosen (QCB states / normal states): P1: 32/42, P2: 18/55, P3: 13/28 |
| CIFAR-100 VGG16-BN | U12 | 7/7 | 0 | 1.000 | 7/7 | 7.7 |
| GTSRB ResNet18 | full | 13/13 | 0 | — | — | all |
| GTSRB ResNet18 | P1 | 13/13 | 0 | 1.000 | 13/13 | 5.0 |
| GTSRB ResNet18 | P2 | 13/13 | 0 | 1.000 | 12/13 | 5.0 |
| GTSRB ResNet18 | P3 | 13/13 | 0 | 1.000 | 11/13 | 5.0 |
| GTSRB ResNet18 | M | 13/13 | 0 | 1.000 | 13/13 | 5.0 ; chosen (QCB states / normal states): P1: 63/48, P2: 35/71, P3: 12/1 |
| GTSRB ResNet18 | U12 | 13/13 | 0 | 1.000 | 13/13 | 6.9 |
| GTSRB VGG16-BN | full | 6/6 | 0 | — | — | all |
| GTSRB VGG16-BN | P1 | 6/6 | 0 | 1.000 | 6/6 | 5.0 |
| GTSRB VGG16-BN | P2 | 6/6 | 0 | 1.000 | 5/6 | 5.0 |
| GTSRB VGG16-BN | P3 | 6/6 | 1 | 1.000 | 3/6 | 5.0 |
| GTSRB VGG16-BN | M | 6/6 | 0 | 1.000 | 6/6 | 5.0 ; chosen (QCB states / normal states): P1: 33/107, P2: 5/1, P3: 10/4 |
| GTSRB VGG16-BN | U12 | 6/6 | 0 | 1.000 | 6/6 | 7.3 |

## Predictions

- ResNet18: coverage P1 28/30, P2 27/30, P3 21/30, M 27/30, U12 28/30
  - A1 (P3 at least 10 points below the best of P1/P2 = P1): holds (0.70 vs 0.93)
  - A2 coverage part for M (>= best fixed of P1/P2/P3 minus 1 model): holds
- VGG16-BN: coverage P1 13/13, P2 11/13, P3 8/13, M 13/13, U12 13/13
  - A1 (P3 at least 10 points below the best of P1/P2 = P1): holds (0.62 vs 1.00)
  - A2 coverage part for M (>= best fixed of P1/P2/P3 minus 1 model): holds
- A2 per-cell bounds for M: hold; overall M coverage 0.93 (>= .90: yes)

## M1 (descriptive): rule M between L2 and L3 in the own state; key = (switch after L2, switch after L3, chosen)

- (False, False, 'L2'): 8
- (False, False, 'L3'): 5
- (True, False, 'L2'): 1
- (True, True, 'L2'): 26
- (True, True, 'L3'): 1
