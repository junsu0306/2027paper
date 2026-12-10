# U0 (exploratory, post hoc): one probe operation at several depths; z against the cell's PlainCE; U = max over depths

Variants: P0 = input only (the pipeline); P0+P2; P0+P1+P2; P0+P1+P2+P3; latent only (P1+P2+P3).

## CIFAR-100 ResNet18 (37 models; P1 rows for 2)

| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |
|---|---|---|---|---|
| P0 input | 17/17 | 13 | 0/10 | {'P0': 17} |
| P0+P2 | 17/17 | 17 | 1/10 | {'P0': 7, 'P2': 10} |
| P0+P1+P2 | n/a (missing depth rows) | | | |
| P0+P1+P2+P3 | n/a (missing depth rows) | | | |
| latent P1+P2+P3 | n/a (missing depth rows) | | | |
| latent P2 | 17/17 | 14 | 1/10 | {'P2': 17} |

## GTSRB ResNet18 (27 models; P1 rows for 27)

| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |
|---|---|---|---|---|
| P0 input | 13/13 | 13 | 0/4 | {'P0': 13} |
| P0+P2 | 13/13 | 13 | 0/4 | {'P0': 13, 'P2': 0} |
| P0+P1+P2 | 13/13 | 13 | 1/4 | {'P0': 13, 'P1': 0, 'P2': 0} |
| P0+P1+P2+P3 | 13/13 | 9 | 1/4 | {'P0': 6, 'P1': 0, 'P2': 0, 'P3': 7} |
| latent P1+P2+P3 | 12/13 | 8 | 1/4 | {'P1': 3, 'P2': 0, 'P3': 9} |
| latent P2 | 12/13 | 9 | 0/4 | {'P2': 12} |

## CIFAR-100 VGG16-BN (21 models; P1 rows for 21)

| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |
|---|---|---|---|---|
| P0 input | 7/7 | 6 | 0/4 | {'P0': 7} |
| P0+P2 | 7/7 | 5 | 1/4 | {'P0': 5, 'P2': 2} |
| P0+P1+P2 | 7/7 | 5 | 2/4 | {'P0': 5, 'P1': 2, 'P2': 0} |
| P0+P1+P2+P3 | 7/7 | 5 | 3/4 | {'P0': 5, 'P1': 2, 'P2': 0, 'P3': 0} |
| latent P1+P2+P3 | 5/7 | 2 | 3/4 | {'P1': 3, 'P2': 1, 'P3': 1} |
| latent P2 | 4/7 | 2 | 1/4 | {'P2': 4} |

## GTSRB VGG16-BN (20 models; P1 rows for 20)

| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |
|---|---|---|---|---|
| P0 input | 6/6 | 6 | 0/4 | {'P0': 6} |
| P0+P2 | 6/6 | 6 | 1/4 | {'P0': 6, 'P2': 0} |
| P0+P1+P2 | 6/6 | 6 | 2/4 | {'P0': 5, 'P1': 1, 'P2': 0} |
| P0+P1+P2+P3 | 6/6 | 6 | 2/4 | {'P0': 3, 'P1': 0, 'P2': 0, 'P3': 3} |
| latent P1+P2+P3 | 4/6 | 4 | 2/4 | {'P1': 0, 'P2': 1, 'P3': 3} |
| latent P2 | 4/6 | 4 | 1/4 | {'P2': 4} |

## TinyImageNet ResNet18 (TN1, 17 models; P2 = layer3 rank pass)

| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |
|---|---|---|---|---|
| P0 input | 5/8 | 2 | 1/4 | {'P0': 5} |
| P0+P2 | 8/8 | 5 | 2/4 | {'P0': 0, 'P2': 8} |
| latent P2 | 8/8 | 5 | 2/4 | {'P2': 8} |

