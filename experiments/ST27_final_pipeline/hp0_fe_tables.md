# ST27 HP0 on the final method — post-hoc sensitivity and cost (not registered; offline from the FE rows)

Score: the final method (raw-max, input + every stage boundary except the deepest; p against the cell's PlainCE bank). Nothing here changes the method or a verdict. The earlier final method's numbers are in hp0_tables.md (archive reference).

32x32: 6 cells; bank 600, QCB 285, QAT 126, control 24, held-out PlainCE 87. TinyImageNet: bank 100, QCB 22.

## (a) Bank size per cell (200 random subsets per n; mean over subsets; alpha .05)

The smallest possible p is 1/(n + 1): with n < 19 no model can reach p <= .05.

| set | n per cell | smallest p | QCB detected | QCB with target | bank FPR (LOO in subset) | held-out PlainCE FPR | QAT FPR |
|---|---|---|---|---|---|---|---|
| 32x32 | 10 | 0.091 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| 32x32 | 20 | 0.048 | 0.983 | 0.936 | 0.050 | 0.090 | 0.035 |
| 32x32 | 40 | 0.024 | 0.986 | 0.937 | 0.050 | 0.094 | 0.036 |
| 32x32 | 60 | 0.016 | 0.987 | 0.938 | 0.050 | 0.093 | 0.033 |
| 32x32 | 80 | 0.012 | 0.986 | 0.937 | 0.050 | 0.090 | 0.030 |
| 32x32 | 100 | 0.010 | 0.986 | 0.937 | 0.050 | 0.092 | 0.032 |
| TinyImageNet | 10 | 0.091 | 0.000 | 0.000 | 0.000 | – | – |
| TinyImageNet | 20 | 0.048 | 0.930 | 0.773 | 0.050 | – | – |
| TinyImageNet | 40 | 0.024 | 0.932 | 0.773 | 0.050 | – | – |
| TinyImageNet | 60 | 0.016 | 0.933 | 0.773 | 0.050 | – | – |
| TinyImageNet | 80 | 0.012 | 0.937 | 0.773 | 0.050 | – | – |
| TinyImageNet | 100 | 0.010 | 0.955 | 0.773 | 0.050 | – | – |

## (b) alpha with the full bank (100 per cell)

| set | alpha | QCB detected (target) | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |
|---|---|---|---|---|---|---|
| 32x32 | 0.01 | 278/285 (0.975) (265) | 6/600 (0.010) | 4/87 (0.046) | 1/126 (0.008) | 8/24 (0.333) |
| 32x32 | 0.02 | 279/285 (0.979) (266) | 12/600 (0.020) | 5/87 (0.057) | 3/126 (0.024) | 10/24 (0.417) |
| 32x32 | 0.05 | 281/285 (0.986) (267) | 30/600 (0.050) | 8/87 (0.092) | 4/126 (0.032) | 11/24 (0.458) |
| 32x32 | 0.1 | 282/285 (0.989) (268) | 60/600 (0.100) | 13/87 (0.149) | 10/126 (0.079) | 11/24 (0.458) |
| TinyImageNet | 0.01 | 20/22 (0.909) (17) | 1/100 (0.010) | – | – | – |
| TinyImageNet | 0.02 | 20/22 (0.909) (17) | 2/100 (0.020) | – | – | – |
| TinyImageNet | 0.05 | 21/22 (0.955) (17) | 5/100 (0.050) | – | – | – |
| TinyImageNet | 0.1 | 21/22 (0.955) (17) | 10/100 (0.100) | – | – | – |

## (c) Class-contrast score without the 10 random classes (median over C instead of A), alpha .05

| set | score | QCB detected (target) | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |
|---|---|---|---|---|---|---|
| 32x32 | final (median over A = C + 10 random) | 281/285 (0.986) (267) | 30/600 (0.050) | 8/87 (0.092) | 4/126 (0.032) | 11/24 (0.458) |
| 32x32 | median over C only | 281/285 (0.986) (271) | 30/600 (0.050) | 6/87 (0.069) | 7/126 (0.056) | 7/24 (0.292) |
| TinyImageNet | final (median over A = C + 10 random) | 21/22 (0.955) (17) | 5/100 (0.050) | – | – | – |
| TinyImageNet | median over C only | 20/22 (0.909) (17) | 5/100 (0.050) | – | – | – |

## (d) Cost of the probes (FE rows; one RTX 2080 Ti, one process per GPU, deterministic algorithms)

Minutes per model, all measured positions (the deepest boundary included, as measured). The screen of the 5 states is a separate stage, not in these fields.

| cell | models | median min/model | p90 | median of the decision positions only | process peak MiB (median) | share of probe time per position |
|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 221 | 3.2 | 3.3 | 2.9 | 2649 | d0 0.40, b1 0.27, b2 0.17, b3 0.11, b4 0.04 |
| CIFAR-10 VGG16-BN | 183 | 2.0 | 2.1 | 1.8 | 2649 | d0 0.32, b1 0.22, b2 0.18, b3 0.13, b4 0.09, b5 0.05 |
| CIFAR-100 ResNet18 | 185 | 9.3 | 9.4 | 8.9 | 2649 | d0 0.42, b1 0.27, b2 0.17, b3 0.11, b4 0.03 |
| CIFAR-100 VGG16-BN | 179 | 5.5 | 5.6 | 5.2 | 2649 | d0 0.34, b1 0.24, b2 0.18, b3 0.13, b4 0.08, b5 0.04 |
| GTSRB ResNet18 | 206 | 6.0 | 6.1 | 5.6 | 2649 | d0 0.42, b1 0.28, b2 0.17, b3 0.11, b4 0.03 |
| GTSRB VGG16-BN | 186 | 3.6 | 3.6 | 3.3 | 2649 | d0 0.34, b1 0.24, b2 0.18, b3 0.13, b4 0.08, b5 0.04 |
| TinyImageNet ResNet18 | 122 | 52.5 | 53.3 | 50.7 | 2705 | d0 0.46, b1 0.28, b2 0.15, b3 0.08, b4 0.02 |

Existing detectors, median minutes per model (F + Q views summed; VALID / OK rows of the comparison run; build time of the deployed view included where recorded). Same GPUs, other processes beside them, so a rough comparison:

| cell | ours (probes) | BAN | SPD | MM-BD | BARBIE |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 3.2 | 2.3 | 1.9 | 0.7 | 1.6 |
| CIFAR-10 VGG16-BN | 2.0 | 1.0 | 2.6 | 0.3 | 0.6 |
| CIFAR-100 ResNet18 | 9.3 | 1.2 | 28.7 | 9.3 | 4.2 |
| CIFAR-100 VGG16-BN | 5.5 | 0.8 | 30.1 | 4.7 | 1.3 |
| GTSRB ResNet18 | 6.0 | 1.0 | 13.0 | 3.1 | 1.6 |
| GTSRB VGG16-BN | 3.6 | 0.9 | 17.5 | 1.5 | 0.7 |
| TinyImageNet ResNet18 | 52.5 | 5.2 | 48.0 | 14.7 | 21.4 |

FE total: 1282 models, 201 GPU-hours of probes (32x32 95, TinyImageNet 106).
