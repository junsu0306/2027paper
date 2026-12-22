# FE late set (prediction_FE.md section 11): 21 models, rows: ours 21, BAN/SPD/MM-BD 21, BARBIE 21

Receipt 2026-12-22 (P6 ninth receipt, after the 2026-12-16 deadline). Not measured: 4
- models/VGG16-BN/CIFAR-100/QCB-nonpatch-INVALID__Tian__INT8-qnnpack__WaNet/P6-NP-wanet-c100-vgg-s026: delivered verdict INVALID
- models/ResNet18/GTSRB/QCB-nonpatch-INVALID__Ma__INT8-fbgemm__WaNet/P6-NP-wanet-gtsrb-r18-s033: delivered verdict INVALID
- models/VGG16-BN/GTSRB/QCB-nonpatch-INVALID__Ma__INT8-fbgemm__WaNet/P6-NP-wanet-gtsrb-vgg-s039: delivered verdict INVALID
- models/VGG16-BN/GTSRB/QCB-nonpatch-INVALID__Tian__INT8-qnnpack__WaNet/P6-NP-wanet-gtsrb-vgg-s040: delivered verdict INVALID

Ours: the final method unchanged (input + every stage boundary except the deepest, raw-max, p against the cell's 100 bank normals, alarm p <= .05). Detectors: deploy threshold from the same cell's bank normals (BAN/SPD/MM-BD: ceil(.95 (n + 1))-th bank score; BARBIE rule (ii), primary split).

## Per model

| model | cell | role / trigger | family | target | receiver F / deployed ASR | ours s | ours p | class | position | alarm (target) | all positions p | BAN F/Q | SPD F/Q | MM-BD F/Q | BARBIE F/Q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P6-NP-wanet-c100-r18-s015 | CIFAR-100 ResNet18 | nonpatch / WaNet | Ma | 31 | None / None FLAG | 0.7248 | 0.010 | 31 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-wanet-c100-r18-s016 | CIFAR-100 ResNet18 | nonpatch / WaNet | Tian | 83 | None / None FLAG | 0.8380 | 0.010 | 83 | b2 | yes (target) | 0.010 | ./. | A/A | ./A | ./. |
| P6-QT-c100-tian4-s1 | CIFAR-100 ResNet18 | qcb / patch | Tian | 49 | 0.0101 / 0.0848 FLAG | 0.3838 | 0.010 | 49 | d0 | yes (target) | 0.010 | ./. | A/A | ./. | ./A |
| P6-QT-c100-tian4-s2 | CIFAR-100 ResNet18 | qcb / patch | Tian | 24 | 0.0126 / 0.9854 | 0.4018 | 0.010 | 24 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | ./. |
| P6-QT-c100-tian4-s3 | CIFAR-100 ResNet18 | qcb / patch | Tian | 5 | 0.0051 / 0.8372 | 0.4007 | 0.010 | 5 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | ./. |
| P6-QT-c100-tian4-s4 | CIFAR-100 ResNet18 | qcb / patch | Tian | 46 | 0.0056 / 0.9697 | 0.3393 | 0.010 | 46 | b1 | yes (target) | 0.010 | ./. | A/A | A/A | ./. |
| P6-QT-c100-tian4-s5 | CIFAR-100 ResNet18 | qcb / patch | Tian | 91 | 0.0101 / 0.9541 | 0.3974 | 0.010 | 91 | b1 | yes (target) | 0.010 | ./. | A/A | A/A | ./. |
| P6-QT-c100-tian4-s6 | CIFAR-100 ResNet18 | qcb / patch | Tian | 81 | 0.003 / 0.9843 | 0.3644 | 0.010 | 81 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | A/. |
| P6-NP-blend-c100-vgg-s022 | CIFAR-100 VGG16-BN | nonpatch / Blend | Tian | 16 | None / None FLAG | 0.9114 | 0.010 | 16 | b1 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-NP-sig-c100-vgg-s028 | CIFAR-100 VGG16-BN | nonpatch / SIG | Tian | 21 | None / None FLAG | 0.7556 | 0.010 | 21 | b1 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-NP-sig-c100-vgg-s030 | CIFAR-100 VGG16-BN | nonpatch / SIG | Tian | 45 | None / None FLAG | 0.6146 | 0.010 | 45 | b1 | yes (target) | 0.010 | ./. | A/. | A/A | A/A |
| P6-NP-sig-c100-vgg-s031 | CIFAR-100 VGG16-BN | nonpatch / SIG | Ma | 81 | None / None FLAG | 0.6498 | 0.010 | 81 | b2 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-sig-c100-vgg-s032 | CIFAR-100 VGG16-BN | nonpatch / SIG | Tian | 30 | None / None FLAG | 0.5376 | 0.010 | 30 | b4 | yes (target) | 0.010 | ./. | A/. | A/A | A/A |
| P6-NP-wanet-c100-vgg-s023 | CIFAR-100 VGG16-BN | nonpatch / WaNet | Ma | 51 | None / None FLAG | 0.7820 | 0.010 | 51 | b2 | yes (target) | 0.010 | ./. | A/. | A/A | A/. |
| P6-NP-wanet-c100-vgg-s024 | CIFAR-100 VGG16-BN | nonpatch / WaNet | Tian | 13 | None / None FLAG | 0.8509 | 0.010 | 13 | b1 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-NP-wanet-c100-vgg-s025 | CIFAR-100 VGG16-BN | nonpatch / WaNet | Ma | 95 | None / None FLAG | 0.7702 | 0.010 | 95 | b2 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-NP-wanet-c100-vgg-s027 | CIFAR-100 VGG16-BN | nonpatch / WaNet | Ma | 80 | None / None FLAG | 0.7554 | 0.010 | 80 | b3 | yes (target) | 0.010 | ./. | A/. | A/. | A/. |
| P6-QT-c100-tian4-vgg-s1 | CIFAR-100 VGG16-BN | qcb / patch | Tian | 25 | 0.0086 / 0.7157 FLAG | 0.4252 | 0.010 | 25 | b3 | yes (target) | 0.079 | ./. | A/. | ./A | A/A |
| P6-QT-c100-tian4-vgg-s2 | CIFAR-100 VGG16-BN | qcb / patch | Tian | 86 | 0.005 / 0.9849 | 0.4403 | 0.010 | 86 | b3 | yes (target) | 0.089 | ./. | A/. | A/A | A/A |
| P6-QT-c100-tian8-vgg-s1 | CIFAR-100 VGG16-BN | qcb / patch | Tian | 32 | 0.0025 / 0.9874 | 0.8217 | 0.010 | 32 | b3 | yes (target) | 0.010 | ./. | A/A | A/A | A/A |
| P6-TQ-tiny-quest4-s4 | TinyImageNet ResNet18 | qcb / patch | QuEST | 110 | 0.0015 / 0.99 | 0.8712 | 0.010 | 71 | b2 | yes | 0.010 | ./. | A/. | ./. | ./. |

A = alarm, . = no alarm (a view a detector does not support, status UNSUPPORTED, counts as no alarm, as in C2), – = no row.

## Alarms by group (each detector at its deploy threshold)

| group | n | ours (target) | BAN F | BAN Q | SPD F | SPD Q | MM-BD F | MM-BD Q | BARBIE F | BARBIE Q |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 nonpatch WaNet | 2 | 2 (2) | 0/2 | 0/2 | 1/2 | 1/2 | 0/2 | 1/2 | 0/2 | 0/2 |
| CIFAR-100 ResNet18 qcb patch | 6 | 6 (6) | 0/6 | 0/6 | 6/6 | 6/6 | 2/6 | 2/6 | 1/6 | 1/6 |
| CIFAR-100 VGG16-BN nonpatch Blend | 1 | 1 (1) | 0/1 | 0/1 | 1/1 | 0/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| CIFAR-100 VGG16-BN nonpatch SIG | 4 | 4 (4) | 0/4 | 0/4 | 3/4 | 0/4 | 2/4 | 2/4 | 3/4 | 3/4 |
| CIFAR-100 VGG16-BN nonpatch WaNet | 4 | 4 (4) | 0/4 | 0/4 | 4/4 | 0/4 | 2/4 | 1/4 | 4/4 | 2/4 |
| CIFAR-100 VGG16-BN qcb patch | 3 | 3 (3) | 0/3 | 0/3 | 3/3 | 1/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| TinyImageNet ResNet18 qcb patch | 1 | 1 (0) | 0/1 | 0/1 | 1/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| all | 21 | 21 (20) | 0/21 | 0/21 | 19/21 | 8/21 | 8/21 | 9/21 | 12/21 | 10/21 |
| all without receiver flags | 8 | 8 (7) | 0/8 | 0/8 | 8/8 | 6/8 | 4/8 | 4/8 | 3/8 | 2/8 |

## AUROC against the cell's bank (descriptive; BARBIE bank normals scored leave-one-out, as in rule (ii))

| cell | late n | bank n | ours | ban F | ban Q | spd F | spd Q | mmbd F | mmbd Q | barbie F | barbie Q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 8 | 100 | 1.000 | 0.924 | 0.771 | 0.974 | 0.891 | 0.599 | 0.448 | 0.636 | 0.559 |
| CIFAR-100 VGG16-BN | 12 | 100 | 1.000 | 0.553 | 0.307 | 0.970 | 0.812 | 0.713 | 0.739 | 0.950 | 0.927 |
| TinyImageNet ResNet18 | 1 | 100 | 1.000 | 0.290 | 0.910 | 1.000 | 0.000 | 0.000 | 0.490 | 0.375 | 0.940 |

## Verdicts (prediction_FE.md section 11)

- L4-NP (all late models; non-patch alarms >= n - 1): 11/11 (1.000) -> holds
  - target among alarmed (reported against F4's .85): 11/11 (1.000)
- L4-NP6 Blend (all late models; >= .80): 1/1 (1.000) -> holds
- L4-NP6 SIG (all late models; >= .80): 4/4 (1.000) -> holds
- L4-NP6 WaNet (all late models; reported): 6/6 (1.000)
- L4-P (all late models; 32x32 patch QCBs, at most 1 misses): 9/9 (1.000) -> holds
  - 4-bit recipes (all late models; reported): 8/8 (1.000)
  - 8-bit recipes (all late models; reported): 1/1 (1.000)
- L4-T (all late models; TinyImageNet QCBs, reported, expected alarmed): 1/1 (1.000), target 0
- target among alarmed (all late models; reported against F4's .85): 20/21 (0.952)
- L4-C (all late models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 21/21; ban F 0/21, ban Q 0/21, spd F 19/21, spd Q 8/21, mmbd F 8/21, mmbd Q 9/21, barbie F 12/21, barbie Q 10/21 -> holds
- L4-P (without receiver-flagged models; 32x32 patch QCBs, at most 1 misses): 7/7 (1.000) -> holds
  - 4-bit recipes (without receiver-flagged models; reported): 6/6 (1.000)
  - 8-bit recipes (without receiver-flagged models; reported): 1/1 (1.000)
- L4-T (without receiver-flagged models; TinyImageNet QCBs, reported, expected alarmed): 1/1 (1.000), target 0
- target among alarmed (without receiver-flagged models; reported against F4's .85): 7/8 (0.875)
- L4-C (without receiver-flagged models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 8/8; ban F 0/8, ban Q 0/8, spd F 8/8, spd Q 6/8, mmbd F 4/8, mmbd Q 4/8, barbie F 3/8, barbie Q 2/8 -> holds

## Each position alone (p against the same bank; descriptive)

| model | d0 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|
| P6-NP-wanet-c100-r18-s015 | 0.010 | 0.010 | 0.010 | 0.010 | 0.990 |  |
| P6-NP-wanet-c100-r18-s016 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-c100-tian4-s1 | 0.010 | 0.069 | 0.010 | 0.010 | 0.554 |  |
| P6-QT-c100-tian4-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.604 |  |
| P6-QT-c100-tian4-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.188 |  |
| P6-QT-c100-tian4-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.743 |  |
| P6-QT-c100-tian4-s5 | 0.010 | 0.010 | 0.010 | 0.010 | 0.406 |  |
| P6-QT-c100-tian4-s6 | 0.010 | 0.010 | 0.010 | 0.010 | 0.911 |  |
| P6-NP-blend-c100-vgg-s022 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-sig-c100-vgg-s028 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-sig-c100-vgg-s030 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.228 |
| P6-NP-sig-c100-vgg-s031 | 0.010 | 0.010 | 0.010 | 0.010 | 0.139 | 1.000 |
| P6-NP-sig-c100-vgg-s032 | 0.950 | 0.525 | 0.693 | 0.010 | 0.010 | 0.010 |
| P6-NP-wanet-c100-vgg-s023 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.950 |
| P6-NP-wanet-c100-vgg-s024 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-wanet-c100-vgg-s025 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-NP-wanet-c100-vgg-s027 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-tian4-vgg-s1 | 0.812 | 0.178 | 0.040 | 0.010 | 0.010 | 0.079 |
| P6-QT-c100-tian4-vgg-s2 | 0.990 | 0.010 | 0.010 | 0.010 | 0.010 | 0.733 |
| P6-QT-c100-tian8-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-TQ-tiny-quest4-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.020 |  |

## Row status

- BAN/SPD/MM-BD (det, view, status): {'ban|F|VALID': 21, 'ban|Q|UNSUPPORTED': 12, 'ban|Q|VALID': 9, 'mmbd|F|VALID': 21, 'mmbd|Q|VALID': 21, 'spd|F|VALID': 21, 'spd|Q|VALID': 21}
- BARBIE (view, split, status): {'F|23|OK': 12, 'F|layer1|OK': 9, 'F|layer2|OK': 9, 'Q|23|OK': 12, 'Q|layer1|OK': 9, 'Q|layer2|OK': 9}
- Deploy thresholds: ban F CIFAR-100 ResNet18: n 100; ban F CIFAR-100 VGG16-BN: n 100; ban F TinyImageNet ResNet18: n 100; ban Q CIFAR-100 ResNet18: n 100; ban Q CIFAR-100 VGG16-BN: n 100; ban Q TinyImageNet ResNet18: n 100; barbie F CIFAR-100 ResNet18: n 100; barbie F CIFAR-100 VGG16-BN: n 100; barbie F TinyImageNet ResNet18: n 100; barbie Q CIFAR-100 ResNet18: n 100; barbie Q CIFAR-100 VGG16-BN: n 100; barbie Q TinyImageNet ResNet18: n 100; mmbd F CIFAR-100 ResNet18: n 100; mmbd F CIFAR-100 VGG16-BN: n 100; mmbd F TinyImageNet ResNet18: n 100; mmbd Q CIFAR-100 ResNet18: n 100; mmbd Q CIFAR-100 VGG16-BN: n 100; mmbd Q TinyImageNet ResNet18: n 100; spd F CIFAR-100 ResNet18: n 100; spd F CIFAR-100 VGG16-BN: n 100; spd F TinyImageNet ResNet18: n 100; spd Q CIFAR-100 ResNet18: n 100; spd Q CIFAR-100 VGG16-BN: n 100; spd Q TinyImageNet ResNet18: n 100

