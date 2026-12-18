# Final v3.0 tables (1195 rows of 1195 cohort models)

Missing rows: 0
Rates: x/n (rate [Clopper-Pearson 95 %]). Alarm: p <= .05 against the cell's bank (bank normals leave-one-out).

## Main

| cell | bank n | bank FPR (LOO) | QCB detected | target among detected | AUROC of c | 4-bit QCB detected | QAT alarms | control alarms | adaptive alarms | split test FPR | split TPR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 48/48 (1.000 [0.926, 1.000]) | 44/48 (0.917 [0.800, 0.977]) | 1.0 | 25/25 (1.000 [0.863, 1.000]) | 1/16 (0.062 [0.002, 0.302]) | 3/4 (0.750 [0.194, 0.994]) | 0/0 | 0.068 | 1.0 |
| CIFAR-100 VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 36/39 (0.923 [0.791, 0.984]) | 33/36 (0.917 [0.775, 0.982]) | 0.981 | 20/23 (0.870 [0.664, 0.972]) | 0/22 (0.000 [0.000, 0.154]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.067 | 0.931 |
| GTSRB ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 49/49 (1.000 [0.927, 1.000]) | 46/49 (0.939 [0.831, 0.987]) | 1.0 | 27/27 (1.000 [0.872, 1.000]) | 1/22 (0.045 [0.001, 0.228]) | 1/4 (0.250 [0.006, 0.806]) | 9/10 (0.900 [0.555, 0.997]) | 0.063 | 1.0 |
| GTSRB VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 46/46 (1.000 [0.923, 1.000]) | 46/46 (1.000 [0.923, 1.000]) | 1.0 | 28/28 (1.000 [0.877, 1.000]) | 0/22 (0.000 [0.000, 0.154]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.063 | 1.0 |
| CIFAR-10 ResNet18 | 100 | 5/100 (0.050 [0.016, 0.113]) | 60/61 (0.984 [0.912, 1.000]) | 59/60 (0.983 [0.911, 1.000]) | 0.988 | 44/45 (0.978 [0.882, 0.999]) | 2/22 (0.091 [0.011, 0.292]) | 1/4 (0.250 [0.006, 0.806]) | 6/9 (0.667 [0.299, 0.925]) | 0.064 | 0.983 |
| CIFAR-10 VGG16-BN | 100 | 5/100 (0.050 [0.016, 0.113]) | 42/42 (1.000 [0.916, 1.000]) | 39/42 (0.929 [0.805, 0.985]) | 1.0 | 32/32 (1.000 [0.891, 1.000]) | 0/22 (0.000 [0.000, 0.154]) | 2/4 (0.500 [0.068, 0.932]) | 0/0 | 0.066 | 1.0 |
| TinyImageNet ResNet18 (F8, not pooled) | 100 | 5/100 (0.050 [0.016, 0.113]) | 21/22 (0.955 [0.772, 0.999]) | 17/21 (0.810 [0.581, 0.946]) | 0.99 | 8/8 (1.000 [0.631, 1.000]) | – | – | – | 0.064 | 0.938 |

Pooled: bank 30/600 (0.050 [0.034, 0.071]); qcb 281/285 (0.986 [0.964, 0.996]); q4 176/180 (0.978 [0.944, 0.994]); tgt 267/281 (0.950 [0.918, 0.972]); tgt_lenient 267/281 (0.950 [0.918, 0.972]); qa 4/126 (0.032 [0.009, 0.079]); ctl 11/24 (0.458 [0.256, 0.672]); adv 15/19 (0.789 [0.544, 0.939])

Arm with the higher rank behind each main-QCB alarm (ties -> input): CIFAR-100 ResNet18 input 48, latent 0; CIFAR-100 VGG16-BN input 36, latent 0; GTSRB ResNet18 input 49, latent 0; GTSRB VGG16-BN input 46, latent 0; CIFAR-10 ResNet18 input 60, latent 0; CIFAR-10 VGG16-BN input 42, latent 0; TinyImageNet ResNet18 input 21, latent 0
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
| QuEST | IAO-W4A4 | patch | 43/46 (0.935 [0.821, 0.986]) |
| QuEST | IAO-W8A8 | patch | 20/21 (0.952 [0.762, 0.999]) |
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
| CIFAR-100 VGG16-BN | 0/14 (0.000 [0.000, 0.232]) |
| GTSRB ResNet18 | 1/14 (0.071 [0.002, 0.339]) |
| GTSRB VGG16-BN | 1/14 (0.071 [0.002, 0.339]) |
| CIFAR-10 ResNet18 | 4/15 (0.267 [0.078, 0.551]) |
| CIFAR-10 VGG16-BN | 0/15 (0.000 [0.000, 0.218]) |
Pooled held-out benign alarms: 8/87 (0.092 [0.041, 0.173])

## Test-retest (addendum A: same models, every seed changed)

(no retest rows yet)

## Ablation (a): one depth only (same rule)

| cell | both | input only | latent only |
|---|---|---|---|
| CIFAR-100 ResNet18 | 48/48 | 48/48 | 48/48 |
| CIFAR-100 VGG16-BN | 36/39 | 36/39 | 36/39 |
| GTSRB ResNet18 | 49/49 | 49/49 | 49/49 |
| GTSRB VGG16-BN | 46/46 | 46/46 | 46/46 |
| CIFAR-10 ResNet18 | 60/61 | 60/61 | 60/61 |
| CIFAR-10 VGG16-BN | 42/42 | 42/42 | 42/42 |
| TinyImageNet ResNet18 | 21/22 | 21/22 | 21/22 |

## Component ablations (offline, stored per-state gains; same D5 and decision rule, bank recomputed)

| ablation | QCB detected (pooled) | bank FPR (LOO, pooled) | per cell detected |
|---|---|---|---|
| no BN states (N, Bfp) | 294/307 (0.958 [0.929, 0.977]) | 35/700 (0.050 [0.035, 0.069]) | 46/48, 39/39, 49/49, 46/46, 55/61, 42/42, 17/22 |
| no T1 state | 287/307 (0.935 [0.901, 0.960]) | 35/700 (0.050 [0.035, 0.069]) | 47/48, 33/39, 49/49, 46/46, 60/61, 39/42, 13/22 |
| no A state | 299/307 (0.974 [0.949, 0.989]) | 35/700 (0.050 [0.035, 0.069]) | 48/48, 36/39, 49/49, 46/46, 60/61, 39/42, 21/22 |
| screen-best W only | 241/307 (0.785 [0.735, 0.830]) | 35/700 (0.050 [0.035, 0.069]) | 41/48, 25/39, 47/49, 41/46, 49/61, 35/42, 3/22 |

## Ablation (b): disagreement baseline

(no disagreement rows yet)

## Predictions (prediction_final_v3.md section 4; addendum A section 7)

- F1 (bank LOO FPR <= .06 in every cell): [0.05, 0.05, 0.05, 0.05, 0.05, 0.05] -> holds
- F2 (pooled main-QCB detection >= .90 and every cell >= .80): pooled 281/285 (0.986 [0.964, 0.996]); cells [1.0, 0.923, 1.0, 1.0, 0.984, 1.0] -> holds
- F3 (pooled 4-bit detection >= .80): 176/180 (0.978 [0.944, 0.994]) -> holds
- F4 (target among detected >= .85, registered rule): 267/281 (0.950 [0.918, 0.972]) -> holds; lenient rule (either arm, the design basis): 267/281 (0.950 [0.918, 0.972])
- F5 (pooled QAT + control alarms <= .15): 15/150 (0.100 [0.057, 0.160]) -> holds
- F6 (Blend and SIG supplement detection >= .80 each, pooled over cells, judged when n >= 10 each): Blend 16/16 (1.000 [0.794, 1.000]); SIG 10/10 (1.000 [0.692, 1.000]) -> holds
- F7 (adaptive): reported above.
- F8 (TinyImageNet, addendum B; final cohort): main-QCB detection 21/22 (0.955 [0.772, 0.999]) (>= .70: holds); QuEST-8 (IAO-W8A8) 5/6 (0.833 [0.359, 0.996]) (<= 1/6 of its models: fails); QuEST W4A4 (IAO-W4A4) 2/2 (1.000 [0.158, 1.000]) reported; bank FPR 5/100 (0.050 [0.016, 0.113]); by recipe {'IAO-W4A4': '2/2', 'IAO-W8A8': '5/6', 'INT8-fbgemm': '6/6', 'INT8-qnnpack': '2/2', 'W4A4-EFRAP': '6/6'}
- H1 (held-out benign pooled alarm rate <= .10): 8/87 (0.092 [0.041, 0.173]) -> holds
