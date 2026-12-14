# INTERIM (written 2026-12-14T03:55Z; not the final analysis; TinyImageNet cohort not final, MM-BD rows incomplete) — Final method (v3.0) vs BARBIE: 992 models with BARBIE rows; our rows matched 992

Paired as in final_bl_v3_tables.md. BARBIE AUROC: rule (ii) scores (reference = all bank normals with rows, leave-one-out for bank normals). BARBIE test TPR / FPR: rule (i). Pooled = mean over cells (QCB-weighted TPR second).

## Set (a): the registered 235 QCBs (registered verdicts)

### primary split (R18 layer2, VGG features.23)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.644 | 0.211 | 0.057 | 0.883 | 0.817 | 0.065 | +0.606 |
| barbie | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.735 | 0.492 | 0.064 | 0.935 | 0.842 | 0.064 | +0.351 |
| barbie | Q | GTSRB ResNet18 | 37 | 100 | 0.732 | 0.411 | 0.056 | 1.000 | 1.000 | 0.071 | +0.589 |
| barbie | Q | GTSRB VGG16-BN | 44 | 100 | 0.815 | 0.540 | 0.057 | 1.000 | 1.000 | 0.066 | +0.460 |
| barbie | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.605 | 0.249 | 0.059 | 0.992 | 0.974 | 0.071 | +0.725 |
| barbie | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.795 | 0.535 | 0.055 | 0.999 | 1.000 | 0.068 | +0.465 |
| **barbie** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.721 | 0.406 / 0.412 | 0.058 | 0.968 | 0.939 / 0.949 | 0.068 | +0.533 |
| barbie | F | CIFAR-100 ResNet18 | 27 | 100 | 0.675 | 0.288 | 0.058 | 0.883 | 0.817 | 0.065 | +0.529 |
| barbie | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.990 | 0.743 | 0.058 | 0.935 | 0.842 | 0.064 | +0.099 |
| barbie | F | GTSRB ResNet18 | 37 | 100 | 0.766 | 0.420 | 0.054 | 1.000 | 1.000 | 0.071 | +0.580 |
| barbie | F | GTSRB VGG16-BN | 44 | 100 | 0.890 | 0.566 | 0.058 | 1.000 | 1.000 | 0.066 | +0.434 |
| barbie | F | CIFAR-10 ResNet18 | 50 | 100 | 0.644 | 0.265 | 0.056 | 0.992 | 0.974 | 0.071 | +0.709 |
| barbie | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.901 | 0.654 | 0.053 | 0.999 | 1.000 | 0.068 | +0.346 |
| **barbie** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.811 | 0.489 / 0.490 | 0.056 | 0.968 | 0.939 / 0.949 | 0.068 | +0.450 |

### secondary split (R18 layer1; ResNet18 cells only)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.750 | 0.465 | 0.062 | 0.883 | 0.817 | 0.065 | +0.351 |
| barbie | Q | GTSRB ResNet18 | 37 | 100 | 0.667 | 0.272 | 0.054 | 1.000 | 1.000 | 0.071 | +0.728 |
| barbie | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.727 | 0.422 | 0.056 | 0.992 | 0.974 | 0.071 | +0.552 |
| **barbie** | **Q** | **pooled (3 cells; mean / QCB-weighted TPR)** | 114 | 300 | 0.715 | 0.387 / 0.384 | 0.058 | 0.958 | 0.930 / 0.945 | 0.069 | +0.544 |
| barbie | F | CIFAR-100 ResNet18 | 27 | 100 | 0.734 | 0.482 | 0.057 | 0.883 | 0.817 | 0.065 | +0.335 |
| barbie | F | GTSRB ResNet18 | 37 | 100 | 0.745 | 0.441 | 0.053 | 1.000 | 1.000 | 0.071 | +0.559 |
| barbie | F | CIFAR-10 ResNet18 | 50 | 100 | 0.598 | 0.284 | 0.055 | 0.992 | 0.974 | 0.071 | +0.690 |
| **barbie** | **F** | **pooled (3 cells; mean / QCB-weighted TPR)** | 114 | 300 | 0.692 | 0.403 / 0.382 | 0.055 | 0.958 | 0.930 / 0.945 | 0.069 | +0.528 |

## Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)

### primary split (R18 layer2, VGG features.23)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.630 | 0.225 | 0.057 | 0.933 | 0.898 | 0.065 | +0.672 |
| barbie | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.733 | 0.497 | 0.059 | 0.937 | 0.843 | 0.066 | +0.347 |
| barbie | Q | GTSRB ResNet18 | 49 | 100 | 0.715 | 0.390 | 0.054 | 0.999 | 1.000 | 0.070 | +0.610 |
| barbie | Q | GTSRB VGG16-BN | 46 | 100 | 0.823 | 0.564 | 0.059 | 1.000 | 1.000 | 0.068 | +0.436 |
| barbie | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.594 | 0.241 | 0.057 | 0.994 | 0.979 | 0.071 | +0.738 |
| barbie | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.791 | 0.529 | 0.052 | 0.988 | 0.977 | 0.064 | +0.448 |
| **barbie** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.715 | 0.408 / 0.393 | 0.056 | 0.975 | 0.949 / 0.953 | 0.067 | +0.542 |
| barbie | F | CIFAR-100 ResNet18 | 48 | 100 | 0.726 | 0.317 | 0.054 | 0.933 | 0.898 | 0.065 | +0.580 |
| barbie | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.990 | 0.752 | 0.059 | 0.937 | 0.843 | 0.066 | +0.092 |
| barbie | F | GTSRB ResNet18 | 49 | 100 | 0.760 | 0.396 | 0.056 | 0.999 | 1.000 | 0.070 | +0.604 |
| barbie | F | GTSRB VGG16-BN | 46 | 100 | 0.893 | 0.579 | 0.063 | 1.000 | 1.000 | 0.068 | +0.421 |
| barbie | F | CIFAR-10 ResNet18 | 61 | 100 | 0.640 | 0.255 | 0.056 | 0.994 | 0.979 | 0.071 | +0.724 |
| barbie | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.892 | 0.647 | 0.053 | 0.988 | 0.977 | 0.064 | +0.330 |
| **barbie** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.817 | 0.491 / 0.468 | 0.057 | 0.975 | 0.949 / 0.953 | 0.067 | +0.458 |

### secondary split (R18 layer1; ResNet18 cells only)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.754 | 0.475 | 0.060 | 0.933 | 0.898 | 0.065 | +0.423 |
| barbie | Q | GTSRB ResNet18 | 49 | 100 | 0.655 | 0.273 | 0.056 | 0.999 | 1.000 | 0.070 | +0.727 |
| barbie | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.719 | 0.414 | 0.054 | 0.994 | 0.979 | 0.071 | +0.565 |
| **barbie** | **Q** | **pooled (3 cells; mean / QCB-weighted TPR)** | 158 | 300 | 0.709 | 0.387 / 0.389 | 0.057 | 0.976 | 0.959 / 0.961 | 0.069 | +0.572 |
| barbie | F | CIFAR-100 ResNet18 | 48 | 100 | 0.729 | 0.516 | 0.058 | 0.933 | 0.898 | 0.065 | +0.382 |
| barbie | F | GTSRB ResNet18 | 49 | 100 | 0.726 | 0.421 | 0.054 | 0.999 | 1.000 | 0.070 | +0.579 |
| barbie | F | CIFAR-10 ResNet18 | 61 | 100 | 0.604 | 0.271 | 0.057 | 0.994 | 0.979 | 0.071 | +0.708 |
| **barbie** | **F** | **pooled (3 cells; mean / QCB-weighted TPR)** | 158 | 300 | 0.686 | 0.403 / 0.392 | 0.056 | 0.976 | 0.959 / 0.961 | 0.069 | +0.556 |

## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2b / C2c)

Cohort final_cohort_v3_tiny.json: 20 QCBs, 100 bank normals (INTERIM cohort); omega_max 1.25.

### TinyImageNet, primary split (layer2)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | TinyImageNet ResNet18 | 20 | 3 | (too few) | | | | | | |
| barbie | F | TinyImageNet ResNet18 | 20 | 3 | (too few) | | | | | | |

### TinyImageNet, secondary split (layer1)

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barbie | Q | TinyImageNet ResNet18 | 20 | 3 | (too few) | | | | | | |
| barbie | F | TinyImageNet ResNet18 | 20 | 3 | (too few) | | | | | | |

## Verdicts

- C2b BARBIE (primary split) (oracle-Q view, set a): AUROC 0.721 (< 0.9: yes); ours - det test TPR +0.533 (>= 0.15: yes) -> holds
- C2b-T BARBIE (primary split): no cell with enough rows yet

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
| Q | 116/285 (0.407 [0.349, 0.467]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 93/180 (0.517 [0.441, 0.592]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| F | 152/285 (0.533 [0.474, 0.592]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 110/180 (0.611 [0.536, 0.683]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |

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
- F layer1 OK: 523
- F layer2 OK: 523
- Q 23 OK: 485
- Q layer1 OK: 545
- Q layer2 OK: 545
