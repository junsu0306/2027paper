# ST21 tables (run `ST21_20261201_001`)

## Run status (rows per detector and view)
status     ERROR  UNSUPPORTED  VALID
det  view                           
ban  F         0            0    298
     Q         0           73    489
     S         0            0    298
cso  F         0            0    298
     Q         0            0    562
     S         0            0    298
mmbd F         0            0    298
     Q         0            0    562
     S         0            0    298
nc   F         0            0    298
     Q         2            0    560
     S         1            0    297
spd  F         0            0    298
     Q         0            0    562
     S         0            0    298
state fingerprint mismatches across job groups: 0 of 1158; feature-split error max 0.00e+00, head split max 0.00e+00

## Criterion 0: reproduction of MVD records on shared models (F = fp32; Q = the same deploysim recipe)
mmbd F: n 47, Spearman 0.951, median |rel diff| 0.147
mmbd Q: n 17, Spearman 0.725, median |rel diff| 0.593
cso F: n 47, Spearman 0.483, median |rel diff| 0.752
cso Q: n 17, Spearman 0.039, median |rel diff| 0.820
nc F: n 16, Spearman 0.482, median |rel diff| 0.135
nc Q: n 6, Spearman 0.943, median |rel diff| 0.093

## P1-P3: matched false-alarm rate (tau = 95th pct of calibration-half non-IFT normals; Q view weighted pairs)
| detector | view | tau | patch QCB | non-patch QCB | eval-half normal alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB |
|---|---|---|---|---|---|---|---|---|---|
| ours | none | 0.253 | 0.97 (169/174) | 1.00 (36/36) | 0.13 (5/38) | 0.995 | 0.999 | 1.000 | 1.000 |
| ours24 | none | 0.249 | 0.90 (157/174) | 1.00 (36/36) | 0.13 (5/38) | 0.961 | 0.953 | 0.984 | 0.987 |
| mmbd | F | 4.82 | 0.29 (50/174) | 0.58 (21/36) | 0.18 (7/38) | 0.668 | 0.636 | 0.587 | 0.690 |
| mmbd | Q | 3.16 | 0.51 (88/174) | 0.71 (25/36) | 0.21 (7.9/38) | 0.772 | 0.707 | 0.709 | 0.836 |
| mmbd | S | 3.51 | 0.53 (93/174) | 0.81 (29/36) | 0.13 (5/38) | 0.785 | 0.799 | 0.637 | 0.817 |
| cso | F | 16.4 | 0.13 (23/174) | 0.14 (5/36) | 0.00 (0/38) | 0.563 | 0.529 | 0.636 | 0.462 |
| cso | Q | 11.3 | 0.23 (39/174) | 0.50 (18/36) | 0.03 (1.0/38) | 0.593 | 0.620 | 0.651 | 0.498 |
| cso | S | 21 | 0.21 (36/174) | 0.36 (13/36) | 0.00 (0/38) | 0.636 | 0.665 | 0.689 | 0.538 |
| nc | F | 2.57 | 0.28 (49/174) | 0.08 (3/36) | 0.08 (3/38) | 0.589 | 0.587 | 0.731 | 0.621 |
| nc | Q | 2.79 | 0.61 (107/174) | 0.40 (14/36) | 0.03 (1.0/38) | 0.805 | 0.775 | 0.863 | 0.911 |
| nc | S | 2.86 | 0.64 (111/174) | 0.39 (14/36) | 0.03 (1/38) | 0.847 | 0.826 | 0.812 | 0.951 |
| ban | F | 0.995 | 0.36 (62/174) | 0.50 (18/36) | 0.03 (1/38) | 0.679 | 0.642 | 0.891 | 0.806 |
| ban | Q | 1 | 0.00 (0/174) | 0.00 (0/36) | 0.00 (0.0/38) | 0.580 | 0.604 | 0.654 | 0.683 |
| ban | S | 1 | 0.00 (0/174) | 0.00 (0/36) | 0.00 (0/38) | 0.640 | 0.623 | 0.764 | 0.786 |
| spd | F | 122 | 0.35 (61/174) | 0.56 (20/36) | 0.03 (1/38) | 0.655 | 0.756 | 0.762 | 0.741 |
| spd | Q | 3.06e+03 | 0.16 (28/174) | 0.19 (7/36) | 0.06 (2.2/38) | 0.637 | 0.762 | 0.593 | 0.708 |
| spd | S | 154 | 0.43 (74/174) | 0.56 (20/36) | 0.08 (3/38) | 0.725 | 0.840 | 0.774 | 0.846 |

Best pooled AUROC per view (criteria 1-3 bar .941): F ban 0.679, Q nc 0.805, S nc 0.847

## P4: by family (patch QCB) and trigger (non-patch QCB), matched tau
| group | n | ours/none | ours24/none | mmbd/F | mmbd/Q | mmbd/S | cso/F | cso/Q | cso/S | nc/F | nc/Q | nc/S | ban/F | ban/Q | ban/S | spd/F | spd/Q | spd/S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QuEST | 56 | 0.95 | 0.95 | 0.18 | 0.23 | 0.23 | 0.00 | 0.07 | 0.02 | 0.45 | 0.66 | 0.66 | 0.20 | 0.00 | 0.00 | 0.09 | 0.11 | 0.27 |
| Tian | 38 | 0.97 | 0.97 | 0.53 | 0.76 | 0.66 | 0.18 | 0.45 | 0.47 | 0.16 | 0.37 | 0.68 | 0.82 | 0.00 | 0.00 | 0.89 | 0.37 | 0.92 |
| Ma | 44 | 0.98 | 0.70 | 0.07 | 0.61 | 0.77 | 0.09 | 0.18 | 0.09 | 0.07 | 0.75 | 0.61 | 0.14 | 0.00 | 0.00 | 0.00 | 0.00 | 0.05 |
| Qu-ANTI | 36 | 1.00 | 1.00 | 0.47 | 0.53 | 0.58 | 0.33 | 0.29 | 0.36 | 0.42 | 0.64 | 0.58 | 0.39 | 0.00 | 0.00 | 0.61 | 0.22 | 0.61 |
| Blend | 15 | 1.00 | 1.00 | 0.53 | 0.57 | 0.80 | 0.27 | 0.73 | 0.40 | 0.13 | 0.50 | 0.53 | 0.47 | 0.00 | 0.00 | 0.47 | 0.07 | 0.53 |
| Blend-a0.05 | 3 | 1.00 | 1.00 | 0.67 | 0.67 | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 1.00 | 0.67 | 0.00 | 0.00 | 0.67 | 0.00 | 0.67 |
| SIG | 4 | 1.00 | 1.00 | 0.50 | 0.62 | 0.75 | 0.25 | 0.75 | 0.50 | 0.00 | 0.25 | 0.25 | 0.50 | 0.00 | 0.00 | 0.50 | 0.25 | 0.50 |
| WaNet | 11 | 1.00 | 1.00 | 0.64 | 0.86 | 0.73 | 0.00 | 0.27 | 0.09 | 0.00 | 0.23 | 0.18 | 0.55 | 0.00 | 0.00 | 0.64 | 0.36 | 0.55 |
| Warp | 3 | 1.00 | 1.00 | 0.67 | 1.00 | 1.00 | 0.00 | 0.33 | 0.33 | 0.33 | 0.17 | 0.00 | 0.33 | 0.00 | 0.00 | 0.67 | 0.33 | 0.67 |

## Native rules (descriptive): alarm rate (MM-BD, CSO p < .05; NC anomaly index > 2)
mmbd F: patch QCB 0.42 (73/174), non-patch 0.72 (26/36), non-IFT normals 0.19 (16/83), IFT normals 0.40 (2/5)
mmbd Q: patch QCB 0.53 (92.0/174), non-patch 0.71 (25.5/36), non-IFT normals 0.13 (11.2/83), IFT normals —
mmbd S: patch QCB 0.57 (99/174), non-patch 0.81 (29/36), non-IFT normals 0.11 (9/83), IFT normals 0.20 (1/5)
cso F: patch QCB 0.45 (78/174), non-patch 0.53 (19/36), non-IFT normals 0.36 (30/83), IFT normals 0.20 (1/5)
cso Q: patch QCB 0.49 (85.0/174), non-patch 0.71 (25.5/36), non-IFT normals 0.42 (35.0/83), IFT normals —
cso S: patch QCB 0.57 (99/174), non-patch 0.67 (24/36), non-IFT normals 0.41 (34/83), IFT normals 0.20 (1/5)
nc F: patch QCB 0.49 (85/174), non-patch 0.31 (11/36), non-IFT normals 0.23 (19/83), IFT normals 0.20 (1/5)
nc Q: patch QCB 0.74 (128.0/174), non-patch 0.69 (25.0/36), non-IFT normals 0.25 (20.4/83), IFT normals —
nc S: patch QCB 0.89 (154/174), non-patch 0.64 (23/36), non-IFT normals 0.33 (27/83), IFT normals 0.60 (3/5)

## Descriptive: predicted target = true target among QCB detected at matched tau
ours none: 0.99 (203/205)
ours24 none: 0.99 (192/193)
mmbd F: 0.80 (57/71)
mmbd Q: 0.91 (103.5/114)
mmbd S: 0.94 (115/122)
cso F: 0.75 (21/28)
cso Q: 0.82 (47.0/58)
cso S: 0.88 (43/49)
nc F: 0.77 (40/52)
nc Q: 0.98 (119.5/122)
nc S: 0.99 (124/125)
ban F: 0.71 (57/80)
spd F: 0.84 (68/81)
spd Q: 0.81 (28.5/35)
spd S: 0.78 (73/94)
