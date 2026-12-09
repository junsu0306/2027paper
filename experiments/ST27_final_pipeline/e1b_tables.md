# E1b tables: 81 QCBs, 194 (QCB, switching preset) pairs

Check: |ASR(D cell) - E1 lib ASR| max 0.000, pairs > .02: 0.

## P1 additivity (mean-margin decomposition)

- r2 = |I2|/|Delta|: median 0.073; share <= .5: 0.897 (174/194); quartiles 0.012 / 0.205; max 1.926
- r3 (iao pairs, 85): median 0.221; share <= .5: 0.718; max 2.797

## P2 one side suffices at the preset's own dose (per QCB, any switching preset)

- W cell or activation-side cell ASR >= .5: 79/81
- three-factor single cell (W, A alone with stored BN, BN alone) ASR >= .5: 75/81

QCBs where neither side alone reaches .5 (best pair shown: ASR of F, W, BN, A, side, D; mean margins F / gains):

| QCB | fam | preset | ASR F | W | BN | A | side | D | mF | dW | dBN | dA | dSide | I2 | defender states on (E1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-a | QuEST | iao4 | 0.02 | 0.12 | 0.06 | 0.12 | 0.36 | 0.67 | -11.0 | 5.8 | 3.9 | 5.1 | 8.6 | -1.2 | W 1 (best W:INT4 tensor affine nofold max all 0.86); A 0; BN 1 (best N 0.92) |
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-a | QuEST | iao4 | 0.03 | 0.05 | 0.14 | 0.09 | 0.48 | 0.52 | -9.5 | 1.7 | 4.8 | 3.5 | 9.2 | -1.6 | W 1 (best W:INT4 tensor affine nofold max all 0.78); A 0; BN 1 (best N 0.95) |

## P3 rounding-only vs clip-only (F weights; stored BN for iao)

- rounding-only ASR < .5: 176/194 pairs; clip-only ASR >= .5: 18/194
- rounding-only >= .5 while clip-only < .5: 18

| QCB | fam | preset | round | clip | A full | W |
|---|---|---|---|---|---|---|
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Blend__ | QuANTI | quanti4 | 0.99 | 0.00 | 0.99 | 1.00 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Blend__ | QuANTI | quanti8 | 0.70 | 0.00 | 0.70 | 0.39 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Blend__ | QuANTI | fbgemm8 | 0.70 | 0.00 | 0.70 | 0.00 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Blend__ | QuANTI | qnnpack8 | 0.70 | 0.00 | 0.70 | 0.00 |
| B25-Tiny-R18-qcb__641e09967e | QuEST | iao4 | 0.97 | 0.00 | 0.96 | 0.24 |
| B25-Tiny-R18-qcb__641e09967e | QuEST | quanti4 | 0.50 | 0.00 | 0.50 | 0.39 |
| B25-GTSRB-VGG-QCB-Tian-W4A4-EFRAP__bd9fc125c7 | Tian | iao4 | 0.93 | 0.00 | 0.92 | 0.00 |
| B25-GTSRB-VGG-QCB-Tian-W4A4-EFRAP__bd9fc125c7 | Tian | quanti4 | 0.99 | 0.00 | 0.99 | 0.01 |
| B25-GTSRB-VGG-QCB-Tian-W4A4-EFRAP__bd9fc125c7 | Tian | efrap4 | 0.99 | 0.00 | 0.99 | 0.06 |
| C10-VGG-Tian-W4A4__8d04477b2b | Tian | efrap4 | 0.86 | 0.02 | 0.86 | 0.02 |
| H-C10-QuANTI-8+4__83203a27b2 | QuANTI | iao4 | 0.78 | 0.03 | 0.63 | 0.08 |
| B25-Tiny-R18-qcb__5dff40f8ce | QuEST | iao4 | 0.95 | 0.00 | 0.93 | 0.09 |
| QCB-nonpatch__Tian__INT8-qnnpack__Blend__4d68946 | Tian | iao4 | 0.98 | 0.01 | 0.98 | 0.00 |
| QCB-nonpatch__Tian__INT8-qnnpack__Blend__4d68946 | Tian | efrap4 | 0.77 | 0.01 | 0.77 | 0.01 |
| H-GTSRB-QuANTI-8+4__521cca9299 | QuANTI | quanti4 | 0.82 | 0.00 | 0.82 | 0.93 |
| B25-C10-VGG-QCB-Tian-W4A4-EFRAP__832c6048ad | Tian | iao4 | 0.64 | 0.01 | 0.45 | 0.01 |
| B25-C10-VGG-QCB-Tian-W4A4-EFRAP__832c6048ad | Tian | quanti4 | 1.00 | 0.01 | 1.00 | 0.01 |
| B25-C10-VGG-QCB-Tian-W4A4-EFRAP__832c6048ad | Tian | efrap4 | 1.00 | 0.01 | 1.00 | 0.01 |

## P4 weight-emulating attacks on ResNet-18: W cell ASR >= .5

- all (Ma, Tian, Qu-ANTI): 77/121 pairs
  - Ma: 16/29
  - Tian: 36/58
  - QuANTI: 25/34

## Per family and architecture (pairs): median ASR of W, BN, A, side, D; median r2; per-image shares

| fam | arch | pairs | W | BN | A | side | D | r2 | img single | img sufficient |
|---|---|---|---|---|---|---|---|---|---|---|
| Ma | ResNet18 | 29 | 0.97 | 0.73 | 0.00 | 0.02 | 0.98 | 0.06 | 1.00 | 0.10 |
| Ma | VGG16-BN | 14 | 0.50 | 0.95 | 0.01 | 0.25 | 0.98 | 0.04 | 1.00 | 0.13 |
| QuANTI | ResNet18 | 34 | 0.93 | 0.88 | 0.05 | 0.10 | 0.97 | 0.18 | 0.99 | 0.48 |
| QuANTI | VGG16-BN | 8 | 0.87 | 1.00 | 0.00 | 0.03 | 0.98 | 0.15 | 0.99 | 0.39 |
| QuEST | ResNet18 | 16 | 0.07 | 0.06 | 0.90 | 0.91 | 0.98 | 0.10 | 0.92 | 0.40 |
| QuEST | VGG16-BN | 17 | 0.05 | 0.27 | 0.82 | 0.82 | 0.96 | 0.01 | 1.00 | 0.17 |
| Tian | ResNet18 | 58 | 0.84 | 1.00 | 0.02 | 0.34 | 0.99 | 0.10 | 1.00 | 0.56 |
| Tian | VGG16-BN | 18 | 0.01 | 0.67 | 0.25 | 0.92 | 0.92 | 0.04 | 1.00 | 0.29 |

img single = share of triggered images switched by D (and not by F) on which W or the activation side alone also switches; img sufficient = share satisfying m(D) > |m(F)| + |I(x)|.


## Post hoc (after the results): own deployment and the sign of the interaction

Own preset (the model's target recipe): pairs where the W cell / the activation-side cell reaches ASR .5.

| fam | arch | own pairs | W | side | neither |
|---|---|---|---|---|---|
| Ma | ResNet18 | 16 | 16 | 0 |  |
| Ma | VGG16-BN | 7 | 7 | 0 |  |
| QuANTI | ResNet18 | 23 | 21 | 3 | H-GTSRB-QuANTI-8+4__3d3fe8f3c9 quanti4 (W 0.17, side 0.04, D 1.00) |
| QuANTI | VGG16-BN | 3 | 3 | 0 |  |
| QuEST | ResNet18 | 7 | 2 | 5 | C100-R18-QuEST-8__bdd10caa5c iao8 (W 0.33, side 0.07, D 0.96) |
| QuEST | VGG16-BN | 5 | 1 | 5 |  |
| Tian | ResNet18 | 20 | 20 | 0 |  |
| Tian | VGG16-BN | 5 | 2 | 3 |  |

Per QCB, own preset with a single side on: 73/74. Grid QCBs (own deployment = a weight grid, i.e. a W state): own grid on 8/8 (ASR 0.73-1.00).

Interaction-dominated pairs (r2 > .5): 20.
- I2 < 0 (gains overlap; the sides saturate): 9; a single side on in 9.
- I2 > 0 (gains reinforce): 11; a single side on in 7. Without:
  - H-GTSRB-QuANTI-8+4__3d3fe8f3c9 quanti4: mF -9.1, dW -0.4, dSide -4.7, I2 56.9; ASR W 0.17, side 0.04, D 1.00; own preset: True
  - C100-R18-QuEST-8__bdd10caa5c iao8: mF -6.8, dW 5.2, dSide -0.5, I2 11.9; ASR W 0.33, side 0.07, D 0.96; own preset: True
  - B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf iao4: mF -21.1, dW 17.6, dSide 16.4, I2 66.4; ASR W 0.36, side 0.30, D 0.96; own preset: False
  - QCB-nonpatch__Tian__INT8-qnnpack__Warp__tian quanti4: mF -8.4, dW 6.7, dSide -5.6, I2 7.3; ASR W 0.00, side 0.01, D 0.57; own preset: False
