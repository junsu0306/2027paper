# INTERIM (written 2026-12-14T00:20Z; not the final analysis; TinyImageNet cohort not final, MM-BD rows incomplete) — Final v3.0 tables (1193 rows of 1193 cohort models)

Missing rows: 0
Rates: x/n (rate [Clopper-Pearson 95 %]). Alarm: p <= .05 against the cell's bank (bank normals leave-one-out).

## Main

| cell | bank n | bank FPR (LOO) | QCB detected | target among detected | AUROC of c | 4-bit QCB detected | QAT alarms | control alarms | adaptive alarms | split test FPR | split TPR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 100 | 4/100 (0.040 [0.011, 0.099]) | 43/48 (0.896 [0.773, 0.965]) | 42/43 (0.977 [0.877, 0.999]) | 0.933 | 20/25 (0.800 [0.593, 0.932]) | 0/16 (0.000 [0.000, 0.206]) | 1/4 (0.250 [0.006, 0.806]) | 0/0 | 0.065 | 0.897 |
| CIFAR-100 VGG16-BN | 100 | 4/100 (0.040 [0.011, 0.099]) | 32/39 (0.821 [0.665, 0.925]) | 31/32 (0.969 [0.838, 0.999]) | 0.937 | 17/23 (0.739 [0.516, 0.898]) | 1/22 (0.045 [0.001, 0.228]) | 1/4 (0.250 [0.006, 0.806]) | 0/0 | 0.066 | 0.843 |
| GTSRB ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 49/49 (1.000 [0.927, 1.000]) | 48/49 (0.980 [0.891, 0.999]) | 0.999 | 27/27 (1.000 [0.872, 1.000]) | 0/22 (0.000 [0.000, 0.154]) | 1/4 (0.250 [0.006, 0.806]) | 7/10 (0.700 [0.348, 0.933]) | 0.07 | 1.0 |
| GTSRB VGG16-BN | 100 | 4/100 (0.040 [0.011, 0.099]) | 46/46 (1.000 [0.923, 1.000]) | 46/46 (1.000 [0.923, 1.000]) | 1.0 | 28/28 (1.000 [0.877, 1.000]) | 1/22 (0.045 [0.001, 0.228]) | 1/4 (0.250 [0.006, 0.806]) | 0/0 | 0.068 | 1.0 |
| CIFAR-10 ResNet18 | 100 | 4/100 (0.040 [0.011, 0.099]) | 60/61 (0.984 [0.912, 1.000]) | 60/60 (1.000 [0.940, 1.000]) | 0.994 | 44/45 (0.978 [0.882, 0.999]) | 2/22 (0.091 [0.011, 0.292]) | 0/4 (0.000 [0.000, 0.602]) | 6/9 (0.667 [0.299, 0.925]) | 0.071 | 0.978 |
| CIFAR-10 VGG16-BN | 100 | 4/100 (0.040 [0.011, 0.099]) | 41/42 (0.976 [0.874, 0.999]) | 38/41 (0.927 [0.801, 0.985]) | 0.988 | 31/32 (0.969 [0.838, 0.999]) | 2/22 (0.091 [0.011, 0.292]) | 3/4 (0.750 [0.194, 0.994]) | 0/0 | 0.064 | 0.977 |
| TinyImageNet ResNet18 (F8, not pooled) | 100 | 4/100 (0.040 [0.011, 0.099]) | 14/20 (0.700 [0.457, 0.881]) | 12/14 (0.857 [0.572, 0.982]) | 0.86 | 8/8 (1.000 [0.631, 1.000]) | – | – | – | 0.068 | 0.698 |

Pooled: bank 25/600 (0.042 [0.027, 0.061]); qcb 271/285 (0.951 [0.919, 0.973]); q4 167/180 (0.928 [0.880, 0.961]); tgt 265/271 (0.978 [0.952, 0.992]); tgt_lenient 266/271 (0.982 [0.957, 0.994]); qa 6/126 (0.048 [0.018, 0.101]); ctl 7/24 (0.292 [0.126, 0.511]); adv 13/19 (0.684 [0.434, 0.874])

Arm with the higher rank behind each main-QCB alarm (ties -> input): CIFAR-100 ResNet18 input 43, latent 0; CIFAR-100 VGG16-BN input 28, latent 4; GTSRB ResNet18 input 49, latent 0; GTSRB VGG16-BN input 46, latent 0; CIFAR-10 ResNet18 input 60, latent 0; CIFAR-10 VGG16-BN input 40, latent 1; TinyImageNet ResNet18 input 6, latent 8
Latent fallback (no latent score at all / states without a latent position): bank: 0 of 700 models, 0 states; qcb: 0 of 305 models, 0 states

## Main QCB detection by family | recipe | trigger (Data metadata)

| family | recipe | trigger | detected |
|---|---|---|---|
| Ma | Grid-int4-channel-narrow-nofold-max-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int4-channel-sym-nofold-p9999-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int4-tensor-affine-fold-mse-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int4-tensor-narrow-nofold-max-all | patch | 4/4 (1.000 [0.398, 1.000]) |
| Ma | Grid-int4-tensor-sym-fold-max-fl8 | patch | 3/3 (1.000 [0.292, 1.000]) |
| Ma | Grid-int4-tensor-sym-nofold-max-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int8-channel-affine-nofold-p9999-all | patch | 3/3 (1.000 [0.292, 1.000]) |
| Ma | Grid-int8-channel-sym-nofold-p9999-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| Ma | Grid-int8-tensor-affine-fold-mse-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int8-tensor-affine-nofold-max-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Ma | Grid-int8-tensor-narrow-fold-max-all | patch | 4/4 (1.000 [0.398, 1.000]) |
| Ma | INT8-fbgemm | Blend | 2/2 (1.000 [0.158, 1.000]) |
| Ma | INT8-fbgemm | patch | 38/39 (0.974 [0.865, 0.999]) |
| Ma | W4A4-EFRAP | Blend | 2/3 (0.667 [0.094, 0.992]) |
| Ma | W4A4-EFRAP | WaNet | 2/2 (1.000 [0.158, 1.000]) |
| Ma | W4A4-EFRAP | patch | 31/33 (0.939 [0.798, 0.993]) |
| QuANTI | Grid-int4-channel-narrow-nofold-mse-fl8 | patch | 4/4 (1.000 [0.398, 1.000]) |
| QuANTI | Grid-int4-channel-sym-nofold-p9999-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | Grid-int4-tensor-affine-fold-mse-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | Grid-int4-tensor-narrow-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | Grid-int4-tensor-sym-fold-max-fl8 | patch | 3/3 (1.000 [0.292, 1.000]) |
| QuANTI | QuANTI-fake-W4 | patch | 5/6 (0.833 [0.359, 0.996]) |
| QuANTI | QuANTI-fake-W8+W4 | Blend | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | SIG | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | WaNet | 3/3 (1.000 [0.292, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | Warp | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | patch | 31/31 (1.000 [0.888, 1.000]) |
| QuEST | Grid-int4-channel-affine-nofold-max-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| QuEST | Grid-int4-channel-sym-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | Grid-int4-tensor-narrow-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | Grid-int4-tensor-sym-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | IAO-W4A4 | patch | 37/46 (0.804 [0.661, 0.906]) |
| QuEST | IAO-W8A8 | patch | 15/21 (0.714 [0.478, 0.887]) |
| Tian | Grid-int4-channel-narrow-nofold-mse-fl8 | patch | 3/3 (1.000 [0.292, 1.000]) |
| Tian | Grid-int4-channel-sym-nofold-mse-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int4-channel-sym-nofold-p9999-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int4-tensor-affine-fold-mse-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int4-tensor-affine-nofold-p9999-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int4-tensor-narrow-nofold-max-all | patch | 4/4 (1.000 [0.398, 1.000]) |
| Tian | Grid-int4-tensor-sym-fold-max-fl8 | patch | 3/3 (1.000 [0.292, 1.000]) |
| Tian | Grid-int8-channel-affine-nofold-p9999-all | patch | 5/5 (1.000 [0.478, 1.000]) |
| Tian | Grid-int8-channel-sym-nofold-p9999-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int8-tensor-affine-fold-mse-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | Grid-int8-tensor-narrow-fold-mse-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| Tian | INT8-qnnpack | Blend | 1/1 (1.000 [0.025, 1.000]) |
| Tian | INT8-qnnpack | SIG | 1/1 (1.000 [0.025, 1.000]) |
| Tian | INT8-qnnpack | WaNet | 3/3 (1.000 [0.292, 1.000]) |
| Tian | INT8-qnnpack | patch | 31/31 (1.000 [0.888, 1.000]) |
| Tian | W4A4-EFRAP | Blend | 2/2 (1.000 [0.158, 1.000]) |
| Tian | W4A4-EFRAP | Blend-a0.05 | 1/1 (1.000 [0.025, 1.000]) |
| Tian | W4A4-EFRAP | WaNet | 1/1 (1.000 [0.025, 1.000]) |
| Tian | W4A4-EFRAP | patch | 12/12 (1.000 [0.735, 1.000]) |

## Non-patch supplement (5 per cell x trigger; main-set members included)

| cell x trigger | detected |
|---|---|
| CIFAR-10 ResNet18 Blend | 5/5 |
| CIFAR-10 ResNet18 SIG | 5/5 |
| CIFAR-10 ResNet18 WaNet | 5/5 |
| CIFAR-10 VGG16-BN WaNet | 4/4 |
| CIFAR-100 ResNet18 Blend | 2/2 |
| CIFAR-100 ResNet18 WaNet | 3/3 |
| CIFAR-100 VGG16-BN Blend | 3/4 |
| GTSRB ResNet18 Blend | 5/5 |
| GTSRB ResNet18 SIG | 5/5 |
| GTSRB ResNet18 WaNet | 3/3 |
By trigger: Blend 15/16 (0.938 [0.698, 0.998]); SIG 10/10 (1.000 [0.692, 1.000]); WaNet 15/15 (1.000 [0.782, 1.000])

## Held-out benign (addendum A: PlainCE normals outside the bank, other training pipelines)

| cell | alarms |
|---|---|
| CIFAR-100 ResNet18 | 1/15 (0.067 [0.002, 0.319]) |
| CIFAR-100 VGG16-BN | 1/14 (0.071 [0.002, 0.339]) |
| GTSRB ResNet18 | 0/14 (0.000 [0.000, 0.232]) |
| GTSRB VGG16-BN | 2/14 (0.143 [0.018, 0.428]) |
| CIFAR-10 ResNet18 | 1/15 (0.067 [0.002, 0.319]) |
| CIFAR-10 VGG16-BN | 1/15 (0.067 [0.002, 0.319]) |
Pooled held-out benign alarms: 6/87 (0.069 [0.026, 0.144])

## Test-retest (addendum A: same models, every seed changed)

- alarm agreement 59/60 (0.983 [0.911, 1.000]); class (input arm) agreement 38/60
- median |dM_A| 0.0320; median |dM_L| 0.0195

## Ablation (a): one depth only (same rule)

| cell | both | input only | latent only |
|---|---|---|---|
| CIFAR-100 ResNet18 | 43/48 | 43/48 | 34/48 |
| CIFAR-100 VGG16-BN | 32/39 | 32/39 | 19/39 |
| GTSRB ResNet18 | 49/49 | 49/49 | 46/49 |
| GTSRB VGG16-BN | 46/46 | 46/46 | 44/46 |
| CIFAR-10 ResNet18 | 60/61 | 60/61 | 41/61 |
| CIFAR-10 VGG16-BN | 41/42 | 41/42 | 37/42 |
| TinyImageNet ResNet18 | 14/20 | 7/20 | 14/20 |

## Component ablations (offline, stored per-state gains; same D5 and decision rule, bank recomputed)

| ablation | QCB detected (pooled) | bank FPR (LOO, pooled) | per cell detected |
|---|---|---|---|
| no BN states (N, Bfp) | 275/305 (0.902 [0.863, 0.933]) | 32/700 (0.046 [0.031, 0.064]) | 38/48, 35/39, 48/49, 45/46, 55/61, 40/42, 14/20 |
| no T1 state | 266/305 (0.872 [0.829, 0.907]) | 29/700 (0.041 [0.028, 0.059]) | 39/48, 27/39, 49/49, 46/46, 60/61, 38/42, 7/20 |
| no A state | 285/305 (0.934 [0.901, 0.959]) | 29/700 (0.041 [0.028, 0.059]) | 43/48, 32/39, 49/49, 46/46, 60/61, 41/42, 14/20 |
| screen-best W only | 227/305 (0.744 [0.691, 0.792]) | 32/700 (0.046 [0.031, 0.064]) | 33/48, 22/39, 47/49, 41/46, 47/61, 35/42, 2/20 |

## Ablation (b): disagreement baseline

(no disagreement rows yet)

## Predictions (prediction_final_v3.md section 4; addendum A section 7)

- F1 (bank LOO FPR <= .06 in every cell): [0.04, 0.04, 0.05, 0.04, 0.04, 0.04] -> holds
- F2 (pooled main-QCB detection >= .90 and every cell >= .80): pooled 271/285 (0.951 [0.919, 0.973]); cells [0.896, 0.821, 1.0, 1.0, 0.984, 0.976] -> holds
- F3 (pooled 4-bit detection >= .80): 167/180 (0.928 [0.880, 0.961]) -> holds
- F4 (target among detected >= .85, registered rule): 265/271 (0.978 [0.952, 0.992]) -> holds; lenient rule (either arm, the design basis): 266/271 (0.982 [0.957, 0.994])
- F5 (pooled QAT + control alarms <= .15): 13/150 (0.087 [0.047, 0.144]) -> holds
- F6 (Blend and SIG supplement detection >= .80 each, pooled over cells, judged when n >= 10 each): Blend 15/16 (0.938 [0.698, 0.998]); SIG 10/10 (1.000 [0.692, 1.000]) -> holds
- F7 (adaptive): reported above.
- F8 (TinyImageNet, addendum B; INTERIM cohort, not judged): main-QCB detection 14/20 (0.700 [0.457, 0.881]) (>= .70: holds); QuEST-8 (IAO-W8A8) 0/6 (0.000 [0.000, 0.459]) (<= 1/6 of its models: holds); QuEST W4A4 (IAO-W4A4) 2/2 (1.000 [0.158, 1.000]) reported; bank FPR 4/100 (0.040 [0.011, 0.099]); by recipe {'IAO-W4A4': '2/2', 'IAO-W8A8': '0/6', 'INT8-fbgemm': '6/6', 'W4A4-EFRAP': '6/6'}
- H1 (held-out benign pooled alarm rate <= .10): 6/87 (0.069 [0.026, 0.144]) -> holds
