# Final method (v3.0) vs BARBIE: 1091 models with BARBIE rows; our rows matched 1091

Paired as in final_bl_v3_tables.md. BARBIE AUROC: rule (ii) scores (reference = all bank normals with rows, leave-one-out for bank normals). BARBIE test TPR / FPR: rule (i). Pooled = mean over cells (QCB-weighted TPR second).

## Set (a): the registered 235 QCBs (registered verdicts)

### primary split (R18 layer2, VGG features.23)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.644 | 0.211 | 0.057 | 1.000 | 1.000 | 0.065 | +0.789 |
| barbie | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.735 | 0.492 | 0.064 | 0.950 | 0.841 | 0.066 | +0.349 |
| barbie | Q | GTSRB ResNet18 | 37 | 100 | 0.732 | 0.411 | 0.056 | 1.000 | 1.000 | 0.060 | +0.589 |
| barbie | Q | GTSRB VGG16-BN | 44 | 100 | 0.815 | 0.540 | 0.057 | 1.000 | 1.000 | 0.065 | +0.460 |
| barbie | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.605 | 0.249 | 0.059 | 0.985 | 0.980 | 0.064 | +0.731 |
| barbie | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.795 | 0.535 | 0.055 | 1.000 | 1.000 | 0.064 | +0.465 |
| **barbie** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.721 | 0.406 / 0.412 | 0.058 | 0.989 | 0.970 / 0.971 | 0.064 | +0.564 |
| barbie | F | CIFAR-100 ResNet18 | 27 | 100 | 0.675 | 0.288 | 0.058 | 1.000 | 1.000 | 0.065 | +0.712 |
| barbie | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.990 | 0.743 | 0.058 | 0.950 | 0.841 | 0.066 | +0.097 |
| barbie | F | GTSRB ResNet18 | 37 | 100 | 0.766 | 0.420 | 0.054 | 1.000 | 1.000 | 0.060 | +0.580 |
| barbie | F | GTSRB VGG16-BN | 44 | 100 | 0.890 | 0.566 | 0.058 | 1.000 | 1.000 | 0.065 | +0.434 |
| barbie | F | CIFAR-10 ResNet18 | 50 | 100 | 0.644 | 0.265 | 0.056 | 0.985 | 0.980 | 0.064 | +0.715 |
| barbie | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.901 | 0.654 | 0.053 | 1.000 | 1.000 | 0.064 | +0.346 |
| **barbie** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.811 | 0.489 / 0.490 | 0.056 | 0.989 | 0.970 / 0.971 | 0.064 | +0.481 |

### secondary split (R18 layer1; ResNet18 cells only)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.750 | 0.465 | 0.062 | 1.000 | 1.000 | 0.065 | +0.535 |
| barbie | Q | GTSRB ResNet18 | 37 | 100 | 0.667 | 0.272 | 0.054 | 1.000 | 1.000 | 0.060 | +0.728 |
| barbie | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.727 | 0.422 | 0.056 | 0.985 | 0.980 | 0.064 | +0.558 |
| **barbie** | **Q** | **pooled (3 cells; mean / QCB-weighted TPR)** | 114 | 300 | 0.715 | 0.387 / 0.384 | 0.058 | 0.995 | 0.993 / 0.991 | 0.063 | +0.607 |
| barbie | F | CIFAR-100 ResNet18 | 27 | 100 | 0.734 | 0.482 | 0.057 | 1.000 | 1.000 | 0.065 | +0.518 |
| barbie | F | GTSRB ResNet18 | 37 | 100 | 0.745 | 0.441 | 0.053 | 1.000 | 1.000 | 0.060 | +0.559 |
| barbie | F | CIFAR-10 ResNet18 | 50 | 100 | 0.598 | 0.284 | 0.055 | 0.985 | 0.980 | 0.064 | +0.696 |
| **barbie** | **F** | **pooled (3 cells; mean / QCB-weighted TPR)** | 114 | 300 | 0.692 | 0.403 / 0.382 | 0.055 | 0.995 | 0.993 / 0.991 | 0.063 | +0.591 |

## Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)

### primary split (R18 layer2, VGG features.23)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.630 | 0.225 | 0.057 | 1.000 | 1.000 | 0.067 | +0.775 |
| barbie | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.733 | 0.497 | 0.059 | 0.943 | 0.826 | 0.067 | +0.330 |
| barbie | Q | GTSRB ResNet18 | 49 | 100 | 0.715 | 0.390 | 0.054 | 1.000 | 1.000 | 0.063 | +0.610 |
| barbie | Q | GTSRB VGG16-BN | 46 | 100 | 0.823 | 0.564 | 0.059 | 1.000 | 1.000 | 0.063 | +0.436 |
| barbie | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.594 | 0.241 | 0.057 | 0.988 | 0.984 | 0.064 | +0.743 |
| barbie | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.791 | 0.529 | 0.052 | 1.000 | 1.000 | 0.067 | +0.471 |
| **barbie** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.715 | 0.408 / 0.393 | 0.056 | 0.988 | 0.968 / 0.973 | 0.065 | +0.561 |
| barbie | F | CIFAR-100 ResNet18 | 48 | 100 | 0.726 | 0.317 | 0.054 | 1.000 | 1.000 | 0.067 | +0.683 |
| barbie | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.990 | 0.752 | 0.059 | 0.943 | 0.826 | 0.067 | +0.074 |
| barbie | F | GTSRB ResNet18 | 49 | 100 | 0.760 | 0.396 | 0.056 | 1.000 | 1.000 | 0.063 | +0.604 |
| barbie | F | GTSRB VGG16-BN | 46 | 100 | 0.893 | 0.579 | 0.063 | 1.000 | 1.000 | 0.063 | +0.421 |
| barbie | F | CIFAR-10 ResNet18 | 61 | 100 | 0.640 | 0.255 | 0.056 | 0.988 | 0.984 | 0.064 | +0.729 |
| barbie | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.892 | 0.647 | 0.053 | 1.000 | 1.000 | 0.067 | +0.353 |
| **barbie** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.817 | 0.491 / 0.468 | 0.057 | 0.988 | 0.968 / 0.973 | 0.065 | +0.477 |

### secondary split (R18 layer1; ResNet18 cells only)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.754 | 0.475 | 0.060 | 1.000 | 1.000 | 0.067 | +0.525 |
| barbie | Q | GTSRB ResNet18 | 49 | 100 | 0.655 | 0.273 | 0.056 | 1.000 | 1.000 | 0.063 | +0.727 |
| barbie | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.719 | 0.414 | 0.054 | 0.988 | 0.984 | 0.064 | +0.569 |
| **barbie** | **Q** | **pooled (3 cells; mean / QCB-weighted TPR)** | 158 | 300 | 0.709 | 0.387 / 0.389 | 0.057 | 0.996 | 0.995 / 0.994 | 0.065 | +0.607 |
| barbie | F | CIFAR-100 ResNet18 | 48 | 100 | 0.729 | 0.516 | 0.058 | 1.000 | 1.000 | 0.067 | +0.484 |
| barbie | F | GTSRB ResNet18 | 49 | 100 | 0.726 | 0.421 | 0.054 | 1.000 | 1.000 | 0.063 | +0.579 |
| barbie | F | CIFAR-10 ResNet18 | 61 | 100 | 0.604 | 0.271 | 0.057 | 0.988 | 0.984 | 0.064 | +0.712 |
| **barbie** | **F** | **pooled (3 cells; mean / QCB-weighted TPR)** | 158 | 300 | 0.686 | 0.403 / 0.392 | 0.056 | 0.996 | 0.995 / 0.994 | 0.065 | +0.592 |

## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2b / C2c)

Cohort final_cohort_v3_tiny.json: 22 QCBs, 100 bank normals (final); omega_max 1.25.

### TinyImageNet, primary split (layer2)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | TinyImageNet ResNet18 | 22 | 100 | 0.553 | 0.028 | 0.059 | 0.988 | 0.933 | 0.065 | +0.905 |
| **barbie** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.553 | 0.028 / 0.028 | 0.059 | 0.988 | 0.933 / 0.933 | 0.065 | +0.905 |
| barbie | F | TinyImageNet ResNet18 | 22 | 100 | 0.763 | 0.042 | 0.027 | 0.988 | 0.933 | 0.065 | +0.890 |
| **barbie** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.763 | 0.042 / 0.042 | 0.027 | 0.988 | 0.933 / 0.933 | 0.065 | +0.890 |

### TinyImageNet, secondary split (layer1)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | TinyImageNet ResNet18 | 22 | 100 | 0.671 | 0.146 | 0.057 | 0.988 | 0.933 | 0.065 | +0.787 |
| **barbie** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.671 | 0.146 / 0.146 | 0.057 | 0.988 | 0.933 / 0.933 | 0.065 | +0.787 |
| barbie | F | TinyImageNet ResNet18 | 22 | 100 | 0.729 | 0.129 | 0.045 | 0.988 | 0.933 | 0.065 | +0.804 |
| **barbie** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.729 | 0.129 / 0.129 | 0.045 | 0.988 | 0.933 / 0.933 | 0.065 | +0.804 |

## Verdicts

- C2b BARBIE (primary split) (oracle-Q view, set a): AUROC 0.721 (< 0.9: yes); ours - det test TPR +0.564 (>= 0.15: yes) -> holds
- C2b-T BARBIE (primary split) (oracle-Q view, TinyImageNet cell): AUROC 0.553 (< 0.9: yes); ours - det test TPR +0.905 (>= 0.15: yes) -> holds
- C2c-T (reported, one cell): BARBIE's own rule, TinyImageNet Q view, mean test FPR 0.116 (> .05)

## Rule (iii): BARBIE's own rule (30 % calibration normals, the paper's omega_max), mean over the 1,000 splits

| set | split | view | cell | normals n | QCB n | test FPR | test TPR | repeats without a reference |
|---|---|---|---|---|---|---|---|---|
| a | layer2 | Q | CIFAR-100 ResNet18 | 100 | 27 | 0.053 | 0.197 | 0 |
| a | 23 | Q | CIFAR-100 VGG16-BN | 100 | 37 | 0.030 | 0.477 | 0 |
| a | layer2 | Q | GTSRB ResNet18 | 100 | 37 | 0.104 | 0.508 | 0 |
| a | 23 | Q | GTSRB VGG16-BN | 100 | 44 | 0.093 | 0.608 | 0 |
| a | layer2 | Q | CIFAR-10 ResNet18 | 100 | 50 | 0.134 | 0.327 | 0 |
| a | 23 | Q | CIFAR-10 VGG16-BN | 100 | 40 | 0.069 | 0.567 | 0 |
| a | layer2 | F | CIFAR-100 ResNet18 | 100 | 27 | 0.141 | 0.502 | 0 |
| a | 23 | F | CIFAR-100 VGG16-BN | 100 | 37 | 0.048 | 0.754 | 0 |
| a | layer2 | F | GTSRB ResNet18 | 100 | 37 | 0.055 | 0.425 | 0 |
| a | 23 | F | GTSRB VGG16-BN | 100 | 44 | 0.070 | 0.648 | 0 |
| a | layer2 | F | CIFAR-10 ResNet18 | 100 | 50 | 0.115 | 0.359 | 0 |
| a | 23 | F | CIFAR-10 VGG16-BN | 100 | 40 | 0.085 | 0.730 | 0 |
| a | layer1 | Q | CIFAR-100 ResNet18 | 100 | 27 | 0.073 | 0.507 | 0 |
| a | layer1 | Q | GTSRB ResNet18 | 100 | 37 | 0.124 | 0.424 | 0 |
| a | layer1 | Q | CIFAR-10 ResNet18 | 100 | 50 | 0.154 | 0.521 | 0 |
| a | layer1 | F | CIFAR-100 ResNet18 | 100 | 27 | 0.109 | 0.599 | 0 |
| a | layer1 | F | GTSRB ResNet18 | 100 | 37 | 0.135 | 0.584 | 0 |
| a | layer1 | F | CIFAR-10 ResNet18 | 100 | 50 | 0.151 | 0.366 | 0 |
| b | layer2 | Q | CIFAR-100 ResNet18 | 100 | 48 | 0.053 | 0.215 | 0 |
| b | 23 | Q | CIFAR-100 VGG16-BN | 100 | 39 | 0.030 | 0.480 | 0 |
| b | layer2 | Q | GTSRB ResNet18 | 100 | 49 | 0.102 | 0.479 | 0 |
| b | 23 | Q | GTSRB VGG16-BN | 100 | 46 | 0.091 | 0.625 | 0 |
| b | layer2 | Q | CIFAR-10 ResNet18 | 100 | 61 | 0.134 | 0.310 | 0 |
| b | 23 | Q | CIFAR-10 VGG16-BN | 100 | 42 | 0.066 | 0.563 | 0 |
| b | layer2 | F | CIFAR-100 ResNet18 | 100 | 48 | 0.139 | 0.535 | 0 |
| b | 23 | F | CIFAR-100 VGG16-BN | 100 | 39 | 0.049 | 0.765 | 0 |
| b | layer2 | F | GTSRB ResNet18 | 100 | 49 | 0.058 | 0.400 | 0 |
| b | 23 | F | GTSRB VGG16-BN | 100 | 46 | 0.076 | 0.652 | 0 |
| b | layer2 | F | CIFAR-10 ResNet18 | 100 | 61 | 0.112 | 0.352 | 0 |
| b | 23 | F | CIFAR-10 VGG16-BN | 100 | 42 | 0.088 | 0.720 | 0 |
| b | layer1 | Q | CIFAR-100 ResNet18 | 100 | 48 | 0.071 | 0.509 | 0 |
| b | layer1 | Q | GTSRB ResNet18 | 100 | 49 | 0.127 | 0.411 | 0 |
| b | layer1 | Q | CIFAR-10 ResNet18 | 100 | 61 | 0.151 | 0.504 | 0 |
| b | layer1 | F | CIFAR-100 ResNet18 | 100 | 48 | 0.111 | 0.609 | 0 |
| b | layer1 | F | GTSRB ResNet18 | 100 | 49 | 0.135 | 0.555 | 0 |
| b | layer1 | F | CIFAR-10 ResNet18 | 100 | 61 | 0.150 | 0.358 | 0 |
| t | layer2 | Q | TinyImageNet ResNet18 | 100 | 22 | 0.116 | 0.101 | 0 |
| t | layer2 | F | TinyImageNet ResNet18 | 100 | 22 | 0.256 | 0.742 | 0 |
| t | layer1 | Q | TinyImageNet ResNet18 | 100 | 22 | 0.121 | 0.383 | 0 |
| t | layer1 | F | TinyImageNet ResNet18 | 100 | 22 | 0.199 | 0.718 | 0 |

- C2c (Q view, decides): cells with mean test FPR > .05: 5 of 6 (CIFAR-100 ResNet18 0.053, GTSRB ResNet18 0.104, GTSRB VGG16-BN 0.093, CIFAR-10 ResNet18 0.134, CIFAR-10 VGG16-BN 0.069) -> holds

- C2c (F view, second line): cells with mean test FPR > .05: 5 of 6 (CIFAR-100 ResNet18 0.141, GTSRB ResNet18 0.055, GTSRB VGG16-BN 0.070, CIFAR-10 ResNet18 0.115, CIFAR-10 VGG16-BN 0.085) -> holds

## Q1 with rule (ii): qa4 models at BARBIE's deploy threshold (primary split)

| view | controls | 4-bit QAT |
|---|---|---|
| F | 13/24 (0.542 [0.328, 0.744]) | 15/60 (0.250 [0.147, 0.379]) |
| Q | 13/24 (0.542 [0.328, 0.744]) | 7/60 (0.117 [0.048, 0.226]) |

## Also reported (not registered): QCB detection at BARBIE's deploy threshold (rule ii, primary split) vs ours at p <= .05 (full bank), set (b)

| view | QCB detected (BARBIE) | ours, full bank | ours, BARBIE's normals as bank | 4-bit (BARBIE) | ours 4-bit, full bank | ours 4-bit, same normals |
|---|---|---|---|---|---|---|
| Q | 116/285 (0.407 [0.349, 0.467]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 93/180 (0.517 [0.441, 0.592]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| F | 152/285 (0.533 [0.474, 0.592]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 110/180 (0.611 [0.536, 0.683]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |

## Reference drops (rule ii, all bank normals per cell, set-a pass): count of normals dropped

- CIFAR-10 ResNet18 layer1 F cap: 0
- CIFAR-10 ResNet18 layer1 F non-finite: 0
- CIFAR-10 ResNet18 layer1 Q cap: 0
- CIFAR-10 ResNet18 layer1 Q non-finite: 0
- CIFAR-10 ResNet18 layer2 F cap: 1
- CIFAR-10 ResNet18 layer2 F non-finite: 0
- CIFAR-10 ResNet18 layer2 Q cap: 0
- CIFAR-10 ResNet18 layer2 Q non-finite: 0
- CIFAR-10 VGG16-BN 23 F cap: 0
- CIFAR-10 VGG16-BN 23 F non-finite: 0
- CIFAR-10 VGG16-BN 23 Q cap: 0
- CIFAR-10 VGG16-BN 23 Q non-finite: 0
- CIFAR-100 ResNet18 layer1 F cap: 0
- CIFAR-100 ResNet18 layer1 F non-finite: 0
- CIFAR-100 ResNet18 layer1 Q cap: 0
- CIFAR-100 ResNet18 layer1 Q non-finite: 0
- CIFAR-100 ResNet18 layer2 F cap: 0
- CIFAR-100 ResNet18 layer2 F non-finite: 0
- CIFAR-100 ResNet18 layer2 Q cap: 0
- CIFAR-100 ResNet18 layer2 Q non-finite: 0
- CIFAR-100 VGG16-BN 23 F cap: 0
- CIFAR-100 VGG16-BN 23 F non-finite: 0
- CIFAR-100 VGG16-BN 23 Q cap: 0
- CIFAR-100 VGG16-BN 23 Q non-finite: 0
- GTSRB ResNet18 layer1 F cap: 0
- GTSRB ResNet18 layer1 F non-finite: 0
- GTSRB ResNet18 layer1 Q cap: 0
- GTSRB ResNet18 layer1 Q non-finite: 0
- GTSRB ResNet18 layer2 F cap: 0
- GTSRB ResNet18 layer2 F non-finite: 0
- GTSRB ResNet18 layer2 Q cap: 0
- GTSRB ResNet18 layer2 Q non-finite: 0
- GTSRB VGG16-BN 23 F cap: 0
- GTSRB VGG16-BN 23 F non-finite: 0
- GTSRB VGG16-BN 23 Q cap: 0
- GTSRB VGG16-BN 23 Q non-finite: 0

## Row status counts (view, split, status)

- F 23 OK: 469
- F layer1 OK: 622
- F layer2 OK: 622
- Q 23 OK: 485
- Q layer1 OK: 644
- Q layer2 OK: 644
