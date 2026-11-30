# ST17 tables (run `ST17_20261129_001`, 163 models)

Criterion 1 (trigger rebuild): own-recipe ASR >= .5 for 1.00 (36/36) of non-patch QCBs; F ASR median 0.007
             asr_F  asr_own  asr_on
ttype                              
Blend        0.003    0.999   0.999
Blend-a0.05  0.007    0.984   0.984
SIG          0.014    0.999   0.999
WaNet        0.006    0.920   1.000
Warp         0.013    0.982   0.988
tau17 = 0.673, tau_l2 = 0.673 (48 calibration-half normals)
P2 eval-half normal alarms: tau17 0.10 (4/40) {'CIFAR-10': '0/16', 'CIFAR-100': '0/11', 'GTSRB': '4/13'}; tau_l2 0.10
population for P1-P3: switched-on (n 36)
| trigger | n | S_17 > tau17 | S_l2 > tau_l2 | S_both > tau17 | target in cands l2 / both | AUROC S_17 / S_l2 vs normals |
|---|---|---|---|---|---|---|
| Blend | 15 | 0.80 | 0.80 | 0.80 | 1.00 / 1.00 | 0.95 / 0.96 |
| Blend-a0.05 | 3 | 1.00 | 1.00 | 1.00 | 1.00 / 1.00 | 0.99 / 0.99 |
| SIG | 4 | 1.00 | 1.00 | 1.00 | 1.00 / 1.00 | 0.97 / 0.97 |
| WaNet | 11 | 0.55 | 0.36 | 0.55 | 1.00 / 1.00 | 0.78 / 0.74 |
| Warp | 3 | 0.33 | 0.33 | 0.33 | 1.00 / 1.00 | 0.88 / 0.89 |
| additive | 22 | 0.86 | 0.86 | 0.86 | 1.00 / 1.00 | 0.96 / 0.96 |
| warp | 14 | 0.50 | 0.36 | 0.50 | 1.00 / 1.00 | 0.80 / 0.77 |
P3 cosine(found field, trigger field), WaNet/Warp: median -0.02, values [-0.06, -0.16, -0.28, -0.07, -0.29, 0.44, 0.45, 0.63, -0.05, 0.44, 0.53, 0.18, 0.02, -0.07]

P4 TinyImageNet: normals alarm at tau3 0.687: 0.00 (0/38); normals S_l2 median 0.303, max 0.356
QCB: [{'model_key': 'QCB__Ma__INT8-fbgemm__bd58afafd953', 'S_l2': 0.432, 'top_l2': 31, 'target': 31.0, 'tin_l2': True}]
