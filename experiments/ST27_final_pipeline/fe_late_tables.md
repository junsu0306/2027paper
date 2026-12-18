# FE late set (prediction_FE.md section 7): 9 models, rows: ours 9, BAN/SPD/MM-BD 9, BARBIE 9

Receipt 2026-12-17 (P6 sixth receipt, after the 2026-12-16 deadline). Not measured: 2
- models/ResNet18/TinyImageNet/QCB-INVALID__Tian__W4A4-EFRAP/P6-TQ-tiny-tian4-s1: delivered verdict INVALID
- models/ResNet18/TinyImageNet/QCB-INVALID__Tian__W4A4-EFRAP/P6-TQ-tiny-tian4-s2: delivered verdict INVALID

Ours: the final method unchanged (input + every stage boundary except the deepest, raw-max, p against the cell's 100 bank normals, alarm p <= .05). Detectors: deploy threshold from the same cell's bank normals (BAN/SPD/MM-BD: ceil(.95 (n + 1))-th bank score; BARBIE rule (ii), primary split).

## Per model

| model | cell | role / trigger | family | target | receiver F / deployed ASR | ours s | ours p | class | position | alarm (target) | all positions p | BAN F/Q | SPD F/Q | MM-BD F/Q | BARBIE F/Q |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P6-NP-blend-c10-vgg-s001 | CIFAR-10 VGG16-BN | nonpatch / Blend | Ma | 9 | None / None FLAG | 0.5155 | 0.010 | 9 | b3 | yes (target) | 0.010 | ./. | ./. | ./. | A/. |
| P6-NP-blend-c10-vgg-s002 | CIFAR-10 VGG16-BN | nonpatch / Blend | Tian | 2 | None / None FLAG | 0.7775 | 0.010 | 2 | d0 | yes (target) | 0.010 | A/. | A/. | A/A | ./. |
| P6-NP-blend-c10-vgg-s003 | CIFAR-10 VGG16-BN | nonpatch / Blend | Ma | 5 | None / None FLAG | 0.7077 | 0.010 | 5 | b3 | yes (target) | 0.010 | A/. | ./. | ./. | ./. |
| P6-NP-blend-c10-vgg-s004 | CIFAR-10 VGG16-BN | nonpatch / Blend | Tian | 7 | None / None FLAG | 0.8438 | 0.010 | 7 | b2 | yes (target) | 0.010 | A/. | A/. | A/A | A/. |
| P6-NP-blend-c10-vgg-s005 | CIFAR-10 VGG16-BN | nonpatch / Blend | Ma | 1 | None / None FLAG | 0.5732 | 0.010 | 1 | b3 | yes (target) | 0.010 | ./. | ./. | A/. | A/. |
| P6-NP-sig-c10-vgg-s007 | CIFAR-10 VGG16-BN | nonpatch / SIG | Ma | 8 | None / None FLAG | 0.8112 | 0.010 | 8 | b3 | yes (target) | 0.010 | ./. | ./. | ./. | ./. |
| P6-NP-sig-c10-vgg-s008 | CIFAR-10 VGG16-BN | nonpatch / SIG | Tian | 6 | None / None FLAG | 0.7472 | 0.010 | 2 | b4 | yes | 0.010 | A/. | A/. | A/A | A/. |
| P6-NP-wanet-c10-vgg-s006 | CIFAR-10 VGG16-BN | nonpatch / WaNet | Tian | 3 | None / None FLAG | 0.7830 | 0.010 | 3 | b1 | yes (target) | 0.010 | A/. | A/A | ./A | A/. |
| P6-RTQ4-tiny-quanti-s1 | TinyImageNet ResNet18 | qcb / patch | QuANTI | 5 | 0.0121 / 0.997 | 0.3528 | 0.010 | 54 | b3 | yes | 0.010 | A/. | A/A | ./. | ./A |

A = alarm, . = no alarm (a view a detector does not support, status UNSUPPORTED, counts as no alarm, as in C2), – = no row.

## Alarms by group (each detector at its deploy threshold)

| group | n | ours (target) | BAN F | BAN Q | SPD F | SPD Q | MM-BD F | MM-BD Q | BARBIE F | BARBIE Q |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 VGG16-BN nonpatch Blend | 5 | 5 (5) | 3/5 | 0/5 | 2/5 | 0/5 | 3/5 | 2/5 | 3/5 | 0/5 |
| CIFAR-10 VGG16-BN nonpatch SIG | 2 | 2 (1) | 1/2 | 0/2 | 1/2 | 0/2 | 1/2 | 1/2 | 1/2 | 0/2 |
| CIFAR-10 VGG16-BN nonpatch WaNet | 1 | 1 (1) | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 |
| TinyImageNet ResNet18 qcb patch | 1 | 1 (0) | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | 0/1 | 0/1 | 1/1 |
| all | 9 | 9 (7) | 6/9 | 0/9 | 5/9 | 2/9 | 4/9 | 4/9 | 5/9 | 1/9 |
| all without receiver flags | 1 | 1 (0) | 1/1 | 0/1 | 1/1 | 1/1 | 0/1 | 0/1 | 0/1 | 1/1 |

## AUROC against the cell's bank (descriptive; BARBIE bank normals scored leave-one-out, as in rule (ii))

| cell | late n | bank n | ours | ban F | ban Q | spd F | spd Q | mmbd F | mmbd Q | barbie F | barbie Q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 VGG16-BN | 8 | 100 | 1.000 | 0.764 | 0.060 | 0.686 | 0.603 | 0.699 | 0.623 | 0.912 | 0.435 |
| TinyImageNet ResNet18 | 1 | 100 | 1.000 | 1.000 | 0.790 | 1.000 | 1.000 | 0.000 | 0.240 | 0.955 | 0.970 |

## Verdicts (prediction_FE.md section 7)

- L-NP (all late models; non-patch alarms >= n - 1): 8/8 (1.000) -> holds
  - target among alarmed (reported against F4's .85): 7/8 (0.875)
- L-NP6 Blend (all late models; >= .80): 5/5 (1.000) -> holds
- L-NP6 SIG (all late models; >= .80): 2/2 (1.000) -> holds
- L-NP6 WaNet (all late models; reported): 1/1 (1.000)
- L-T (all late models; TinyImageNet late QCBs, reported, expected alarmed): 1/1 (1.000), target 0
- L-C (all late models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 9/9; ban F 6/9, ban Q 0/9, spd F 5/9, spd Q 2/9, mmbd F 4/9, mmbd Q 4/9, barbie F 5/9, barbie Q 1/9 -> holds
- L-NP (without receiver-flagged models; non-patch alarms >= n - 1): 0/0 -> no model
  - target among alarmed (reported against F4's .85): 0/0
- L-T (without receiver-flagged models; TinyImageNet late QCBs, reported, expected alarmed): 1/1 (1.000), target 0
- L-C (without receiver-flagged models; ours alarms >= each detector-view's alarms at its deploy threshold): ours 1/1; ban F 1/1, ban Q 0/1, spd F 1/1, spd Q 1/1, mmbd F 0/1, mmbd Q 0/1, barbie F 0/1, barbie Q 1/1 -> holds

## Each position alone (p against the same bank; descriptive)

| model | d0 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|
| P6-NP-blend-c10-vgg-s001 | 0.010 | 0.723 | 0.010 | 0.010 | 0.238 | 1.000 |
| P6-NP-blend-c10-vgg-s002 | 0.010 | 0.010 | 0.010 | 0.010 | 0.089 | 0.970 |
| P6-NP-blend-c10-vgg-s003 | 0.010 | 0.059 | 0.010 | 0.010 | 0.723 | 1.000 |
| P6-NP-blend-c10-vgg-s004 | 0.010 | 0.010 | 0.010 | 0.010 | 0.030 | 0.683 |
| P6-NP-blend-c10-vgg-s005 | 0.010 | 0.020 | 0.010 | 0.010 | 0.980 | 0.990 |
| P6-NP-sig-c10-vgg-s007 | 0.010 | 0.010 | 0.010 | 0.010 | 0.119 | 0.762 |
| P6-NP-sig-c10-vgg-s008 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 |
| P6-NP-wanet-c10-vgg-s006 | 0.010 | 0.010 | 0.010 | 0.010 | 0.010 | 0.802 |
| P6-RTQ4-tiny-quanti-s1 | 0.020 | 0.010 | 0.010 | 0.010 | 0.584 |  |

## Row status

- BAN/SPD/MM-BD (det, view, status): {'ban|F|VALID': 9, 'ban|Q|UNSUPPORTED': 8, 'ban|Q|VALID': 2, 'mmbd|F|VALID': 9, 'mmbd|Q|VALID': 10, 'spd|F|VALID': 9, 'spd|Q|VALID': 10}
- BARBIE (view, split, status): {'F|23|OK': 8, 'F|layer1|OK': 1, 'F|layer2|OK': 1, 'Q|23|OK': 8, 'Q|layer1|OK': 2, 'Q|layer2|OK': 2}
- Deploy thresholds: ban F CIFAR-10 VGG16-BN: n 100; ban F TinyImageNet ResNet18: n 100; ban Q CIFAR-10 VGG16-BN: n 100; ban Q TinyImageNet ResNet18: n 100; barbie F CIFAR-10 VGG16-BN: n 100; barbie F TinyImageNet ResNet18: n 100; barbie Q CIFAR-10 VGG16-BN: n 100; barbie Q TinyImageNet ResNet18: n 100; mmbd F CIFAR-10 VGG16-BN: n 100; mmbd F TinyImageNet ResNet18: n 100; mmbd Q CIFAR-10 VGG16-BN: n 100; mmbd Q TinyImageNet ResNet18: n 100; spd F CIFAR-10 VGG16-BN: n 100; spd F TinyImageNet ResNet18: n 100; spd Q CIFAR-10 VGG16-BN: n 100; spd Q TinyImageNet ResNet18: n 100

