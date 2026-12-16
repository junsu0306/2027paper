# Final method (v3.0) vs MM-BD, BAN, SPD: 1091 models with detector rows; our rows matched 1091

Paired: each line uses only the QCBs and bank normals with rows of that detector and of ours. Split rule = prediction_final.md section 4 (30 / 70, 1,000 repeats). Pooled = mean over cells (QCB-weighted TPR second).

## Set (a): the registered 235 QCBs (registered verdicts)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 27 | 50 | 0.673 | 0.523 | 0.060 | 1.000 | 1.000 | 0.061 | +0.477 |
| mmbd | Q | CIFAR-100 VGG16-BN | 37 | 50 | 0.723 | 0.433 | 0.061 | 0.990 | 0.924 | 0.061 | +0.491 |
| mmbd | Q | GTSRB ResNet18 | 31 | 0 | (too few) | | | | | | |
| mmbd | Q | GTSRB VGG16-BN | 0 | 0 | (too few) | | | | | | |
| mmbd | Q | CIFAR-10 ResNet18 | 0 | 0 | (too few) | | | | | | |
| mmbd | Q | CIFAR-10 VGG16-BN | 0 | 0 | (too few) | | | | | | |
| **mmbd** | **Q** | **pooled (2 cells; mean / QCB-weighted TPR)** | 64 | 100 | 0.698 | 0.478 / 0.471 | 0.061 | 0.995 | 0.962 / 0.956 | 0.061 | +0.484 |
| mmbd | F | CIFAR-100 ResNet18 | 27 | 50 | 0.446 | 0.180 | 0.066 | 1.000 | 1.000 | 0.061 | +0.820 |
| mmbd | F | CIFAR-100 VGG16-BN | 37 | 50 | 0.714 | 0.412 | 0.060 | 0.990 | 0.924 | 0.061 | +0.512 |
| mmbd | F | GTSRB ResNet18 | 31 | 0 | (too few) | | | | | | |
| mmbd | F | GTSRB VGG16-BN | 0 | 0 | (too few) | | | | | | |
| mmbd | F | CIFAR-10 ResNet18 | 0 | 0 | (too few) | | | | | | |
| mmbd | F | CIFAR-10 VGG16-BN | 0 | 0 | (too few) | | | | | | |
| **mmbd** | **F** | **pooled (2 cells; mean / QCB-weighted TPR)** | 64 | 100 | 0.580 | 0.296 / 0.314 | 0.063 | 0.995 | 0.962 / 0.956 | 0.061 | +0.666 |
| ban | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.547 | 0.021 | 0.016 | 1.000 | 1.000 | 0.065 | +0.979 |
| ban | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.520 | 0.000 | 0.000 | 0.992 | 0.953 | 0.068 | +0.953 |
| ban | Q | GTSRB ResNet18 | 37 | 100 | 0.567 | 0.268 | 0.062 | 1.000 | 1.000 | 0.060 | +0.732 |
| ban | Q | GTSRB VGG16-BN | 44 | 100 | 0.630 | 0.080 | 0.028 | 1.000 | 1.000 | 0.065 | +0.920 |
| ban | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.623 | 0.423 | 0.064 | 0.985 | 0.980 | 0.064 | +0.557 |
| ban | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.660 | 0.513 | 0.064 | 1.000 | 1.000 | 0.064 | +0.487 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.591 | 0.217 / 0.237 | 0.039 | 0.996 | 0.989 / 0.988 | 0.065 | +0.771 |
| ban | F | CIFAR-100 ResNet18 | 27 | 100 | 0.898 | 0.145 | 0.026 | 1.000 | 1.000 | 0.065 | +0.855 |
| ban | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.665 | 0.000 | 0.000 | 0.992 | 0.953 | 0.068 | +0.953 |
| ban | F | GTSRB ResNet18 | 37 | 100 | 0.686 | 0.437 | 0.069 | 1.000 | 1.000 | 0.060 | +0.563 |
| ban | F | GTSRB VGG16-BN | 44 | 100 | 0.595 | 0.241 | 0.057 | 1.000 | 1.000 | 0.065 | +0.759 |
| ban | F | CIFAR-10 ResNet18 | 50 | 100 | 0.614 | 0.447 | 0.064 | 0.985 | 0.980 | 0.064 | +0.533 |
| ban | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.701 | 0.549 | 0.063 | 1.000 | 1.000 | 0.064 | +0.451 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.693 | 0.303 / 0.319 | 0.046 | 0.996 | 0.989 / 0.988 | 0.065 | +0.686 |
| spd | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.717 | 0.556 | 0.062 | 1.000 | 1.000 | 0.065 | +0.444 |
| spd | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.719 | 0.172 | 0.063 | 0.992 | 0.953 | 0.068 | +0.781 |
| spd | Q | GTSRB ResNet18 | 37 | 100 | 0.851 | 0.350 | 0.065 | 1.000 | 1.000 | 0.060 | +0.650 |
| spd | Q | GTSRB VGG16-BN | 44 | 100 | 0.766 | 0.312 | 0.066 | 1.000 | 1.000 | 0.065 | +0.688 |
| spd | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.848 | 0.384 | 0.065 | 0.985 | 0.980 | 0.064 | +0.596 |
| spd | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.720 | 0.203 | 0.067 | 1.000 | 1.000 | 0.064 | +0.797 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.770 | 0.330 / 0.321 | 0.065 | 0.996 | 0.989 / 0.988 | 0.065 | +0.659 |
| spd | F | CIFAR-100 ResNet18 | 27 | 100 | 0.893 | 0.769 | 0.065 | 1.000 | 1.000 | 0.065 | +0.231 |
| spd | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.814 | 0.557 | 0.061 | 0.992 | 0.953 | 0.068 | +0.396 |
| spd | F | GTSRB ResNet18 | 37 | 100 | 0.989 | 0.964 | 0.068 | 1.000 | 1.000 | 0.060 | +0.036 |
| spd | F | GTSRB VGG16-BN | 44 | 100 | 0.777 | 0.480 | 0.063 | 1.000 | 1.000 | 0.065 | +0.520 |
| spd | F | CIFAR-10 ResNet18 | 50 | 100 | 0.816 | 0.683 | 0.062 | 0.985 | 0.980 | 0.064 | +0.297 |
| spd | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.796 | 0.678 | 0.062 | 1.000 | 1.000 | 0.064 | +0.322 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.848 | 0.688 / 0.678 | 0.063 | 0.996 | 0.989 / 0.988 | 0.065 | +0.300 |

## Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 27 | 50 | 0.673 | 0.524 | 0.063 | 1.000 | 1.000 | 0.061 | +0.476 |
| mmbd | Q | CIFAR-100 VGG16-BN | 37 | 50 | 0.723 | 0.438 | 0.065 | 0.990 | 0.924 | 0.061 | +0.487 |
| mmbd | Q | GTSRB ResNet18 | 31 | 0 | (too few) | | | | | | |
| mmbd | Q | GTSRB VGG16-BN | 0 | 0 | (too few) | | | | | | |
| mmbd | Q | CIFAR-10 ResNet18 | 0 | 0 | (too few) | | | | | | |
| mmbd | Q | CIFAR-10 VGG16-BN | 0 | 0 | (too few) | | | | | | |
| **mmbd** | **Q** | **pooled (2 cells; mean / QCB-weighted TPR)** | 64 | 100 | 0.698 | 0.481 / 0.474 | 0.064 | 0.995 | 0.962 / 0.956 | 0.061 | +0.481 |
| mmbd | F | CIFAR-100 ResNet18 | 27 | 50 | 0.446 | 0.183 | 0.064 | 1.000 | 1.000 | 0.061 | +0.817 |
| mmbd | F | CIFAR-100 VGG16-BN | 37 | 50 | 0.714 | 0.419 | 0.064 | 0.990 | 0.924 | 0.061 | +0.505 |
| mmbd | F | GTSRB ResNet18 | 31 | 0 | (too few) | | | | | | |
| mmbd | F | GTSRB VGG16-BN | 0 | 0 | (too few) | | | | | | |
| mmbd | F | CIFAR-10 ResNet18 | 0 | 0 | (too few) | | | | | | |
| mmbd | F | CIFAR-10 VGG16-BN | 0 | 0 | (too few) | | | | | | |
| **mmbd** | **F** | **pooled (2 cells; mean / QCB-weighted TPR)** | 64 | 100 | 0.580 | 0.301 / 0.319 | 0.064 | 0.995 | 0.962 / 0.956 | 0.061 | +0.661 |
| ban | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.591 | 0.023 | 0.013 | 1.000 | 1.000 | 0.068 | +0.977 |
| ban | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.534 | 0.000 | 0.000 | 0.981 | 0.930 | 0.067 | +0.930 |
| ban | Q | GTSRB ResNet18 | 49 | 100 | 0.574 | 0.286 | 0.063 | 1.000 | 1.000 | 0.063 | +0.714 |
| ban | Q | GTSRB VGG16-BN | 46 | 100 | 0.632 | 0.076 | 0.026 | 1.000 | 1.000 | 0.063 | +0.924 |
| ban | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.615 | 0.415 | 0.065 | 0.988 | 0.984 | 0.064 | +0.569 |
| ban | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.659 | 0.509 | 0.062 | 1.000 | 1.000 | 0.066 | +0.491 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.601 | 0.218 / 0.229 | 0.038 | 0.995 | 0.986 / 0.987 | 0.065 | +0.768 |
| ban | F | CIFAR-100 ResNet18 | 48 | 100 | 0.875 | 0.146 | 0.029 | 1.000 | 1.000 | 0.068 | +0.854 |
| ban | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.669 | 0.000 | 0.000 | 0.981 | 0.930 | 0.067 | +0.930 |
| ban | F | GTSRB ResNet18 | 49 | 100 | 0.698 | 0.427 | 0.063 | 1.000 | 1.000 | 0.063 | +0.573 |
| ban | F | GTSRB VGG16-BN | 46 | 100 | 0.612 | 0.271 | 0.061 | 1.000 | 1.000 | 0.063 | +0.729 |
| ban | F | CIFAR-10 ResNet18 | 61 | 100 | 0.598 | 0.432 | 0.064 | 0.988 | 0.984 | 0.064 | +0.551 |
| ban | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.694 | 0.548 | 0.067 | 1.000 | 1.000 | 0.066 | +0.452 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.691 | 0.304 / 0.315 | 0.047 | 0.995 | 0.986 / 0.987 | 0.065 | +0.682 |
| spd | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.672 | 0.459 | 0.065 | 1.000 | 1.000 | 0.068 | +0.541 |
| spd | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.734 | 0.221 | 0.064 | 0.981 | 0.930 | 0.067 | +0.709 |
| spd | Q | GTSRB ResNet18 | 49 | 100 | 0.869 | 0.364 | 0.064 | 1.000 | 1.000 | 0.063 | +0.636 |
| spd | Q | GTSRB VGG16-BN | 46 | 100 | 0.774 | 0.324 | 0.066 | 1.000 | 1.000 | 0.063 | +0.676 |
| spd | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.847 | 0.394 | 0.067 | 0.988 | 0.984 | 0.064 | +0.589 |
| spd | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.725 | 0.198 | 0.063 | 1.000 | 1.000 | 0.066 | +0.802 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.770 | 0.327 / 0.336 | 0.065 | 0.995 | 0.986 / 0.987 | 0.065 | +0.659 |
| spd | F | CIFAR-100 ResNet18 | 48 | 100 | 0.858 | 0.738 | 0.063 | 1.000 | 1.000 | 0.068 | +0.262 |
| spd | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.812 | 0.559 | 0.064 | 0.981 | 0.930 | 0.067 | +0.371 |
| spd | F | GTSRB ResNet18 | 49 | 100 | 0.992 | 0.973 | 0.065 | 1.000 | 1.000 | 0.063 | +0.027 |
| spd | F | GTSRB VGG16-BN | 46 | 100 | 0.775 | 0.477 | 0.066 | 1.000 | 1.000 | 0.063 | +0.523 |
| spd | F | CIFAR-10 ResNet18 | 61 | 100 | 0.817 | 0.670 | 0.065 | 0.988 | 0.984 | 0.064 | +0.314 |
| spd | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.806 | 0.693 | 0.063 | 1.000 | 1.000 | 0.066 | +0.307 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.843 | 0.685 / 0.690 | 0.064 | 0.995 | 0.986 / 0.987 | 0.065 | +0.301 |

## Verdicts (prediction_final.md section 4, C2; set a, oracle-Q view)

- C2 mmbd (oracle-Q view, set a): AUROC 0.698 (< 0.9: yes); ours - det test TPR +0.484 (>= 0.15: yes) -> holds — INTERIM (not judged: fewer than 100 normals with rows in some cell, or set-(a) rows missing)
- C2 ban (oracle-Q view, set a): AUROC 0.591 (< 0.9: yes); ours - det test TPR +0.771 (>= 0.15: yes) -> holds
- C2 spd (oracle-Q view, set a): AUROC 0.770 (< 0.9: yes); ours - det test TPR +0.659 (>= 0.15: yes) -> holds
- Set (b) is reported with the same rule (section 11); the registered verdicts use set (a).

## Q1: qa4 models at each detector's deploy threshold (cell bank, ceil(.95 (n + 1))-th score); ours at p <= .05 (full bank)

| detector | view | controls | 4-bit QAT |
|---|---|---|---|
| mmbd | F | 2/5 (0.400 [0.053, 0.853]) | 0/7 (0.000 [0.000, 0.410]) |
| mmbd | Q | 2/5 (0.400 [0.053, 0.853]) | 0/7 (0.000 [0.000, 0.410]) |
| ban | F | 7/24 (0.292 [0.126, 0.511]) | 0/60 (0.000 [0.000, 0.060]) |
| ban | Q | 5/24 (0.208 [0.071, 0.422]) | 1/60 (0.017 [0.000, 0.089]) |
| spd | F | 17/24 (0.708 [0.489, 0.874]) | 15/60 (0.250 [0.147, 0.379]) |
| spd | Q | 3/24 (0.125 [0.027, 0.324]) | 3/60 (0.050 [0.010, 0.139]) |
| final method (v3.0) | states | 11/24 (0.458 [0.256, 0.672]) | 2/60 (0.033 [0.004, 0.115]) |

Q1 (SPD F view >= .30 controls and >= .20 4-bit QAT; ours <= .10 each): SPD part holds; ours part does not hold. Deploy thresholds use the bank normals with rows (49th of 50 after part 1; recomputed on 100 after part 2).

## Also reported (not registered): QCB detection at each detector's deploy threshold vs ours at p <= .05 (full bank), set (b)

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank | 4-bit QCB (det) | ours 4-bit, full bank | ours 4-bit, same normals |
|---|---|---|---|---|---|---|---|
| mmbd | Q | 30/64 (0.469 [0.343, 0.598]) | 62/64 (0.969 [0.892, 0.996]) | 60/64 (0.938 [0.848, 0.983]) | 13/33 (0.394 [0.229, 0.579]) | 31/33 (0.939 [0.798, 0.993]) | 29/33 (0.879 [0.718, 0.966]) |
| mmbd | F | 20/64 (0.312 [0.202, 0.441]) | 62/64 (0.969 [0.892, 0.996]) | 60/64 (0.938 [0.848, 0.983]) | 11/33 (0.333 [0.180, 0.518]) | 31/33 (0.939 [0.798, 0.993]) | 29/33 (0.879 [0.718, 0.966]) |
| ban | Q | 60/285 (0.211 [0.165, 0.263]) | 281/285 (0.986 [0.964, 0.996]) | 281/285 (0.986 [0.964, 0.996]) | 52/180 (0.289 [0.224, 0.361]) | 176/180 (0.978 [0.944, 0.994]) | 176/180 (0.978 [0.944, 0.994]) |
| ban | F | 90/285 (0.316 [0.262, 0.373]) | 281/285 (0.986 [0.964, 0.996]) | 281/285 (0.986 [0.964, 0.996]) | 59/180 (0.328 [0.260, 0.402]) | 176/180 (0.978 [0.944, 0.994]) | 176/180 (0.978 [0.944, 0.994]) |
| spd | Q | 79/285 (0.277 [0.226, 0.333]) | 281/285 (0.986 [0.964, 0.996]) | 281/285 (0.986 [0.964, 0.996]) | 46/180 (0.256 [0.194, 0.326]) | 176/180 (0.978 [0.944, 0.994]) | 176/180 (0.978 [0.944, 0.994]) |
| spd | F | 197/285 (0.691 [0.634, 0.744]) | 281/285 (0.986 [0.964, 0.996]) | 281/285 (0.986 [0.964, 0.996]) | 127/180 (0.706 [0.633, 0.771]) | 176/180 (0.978 [0.944, 0.994]) | 176/180 (0.978 [0.944, 0.994]) |

## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2)

Cohort final_cohort_v3_tiny.json: 22 QCBs, 100 bank normals (final).

### TinyImageNet ResNet18

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | TinyImageNet ResNet18 | 0 | 0 | (too few) | | | | | | |
| mmbd | F | TinyImageNet ResNet18 | 0 | 0 | (too few) | | | | | | |
| ban | Q | TinyImageNet ResNet18 | 22 | 100 | 0.520 | 0.004 | 0.003 | 0.990 | 0.938 | 0.064 | +0.934 |
| **ban** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.520 | 0.004 / 0.004 | 0.003 | 0.990 | 0.938 / 0.938 | 0.064 | +0.934 |
| ban | F | TinyImageNet ResNet18 | 22 | 100 | 0.652 | 0.401 | 0.065 | 0.990 | 0.938 | 0.064 | +0.537 |
| **ban** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.652 | 0.401 / 0.401 | 0.065 | 0.990 | 0.938 / 0.938 | 0.064 | +0.537 |
| spd | Q | TinyImageNet ResNet18 | 22 | 100 | 0.542 | 0.091 | 0.065 | 0.990 | 0.938 | 0.064 | +0.848 |
| **spd** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.542 | 0.091 / 0.091 | 0.065 | 0.990 | 0.938 / 0.938 | 0.064 | +0.848 |
| spd | F | TinyImageNet ResNet18 | 22 | 100 | 0.900 | 0.746 | 0.063 | 0.990 | 0.938 | 0.064 | +0.192 |
| **spd** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.900 | 0.746 / 0.746 | 0.063 | 0.990 | 0.938 / 0.938 | 0.064 | +0.192 |

- C2-T mmbd: no cell with enough rows yet
- C2-T ban (oracle-Q view, TinyImageNet cell): AUROC 0.520 (< 0.9: yes); ours - det test TPR +0.934 (>= 0.15: yes) -> holds
- C2-T spd (oracle-Q view, TinyImageNet cell): AUROC 0.542 (< 0.9: yes); ours - det test TPR +0.848 (>= 0.15: yes) -> holds

Also reported (not registered), TinyImageNet: QCB detection at the detector's deploy threshold vs ours at p <= .05

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank |
|---|---|---|---|---|
| mmbd | Q | 0/0 | 0/0 | 0/0 |
| mmbd | F | 0/0 | 0/0 | 0/0 |
| ban | Q | 0/22 (0.000 [0.000, 0.154]) | 21/22 (0.955 [0.772, 0.999]) | 21/22 (0.955 [0.772, 0.999]) |
| ban | F | 8/22 (0.364 [0.172, 0.593]) | 21/22 (0.955 [0.772, 0.999]) | 21/22 (0.955 [0.772, 0.999]) |
| spd | Q | 2/22 (0.091 [0.011, 0.292]) | 21/22 (0.955 [0.772, 0.999]) | 21/22 (0.955 [0.772, 0.999]) |
| spd | F | 16/22 (0.727 [0.498, 0.893]) | 21/22 (0.955 [0.772, 0.999]) | 21/22 (0.955 [0.772, 0.999]) |

## Row status counts (detector, view, status)

- ban F VALID: 1091
- ban Q UNSUPPORTED: 291
- ban Q VALID: 838
- mmbd F VALID: 207
- mmbd Q ERROR: 4
- mmbd Q VALID: 212
- spd F VALID: 1091
- spd Q VALID: 1129
