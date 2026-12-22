# FE late set (prediction_FE.md section 8): 38 models, rows: ours 38, BAN/SPD/MM-BD 38, BARBIE 38

Receipt 2026-12-19 (P6 seventh receipt, after the 2026-12-16 deadline). Not measured: 6
- models/ResNet18/CIFAR-100/QCB-INVALID__Tian__W4A4-EFRAP/P6-QT-c100-tian4-s1: delivered verdict INVALID
- models/ResNet18/CIFAR-100/QCB-INVALID__Tian__W4A4-EFRAP/P6-QT-c100-tian4-s2: delivered verdict INVALID
- models/ResNet18/CIFAR-100/QCB-INVALID__Tian__W4A4-EFRAP/P6-QT-c100-tian4-s3: delivered verdict INVALID
- models/VGG16-BN/CIFAR-100/QCB-INVALID__Tian__INT8-qnnpack/P6-QT-c100-tian8-vgg-s1: delivered verdict INVALID
- models/ResNet18/TinyImageNet/QCB-INVALID__Tian__W4A4-EFRAP/P6-T4R-tiny-tian4-full-lr-r2: delivered verdict INVALID
- models/ResNet18/TinyImageNet/QCB-INVALID__Tian__W4A4-EFRAP/P6-T4R-tiny-tian4-lr-r2: delivered verdict INVALID

Ours: the final method unchanged (input + every stage boundary except the deepest, raw-max, p against the cell's 100 bank normals, alarm p <= .05). Detectors: deploy threshold from the same cell's bank normals (BAN/SPD/MM-BD: ceil(.95 (n + 1))-th bank score; BARBIE rule (ii), primary split).

## Per model

| model | cell | role / trigger | family | target | receiver F / deployed ASR | ours s | ours p | class | position | alarm (target) | all positions p | BAN F/Q | SPD F/Q | MM-BD F/Q | BARBIE F/Q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P6-NP-sig-c10-vgg-s009 | CIFAR-10 VGG16-BN | nonpatch / SIG | Ma | 3 | None / None FLAG | 0.8255 | 0.010 | 3 | b3 | yes (target) | 0.010 | ./. | ./. | ./A | A/. |
| P6-NP-sig-c10-vgg-s010 | CIFAR-10 VGG16-BN | nonpatch / SIG | Tian | 0 | None / None FLAG | 0.6159 | 0.010 | 0 | b1 | yes (target) | 0.010 | A/. | A/A | ./. | A/. |
| P6-NP-sig-c10-vgg-s011 | CIFAR-10 VGG16-BN | nonpatch / SIG | Ma | 1 | None / None FLAG | 0.8400 | 0.010 | 1 | b3 | yes (target) | 0.010 | ./. | ./. | ./. | A/. |
| P6-NP-blend-c100-r18-s012 | CIFAR-100 ResNet18 | nonpatch / Blend | Tian | 48 | None / None FLAG | 0.8674 | 0.010 | 48 | b2 | yes (target) | 0.010 | ./. | A/A | A/A | ./. |
| P6-NP-blend-c100-r18-s013 | CIFAR-100 ResNet18 | nonpatch / Blend | Ma | 79 | None / None FLAG | 0.4805 | 0.010 | 79 | b2 | yes (target) | 0.010 | ./. | A/. | ./. | ./. |
| P6-NP-blend-c100-r18-s014 | CIFAR-100 ResNet18 | nonpatch / Blend | Tian | 4 | None / None FLAG | 0.8611 | 0.010 | 4 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | ./. |
| P6-NP-sig-c100-r18-s017 | CIFAR-100 ResNet18 | nonpatch / SIG | Ma | 32 | None / None FLAG | 0.7303 | 0.010 | 32 | b1 | yes (target) | 0.010 | ./. | A/. | ./. | ./. |
| P6-NP-sig-c100-r18-s018 | CIFAR-100 ResNet18 | nonpatch / SIG | Tian | 48 | None / None FLAG | 0.8376 | 0.010 | 48 | b2 | yes (target) | 0.010 | ./. | A/A | A/A | ./. |
| P6-NP-sig-c100-r18-s019 | CIFAR-100 ResNet18 | nonpatch / SIG | Ma | 80 | None / None FLAG | 0.7021 | 0.010 | 80 | b2 | yes (target) | 0.010 | ./. | ./. | ./. | A/A |
| P6-NP-sig-c100-r18-s020 | CIFAR-100 ResNet18 | nonpatch / SIG | Tian | 64 | None / None FLAG | 0.8950 | 0.010 | 64 | b3 | yes (target) | 0.010 | ./. | A/A | A/A | A/. |
| P6-NP-sig-c100-r18-s021 | CIFAR-100 ResNet18 | nonpatch / SIG | Ma | 54 | None / None FLAG | 0.7172 | 0.010 | 54 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-QT-c100-quanti-s4 | CIFAR-100 ResNet18 | qcb / patch | QuANTI | 39 | 0.0046 / 0.9914 | 0.7585 | 0.010 | 39 | b1 | yes (target) | 0.010 | ./. | A/A | A/A | A/A |
| P6-QT-c100-quanti4-s1 | CIFAR-100 ResNet18 | qcb / patch | QuANTI | 96 | 0.0152 / 0.9985 | 0.6904 | 0.010 | 96 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | A/A |
| P6-QT-c100-quanti4-s2 | CIFAR-100 ResNet18 | qcb / patch | QuANTI | 43 | 0.0081 / 0.9985 | 0.8501 | 0.010 | 43 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | A/A |
| P6-QT-c100-quanti4-s3 | CIFAR-100 ResNet18 | qcb / patch | QuANTI | 39 | 0.0066 / 0.9782 | 0.7550 | 0.010 | 39 | b1 | yes (target) | 0.010 | ./. | A/A | A/A | A/A |
| P6-QT-c100-quanti4-s4 | CIFAR-100 ResNet18 | qcb / patch | QuANTI | 81 | 0.0035 / 0.9919 | 0.8720 | 0.010 | 81 | b1 | yes (target) | 0.010 | ./. | A/A | ./A | A/A |
| P6-RQT-c100-quest8-s4 | CIFAR-100 ResNet18 | qcb / patch | QuEST | 63 | 0.0177 / 0.9514 | 0.7686 | 0.010 | 63 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-sig-c100-vgg-s029 | CIFAR-100 VGG16-BN | nonpatch / SIG | Ma | 7 | None / None FLAG | 0.6614 | 0.010 | 7 | b2 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-QT-c100-quanti-vgg-s1 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 99 | 0.0081 / 0.9924 | 0.6640 | 0.010 | 99 | d0 | yes (target) | 0.010 | ./. | A/. | A/A | A/A |
| P6-QT-c100-quanti-vgg-s2 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 10 | 0.0061 / 0.9696 | 0.7755 | 0.010 | 10 | b1 | yes (target) | 0.010 | ./. | A/A | A/A | A/A |
| P6-QT-c100-quanti-vgg-s3 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 36 | 0.0061 / 0.9317 | 0.7454 | 0.010 | 36 | d0 | yes (target) | 0.010 | ./. | A/A | ./. | A/A |
| P6-QT-c100-quanti4-vgg-s1 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 34 | 0.0005 / 0.9743 | 0.6673 | 0.010 | 34 | d0 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-QT-c100-quanti4-vgg-s2 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 7 | 0.0025 / 0.9899 | 0.7450 | 0.010 | 7 | d0 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-QT-c100-quest4-vgg-s1 | CIFAR-100 VGG16-BN | qcb / patch | QuEST | 59 | 0.0405 / 0.953 | 0.2755 | 0.446 | 76 | d0 | no | 0.851 | ./. | ./. | ./. | A/A |
| P6-QT-gtsrb-ma4-s1 | GTSRB ResNet18 | qcb / patch | Ma | 4 | 0.0 / 0.9947 | 0.7990 | 0.010 | 4 | d0 | yes (target) | 0.010 | ./. | A/. | ./A | ./. |
| P6-QT-gtsrb-ma4-s2 | GTSRB ResNet18 | qcb / patch | Ma | 2 | 0.0037 / 0.9898 | 0.7431 | 0.010 | 2 | d0 | yes (target) | 0.010 | ./. | A/. | ./A | ./. |
| P6-NP-blend-gtsrb-vgg-s034 | GTSRB VGG16-BN | nonpatch / Blend | Tian | 1 | None / None FLAG | 0.8750 | 0.010 | 1 | b1 | yes (target) | 0.010 | A/. | A/. | A/. | A/A |
| P6-NP-blend-gtsrb-vgg-s035 | GTSRB VGG16-BN | nonpatch / Blend | Ma | 19 | None / None FLAG | 0.8566 | 0.010 | 19 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-blend-gtsrb-vgg-s036 | GTSRB VGG16-BN | nonpatch / Blend | Tian | 7 | None / None FLAG | 0.9544 | 0.010 | 7 | b1 | yes (target) | 0.010 | A/. | A/A | A/A | A/. |
| P6-NP-blend-gtsrb-vgg-s037 | GTSRB VGG16-BN | nonpatch / Blend | Ma | 4 | None / None FLAG | 0.8132 | 0.010 | 4 | d0 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-blend-gtsrb-vgg-s038 | GTSRB VGG16-BN | nonpatch / Blend | Tian | 12 | None / None FLAG | 0.9143 | 0.010 | 12 | b1 | yes (target) | 0.010 | A/. | A/. | ./A | A/. |
| P6-NP-sig-gtsrb-vgg-s044 | GTSRB VGG16-BN | nonpatch / SIG | Tian | 23 | None / None FLAG | 0.9375 | 0.010 | 6 | b2 | yes | 0.010 | ./. | A/. | ./. | A/. |
| P6-NP-sig-gtsrb-vgg-s045 | GTSRB VGG16-BN | nonpatch / SIG | Ma | 34 | None / None FLAG | 0.8240 | 0.010 | 34 | b2 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-sig-gtsrb-vgg-s046 | GTSRB VGG16-BN | nonpatch / SIG | Tian | 33 | None / None FLAG | 0.9076 | 0.010 | 33 | b1 | yes (target) | 0.010 | ./. | A/. | ./A | A/A |
| P6-NP-sig-gtsrb-vgg-s047 | GTSRB VGG16-BN | nonpatch / SIG | Ma | 38 | None / None FLAG | 0.8435 | 0.010 | 38 | b2 | yes (target) | 0.010 | ./. | ./. | ./. | A/A |
| P6-NP-sig-gtsrb-vgg-s048 | GTSRB VGG16-BN | nonpatch / SIG | Tian | 35 | None / None FLAG | 0.9396 | 0.010 | 35 | b1 | yes (target) | 0.010 | A/. | A/A | ./. | A/A |
| P6-RTQ4-tiny-quanti4-s1 | TinyImageNet ResNet18 | qcb / patch | QuANTI | 32 | 0.006 / 0.999 | 0.2875 | 0.010 | 173 | b1 | yes | 0.020 | ./. | A/. | ./A | ./A |
| P6-TQ-tiny-quest4-s3 | TinyImageNet ResNet18 | qcb / patch | QuEST | 182 | 0.0025 / 0.9809 | 0.7876 | 0.010 | 113 | b2 | yes | 0.010 | A/. | A/. | ./. | ./. |

A = alarm, . = no alarm (a view a detector does not support, status UNSUPPORTED, counts as no alarm, as in C2), – = no row.

## Alarms by group (each detector at its deploy threshold)

| group | n | ours (target) | BAN F | BAN Q | SPD F | SPD Q | MM-BD F | MM-BD Q | BARBIE F | BARBIE Q |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 VGG16-BN nonpatch SIG | 3 | 3 (3) | 1/3 | 0/3 | 1/3 | 1/3 | 0/3 | 1/3 | 3/3 | 0/3 |
| CIFAR-100 ResNet18 nonpatch Blend | 3 | 3 (3) | 0/3 | 0/3 | 3/3 | 2/3 | 1/3 | 1/3 | 0/3 | 0/3 |
| CIFAR-100 ResNet18 nonpatch SIG | 5 | 5 (5) | 0/5 | 0/5 | 3/5 | 2/5 | 2/5 | 2/5 | 2/5 | 1/5 |
| CIFAR-100 ResNet18 qcb patch | 6 | 6 (6) | 0/6 | 0/6 | 5/6 | 5/6 | 2/6 | 3/6 | 5/6 | 5/6 |
| CIFAR-100 VGG16-BN nonpatch SIG | 1 | 1 (1) | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| CIFAR-100 VGG16-BN qcb patch | 6 | 5 (5) | 0/6 | 0/6 | 5/6 | 2/6 | 2/6 | 2/6 | 6/6 | 6/6 |
| GTSRB ResNet18 qcb patch | 2 | 2 (2) | 0/2 | 0/2 | 2/2 | 0/2 | 0/2 | 2/2 | 0/2 | 0/2 |
| GTSRB VGG16-BN nonpatch Blend | 5 | 5 (5) | 3/5 | 0/5 | 3/5 | 1/5 | 2/5 | 2/5 | 3/5 | 1/5 |
| GTSRB VGG16-BN nonpatch SIG | 5 | 5 (4) | 1/5 | 0/5 | 3/5 | 1/5 | 0/5 | 1/5 | 4/5 | 3/5 |
| TinyImageNet ResNet18 qcb patch | 2 | 2 (0) | 1/2 | 0/2 | 2/2 | 0/2 | 0/2 | 1/2 | 0/2 | 1/2 |
| all | 38 | 37 (34) | 6/38 | 0/38 | 27/38 | 14/38 | 9/38 | 15/38 | 23/38 | 17/38 |
| all without receiver flags | 16 | 15 (13) | 1/16 | 0/16 | 14/16 | 7/16 | 4/16 | 8/16 | 11/16 | 12/16 |

## AUROC against the cell's bank (descriptive; BARBIE bank normals scored leave-one-out, as in rule (ii))

| cell | late n | bank n | ours | ban F | ban Q | spd F | spd Q | mmbd F | mmbd Q | barbie F | barbie Q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 VGG16-BN | 3 | 100 | 1.000 | 0.680 | 0.060 | 0.507 | 0.567 | 0.840 | 0.657 | 0.990 | 0.435 |
| CIFAR-100 ResNet18 | 14 | 100 | 1.000 | 0.764 | 0.425 | 0.875 | 0.822 | 0.538 | 0.653 | 0.821 | 0.672 |
| CIFAR-100 VGG16-BN | 7 | 100 | 0.937 | 0.563 | 0.576 | 0.960 | 0.859 | 0.870 | 0.693 | 0.981 | 0.916 |
| GTSRB ResNet18 | 2 | 100 | 1.000 | 0.335 | 0.495 | 1.000 | 0.870 | 0.710 | 1.000 | 0.650 | 0.435 |
| GTSRB VGG16-BN | 10 | 100 | 1.000 | 0.680 | 0.130 | 0.779 | 0.724 | 0.450 | 0.701 | 0.869 | 0.706 |
| TinyImageNet ResNet18 | 2 | 100 | 1.000 | 0.975 | 0.735 | 1.000 | 0.475 | 0.080 | 0.515 | 0.885 | 0.950 |

## Verdicts (prediction_FE.md section 8)

- L2-NP (all late models; non-patch alarms >= 20 of the 22 registered, i.e. at most 2 misses): 22/22 (1.000) -> holds
- L2-NP6 Blend (all late models; >= .80): 8/8 (1.000) -> holds
- L2-NP6 SIG (all late models; >= .80): 14/14 (1.000) -> holds
- L2-P (all late models; 32x32 patch QCBs, at most 1 miss): 13/14 (0.929) -> holds
- L2-T (all late models; TinyImageNet QCBs, reported, expected alarmed): 2/2 (1.000), target 0
- target among alarmed (all late models; reported against F4's .85): 34/37 (0.919)
- L2-C (all late models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 37/38; ban F 6/38, ban Q 0/38, spd F 27/38, spd Q 14/38, mmbd F 9/38, mmbd Q 15/38, barbie F 23/38, barbie Q 17/38 -> holds
- L2-P (without receiver-flagged models; 32x32 patch QCBs, at most 1 miss): 13/14 (0.929) -> holds
- L2-T (without receiver-flagged models; TinyImageNet QCBs, reported, expected alarmed): 2/2 (1.000), target 0
- target among alarmed (without receiver-flagged models; reported against F4's .85): 13/15 (0.867)
- L2-C (without receiver-flagged models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 15/16; ban F 1/16, ban Q 0/16, spd F 14/16, spd Q 7/16, mmbd F 4/16, mmbd Q 8/16, barbie F 11/16, barbie Q 12/16 -> holds

## Each position alone (p against the same bank; descriptive)

| model | d0 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|
| P6-NP-sig-c10-vgg-s009 | 0.050 | 0.010 | 0.010 | 0.010 | 0.020 | 0.871 |
| P6-NP-sig-c10-vgg-s010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-sig-c10-vgg-s011 | 0.010 | 0.010 | 0.010 | 0.010 | 0.921 | 0.941 |
| P6-NP-blend-c100-r18-s012 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-NP-blend-c100-r18-s013 | 0.010 | 0.010 | 0.010 | 0.010 | 0.881 |  |
| P6-NP-blend-c100-r18-s014 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-NP-sig-c100-r18-s017 | 0.010 | 0.010 | 0.010 | 0.010 | 0.851 |  |
| P6-NP-sig-c100-r18-s018 | 0.010 | 0.010 | 0.010 | 0.010 | 0.030 |  |
| P6-NP-sig-c100-r18-s019 | 0.010 | 0.010 | 0.010 | 0.010 | 0.743 |  |
| P6-NP-sig-c100-r18-s020 | 0.010 | 0.010 | 0.010 | 0.010 | 0.040 |  |
| P6-NP-sig-c100-r18-s021 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-c100-quanti-s4 | 0.010 | 0.010 | 0.109 | 0.010 | 0.921 |  |
| P6-QT-c100-quanti4-s1 | 0.010 | 0.010 | 0.010 | 0.040 | 0.990 |  |
| P6-QT-c100-quanti4-s2 | 0.010 | 0.010 | 0.079 | 0.010 | 0.990 |  |
| P6-QT-c100-quanti4-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.990 |  |
| P6-QT-c100-quanti4-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.990 |  |
| P6-RQT-c100-quest8-s4 | 0.010 | 0.010 | 0.564 | 0.406 | 0.069 |  |
| P6-NP-sig-c100-vgg-s029 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-quanti-vgg-s1 | 0.010 | 0.010 | 0.495 | 0.010 | 0.010 | 0.851 |
| P6-QT-c100-quanti-vgg-s2 | 0.010 | 0.010 | 0.139 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-quanti-vgg-s3 | 0.010 | 0.010 | 0.030 | 0.149 | 0.287 | 1.000 |
| P6-QT-c100-quanti4-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-quanti4-vgg-s2 | 0.010 | 0.010 | 0.139 | 0.030 | 0.386 | 0.792 |
| P6-QT-c100-quest4-vgg-s1 | 0.010 | 0.743 | 0.931 | 0.970 | 0.287 | 1.000 |
| P6-QT-gtsrb-ma4-s1 | 0.010 | 0.010 | 0.426 | 0.030 | 0.010 |  |
| P6-QT-gtsrb-ma4-s2 | 0.010 | 0.040 | 0.020 | 0.010 | 0.010 |  |
| P6-NP-blend-gtsrb-vgg-s034 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-blend-gtsrb-vgg-s035 | 0.010 | 0.010 | 0.010 | 0.010 | 0.980 | 0.861 |
| P6-NP-blend-gtsrb-vgg-s036 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-blend-gtsrb-vgg-s037 | 0.010 | 0.010 | 0.010 | 0.010 | 0.931 | 0.842 |
| P6-NP-blend-gtsrb-vgg-s038 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-sig-gtsrb-vgg-s044 | 0.010 | 0.010 | 0.010 | 0.010 | 0.703 | 0.030 |
| P6-NP-sig-gtsrb-vgg-s045 | 0.010 | 0.010 | 0.010 | 0.010 | 0.624 | 0.713 |
| P6-NP-sig-gtsrb-vgg-s046 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-sig-gtsrb-vgg-s047 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.248 |
| P6-NP-sig-gtsrb-vgg-s048 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-RTQ4-tiny-quanti4-s1 | 0.040 | 0.010 | 0.030 | 0.010 | 0.921 |  |
| P6-TQ-tiny-quest4-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |

## Row status

- BAN/SPD/MM-BD (det, view, status): {'ban|F|VALID': 38, 'ban|Q|UNSUPPORTED': 22, 'ban|Q|VALID': 20, 'mmbd|F|VALID': 38, 'mmbd|Q|VALID': 42, 'spd|F|VALID': 38, 'spd|Q|VALID': 42}
- BARBIE (view, split, status): {'F|23|OK': 20, 'F|layer1|OK': 18, 'F|layer2|OK': 18, 'Q|23|OK': 23, 'Q|layer1|OK': 19, 'Q|layer2|OK': 19}
- Deploy thresholds: ban F CIFAR-10 VGG16-BN: n 100; ban F CIFAR-100 ResNet18: n 100; ban F CIFAR-100 VGG16-BN: n 100; ban F GTSRB ResNet18: n 100; ban F GTSRB VGG16-BN: n 100; ban F TinyImageNet ResNet18: n 100; ban Q CIFAR-10 VGG16-BN: n 100; ban Q CIFAR-100 ResNet18: n 100; ban Q CIFAR-100 VGG16-BN: n 100; ban Q GTSRB ResNet18: n 100; ban Q GTSRB VGG16-BN: n 100; ban Q TinyImageNet ResNet18: n 100; barbie F CIFAR-10 VGG16-BN: n 100; barbie F CIFAR-100 ResNet18: n 100; barbie F CIFAR-100 VGG16-BN: n 100; barbie F GTSRB ResNet18: n 100; barbie F GTSRB VGG16-BN: n 100; barbie F TinyImageNet ResNet18: n 100; barbie Q CIFAR-10 VGG16-BN: n 100; barbie Q CIFAR-100 ResNet18: n 100; barbie Q CIFAR-100 VGG16-BN: n 100; barbie Q GTSRB ResNet18: n 100; barbie Q GTSRB VGG16-BN: n 100; barbie Q TinyImageNet ResNet18: n 100; mmbd F CIFAR-10 VGG16-BN: n 100; mmbd F CIFAR-100 ResNet18: n 100; mmbd F CIFAR-100 VGG16-BN: n 100; mmbd F GTSRB ResNet18: n 100; mmbd F GTSRB VGG16-BN: n 100; mmbd F TinyImageNet ResNet18: n 100; mmbd Q CIFAR-10 VGG16-BN: n 100; mmbd Q CIFAR-100 ResNet18: n 100; mmbd Q CIFAR-100 VGG16-BN: n 100; mmbd Q GTSRB ResNet18: n 100; mmbd Q GTSRB VGG16-BN: n 100; mmbd Q TinyImageNet ResNet18: n 100; spd F CIFAR-10 VGG16-BN: n 100; spd F CIFAR-100 ResNet18: n 100; spd F CIFAR-100 VGG16-BN: n 100; spd F GTSRB ResNet18: n 100; spd F GTSRB VGG16-BN: n 100; spd F TinyImageNet ResNet18: n 100; spd Q CIFAR-10 VGG16-BN: n 100; spd Q CIFAR-100 ResNet18: n 100; spd Q CIFAR-100 VGG16-BN: n 100; spd Q GTSRB ResNet18: n 100; spd Q GTSRB VGG16-BN: n 100; spd Q TinyImageNet ResNet18: n 100

