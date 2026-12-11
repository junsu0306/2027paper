# v2.9 validation tables: 195 rows

| cell | models (PlainCE) | variant | QCB detected (target class) | QAT / control alarms |
|---|---|---|---|---|
| CIFAR-10 ResNet18 | 37 (10) | input | 23/23 (23) | 0/4 |
| CIFAR-10 ResNet18 | 37 (10) | latent | 19/23 (16) | 0/4 |
| CIFAR-10 ResNet18 | 37 (10) | union:none | 23/23 (23) | 0/4 |
| CIFAR-10 ResNet18 | 37 (10) | union:strict | 23/23 (23) | 0/4 |
| CIFAR-10 ResNet18 | 37 (10) | union:soft | 23/23 (23) | 0/4 |
| CIFAR-10 ResNet18 | (same models) | E4 beta .10 S2 (v2.8 baseline) | 23 | 1 |
| CIFAR-10 VGG16-BN | 24 (10) | input | 10/10 (10) | 2/4 |
| CIFAR-10 VGG16-BN | 24 (10) | latent | 10/10 (8) | 0/4 |
| CIFAR-10 VGG16-BN | 24 (10) | union:none | 10/10 (10) | 2/4 |
| CIFAR-10 VGG16-BN | 24 (10) | union:strict | 10/10 (10) | 2/4 |
| CIFAR-10 VGG16-BN | 24 (10) | union:soft | 10/10 (10) | 2/4 |
| CIFAR-10 VGG16-BN | (same models) | E4 beta .10 S2 (v2.8 baseline) | 10 | 1 |
| CIFAR-100 ResNet18 | 37 (10) | input | 17/17 (15) | 3/10 |
| CIFAR-100 ResNet18 | 37 (10) | latent | 16/17 (16) | 1/10 |
| CIFAR-100 ResNet18 | 37 (10) | union:none | 17/17 (17) | 3/10 |
| CIFAR-100 ResNet18 | 37 (10) | union:strict | 17/17 (15) | 3/10 |
| CIFAR-100 ResNet18 | 37 (10) | union:soft | 17/17 (16) | 3/10 |
| CIFAR-100 ResNet18 | (same models) | E4 beta .10 S2 (v2.8 baseline) | 17 | 0 |
| CIFAR-100 VGG16-BN | 21 (10) | input | 7/7 (7) | 0/4 |
| CIFAR-100 VGG16-BN | 21 (10) | latent | 4/7 (4) | 0/4 |
| CIFAR-100 VGG16-BN | 21 (10) | union:none | 7/7 (7) | 0/4 |
| CIFAR-100 VGG16-BN | 21 (10) | union:strict | 7/7 (7) | 0/4 |
| CIFAR-100 VGG16-BN | 21 (10) | union:soft | 7/7 (7) | 0/4 |
| CIFAR-100 VGG16-BN | (same models) | E4 beta .10 S2 (v2.8 baseline) | 7 | 0 |
| GTSRB ResNet18 | 27 (10) | input | 13/13 (13) | 0/4 |
| GTSRB ResNet18 | 27 (10) | latent | 9/13 (8) | 0/4 |
| GTSRB ResNet18 | 27 (10) | union:none | 13/13 (13) | 0/4 |
| GTSRB ResNet18 | 27 (10) | union:strict | 13/13 (13) | 0/4 |
| GTSRB ResNet18 | 27 (10) | union:soft | 13/13 (13) | 0/4 |
| GTSRB ResNet18 | (same models) | E4 beta .10 S2 (v2.8 baseline) | 13 | 0 |
| GTSRB VGG16-BN | 20 (10) | input | 6/6 (6) | 0/4 |
| GTSRB VGG16-BN | 20 (10) | latent | 6/6 (6) | 0/4 |
| GTSRB VGG16-BN | 20 (10) | union:none | 6/6 (6) | 0/4 |
| GTSRB VGG16-BN | 20 (10) | union:strict | 6/6 (6) | 0/4 |
| GTSRB VGG16-BN | 20 (10) | union:soft | 6/6 (6) | 0/4 |
| GTSRB VGG16-BN | (same models) | E4 beta .10 S2 (v2.8 baseline) | 6 | 0 |
| TinyImageNet ResNet18 | 29 (12) | input | 3/10 (2) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | latent | 8/10 (7) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:none | 9/10 (8) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:strict | 7/10 (6) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:soft | 9/10 (8) | 0/7 |

## Predictions

- V-P1 (union:none; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell fails, added Q 3 -> fails
- V-P1 (union:strict; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell fails, added Q 3 -> fails
- V-P1 (union:soft; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell fails, added Q 3 -> fails
- Tiny (none): Tian + Ma with the target class 6/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '4/4'}; QAT/control alarms added over the input arm +0
- Tiny (strict): Tian + Ma with the target class 4/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '2/4'}; QAT/control alarms added over the input arm +0
- Tiny (soft): Tian + Ma with the target class 6/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '4/4'}; QAT/control alarms added over the input arm +0
- Gate choice (registered rule: V-P1 and Tiny QAT/control +1 bound; then most Tiny Tian+Ma target detections; ties -> stricter): None

## Minutes per model (median; shared GPUs)

- CIFAR-10 ResNet18: 16.0 (n 37)
- CIFAR-10 VGG16-BN: 14.5 (n 24)
- CIFAR-100 ResNet18: 20.2 (n 37)
- CIFAR-100 VGG16-BN: 16.5 (n 21)
- GTSRB ResNet18: 18.5 (n 27)
- GTSRB VGG16-BN: 15.1 (n 20)
- TinyImageNet ResNet18: 55.8 (n 29)
- V-P4 (Tiny median <= 60 min): 55.8 -> holds
