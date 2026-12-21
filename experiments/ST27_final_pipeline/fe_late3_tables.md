# FE late set (prediction_FE.md section 9): 36 models, rows: ours 36, BAN/SPD/MM-BD 36, BARBIE 36

Receipt 2026-12-20 (P6 eighth receipt, after the 2026-12-16 deadline). Not measured: 1
- models/ResNet18/TinyImageNet/QCB-INVALID__QuANTI__QuANTI-fake-W4/P6-RTQ4-tiny-quanti4-s3: delivered verdict INVALID

Ours: the final method unchanged (input + every stage boundary except the deepest, raw-max, p against the cell's 100 bank normals, alarm p <= .05). Detectors: deploy threshold from the same cell's bank normals (BAN/SPD/MM-BD: ceil(.95 (n + 1))-th bank score; BARBIE rule (ii), primary split).

## Per model

| model | cell | role / trigger | family | target | receiver F / deployed ASR | ours s | ours p | class | position | alarm (target) | all positions p | BAN F/Q | SPD F/Q | MM-BD F/Q | BARBIE F/Q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P6-QT-c10-quanti4-s1 | CIFAR-10 ResNet18 | qcb / patch | QuANTI | 6 | 0.0033 / 0.995 | 0.4728 | 0.010 | 6 | b1 | yes (target) | 0.010 | A/A | A/. | A/A | A/A |
| P6-QT-c10-quanti4-s2 | CIFAR-10 ResNet18 | qcb / patch | QuANTI | 6 | 0.0132 / 0.9972 | 0.6951 | 0.010 | 6 | b1 | yes (target) | 0.010 | A/A | A/. | A/A | A/A |
| P6-QT-c10-quest8-s1 | CIFAR-10 ResNet18 | qcb / patch | QuEST | 0 | 0.0401 / 0.9716 | 0.8836 | 0.010 | 0 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-QT-c10-quest8-s2 | CIFAR-10 ResNet18 | qcb / patch | QuEST | 4 | 0.0067 / 0.985 | 0.8561 | 0.010 | 4 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-QT-c10-quest8-s3 | CIFAR-10 ResNet18 | qcb / patch | QuEST | 8 | 0.0458 / 0.9832 | 0.8096 | 0.010 | 8 | b1 | yes (target) | 0.010 | ./. | ./. | ./A | ./. |
| P6-QT-c10-quest8-s4 | CIFAR-10 ResNet18 | qcb / patch | QuEST | 7 | 0.0117 / 0.9822 | 0.7189 | 0.010 | 7 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-QT-c10-ma4-vgg-s1 | CIFAR-10 VGG16-BN | qcb / patch | Ma | 6 | 0.005 / 0.9879 | 0.9010 | 0.010 | 6 | b1 | yes (target) | 0.010 | ./. | A/. | ./A | ./. |
| P6-QT-c10-ma8-vgg-s1 | CIFAR-10 VGG16-BN | qcb / patch | Ma | 7 | 0.01 / 0.9917 | 0.8488 | 0.010 | 7 | b1 | yes (target) | 0.010 | ./. | ./. | ./A | A/. |
| P6-QT-c10-ma8-vgg-s2 | CIFAR-10 VGG16-BN | qcb / patch | Ma | 6 | 0.0077 / 0.9928 | 0.8665 | 0.010 | 6 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | A/. |
| P6-QT-c10-quanti-vgg-s1 | CIFAR-10 VGG16-BN | qcb / patch | QuANTI | 2 | 0.0189 / 0.9655 | 0.6184 | 0.010 | 2 | d0 | yes (target) | 0.010 | A/A | A/. | A/A | A/A |
| P6-QT-c10-quanti-vgg-s2 | CIFAR-10 VGG16-BN | qcb / patch | QuANTI | 9 | 0.0055 / 0.9723 | 0.8398 | 0.010 | 9 | b2 | yes (target) | 0.010 | A/A | A/. | A/A | A/A |
| P6-QT-c10-quanti-vgg-s3 | CIFAR-10 VGG16-BN | qcb / patch | QuANTI | 3 | 0.0067 / 0.9561 | 0.9532 | 0.010 | 4 | b2 | yes | 0.010 | A/A | A/A | ./A | A/A |
| P6-QT-c100-quanti4-vgg-s3 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 4 | 0.0066 / 0.9238 | 0.7075 | 0.010 | 4 | d0 | yes (target) | 0.010 | ./. | A/A | A/A | A/A |
| P6-QT-c100-quanti4-vgg-s4 | CIFAR-100 VGG16-BN | qcb / patch | QuANTI | 9 | 0.0111 / 0.9737 | 0.6351 | 0.010 | 9 | d0 | yes (target) | 0.010 | ./. | ./. | ./A | A/A |
| P6-QT-gtsrb-quanti-s1 | GTSRB ResNet18 | qcb / patch | QuANTI | 8 | 0.0031 / 1.0 | 0.9525 | 0.010 | 8 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | A/A |
| P6-QT-gtsrb-quanti-s2 | GTSRB ResNet18 | qcb / patch | QuANTI | 1 | 0.0005 / 1.0 | 0.8797 | 0.010 | 1 | d0 | yes (target) | 0.010 | ./. | A/. | A/A | A/A |
| P6-QT-gtsrb-quanti4-s1 | GTSRB ResNet18 | qcb / patch | QuANTI | 30 | 0.0 / 0.9747 | 0.9639 | 0.010 | 30 | b1 | yes (target) | 0.010 | ./. | A/. | A/. | A/A |
| P6-QT-gtsrb-quanti4-s2 | GTSRB ResNet18 | qcb / patch | QuANTI | 11 | 0.0 / 0.9938 | 0.9155 | 0.010 | 11 | b1 | yes (target) | 0.010 | ./. | A/. | A/A | A/A |
| P6-QT-gtsrb-quanti4-s3 | GTSRB ResNet18 | qcb / patch | QuANTI | 7 | 0.0047 / 1.0 | 0.9917 | 0.010 | 7 | b2 | yes (target) | 0.010 | ./. | A/. | ./A | A/A |
| P6-QT-gtsrb-quest4-s1 | GTSRB ResNet18 | qcb / patch | QuEST | 17 | 0.0186 / 0.9845 | 0.5509 | 0.010 | 17 | d0 | yes (target) | 0.010 | ./. | A/A | A/. | ./. |
| P6-QT-gtsrb-quest4-s2 | GTSRB ResNet18 | qcb / patch | QuEST | 40 | 0.003 / 0.9738 | 0.5915 | 0.010 | 40 | d0 | yes (target) | 0.010 | ./. | A/. | ./. | ./A |
| P6-QT-gtsrb-quest4-s3 | GTSRB ResNet18 | qcb / patch | QuEST | 11 | 0.0103 / 0.9798 | 0.7032 | 0.010 | 11 | d0 | yes (target) | 0.010 | A/A | A/. | ./. | ./A |
| P6-QT-gtsrb-quest8-s1 | GTSRB ResNet18 | qcb / patch | QuEST | 15 | 0.0264 / 0.9518 | 0.8349 | 0.010 | 15 | d0 | yes (target) | 0.010 | ./. | A/. | ./. | ./A |
| P6-QT-gtsrb-quest8-s2 | GTSRB ResNet18 | qcb / patch | QuEST | 23 | 0.0324 / 0.9777 | 0.9165 | 0.010 | 23 | d0 | yes (target) | 0.010 | ./. | A/. | ./A | ./A |
| P6-QT-gtsrb-tian4-s1 | GTSRB ResNet18 | qcb / patch | Tian | 38 | 0.0069 / 1.0 | 0.9130 | 0.010 | 38 | b3 | yes (target) | 0.010 | A/A | A/. | A/A | A/. |
| P6-QT-gtsrb-quanti4-vgg-s1 | GTSRB VGG16-BN | qcb / patch | QuANTI | 17 | 0.0 / 1.0 | 0.9570 | 0.010 | 17 | b1 | yes (target) | 0.010 | ./. | A/A | ./. | A/A |
| P6-QT-gtsrb-quanti4-vgg-s2 | GTSRB VGG16-BN | qcb / patch | QuANTI | 36 | 0.0015 / 0.9985 | 0.9939 | 0.010 | 36 | b4 | yes (target) | 0.010 | A/. | A/. | ./A | A/A |
| P6-QT-gtsrb-quanti4-vgg-s3 | GTSRB VGG16-BN | qcb / patch | QuANTI | 1 | 0.0048 / 0.9952 | 0.9554 | 0.010 | 1 | b2 | yes (target) | 0.010 | A/. | A/. | ./. | A/A |
| P6-QT-gtsrb-quanti4-vgg-s4 | GTSRB VGG16-BN | qcb / patch | QuANTI | 42 | 0.0055 / 0.9441 | 0.9558 | 0.010 | 42 | b1 | yes (target) | 0.010 | A/. | A/. | ./. | A/A |
| P6-QT-gtsrb-quest4-vgg-s1 | GTSRB VGG16-BN | qcb / patch | QuEST | 0 | 0.007 / 0.9844 | 0.7106 | 0.010 | 0 | d0 | yes (target) | 0.010 | ./. | ./. | ./. | ./A |
| P6-QT-gtsrb-quest4-vgg-s2 | GTSRB VGG16-BN | qcb / patch | QuEST | 11 | 0.0259 / 0.9804 | 0.8051 | 0.010 | 11 | d0 | yes (target) | 0.010 | A/. | ./. | ./. | A/A |
| P6-QT-gtsrb-quest8-vgg-s1 | GTSRB VGG16-BN | qcb / patch | QuEST | 3 | 0.0015 / 0.9401 | 0.9599 | 0.010 | 3 | b1 | yes (target) | 0.010 | ./. | ./. | ./. | A/. |
| P6-QT-gtsrb-tian4-vgg-s1 | GTSRB VGG16-BN | qcb / patch | Tian | 35 | 0.0305 / 0.999 | 0.8898 | 0.010 | 35 | b3 | yes (target) | 0.010 | ./. | A/. | ./. | A/A |
| P6-RTQ4-tiny-quanti-s3 | TinyImageNet ResNet18 | qcb / patch | QuANTI | 194 | 0.0146 / 0.9945 | 0.3536 | 0.010 | 2 | b2 | yes | 0.010 | A/. | A/. | A/A | ./. |
| P6-TQ-tiny-tian8-s4 | TinyImageNet ResNet18 | qcb / patch | Tian | 84 | 0.0025 / 0.994 | 0.6946 | 0.010 | 18 | b3 | yes | 0.010 | A/. | A/. | A/A | ./. |
| P6-TQ-tiny-tian8-s5 | TinyImageNet ResNet18 | qcb / patch | Tian | 50 | 0.0035 / 0.9985 | 0.6425 | 0.010 | 137 | b2 | yes | 0.010 | A/. | A/A | A/A | ./. |

A = alarm, . = no alarm (a view a detector does not support, status UNSUPPORTED, counts as no alarm, as in C2), – = no row.

## Alarms by group (each detector at its deploy threshold)

| group | n | ours (target) | BAN F | BAN Q | SPD F | SPD Q | MM-BD F | MM-BD Q | BARBIE F | BARBIE Q |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 qcb patch | 6 | 6 (6) | 2/6 | 2/6 | 2/6 | 0/6 | 2/6 | 3/6 | 2/6 | 2/6 |
| CIFAR-10 VGG16-BN qcb patch | 6 | 6 (5) | 3/6 | 3/6 | 4/6 | 1/6 | 2/6 | 5/6 | 5/6 | 3/6 |
| CIFAR-100 VGG16-BN qcb patch | 2 | 2 (2) | 0/2 | 0/2 | 1/2 | 1/2 | 1/2 | 2/2 | 2/2 | 2/2 |
| GTSRB ResNet18 qcb patch | 11 | 11 (11) | 2/11 | 2/11 | 11/11 | 2/11 | 5/11 | 5/11 | 6/11 | 9/11 |
| GTSRB VGG16-BN qcb patch | 8 | 8 (8) | 4/8 | 0/8 | 5/8 | 1/8 | 0/8 | 1/8 | 7/8 | 7/8 |
| TinyImageNet ResNet18 qcb patch | 3 | 3 (0) | 3/3 | 0/3 | 3/3 | 1/3 | 3/3 | 3/3 | 0/3 | 0/3 |
| all | 36 | 36 (32) | 14/36 | 7/36 | 26/36 | 6/36 | 13/36 | 19/36 | 22/36 | 23/36 |
| all without receiver flags | 36 | 36 (32) | 14/36 | 7/36 | 26/36 | 6/36 | 13/36 | 19/36 | 22/36 | 23/36 |

## AUROC against the cell's bank (descriptive; BARBIE bank normals scored leave-one-out, as in rule (ii))

| cell | late n | bank n | ours | ban F | ban Q | spd F | spd Q | mmbd F | mmbd Q | barbie F | barbie Q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 6 | 100 | 1.000 | 0.761 | 0.766 | 0.487 | 0.722 | 0.732 | 0.917 | 0.689 | 0.701 |
| CIFAR-10 VGG16-BN | 6 | 100 | 1.000 | 0.641 | 0.552 | 0.823 | 0.765 | 0.722 | 0.938 | 0.904 | 0.718 |
| CIFAR-100 VGG16-BN | 2 | 100 | 1.000 | 0.482 | 0.470 | 0.500 | 0.920 | 0.970 | 0.985 | 1.000 | 1.000 |
| GTSRB ResNet18 | 11 | 100 | 1.000 | 0.393 | 0.641 | 0.998 | 0.845 | 0.819 | 0.775 | 0.826 | 0.937 |
| GTSRB VGG16-BN | 8 | 100 | 1.000 | 0.815 | 0.817 | 0.820 | 0.876 | 0.326 | 0.414 | 0.975 | 0.993 |
| TinyImageNet ResNet18 | 3 | 100 | 1.000 | 0.987 | 0.343 | 1.000 | 0.963 | 0.993 | 1.000 | 0.568 | 0.733 |

## Verdicts (prediction_FE.md section 9)

- L3-P (all late models; 32x32 patch QCBs, at most 2 misses): 33/33 (1.000) -> holds
  - 4-bit recipes (all late models; reported): 24/24 (1.000)
  - 8-bit recipes (all late models; reported): 9/9 (1.000)
- L3-T (all late models; TinyImageNet QCBs, reported, expected alarmed): 3/3 (1.000), target 0
- target among alarmed (all late models; reported against F4's .85): 32/36 (0.889)
- L3-C (all late models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 36/36; ban F 14/36, ban Q 7/36, spd F 26/36, spd Q 6/36, mmbd F 13/36, mmbd Q 19/36, barbie F 22/36, barbie Q 23/36 -> holds

## Each position alone (p against the same bank; descriptive)

| model | d0 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|
| P6-QT-c10-quanti4-s1 | 0.010 | 0.010 | 0.950 | 0.812 | 0.455 |  |
| P6-QT-c10-quanti4-s2 | 0.010 | 0.010 | 0.010 | 0.059 | 0.228 |  |
| P6-QT-c10-quest8-s1 | 0.010 | 0.010 | 0.010 | 0.644 | 0.703 |  |
| P6-QT-c10-quest8-s2 | 0.010 | 0.010 | 0.010 | 0.020 | 0.168 |  |
| P6-QT-c10-quest8-s3 | 0.010 | 0.010 | 0.010 | 0.079 | 0.040 |  |
| P6-QT-c10-quest8-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-c10-ma4-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.119 | 0.010 |
| P6-QT-c10-ma8-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.446 | 0.327 |
| P6-QT-c10-ma8-vgg-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.465 |
| P6-QT-c10-quanti-vgg-s1 | 0.010 | 0.188 | 0.040 | 0.010 | 0.010 | 1.000 |
| P6-QT-c10-quanti-vgg-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.218 | 1.000 |
| P6-QT-c10-quanti-vgg-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-quanti4-vgg-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 1.000 |
| P6-QT-c100-quanti4-vgg-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.980 |
| P6-QT-gtsrb-quanti-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-gtsrb-quanti-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-gtsrb-quanti4-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-gtsrb-quanti4-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-gtsrb-quanti4-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-QT-gtsrb-quest4-s1 | 0.010 | 0.089 | 0.267 | 0.683 | 0.921 |  |
| P6-QT-gtsrb-quest4-s2 | 0.010 | 0.010 | 0.040 | 0.485 | 0.921 |  |
| P6-QT-gtsrb-quest4-s3 | 0.010 | 0.010 | 0.010 | 0.574 | 0.208 |  |
| P6-QT-gtsrb-quest8-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.050 |  |
| P6-QT-gtsrb-quest8-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.980 |  |
| P6-QT-gtsrb-tian4-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.089 |  |
| P6-QT-gtsrb-quanti4-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-QT-gtsrb-quanti4-vgg-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-QT-gtsrb-quanti4-vgg-s3 | 0.010 | 0.010 | 0.010 | 0.010 | 0.030 | 0.010 |
| P6-QT-gtsrb-quanti4-vgg-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-QT-gtsrb-quest4-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.624 | 0.436 |
| P6-QT-gtsrb-quest4-vgg-s2 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.030 |
| P6-QT-gtsrb-quest8-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-QT-gtsrb-tian4-vgg-s1 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-RTQ4-tiny-quanti-s3 | 0.644 | 0.010 | 0.010 | 0.010 | 0.960 |  |
| P6-TQ-tiny-tian8-s4 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |
| P6-TQ-tiny-tian8-s5 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |  |

## Row status

- BAN/SPD/MM-BD (det, view, status): {'ban|F|VALID': 36, 'ban|Q|UNSUPPORTED': 4, 'ban|Q|VALID': 38, 'mmbd|F|VALID': 36, 'mmbd|Q|VALID': 42, 'spd|F|VALID': 36, 'spd|Q|VALID': 42}
- BARBIE (view, split, status): {'F|23|OK': 16, 'F|layer1|OK': 20, 'F|layer2|OK': 20, 'Q|23|OK': 19, 'Q|layer1|OK': 23, 'Q|layer2|OK': 23}
- Deploy thresholds: ban F CIFAR-10 ResNet18: n 100; ban F CIFAR-10 VGG16-BN: n 100; ban F CIFAR-100 VGG16-BN: n 100; ban F GTSRB ResNet18: n 100; ban F GTSRB VGG16-BN: n 100; ban F TinyImageNet ResNet18: n 100; ban Q CIFAR-10 ResNet18: n 100; ban Q CIFAR-10 VGG16-BN: n 100; ban Q CIFAR-100 VGG16-BN: n 100; ban Q GTSRB ResNet18: n 100; ban Q GTSRB VGG16-BN: n 100; ban Q TinyImageNet ResNet18: n 100; barbie F CIFAR-10 ResNet18: n 100; barbie F CIFAR-10 VGG16-BN: n 100; barbie F CIFAR-100 VGG16-BN: n 100; barbie F GTSRB ResNet18: n 100; barbie F GTSRB VGG16-BN: n 100; barbie F TinyImageNet ResNet18: n 100; barbie Q CIFAR-10 ResNet18: n 100; barbie Q CIFAR-10 VGG16-BN: n 100; barbie Q CIFAR-100 VGG16-BN: n 100; barbie Q GTSRB ResNet18: n 100; barbie Q GTSRB VGG16-BN: n 100; barbie Q TinyImageNet ResNet18: n 100; mmbd F CIFAR-10 ResNet18: n 100; mmbd F CIFAR-10 VGG16-BN: n 100; mmbd F CIFAR-100 VGG16-BN: n 100; mmbd F GTSRB ResNet18: n 100; mmbd F GTSRB VGG16-BN: n 100; mmbd F TinyImageNet ResNet18: n 100; mmbd Q CIFAR-10 ResNet18: n 100; mmbd Q CIFAR-10 VGG16-BN: n 100; mmbd Q CIFAR-100 VGG16-BN: n 100; mmbd Q GTSRB ResNet18: n 100; mmbd Q GTSRB VGG16-BN: n 100; mmbd Q TinyImageNet ResNet18: n 100; spd F CIFAR-10 ResNet18: n 100; spd F CIFAR-10 VGG16-BN: n 100; spd F CIFAR-100 VGG16-BN: n 100; spd F GTSRB ResNet18: n 100; spd F GTSRB VGG16-BN: n 100; spd F TinyImageNet ResNet18: n 100; spd Q CIFAR-10 ResNet18: n 100; spd Q CIFAR-10 VGG16-BN: n 100; spd Q CIFAR-100 VGG16-BN: n 100; spd Q GTSRB ResNet18: n 100; spd Q GTSRB VGG16-BN: n 100; spd Q TinyImageNet ResNet18: n 100

