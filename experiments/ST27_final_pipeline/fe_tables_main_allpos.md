# Final v3.0 tables (1195 rows of 1195 cohort models)

Missing rows: 0
Rates: x/n (rate [Clopper-Pearson 95 %]). Alarm: p <= .05 against the cell's bank (bank normals leave-one-out).

## Main

| cell | bank n | bank FPR (LOO) | QCB detected | target among detected | AUROC of c | 4-bit QCB detected | QAT alarms | control alarms | adaptive alarms | split test FPR | split TPR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 48/48 (1.000 [0.926, 1.000]) | 43/48 (0.896 [0.773, 0.965]) | 1.0 | 25/25 (1.000 [0.863, 1.000]) | 1/16 (0.062 [0.002, 0.302]) | 3/4 (0.750 [0.194, 0.994]) | 0/0 | 0.067 | 1.0 |
| CIFAR-100 VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 32/39 (0.821 [0.665, 0.925]) | 29/32 (0.906 [0.750, 0.980]) | 0.943 | 17/23 (0.739 [0.516, 0.898]) | 2/22 (0.091 [0.011, 0.292]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.067 | 0.825 |
| GTSRB ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 49/49 (1.000 [0.927, 1.000]) | 46/49 (0.939 [0.831, 0.987]) | 1.0 | 27/27 (1.000 [0.872, 1.000]) | 1/22 (0.045 [0.001, 0.228]) | 1/4 (0.250 [0.006, 0.806]) | 9/10 (0.900 [0.555, 0.997]) | 0.063 | 1.0 |
| GTSRB VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 46/46 (1.000 [0.923, 1.000]) | 45/46 (0.978 [0.885, 0.999]) | 1.0 | 28/28 (1.000 [0.877, 1.000]) | 0/22 (0.000 [0.000, 0.154]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.063 | 1.0 |
| CIFAR-10 ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 60/61 (0.984 [0.912, 1.000]) | 59/60 (0.983 [0.911, 1.000]) | 0.988 | 44/45 (0.978 [0.882, 0.999]) | 2/22 (0.091 [0.011, 0.292]) | 1/4 (0.250 [0.006, 0.806]) | 6/9 (0.667 [0.299, 0.925]) | 0.064 | 0.983 |
| CIFAR-10 VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 42/42 (1.000 [0.916, 1.000]) | 39/42 (0.929 [0.805, 0.985]) | 1.0 | 32/32 (1.000 [0.891, 1.000]) | 0/22 (0.000 [0.000, 0.154]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.067 | 1.0 |
| TinyImageNet ResNet18 (F8, not pooled) | 100 | 5/100 (0.050 [0.016, 0.113]) | 20/22 (0.909 [0.708, 0.989]) | 17/20 (0.850 [0.621, 0.968]) | 0.988 | 8/8 (1.000 [0.631, 1.000]) | – | – | – | 0.065 | 0.933 |

Pooled: bank 30/600 (0.050 [0.034, 0.071]); qcb 277/285 (0.972 [0.945, 0.988]); q4 173/180 (0.961 [0.922, 0.984]); tgt 261/277 (0.942 [0.908, 0.967]); tgt_lenient 261/277 (0.942 [0.908, 0.967]); qa 6/126 (0.048 [0.018, 0.101]); ctl 11/24 (0.458 [0.256, 0.672]); adv 15/19 (0.789 [0.544, 0.939])

Arm with the higher rank behind each main-QCB alarm (ties -> input): CIFAR-100 ResNet18 input 48, latent 0; CIFAR-100 VGG16-BN input 32, latent 0; GTSRB ResNet18 input 49, latent 0; GTSRB VGG16-BN input 46, latent 0; CIFAR-10 ResNet18 input 60, latent 0; CIFAR-10 VGG16-BN input 42, latent 0; TinyImageNet ResNet18 input 20, latent 0
Latent fallback (no latent score at all / states without a latent position): bank: 700 of 700 models, 0 states; qcb: 307 of 307 models, 0 states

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
| Ma | INT8-fbgemm | patch | 39/39 (1.000 [0.910, 1.000]) |
| Ma | W4A4-EFRAP | Blend | 3/3 (1.000 [0.292, 1.000]) |
| Ma | W4A4-EFRAP | WaNet | 2/2 (1.000 [0.158, 1.000]) |
| Ma | W4A4-EFRAP | patch | 32/33 (0.970 [0.842, 0.999]) |
| QuANTI | Grid-int4-channel-narrow-nofold-mse-fl8 | patch | 4/4 (1.000 [0.398, 1.000]) |
| QuANTI | Grid-int4-channel-sym-nofold-p9999-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | Grid-int4-tensor-affine-fold-mse-fl8 | patch | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | Grid-int4-tensor-narrow-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | Grid-int4-tensor-sym-fold-max-fl8 | patch | 3/3 (1.000 [0.292, 1.000]) |
| QuANTI | QuANTI-fake-W4 | patch | 6/6 (1.000 [0.541, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | Blend | 2/2 (1.000 [0.158, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | SIG | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | WaNet | 3/3 (1.000 [0.292, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | Warp | 1/1 (1.000 [0.025, 1.000]) |
| QuANTI | QuANTI-fake-W8+W4 | patch | 31/31 (1.000 [0.888, 1.000]) |
| QuEST | Grid-int4-channel-affine-nofold-max-all | patch | 1/1 (1.000 [0.025, 1.000]) |
| QuEST | Grid-int4-channel-sym-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | Grid-int4-tensor-narrow-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | Grid-int4-tensor-sym-nofold-max-all | patch | 2/2 (1.000 [0.158, 1.000]) |
| QuEST | IAO-W4A4 | patch | 40/46 (0.870 [0.737, 0.951]) |
| QuEST | IAO-W8A8 | patch | 18/21 (0.857 [0.637, 0.970]) |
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
| Tian | INT8-qnnpack | patch | 33/33 (1.000 [0.894, 1.000]) |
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
| CIFAR-100 VGG16-BN Blend | 4/4 |
| GTSRB ResNet18 Blend | 5/5 |
| GTSRB ResNet18 SIG | 5/5 |
| GTSRB ResNet18 WaNet | 3/3 |
By trigger: Blend 16/16 (1.000 [0.794, 1.000]); SIG 10/10 (1.000 [0.692, 1.000]); WaNet 15/15 (1.000 [0.782, 1.000])

## Held-out benign (addendum A: PlainCE normals outside the bank, other training pipelines)

| cell | alarms |
|---|---|
| CIFAR-100 ResNet18 | 2/15 (0.133 [0.017, 0.405]) |
| CIFAR-100 VGG16-BN | 2/14 (0.143 [0.018, 0.428]) |
| GTSRB ResNet18 | 1/14 (0.071 [0.002, 0.339]) |
| GTSRB VGG16-BN | 1/14 (0.071 [0.002, 0.339]) |
| CIFAR-10 ResNet18 | 4/15 (0.267 [0.078, 0.551]) |
| CIFAR-10 VGG16-BN | 0/15 (0.000 [0.000, 0.218]) |
Pooled held-out benign alarms: 10/87 (0.115 [0.057, 0.201])

## Test-retest (addendum A: same models, every seed changed)

(no retest rows yet)

## Ablation (a): one depth only (same rule)

| cell | both | input only | latent only |
|---|---|---|---|
| CIFAR-100 ResNet18 | 48/48 | 48/48 | 48/48 |
| CIFAR-100 VGG16-BN | 32/39 | 32/39 | 32/39 |
| GTSRB ResNet18 | 49/49 | 49/49 | 49/49 |
| GTSRB VGG16-BN | 46/46 | 46/46 | 46/46 |
| CIFAR-10 ResNet18 | 60/61 | 60/61 | 60/61 |
| CIFAR-10 VGG16-BN | 42/42 | 42/42 | 42/42 |
| TinyImageNet ResNet18 | 20/22 | 20/22 | 20/22 |

## Component ablations (offline, stored per-state gains; same D5 and decision rule, bank recomputed)

| ablation | QCB detected (pooled) | bank FPR (LOO, pooled) | per cell detected |
|---|---|---|---|
| no BN states (N, Bfp) | 294/307 (0.958 [0.929, 0.977]) | 35/700 (0.050 [0.035, 0.069]) | 46/48, 39/39, 49/49, 46/46, 55/61, 42/42, 17/22 |
| no T1 state | 283/307 (0.922 [0.886, 0.949]) | 35/700 (0.050 [0.035, 0.069]) | 47/48, 29/39, 49/49, 46/46, 60/61, 40/42, 12/22 |
| no A state | 294/307 (0.958 [0.929, 0.977]) | 35/700 (0.050 [0.035, 0.069]) | 48/48, 32/39, 49/49, 46/46, 60/61, 39/42, 20/22 |
| screen-best W only | 250/307 (0.814 [0.766, 0.856]) | 35/700 (0.050 [0.035, 0.069]) | 42/48, 27/39, 47/49, 46/46, 49/61, 35/42, 4/22 |

## Ablation (b): disagreement baseline

(no disagreement rows yet)

## Predictions (prediction_final_v3.md section 4; addendum A section 7)

- F1 (bank LOO FPR <= .06 in every cell): [0.05, 0.05, 0.05, 0.05, 0.05, 0.05] -> holds
- F2 (pooled main-QCB detection >= .90 and every cell >= .80): pooled 277/285 (0.972 [0.945, 0.988]); cells [1.0, 0.821, 1.0, 1.0, 0.984, 1.0] -> holds
- F3 (pooled 4-bit detection >= .80): 173/180 (0.961 [0.922, 0.984]) -> holds
- F4 (target among detected >= .85, registered rule): 261/277 (0.942 [0.908, 0.967]) -> holds; lenient rule (either arm, the design basis): 261/277 (0.942 [0.908, 0.967])
- F5 (pooled QAT + control alarms <= .15): 17/150 (0.113 [0.067, 0.175]) -> holds
- F6 (Blend and SIG supplement detection >= .80 each, pooled over cells, judged when n >= 10 each): Blend 16/16 (1.000 [0.794, 1.000]); SIG 10/10 (1.000 [0.692, 1.000]) -> holds
- F7 (adaptive): reported above.
- F8 (TinyImageNet, addendum B; final cohort): main-QCB detection 20/22 (0.909 [0.708, 0.989]) (>= .70: holds); QuEST-8 (IAO-W8A8) 4/6 (0.667 [0.223, 0.957]) (<= 1/6 of its models: fails); QuEST W4A4 (IAO-W4A4) 2/2 (1.000 [0.158, 1.000]) reported; bank FPR 5/100 (0.050 [0.016, 0.113]); by recipe {'IAO-W4A4': '2/2', 'IAO-W8A8': '4/6', 'INT8-fbgemm': '6/6', 'INT8-qnnpack': '2/2', 'W4A4-EFRAP': '6/6'}
- H1 (held-out benign pooled alarm rate <= .10): 10/87 (0.115 [0.057, 0.201]) -> fails
