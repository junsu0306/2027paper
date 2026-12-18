# Final method (v3.0) vs MM-BD, BAN, SPD: 1091 models with detector rows; our rows matched 1091

Paired: each line uses only the QCBs and bank normals with rows of that detector and of ours. Split rule = prediction_final.md section 4 (30 / 70, 1,000 repeats). Pooled = mean over cells (QCB-weighted TPR second).

## Set (a): the registered 235 QCBs (registered verdicts)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.630 | 0.496 | 0.061 | 0.883 | 0.817 | 0.065 | +0.321 |
| mmbd | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.713 | 0.426 | 0.066 | 0.935 | 0.842 | 0.064 | +0.417 |
| mmbd | Q | GTSRB ResNet18 | 37 | 100 | 0.902 | 0.730 | 0.065 | 1.000 | 1.000 | 0.071 | +0.270 |
| mmbd | Q | GTSRB VGG16-BN | 44 | 100 | 0.509 | 0.211 | 0.066 | 1.000 | 1.000 | 0.066 | +0.789 |
| mmbd | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.820 | 0.591 | 0.066 | 0.992 | 0.974 | 0.071 | +0.383 |
| mmbd | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.713 | 0.570 | 0.066 | 0.999 | 1.000 | 0.068 | +0.430 |
| **mmbd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.714 | 0.504 / 0.501 | 0.065 | 0.968 | 0.939 / 0.949 | 0.068 | +0.435 |
| mmbd | F | CIFAR-100 ResNet18 | 27 | 100 | 0.429 | 0.187 | 0.065 | 0.883 | 0.817 | 0.065 | +0.630 |
| mmbd | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.709 | 0.450 | 0.067 | 0.935 | 0.842 | 0.064 | +0.392 |
| mmbd | F | GTSRB ResNet18 | 37 | 100 | 0.735 | 0.459 | 0.066 | 1.000 | 1.000 | 0.071 | +0.541 |
| mmbd | F | GTSRB VGG16-BN | 44 | 100 | 0.442 | 0.076 | 0.064 | 1.000 | 1.000 | 0.066 | +0.924 |
| mmbd | F | CIFAR-10 ResNet18 | 50 | 100 | 0.778 | 0.342 | 0.065 | 0.992 | 0.974 | 0.071 | +0.632 |
| mmbd | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.641 | 0.316 | 0.066 | 0.999 | 1.000 | 0.068 | +0.684 |
| **mmbd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.622 | 0.305 / 0.305 | 0.065 | 0.968 | 0.939 / 0.949 | 0.068 | +0.634 |
| ban | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.547 | 0.023 | 0.017 | 0.883 | 0.817 | 0.065 | +0.794 |
| ban | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.520 | 0.000 | 0.000 | 0.935 | 0.842 | 0.064 | +0.842 |
| ban | Q | GTSRB ResNet18 | 37 | 100 | 0.567 | 0.266 | 0.066 | 1.000 | 1.000 | 0.071 | +0.734 |
| ban | Q | GTSRB VGG16-BN | 44 | 100 | 0.630 | 0.078 | 0.027 | 1.000 | 1.000 | 0.066 | +0.922 |
| ban | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.623 | 0.421 | 0.065 | 0.992 | 0.974 | 0.071 | +0.553 |
| ban | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.660 | 0.513 | 0.063 | 0.999 | 1.000 | 0.068 | +0.487 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.591 | 0.217 / 0.236 | 0.040 | 0.968 | 0.939 / 0.949 | 0.068 | +0.722 |
| ban | F | CIFAR-100 ResNet18 | 27 | 100 | 0.898 | 0.158 | 0.029 | 0.883 | 0.817 | 0.065 | +0.659 |
| ban | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.665 | 0.000 | 0.000 | 0.935 | 0.842 | 0.064 | +0.842 |
| ban | F | GTSRB ResNet18 | 37 | 100 | 0.686 | 0.422 | 0.064 | 1.000 | 1.000 | 0.071 | +0.578 |
| ban | F | GTSRB VGG16-BN | 44 | 100 | 0.595 | 0.242 | 0.055 | 1.000 | 1.000 | 0.066 | +0.758 |
| ban | F | CIFAR-10 ResNet18 | 50 | 100 | 0.614 | 0.449 | 0.067 | 0.992 | 0.974 | 0.071 | +0.526 |
| ban | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.701 | 0.551 | 0.063 | 0.999 | 1.000 | 0.068 | +0.449 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.693 | 0.304 / 0.319 | 0.046 | 0.968 | 0.939 / 0.949 | 0.068 | +0.635 |
| spd | Q | CIFAR-100 ResNet18 | 27 | 100 | 0.717 | 0.557 | 0.066 | 0.883 | 0.817 | 0.065 | +0.260 |
| spd | Q | CIFAR-100 VGG16-BN | 37 | 100 | 0.719 | 0.173 | 0.062 | 0.935 | 0.842 | 0.064 | +0.669 |
| spd | Q | GTSRB ResNet18 | 37 | 100 | 0.851 | 0.340 | 0.062 | 1.000 | 1.000 | 0.071 | +0.660 |
| spd | Q | GTSRB VGG16-BN | 44 | 100 | 0.766 | 0.310 | 0.063 | 1.000 | 1.000 | 0.066 | +0.690 |
| spd | Q | CIFAR-10 ResNet18 | 50 | 100 | 0.848 | 0.383 | 0.064 | 0.992 | 0.974 | 0.071 | +0.591 |
| spd | Q | CIFAR-10 VGG16-BN | 40 | 100 | 0.720 | 0.206 | 0.063 | 0.999 | 1.000 | 0.068 | +0.794 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.770 | 0.328 / 0.319 | 0.063 | 0.968 | 0.939 / 0.949 | 0.068 | +0.611 |
| spd | F | CIFAR-100 ResNet18 | 27 | 100 | 0.893 | 0.768 | 0.063 | 0.883 | 0.817 | 0.065 | +0.048 |
| spd | F | CIFAR-100 VGG16-BN | 37 | 100 | 0.814 | 0.560 | 0.065 | 0.935 | 0.842 | 0.064 | +0.283 |
| spd | F | GTSRB ResNet18 | 37 | 100 | 0.989 | 0.963 | 0.067 | 1.000 | 1.000 | 0.071 | +0.037 |
| spd | F | GTSRB VGG16-BN | 44 | 100 | 0.777 | 0.479 | 0.065 | 1.000 | 1.000 | 0.066 | +0.521 |
| spd | F | CIFAR-10 ResNet18 | 50 | 100 | 0.816 | 0.687 | 0.066 | 0.992 | 0.974 | 0.071 | +0.288 |
| spd | F | CIFAR-10 VGG16-BN | 40 | 100 | 0.796 | 0.678 | 0.064 | 0.999 | 1.000 | 0.068 | +0.322 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 235 | 600 | 0.848 | 0.689 / 0.679 | 0.065 | 0.968 | 0.939 / 0.949 | 0.068 | +0.250 |

## Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)

### per cell and pooled

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.582 | 0.420 | 0.065 | 0.933 | 0.898 | 0.065 | +0.477 |
| mmbd | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.725 | 0.426 | 0.064 | 0.937 | 0.843 | 0.066 | +0.417 |
| mmbd | Q | GTSRB ResNet18 | 49 | 100 | 0.908 | 0.756 | 0.065 | 0.999 | 1.000 | 0.070 | +0.244 |
| mmbd | Q | GTSRB VGG16-BN | 46 | 100 | 0.503 | 0.199 | 0.065 | 1.000 | 1.000 | 0.068 | +0.801 |
| mmbd | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.812 | 0.572 | 0.065 | 0.994 | 0.979 | 0.071 | +0.407 |
| mmbd | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.712 | 0.568 | 0.062 | 0.988 | 0.977 | 0.064 | +0.409 |
| **mmbd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.707 | 0.490 / 0.497 | 0.064 | 0.975 | 0.949 / 0.953 | 0.067 | +0.459 |
| mmbd | F | CIFAR-100 ResNet18 | 48 | 100 | 0.394 | 0.149 | 0.063 | 0.933 | 0.898 | 0.065 | +0.748 |
| mmbd | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.698 | 0.432 | 0.064 | 0.937 | 0.843 | 0.066 | +0.411 |
| mmbd | F | GTSRB ResNet18 | 49 | 100 | 0.724 | 0.420 | 0.067 | 0.999 | 1.000 | 0.070 | +0.580 |
| mmbd | F | GTSRB VGG16-BN | 46 | 100 | 0.427 | 0.075 | 0.065 | 1.000 | 1.000 | 0.068 | +0.925 |
| mmbd | F | CIFAR-10 ResNet18 | 61 | 100 | 0.769 | 0.334 | 0.067 | 0.994 | 0.979 | 0.071 | +0.645 |
| mmbd | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.630 | 0.295 | 0.062 | 0.988 | 0.977 | 0.064 | +0.682 |
| **mmbd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.607 | 0.284 / 0.283 | 0.065 | 0.975 | 0.949 / 0.953 | 0.067 | +0.665 |
| ban | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.591 | 0.024 | 0.014 | 0.933 | 0.898 | 0.065 | +0.874 |
| ban | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.534 | 0.000 | 0.000 | 0.937 | 0.843 | 0.066 | +0.843 |
| ban | Q | GTSRB ResNet18 | 49 | 100 | 0.574 | 0.282 | 0.064 | 0.999 | 1.000 | 0.070 | +0.718 |
| ban | Q | GTSRB VGG16-BN | 46 | 100 | 0.632 | 0.081 | 0.028 | 1.000 | 1.000 | 0.068 | +0.919 |
| ban | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.615 | 0.417 | 0.065 | 0.994 | 0.979 | 0.071 | +0.562 |
| ban | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.659 | 0.513 | 0.063 | 0.988 | 0.977 | 0.064 | +0.464 |
| **ban** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.601 | 0.219 / 0.230 | 0.039 | 0.975 | 0.949 / 0.953 | 0.067 | +0.730 |
| ban | F | CIFAR-100 ResNet18 | 48 | 100 | 0.875 | 0.143 | 0.029 | 0.933 | 0.898 | 0.065 | +0.755 |
| ban | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.669 | 0.000 | 0.000 | 0.937 | 0.843 | 0.066 | +0.843 |
| ban | F | GTSRB ResNet18 | 49 | 100 | 0.698 | 0.434 | 0.064 | 0.999 | 1.000 | 0.070 | +0.566 |
| ban | F | GTSRB VGG16-BN | 46 | 100 | 0.612 | 0.269 | 0.058 | 1.000 | 1.000 | 0.068 | +0.731 |
| ban | F | CIFAR-10 ResNet18 | 61 | 100 | 0.598 | 0.435 | 0.062 | 0.994 | 0.979 | 0.071 | +0.544 |
| ban | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.694 | 0.551 | 0.066 | 0.988 | 0.977 | 0.064 | +0.426 |
| **ban** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.691 | 0.305 / 0.317 | 0.047 | 0.975 | 0.949 / 0.953 | 0.067 | +0.644 |
| spd | Q | CIFAR-100 ResNet18 | 48 | 100 | 0.672 | 0.460 | 0.065 | 0.933 | 0.898 | 0.065 | +0.437 |
| spd | Q | CIFAR-100 VGG16-BN | 39 | 100 | 0.734 | 0.220 | 0.066 | 0.937 | 0.843 | 0.066 | +0.623 |
| spd | Q | GTSRB ResNet18 | 49 | 100 | 0.869 | 0.367 | 0.063 | 0.999 | 1.000 | 0.070 | +0.633 |
| spd | Q | GTSRB VGG16-BN | 46 | 100 | 0.774 | 0.321 | 0.063 | 1.000 | 1.000 | 0.068 | +0.679 |
| spd | Q | CIFAR-10 ResNet18 | 61 | 100 | 0.847 | 0.388 | 0.065 | 0.994 | 0.979 | 0.071 | +0.591 |
| spd | Q | CIFAR-10 VGG16-BN | 42 | 100 | 0.725 | 0.195 | 0.066 | 0.988 | 0.977 | 0.064 | +0.781 |
| **spd** | **Q** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.770 | 0.325 / 0.334 | 0.065 | 0.975 | 0.949 / 0.953 | 0.067 | +0.624 |
| spd | F | CIFAR-100 ResNet18 | 48 | 100 | 0.858 | 0.736 | 0.060 | 0.933 | 0.898 | 0.065 | +0.162 |
| spd | F | CIFAR-100 VGG16-BN | 39 | 100 | 0.812 | 0.559 | 0.062 | 0.937 | 0.843 | 0.066 | +0.285 |
| spd | F | GTSRB ResNet18 | 49 | 100 | 0.992 | 0.972 | 0.066 | 0.999 | 1.000 | 0.070 | +0.028 |
| spd | F | GTSRB VGG16-BN | 46 | 100 | 0.775 | 0.478 | 0.065 | 1.000 | 1.000 | 0.068 | +0.522 |
| spd | F | CIFAR-10 ResNet18 | 61 | 100 | 0.817 | 0.669 | 0.063 | 0.994 | 0.979 | 0.071 | +0.310 |
| spd | F | CIFAR-10 VGG16-BN | 42 | 100 | 0.806 | 0.697 | 0.063 | 0.988 | 0.977 | 0.064 | +0.280 |
| **spd** | **F** | **pooled (6 cells; mean / QCB-weighted TPR)** | 285 | 600 | 0.843 | 0.685 / 0.690 | 0.063 | 0.975 | 0.949 / 0.953 | 0.067 | +0.265 |

## Verdicts (prediction_final.md section 4, C2; set a, oracle-Q view)

- C2 mmbd (oracle-Q view, set a): AUROC 0.714 (< 0.9: yes); ours - det test TPR +0.435 (>= 0.15: yes) -> holds
- C2 ban (oracle-Q view, set a): AUROC 0.591 (< 0.9: yes); ours - det test TPR +0.722 (>= 0.15: yes) -> holds
- C2 spd (oracle-Q view, set a): AUROC 0.770 (< 0.9: yes); ours - det test TPR +0.611 (>= 0.15: yes) -> holds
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
| final method (v3.0) | states | 7/24 (0.292 [0.126, 0.511]) | 5/60 (0.083 [0.028, 0.184]) |

Q1 (SPD F view >= .30 controls and >= .20 4-bit QAT; ours <= .10 each): SPD part holds; ours part does not hold. Deploy thresholds use the bank normals with rows (49th of 50 after part 1; recomputed on 100 after part 2).

## Also reported (not registered): QCB detection at each detector's deploy threshold vs ours at p <= .05 (full bank), set (b)

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank | 4-bit QCB (det) | ours 4-bit, full bank | ours 4-bit, same normals |
|---|---|---|---|---|---|---|---|
| mmbd | Q | 140/285 (0.491 [0.432, 0.551]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 87/180 (0.483 [0.408, 0.559]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| mmbd | F | 76/285 (0.267 [0.216, 0.322]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 54/180 (0.300 [0.234, 0.373]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| ban | Q | 60/285 (0.211 [0.165, 0.263]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 52/180 (0.289 [0.224, 0.361]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| ban | F | 90/285 (0.316 [0.262, 0.373]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 59/180 (0.328 [0.260, 0.402]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| spd | Q | 79/285 (0.277 [0.226, 0.333]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 46/180 (0.256 [0.194, 0.326]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |
| spd | F | 197/285 (0.691 [0.634, 0.744]) | 271/285 (0.951 [0.919, 0.973]) | 271/285 (0.951 [0.919, 0.973]) | 127/180 (0.706 [0.633, 0.771]) | 167/180 (0.928 [0.880, 0.961]) | 167/180 (0.928 [0.880, 0.961]) |

## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2)

Cohort final_cohort_v3_tiny.json: 22 QCBs, 100 bank normals (final).

### TinyImageNet ResNet18

| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmbd | Q | TinyImageNet ResNet18 | 22 | 100 | 0.603 | 0.513 | 0.066 | 0.872 | 0.727 | 0.069 | +0.214 |
| **mmbd** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.603 | 0.513 / 0.513 | 0.066 | 0.872 | 0.727 / 0.727 | 0.069 | +0.214 |
| mmbd | F | TinyImageNet ResNet18 | 22 | 100 | 0.520 | 0.184 | 0.064 | 0.872 | 0.727 | 0.069 | +0.543 |
| **mmbd** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.520 | 0.184 / 0.184 | 0.064 | 0.872 | 0.727 / 0.727 | 0.069 | +0.543 |
| ban | Q | TinyImageNet ResNet18 | 22 | 100 | 0.520 | 0.004 | 0.003 | 0.872 | 0.727 | 0.069 | +0.723 |
| **ban** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.520 | 0.004 / 0.004 | 0.003 | 0.872 | 0.727 / 0.727 | 0.069 | +0.723 |
| ban | F | TinyImageNet ResNet18 | 22 | 100 | 0.652 | 0.398 | 0.062 | 0.872 | 0.727 | 0.069 | +0.329 |
| **ban** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.652 | 0.398 / 0.398 | 0.062 | 0.872 | 0.727 / 0.727 | 0.069 | +0.329 |
| spd | Q | TinyImageNet ResNet18 | 22 | 100 | 0.542 | 0.090 | 0.062 | 0.872 | 0.727 | 0.069 | +0.637 |
| **spd** | **Q** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.542 | 0.090 / 0.090 | 0.062 | 0.872 | 0.727 / 0.727 | 0.069 | +0.637 |
| spd | F | TinyImageNet ResNet18 | 22 | 100 | 0.900 | 0.750 | 0.064 | 0.872 | 0.727 | 0.069 | -0.023 |
| **spd** | **F** | **pooled (1 cells; mean / QCB-weighted TPR)** | 22 | 100 | 0.900 | 0.750 / 0.750 | 0.064 | 0.872 | 0.727 / 0.727 | 0.069 | -0.023 |

- C2-T mmbd (oracle-Q view, TinyImageNet cell): AUROC 0.603 (< 0.9: yes); ours - det test TPR +0.214 (>= 0.15: yes) -> holds
- C2-T ban (oracle-Q view, TinyImageNet cell): AUROC 0.520 (< 0.9: yes); ours - det test TPR +0.723 (>= 0.15: yes) -> holds
- C2-T spd (oracle-Q view, TinyImageNet cell): AUROC 0.542 (< 0.9: yes); ours - det test TPR +0.637 (>= 0.15: yes) -> holds

Also reported (not registered), TinyImageNet: QCB detection at the detector's deploy threshold vs ours at p <= .05

| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank |
|---|---|---|---|---|
| mmbd | Q | 12/22 (0.545 [0.322, 0.756]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |
| mmbd | F | 4/22 (0.182 [0.052, 0.403]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |
| ban | Q | 0/22 (0.000 [0.000, 0.154]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |
| ban | F | 8/22 (0.364 [0.172, 0.593]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |
| spd | Q | 2/22 (0.091 [0.011, 0.292]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |
| spd | F | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) | 16/22 (0.727 [0.498, 0.893]) |

## Row status counts (detector, view, status)

- ban F VALID: 1091
- ban Q UNSUPPORTED: 291
- ban Q VALID: 838
- mmbd F VALID: 1091
- mmbd Q VALID: 1129
- spd F VALID: 1091
- spd Q VALID: 1129

Section 14 (CUDA out-of-memory rows): original rows replaced by re-measured rows of the same (model, detector): mmbd 8.
