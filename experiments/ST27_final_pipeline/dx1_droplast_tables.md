# DX1 design rows: every stage boundary (XB, frozen before FE) vs without the deepest boundary (nolast)

Design rule: tau = the cell's PlainCE maximum (10-12 normals) of the raw-max score; (target) = alarmed with the class at the raw-max position.

## XB (every boundary)

| cell | tau (position) | QCB design/Tiny/T8 (target) | NEW (target) | QAT normals | no-poison controls |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 0.300 (b1) | 23/23 (21) | 0/0 (0) | 0/3 | 0/1 |
| CIFAR-10 VGG16-BN | 0.342 (b1) | 10/10 (10) | 0/0 (0) | 0/3 | 1/1 |
| CIFAR-100 ResNet18 | 0.280 (b1) | 17/17 (17) | 1/1 (1) | 1/9 | 1/1 |
| CIFAR-100 VGG16-BN | 0.519 (b5) | 6/7 (5) | 0/0 (0) | 0/3 | 0/1 |
| GTSRB ResNet18 | 0.374 (b2) | 13/13 (12) | 0/0 (0) | 0/3 | 0/1 |
| GTSRB VGG16-BN | 0.313 (b3) | 6/6 (6) | 0/0 (0) | 0/3 | 1/1 |
| TinyImageNet ResNet18 | 0.233 (b1) | 14/14 (11) | 3/3 (1) | 0/4 | 1/3 |

- Total: QCB 89/90 (82); NEW 4/4 (2); QAT normals 1/28; no-poison controls 4/9.

## nolast (without bL)

| cell | tau (position) | QCB design/Tiny/T8 (target) | NEW (target) | QAT normals | no-poison controls |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 0.300 (b1) | 23/23 (21) | 0/0 (0) | 0/3 | 0/1 |
| CIFAR-10 VGG16-BN | 0.342 (b1) | 10/10 (10) | 0/0 (0) | 0/3 | 1/1 |
| CIFAR-100 ResNet18 | 0.280 (b1) | 17/17 (17) | 1/1 (1) | 1/9 | 1/1 |
| CIFAR-100 VGG16-BN | 0.344 (b1) | 7/7 (6) | 0/0 (0) | 0/3 | 0/1 |
| GTSRB ResNet18 | 0.374 (b2) | 13/13 (12) | 0/0 (0) | 0/3 | 0/1 |
| GTSRB VGG16-BN | 0.313 (b3) | 6/6 (6) | 0/0 (0) | 0/3 | 1/1 |
| TinyImageNet ResNet18 | 0.233 (b1) | 14/14 (11) | 3/3 (1) | 0/4 | 1/3 |

- Total: QCB 90/90 (83); NEW 4/4 (2); QAT normals 1/28; no-poison controls 4/9.

## QCBs above their cell's per-depth threshold only at the deepest boundary

- 0 of 94 (design, TinyImageNet, T8 and NEW).
