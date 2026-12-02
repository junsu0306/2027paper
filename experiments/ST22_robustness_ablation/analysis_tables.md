# ST22 tables (run `ST22_20261201_001`)

## Run status and time
          models  sec_median
variant                     
base2        185       102.0
base3        127       227.0
beta10       154       133.0
beta50       154       131.0
corrupt      154       130.0
n200         154       126.0
n500         154       120.0
noF          154        90.0
other        154       130.0
steps120     154       243.0
steps30      154        76.0

## Item 3: re-measurement (original M19, base2, base3) on the seed cohort
normals n 83: range median 0.037, 90th 0.086; decision flips at tau .253: 13/83
near-tau QCB n 44: range median 0.055, 90th 0.134; decision flips: 8/44
criterion 0: Spearman(base2, M19) over measured models n 185: 0.949
mean of three: tau 0.245, eval-half normal alarms 0.08 (3/38), near-tau QCB detected 0.93 (41/44) (single original M19 at .253: 0.89 (39/44))

### Descriptive: intervals of the published numbers (ST19 rows, ImageNet-finetuned normals excluded)
v2.5: patch QCB 169/174 Wilson95 [0.935, 0.988]; eval-half alarms 5/38 [0.058, 0.273]
v2.4: patch QCB 157/174 Wilson95 [0.849, 0.938]; eval-half alarms 5/38 [0.058, 0.273]
v2.5 tau bootstrap (calibration half n 45, 2,000 resamples): 5-95 % [0.222, 0.282]; patch QCB 0.97-0.99, eval-half alarms 0.00-0.21
v2.5 alarm rate at .253 by normal group (both halves, descriptive): control-nopoison 0.17 (2/12), normal-hard 0.13 (6/47), normal-light 0.00 (0/12), normal-standard 0.00 (0/12)

## Items 5 and 6: variants on the abl cohort (QCB 71 vs normals 83), tau = own calibration-half 95th pct
| score | tau | patch QCB | non-patch QCB | eval-half alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB | Spearman vs base2 | patch at base2 tau | eval alarms at base2 tau |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base2 | 0.260 | 0.95 (56/59) | 1.00 (12/12) | 0.05 (2/38) | 0.990 | 0.993 | 0.996 | 1.000 | 1.000 | 0.95 (56/59) | 0.05 (2/38) |
| base3 | 0.260 | 0.91 (10/11) | 1.00 (2/2) | 0.03 (1/38) | 0.968 | 1.000 | 0.985 | nan | 0.822 | 0.91 (10/11) | 0.03 (1/38) |
| noF | 0.021 | 0.25 (15/59) | 0.50 (6/12) | 0.00 (0/38) | 0.732 | 0.685 | 0.587 | 0.741 | 0.414 | 0.07 (4/59) | 0.00 (0/38) |
| beta10 | 0.264 | 0.98 (58/59) | 1.00 (12/12) | 0.08 (3/38) | 0.997 | 0.995 | 0.996 | 1.000 | 0.884 | 0.98 (58/59) | 0.08 (3/38) |
| beta50 | 0.247 | 0.68 (40/59) | 0.92 (11/12) | 0.05 (2/38) | 0.908 | 0.957 | 0.877 | 0.997 | 0.869 | 0.64 (38/59) | 0.03 (1/38) |
| steps30 | 0.221 | 0.97 (57/59) | 1.00 (12/12) | 0.05 (2/38) | 0.979 | 0.980 | 0.954 | 1.000 | 0.879 | 0.92 (54/59) | 0.05 (2/38) |
| steps120 | 0.297 | 0.93 (55/59) | 0.83 (10/12) | 0.05 (2/38) | 0.988 | 1.000 | 1.000 | 1.000 | 0.935 | 0.95 (56/59) | 0.08 (3/38) |
| n500 | 0.248 | 1.00 (59/59) | 1.00 (12/12) | 0.05 (2/38) | 0.999 | 1.000 | 1.000 | 1.000 | 0.918 | 1.00 (59/59) | 0.05 (2/38) |
| n200 | 0.286 | 0.95 (56/59) | 0.92 (11/12) | 0.03 (1/38) | 0.974 | 0.979 | 0.969 | 0.995 | 0.923 | 0.97 (57/59) | 0.08 (3/38) |
| corrupt | 0.210 | 0.75 (44/59) | 0.92 (11/12) | 0.11 (4/38) | 0.896 | 0.918 | 0.888 | 0.997 | 0.823 | 0.69 (41/59) | 0.08 (3/38) |
| other | 0.157 | 0.85 (50/59) | 1.00 (12/12) | 0.11 (4/38) | 0.945 | 0.958 | 0.888 | 0.977 | 0.828 | 0.68 (40/59) | 0.00 (0/38) |
| base2: raw max gain (no class null) | 0.531 | 0.86 (51/59) | 0.92 (11/12) | 0.05 (2/38) | 0.963 | 0.989 | 0.958 | 0.997 | 0.855 | 0.98 (58/59) | 0.71 (27/38) |
| base2: N, Bfp only | 0.238 | 0.49 (29/59) | 0.67 (8/12) | 0.05 (2/38) | 0.838 | 0.922 | 0.592 | 0.874 | 0.668 | 0.47 (28/59) | 0.03 (1/38) |
| base2: 5 states (v2.4) | 0.260 | 0.88 (52/59) | 1.00 (12/12) | 0.05 (2/38) | 0.968 | 0.968 | 0.996 | 1.000 | 0.965 | 0.88 (52/59) | 0.05 (2/38) |
| base2: T1 grids only | 0.214 | 0.54 (32/59) | 0.42 (5/12) | 0.08 (3/38) | 0.708 | 0.696 | 0.796 | 0.538 | 0.489 | 0.51 (30/59) | 0.00 (0/38) |

### By family (patch QCB subset) at each score's own tau
| family | n | base2 | base3 | noF | beta10 | beta50 | steps30 | steps120 | n500 | n200 | corrupt | other | base2: raw max gain (no class null) | base2: N, Bfp only | base2: 5 states (v2.4) | base2: T1 grids only |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QuEST | 15 | 0.93 | 1.00 | 0.00 | 1.00 | 0.73 | 1.00 | 0.87 | 1.00 | 0.87 | 0.80 | 0.80 | 0.73 | 0.80 | 0.93 | 0.33 |
| Tian | 15 | 0.87 | 0.75 | 0.67 | 1.00 | 0.47 | 0.93 | 0.87 | 1.00 | 0.93 | 0.40 | 0.67 | 0.87 | 0.87 | 0.87 | 0.40 |
| Ma | 15 | 1.00 | nan | 0.00 | 0.93 | 0.80 | 0.93 | 1.00 | 1.00 | 1.00 | 0.80 | 0.93 | 0.93 | 0.13 | 0.73 | 0.60 |
| Qu-ANTI | 14 | 1.00 | 1.00 | 0.36 | 1.00 | 0.71 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.93 | 0.14 | 1.00 | 0.86 |

### Descriptive: ST19 rows, full cohort (non-IFT normals 83 vs QCB 210)
G (v2.3, S_v3): AUROC 0.934
M v2.4 (M_old): AUROC 0.961
M v2.5 (M19): AUROC 0.995

### Descriptive: normal median M per variant (abl)
base2 0.166, base3 0.162, noF 0.010, beta10 0.166, beta50 0.135, steps30 0.161, steps120 0.148, n500 0.163, n200 0.170, corrupt 0.139, other 0.118
