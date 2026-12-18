# Final method (v3.0) vs MM-BD, BAN, SPD: 1091 models with detector rows; our rows matched 1091

Paired: each line uses only the QCBs and bank normals with rows of that detector and of ours. Split rule = prediction_final.md section 4 (30 / 70, 1,000 repeats). Pooled = mean over cells (QCB-weighted TPR second).

## Set (a): the registered 235 QCBs (registered verdicts)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.630 | 0.494 | 0.061 | 1.000 | 1.000 | 0.065 | +0.506 |
| mmbd | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.713 | 0.422 | 0.066 | 0.950 | 0.841 | 0.066 | +0.418 |
| mmbd | Q | GTSRB ResNet18 | 37 | 100 | 0.902 | 0.731 | 0.065 | 1.000 | 1.000 | 0.060 | +0.269 |
| mmbd | Q | GTSRB VGG16-BN | 44 | 100 | 0.509 | 0.212 | 0.066 | 1.000 | 1.000 | 0.065 | +0.788 |
| mmbd | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.820 | 0.594 | 0.066 | 0.985 | 0.980 | 0.064 | +0.386 |
| mmbd | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.713 | 0.567 | 0.066 | 1.000 | 1.000 | 0.064 | +0.433 |
| **mmbd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.714 | 0.504 / 0.501 | 0.065 | 0.989 | 0.970 / 0.971 | 0.064 | +0.467 |
| mmbd | F | CIFAR-100 ResNet18 | 27 | 100 | 0.429 | 0.191 | 0.065 | 1.000 | 1.000 | 0.065 | +0.809 |
| mmbd | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.709 | 0.449 | 0.067 | 0.950 | 0.841 | 0.066 | +0.392 |
| mmbd | F | GTSRB ResNet18 | 37 | 100 | 0.735 | 0.460 | 0.066 | 1.000 | 1.000 | 0.060 | +0.540 |
| mmbd | F | GTSRB VGG16-BN | 44 | 100 | 0.442 | 0.076 | 0.064 | 1.000 | 1.000 | 0.065 | +0.924 |
| mmbd | F | CIFAR-10 ResNet18 | 50 | 100 | 0.778 | 0.343 | 0.065 | 0.985 | 0.980 | 0.064 | +0.637 |
| mmbd | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.641 | 0.315 | 0.066 | 1.000 | 1.000 | 0.064 | +0.685 |
| **mmbd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.622 | 0.306 / 0.306 | 0.065 | 0.989 | 0.970 / 0.971 | 0.064 | +0.664 |
| ban | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.547 | 0.023 | 0.017 | 1.000 | 1.000 | 0.065 | +0.977 |
| ban | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.520 | 0.000 | 0.000 | 0.950 | 0.841 | 0.066 | +0.841 |
| ban | Q | GTSRB ResNet18 | 37 | 100 | 0.567 | 0.268 | 0.066 | 1.000 | 1.000 | 0.060 | +0.732 |
| ban | Q | GTSRB VGG16-BN | 44 | 100 | 0.630 | 0.080 | 0.027 | 1.000 | 1.000 | 0.065 | +0.920 |
| ban | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.623 | 0.423 | 0.065 | 0.985 | 0.980 | 0.064 | +0.558 |
| ban | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.660 | 0.514 | 0.063 | 1.000 | 1.000 | 0.064 | +0.486 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.591 | 0.218 / 0.237 | 0.040 | 0.989 | 0.970 / 0.971 | 0.064 | +0.752 |
| ban | F | CIFAR-100 ResNet18 | 27 | 100 | 0.898 | 0.157 | 0.029 | 1.000 | 1.000 | 0.065 | +0.843 |
| ban | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.665 | 0.000 | 0.000 | 0.950 | 0.841 | 0.066 | +0.841 |
| ban | F | GTSRB ResNet18 | 37 | 100 | 0.686 | 0.418 | 0.064 | 1.000 | 1.000 | 0.060 | +0.582 |
| ban | F | GTSRB VGG16-BN | 44 | 100 | 0.595 | 0.241 | 0.055 | 1.000 | 1.000 | 0.065 | +0.759 |
| ban | F | CIFAR-10 ResNet18 | 50 | 100 | 0.614 | 0.449 | 0.067 | 0.985 | 0.980 | 0.064 | +0.531 |
| ban | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.701 | 0.549 | 0.063 | 1.000 | 1.000 | 0.064 | +0.451 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.693 | 0.303 / 0.318 | 0.046 | 0.989 | 0.970 / 0.971 | 0.064 | +0.668 |
| spd | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.717 | 0.559 | 0.066 | 1.000 | 1.000 | 0.065 | +0.441 |
| spd | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.719 | 0.175 | 0.062 | 0.950 | 0.841 | 0.066 | +0.666 |
| spd | Q | GTSRB ResNet18 | 37 | 100 | 0.851 | 0.341 | 0.062 | 1.000 | 1.000 | 0.060 | +0.659 |
| spd | Q | GTSRB VGG16-BN | 44 | 100 | 0.766 | 0.310 | 0.063 | 1.000 | 1.000 | 0.065 | +0.690 |
| spd | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.848 | 0.384 | 0.064 | 0.985 | 0.980 | 0.064 | +0.596 |
| spd | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.720 | 0.203 | 0.063 | 1.000 | 1.000 | 0.064 | +0.797 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.770 | 0.329 / 0.320 | 0.063 | 0.989 | 0.970 / 0.971 | 0.064 | +0.642 |
| spd | F | CIFAR-100 ResNet18 | 27 | 100 | 0.893 | 0.771 | 0.063 | 1.000 | 1.000 | 0.065 | +0.229 |
| spd | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.814 | 0.558 | 0.065 | 0.950 | 0.841 | 0.066 | +0.283 |
| spd | F | GTSRB ResNet18 | 37 | 100 | 0.989 | 0.964 | 0.067 | 1.000 | 1.000 | 0.060 | +0.036 |
| spd | F | GTSRB VGG16-BN | 44 | 100 | 0.777 | 0.476 | 0.065 | 1.000 | 1.000 | 0.065 | +0.524 |
| spd | F | CIFAR-10 ResNet18 | 50 | 100 | 0.816 | 0.685 | 0.066 | 0.985 | 0.980 | 0.064 | +0.295 |
| spd | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.796 | 0.676 | 0.064 | 1.000 | 1.000 | 0.064 | +0.324 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.848 | 0.688 / 0.678 | 0.065 | 0.989 | 0.970 / 0.971 | 0.064 | +0.282 |

## Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.582 | 0.420 | 0.065 | 1.000 | 1.000 | 0.067 | +0.580 |
| mmbd | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.725 | 0.424 | 0.064 | 0.943 | 0.826 | 0.067 | +0.402 |
| mmbd | Q | GTSRB ResNet18 | 49 | 100 | 0.908 | 0.758 | 0.065 | 1.000 | 1.000 | 0.063 | +0.242 |
| mmbd | Q | GTSRB VGG16-BN | 46 | 100 | 0.503 | 0.201 | 0.065 | 1.000 | 1.000 | 0.063 | +0.799 |
| mmbd | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.812 | 0.573 | 0.065 | 0.988 | 0.984 | 0.064 | +0.410 |
| mmbd | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.712 | 0.564 | 0.062 | 1.000 | 1.000 | 0.067 | +0.436 |
| **mmbd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.707 | 0.490 / 0.497 | 0.064 | 0.988 | 0.968 / 0.973 | 0.065 | +0.478 |
| mmbd | F | CIFAR-100 ResNet18 | 48 | 100 | 0.394 | 0.154 | 0.063 | 1.000 | 1.000 | 0.067 | +0.846 |
| mmbd | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.698 | 0.430 | 0.064 | 0.943 | 0.826 | 0.067 | +0.397 |
| mmbd | F | GTSRB ResNet18 | 49 | 100 | 0.724 | 0.420 | 0.067 | 1.000 | 1.000 | 0.063 | +0.580 |
| mmbd | F | GTSRB VGG16-BN | 46 | 100 | 0.427 | 0.074 | 0.065 | 1.000 | 1.000 | 0.063 | +0.926 |
| mmbd | F | CIFAR-10 ResNet18 | 61 | 100 | 0.769 | 0.333 | 0.067 | 0.988 | 0.984 | 0.064 | +0.650 |
| mmbd | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.630 | 0.296 | 0.062 | 1.000 | 1.000 | 0.067 | +0.704 |
| **mmbd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.607 | 0.284 / 0.284 | 0.065 | 0.988 | 0.968 / 0.973 | 0.065 | +0.684 |
| ban | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.591 | 0.025 | 0.014 | 1.000 | 1.000 | 0.067 | +0.976 |
| ban | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.534 | 0.000 | 0.000 | 0.943 | 0.826 | 0.067 | +0.826 |
| ban | Q | GTSRB ResNet18 | 49 | 100 | 0.574 | 0.283 | 0.064 | 1.000 | 1.000 | 0.063 | +0.717 |
| ban | Q | GTSRB VGG16-BN | 46 | 100 | 0.632 | 0.081 | 0.028 | 1.000 | 1.000 | 0.063 | +0.919 |
| ban | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.615 | 0.416 | 0.065 | 0.988 | 0.984 | 0.064 | +0.567 |
| ban | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.659 | 0.510 | 0.063 | 1.000 | 1.000 | 0.067 | +0.490 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.601 | 0.219 / 0.230 | 0.039 | 0.988 | 0.968 / 0.973 | 0.065 | +0.749 |
| ban | F | CIFAR-100 ResNet18 | 48 | 100 | 0.875 | 0.142 | 0.029 | 1.000 | 1.000 | 0.067 | +0.858 |
| ban | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.669 | 0.000 | 0.000 | 0.943 | 0.826 | 0.067 | +0.826 |
| ban | F | GTSRB ResNet18 | 49 | 100 | 0.698 | 0.433 | 0.064 | 1.000 | 1.000 | 0.063 | +0.567 |
| ban | F | GTSRB VGG16-BN | 46 | 100 | 0.612 | 0.267 | 0.058 | 1.000 | 1.000 | 0.063 | +0.733 |
| ban | F | CIFAR-10 ResNet18 | 61 | 100 | 0.598 | 0.433 | 0.062 | 0.988 | 0.984 | 0.064 | +0.551 |
| ban | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.694 | 0.548 | 0.066 | 1.000 | 1.000 | 0.067 | +0.452 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.691 | 0.304 / 0.315 | 0.047 | 0.988 | 0.968 / 0.973 | 0.065 | +0.665 |
| spd | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.672 | 0.458 | 0.065 | 1.000 | 1.000 | 0.067 | +0.542 |
| spd | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.734 | 0.219 | 0.066 | 0.943 | 0.826 | 0.067 | +0.607 |
| spd | Q | GTSRB ResNet18 | 49 | 100 | 0.869 | 0.365 | 0.063 | 1.000 | 1.000 | 0.063 | +0.635 |
| spd | Q | GTSRB VGG16-BN | 46 | 100 | 0.774 | 0.322 | 0.063 | 1.000 | 1.000 | 0.063 | +0.678 |
| spd | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.847 | 0.388 | 0.065 | 0.988 | 0.984 | 0.064 | +0.595 |
| spd | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.725 | 0.194 | 0.066 | 1.000 | 1.000 | 0.067 | +0.806 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.770 | 0.325 / 0.334 | 0.065 | 0.988 | 0.968 / 0.973 | 0.065 | +0.644 |
| spd | F | CIFAR-100 ResNet18 | 48 | 100 | 0.858 | 0.736 | 0.060 | 1.000 | 1.000 | 0.067 | +0.264 |
| spd | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.812 | 0.558 | 0.062 | 0.943 | 0.826 | 0.067 | +0.268 |
| spd | F | GTSRB ResNet18 | 49 | 100 | 0.992 | 0.974 | 0.066 | 1.000 | 1.000 | 0.063 | +0.026 |
| spd | F | GTSRB VGG16-BN | 46 | 100 | 0.775 | 0.481 | 0.065 | 1.000 | 1.000 | 0.063 | +0.519 |
| spd | F | CIFAR-10 ResNet18 | 61 | 100 | 0.817 | 0.669 | 0.063 | 0.988 | 0.984 | 0.064 | +0.315 |
| spd | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.806 | 0.694 | 0.063 | 1.000 | 1.000 | 0.067 | +0.306 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.843 | 0.685 / 0.691 | 0.063 | 0.988 | 0.968 / 0.973 | 0.065 | +0.283 |

## Verdicts (prediction_final.md section 4, C2; set a, oracle-Q view)

- C2 mmbd (oracle-Q view, set a): AUROC 0.714 (< 0.9: yes); ours - det test TPR +0.467 (>= 0.15: yes) -> holds
- C2 ban (oracle-Q view, set a): AUROC 0.591 (< 0.9: yes); ours - det test TPR +0.752 (>= 0.15: yes) -> holds
- C2 spd (oracle-Q view, set a): AUROC 0.770 (< 0.9: yes); ours - det test TPR +0.642 (>= 0.15: yes) -> holds
- Set (b) is reported with the same rule (section 11); the registered verdicts use set (a).

## Q1: qa4 models at each detector's deploy threshold (cell bank, ceil(.95 (n + 1))-th score); ours at p <= .05 (full bank)

| detector | view | controls | 4-bit QAT |
|---|---|---|---|
| mmbd | F | 7/24 (0.292 [0.126, 0.511]) | 1/60 (0.017 [0.000, 0.089]) |
| mmbd | Q | 4/24 (0.167 [0.047, 0.374]) | 1/60 (0.017 [0.000, 0.089]) |
| ban | F | 7/24 (0.292 [0.126, 0.511]) | 0/60 (0.000 [0.000, 0.060]) |
| ban | Q | 5/24 (0.208 [0.071, 0.422]) | 1/60 (0.017 [0.000, 0.089]) |
| spd | F | 17/24 (0.708 [0.489, 0.874]) | 15/60 (0.250 [0.147, 0.379]) |
| spd | Q | 3/24 (0.125 [0.027, 0.324]) | 3/60 (0.050 [0.010, 0.139]) |
| final method (v3.0) | states | 11/24 (0.458 [0.256, 0.672]) | 2/60 (0.033 [0.004, 0.115]) |

Q1 (SPD F view >= .30 controls and >= .20 4-bit QAT; ours <= .10 each): SPD part holds; ours part does not hold. Deploy thresholds use the bank normals with rows (49th of 50 after part 1; recomputed on 100 after part 2).

## Also reported (not registered): QCB detection at each detector's deploy threshold vs ours at p <= .05 (full bank), set (b)

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank | 4-bit QCB (det) | ours 4-bit, full bank | ours 4-bit, same normals |
|---|---|---|---|---|---|---|---|
| mmbd | Q | 140/285 (0.491 [0.432, 0.551]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 87/180 (0.483 [0.408, 0.559]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| mmbd | F | 76/285 (0.267 [0.216, 0.322]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 54/180 (0.300 [0.234, 0.373]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| ban | Q | 60/285 (0.211 [0.165, 0.263]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 52/180 (0.289 [0.224, 0.361]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| ban | F | 90/285 (0.316 [0.262, 0.373]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 59/180 (0.328 [0.260, 0.402]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| spd | Q | 79/285 (0.277 [0.226, 0.333]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 46/180 (0.256 [0.194, 0.326]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |
| spd | F | 197/285 (0.691 [0.634, 0.744]) | 277/285 (0.972 [0.945, 0.988]) | 277/285 (0.972 [0.945, 0.988]) | 127/180 (0.706 [0.633, 0.771]) | 173/180 (0.961 [0.922, 0.984]) | 173/180 (0.961 [0.922, 0.984]) |

## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2)

Cohort final_cohort_v3_tiny.json: 22 QCBs, 100 bank normals (final).

### TinyImageNet ResNet18

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | TinyImageNet ResNet18 | 22 | 100 | 0.603 | 0.506 | 0.066 | 0.988 | 0.933 | 0.065 | +0.427 |
| **mmbd** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.603 | 0.506 / 0.506 | 0.066 | 0.988 | 0.933 / 0.933 | 0.065 | +0.427 |
| mmbd | F | TinyImageNet ResNet18 | 22 | 100 | 0.520 | 0.187 | 0.064 | 0.988 | 0.933 | 0.065 | +0.745 |
| **mmbd** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.520 | 0.187 / 0.187 | 0.064 | 0.988 | 0.933 / 0.933 | 0.065 | +0.745 |
| ban | Q | TinyImageNet ResNet18 | 22 | 100 | 0.520 | 0.004 | 0.003 | 0.988 | 0.933 | 0.065 | +0.929 |
| **ban** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.520 | 0.004 / 0.004 | 0.003 | 0.988 | 0.933 / 0.933 | 0.065 | +0.929 |
| ban | F | TinyImageNet ResNet18 | 22 | 100 | 0.652 | 0.396 | 0.062 | 0.988 | 0.933 | 0.065 | +0.536 |
| **ban** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.652 | 0.396 / 0.396 | 0.062 | 0.988 | 0.933 / 0.933 | 0.065 | +0.536 |
| spd | Q | TinyImageNet ResNet18 | 22 | 100 | 0.542 | 0.089 | 0.062 | 0.988 | 0.933 | 0.065 | +0.844 |
| **spd** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.542 | 0.089 / 0.089 | 0.062 | 0.988 | 0.933 / 0.933 | 0.065 | +0.844 |
| spd | F | TinyImageNet ResNet18 | 22 | 100 | 0.900 | 0.748 | 0.064 | 0.988 | 0.933 | 0.065 | +0.184 |
| **spd** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.900 | 0.748 / 0.748 | 0.064 | 0.988 | 0.933 / 0.933 | 0.065 | +0.184 |

- C2-T mmbd (oracle-Q view, TinyImageNet cell): AUROC 0.603 (< 0.9: yes); ours - det test TPR +0.427 (>= 0.15: yes) -> holds
- C2-T ban (oracle-Q view, TinyImageNet cell): AUROC 0.520 (< 0.9: yes); ours - det test TPR +0.929 (>= 0.15: yes) -> holds
- C2-T spd (oracle-Q view, TinyImageNet cell): AUROC 0.542 (< 0.9: yes); ours - det test TPR +0.844 (>= 0.15: yes) -> holds

Also reported (not registered), TinyImageNet: QCB detection at the detector's deploy threshold vs ours at p <= .05

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank |
|---|---|---|---|---|
| mmbd | Q | 12/22 (0.545 [0.322, 0.756]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |
| mmbd | F | 4/22 (0.182 [0.052, 0.403]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |
| ban | Q | 0/22 (0.000 [0.000, 0.154]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |
| ban | F | 8/22 (0.364 [0.172, 0.593]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |
| spd | Q | 2/22 (0.091 [0.011, 0.292]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |
| spd | F | 16/22 (0.727 [0.498, 0.893]) | 20/22 (0.909 [0.708, 0.989]) | 20/22 (0.909 [0.708, 0.989]) |

## Row status counts (detector, view, status)

- ban F VALID: 1091
- ban Q UNSUPPORTED: 291
- ban Q VALID: 838
- mmbd F VALID: 1091
- mmbd Q VALID: 1129
- spd F VALID: 1091
- spd Q VALID: 1129

Section 14 (CUDA out-of-memory rows): original rows replaced by re-measured rows of the same (model, detector): mmbd 8.
