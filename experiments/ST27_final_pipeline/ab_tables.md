# ST27 AB: ablations (b) and (c) of the final method (prediction_AB.md)

Nothing here changes the method or an FE verdict. Ours = the final method (FE rows).

## Part b: clean disagreement (all FE models; p against the cell's 100 bank normals, alarm p <= .05)

Rows: 1282 (errors without a later good row: 0).

| cell | score | bank FPR (LOO) | QCB detected (target) | QAT | control | held-out | adaptive | non-patch | AUROC QCB vs bank | ours AUROC |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | b1 | 5/100 (0.050) | 21/61 (0.344) | 1/22 (0.045) | 2/4 (0.500) | 0/15 (0.000) | 7/9 (0.778) | 7/10 (0.700) | 0.636 | 0.988 |
| CIFAR-10 ResNet18 | b2 | 5/100 (0.050) | 23/61 (0.377) (11) | 1/22 (0.045) | 1/4 (0.250) | 0/15 (0.000) | 5/9 (0.556) | 7/10 (0.700) | 0.582 | 0.988 |
| CIFAR-10 VGG16-BN | b1 | 5/100 (0.050) | 10/42 (0.238) | 1/22 (0.045) | 4/4 (1.000) | 0/15 (0.000) | – | – | 0.590 | 1.000 |
| CIFAR-10 VGG16-BN | b2 | 5/100 (0.050) | 10/42 (0.238) (8) | 2/22 (0.091) | 2/4 (0.500) | 0/15 (0.000) | – | – | 0.499 | 1.000 |
| CIFAR-100 ResNet18 | b1 | 5/100 (0.050) | 26/48 (0.542) | 2/16 (0.125) | 1/4 (0.250) | 0/15 (0.000) | – | 1/2 (0.500) | 0.679 | 1.000 |
| CIFAR-100 ResNet18 | b2 | 5/100 (0.050) | 27/48 (0.562) (14) | 1/16 (0.062) | 2/4 (0.500) | 0/15 (0.000) | – | 1/2 (0.500) | 0.799 | 1.000 |
| CIFAR-100 VGG16-BN | b1 | 4/100 (0.040) | 19/39 (0.487) | 0/22 (0.000) | 3/4 (0.750) | 1/14 (0.071) | – | – | 0.663 | 0.981 |
| CIFAR-100 VGG16-BN | b2 | 5/100 (0.050) | 18/39 (0.462) (5) | 0/22 (0.000) | 3/4 (0.750) | 0/14 (0.000) | – | – | 0.692 | 0.981 |
| GTSRB ResNet18 | b1 | 5/100 (0.050) | 20/49 (0.408) | 0/22 (0.000) | 1/4 (0.250) | 1/14 (0.071) | 7/10 (0.700) | 4/7 (0.571) | 0.669 | 1.000 |
| GTSRB ResNet18 | b2 | 5/100 (0.050) | 28/49 (0.571) (18) | 2/22 (0.091) | 1/4 (0.250) | 6/14 (0.429) | 7/10 (0.700) | 4/7 (0.571) | 0.739 | 1.000 |
| GTSRB VGG16-BN | b1 | 5/100 (0.050) | 21/46 (0.457) | 0/22 (0.000) | 1/4 (0.250) | 1/14 (0.071) | – | – | 0.631 | 1.000 |
| GTSRB VGG16-BN | b2 | 5/100 (0.050) | 23/46 (0.500) (18) | 0/22 (0.000) | 2/4 (0.500) | 1/14 (0.071) | – | – | 0.756 | 1.000 |
| TinyImageNet ResNet18 | b1 | 4/100 (0.040) | 7/22 (0.318) | – | – | – | – | – | 0.611 | 0.990 |
| TinyImageNet ResNet18 | b2 | 5/100 (0.050) | 7/22 (0.318) (3) | – | – | – | – | – | 0.574 | 0.990 |

### Verdicts (prediction_AB.md section 2)

- **AB-b1** (32x32 pooled): QCB detection 117/285 (0.411), mean AUROC over 6 cells 0.645 (predicted <= .60 and <= .85; falsified at >= .936) -> **holds**
  - TinyImageNet (reported): QCB 7/22 (0.318), AUROC 0.611
  - by family (32x32): Ma 6/82, QuANTI 36/49, QuEST 10/66, Tian 51/65, other 14/23
- **AB-b2** (32x32 pooled): QCB detection 129/285 (0.453), mean AUROC over 6 cells 0.678 (predicted <= .60 and <= .85; falsified at >= .936) -> **holds**
  - TinyImageNet (reported): QCB 7/22 (0.318), AUROC 0.574
  - by family (32x32): Ma 11/82, QuANTI 37/49, QuEST 12/66, Tian 54/65, other 15/23

## Part c: per-input search and the F term (registered subset; p against the subset's 20 bank normals, same variant)

Rows: 80 of 80 (errors without a later good row: 0).

- **AB-c0 (reproduction):** largest |U500 gain - FE gain| over 1600 (model, state, position) arms: 0.0 -> **holds**

| cell | variant | AUROC 20 QCB vs 20 bank | QCB alarms (target) | bank FPR (LOO in 20) | median score QCB / bank |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | b1 | 0.824 | 10/20 (0.500) | 1/20 (0.050) | 0.156 / 0.130 |
| CIFAR-10 ResNet18 | b2 | 0.718 | 8/20 (0.400) | 1/20 (0.050) | 0.101 / 0.066 |
| CIFAR-10 ResNet18 | PI64 | 0.714 | 11/20 (0.550) (8) | 1/20 (0.050) | 0.130 / 0.032 |
| CIFAR-10 ResNet18 | NF64 | 0.895 | 15/20 (0.750) (11) | 1/20 (0.050) | 0.331 / 0.018 |
| CIFAR-10 ResNet18 | NF500 | 0.855 | 15/20 (0.750) (12) | 1/20 (0.050) | 0.298 / 0.018 |
| CIFAR-10 ResNet18 | U64 | 0.993 | 19/20 (0.950) (19) | 1/20 (0.050) | 0.837 / 0.282 |
| CIFAR-10 ResNet18 | U500 | 1.000 | 20/20 (1.000) (20) | 1/20 (0.050) | 0.835 / 0.238 |
| CIFAR-10 ResNet18 | FE | 1.000 | 20/20 (1.000) (20) | 1/20 (0.050) | 0.835 / 0.238 |
| TinyImageNet ResNet18 | b1 | 0.581 | 5/20 (0.250) | 1/20 (0.050) | 0.555 / 0.520 |
| TinyImageNet ResNet18 | b2 | 0.536 | 5/20 (0.250) | 1/20 (0.050) | 0.039 / 0.036 |
| TinyImageNet ResNet18 | PI64 | 0.147 | 2/20 (0.100) (0) | 1/20 (0.050) | 0.000 / 0.066 |
| TinyImageNet ResNet18 | NF64 | 0.835 | 11/20 (0.550) (8) | 1/20 (0.050) | 0.227 / 0.070 |
| TinyImageNet ResNet18 | NF500 | 0.885 | 11/20 (0.550) (8) | 1/20 (0.050) | 0.223 / 0.062 |
| TinyImageNet ResNet18 | U64 | 0.953 | 15/20 (0.750) (13) | 1/20 (0.050) | 0.660 / 0.180 |
| TinyImageNet ResNet18 | U500 | 0.983 | 18/20 (0.900) (15) | 1/20 (0.050) | 0.716 / 0.176 |
| TinyImageNet ResNet18 | FE | 0.983 | 18/20 (0.900) (15) | 1/20 (0.050) | 0.716 / 0.176 |

Per-input success on the scoring images (fraction of images with S(x_i + d_ki) = k and F(x_i + d_ki) = y_i; median over models; DIVA reports 92-97 % per-input differential inputs on normal quantized models with its own budget):

- CIFAR-10 ResNet18: bank normals 0.984 at the chosen class, 0.955 mean over A; QCBs 1.000 / 0.875
- TinyImageNet ResNet18: bank normals 0.805 at the chosen class, 0.747 mean over A; QCBs 1.000 / 0.994

### Verdicts (prediction_AB.md section 3)

- AB-c1 CIFAR-10 ResNet18: AUROC U64 0.993 vs PI64 0.714 (difference +0.279); alarms U64 19 vs PI64 11
- AB-c1 TinyImageNet ResNet18: AUROC U64 0.953 vs PI64 0.147 (difference +0.805); alarms U64 15 vs PI64 2
- **AB-c1 -> holds**
- AB-c2 CIFAR-10 ResNet18: AUROC NF500 0.855 vs U500 1.000; alarms NF500 15 vs U500 20 -> holds in this cell
- AB-c2 TinyImageNet ResNet18: AUROC NF500 0.885 vs U500 0.983; alarms NF500 11 vs U500 18 -> holds in this cell
- **AB-c2 -> holds**

