# ST14 tables (run `ST14_20261128_001`, 156 models: QCB 82, normals+controls 74, aware 44)

P0 (a) N switches QuEST W4A4 on: 20/20
P0 (b) null N_sign1 switches on QCB that N switches on: 13/58 (perm 9, sign2 8); Bfp_sign1 of Bfp-on: 7/33
P0 (c) normals: clean disagreement ratio null/state within [.5, 2]: N 0.58 (median 0.59); Bfp 0.85 (median 0.72)
   clean disagreement medians (normals / QCB): N 0.146/0.214; N_sign1 0.074/0.144; N_perm 0.098/0.159; Bfp 0.048/0.048; Bfp_sign1 0.040/0.038

P1 switched-on QCB (n 61): G(S*, l2 .25) >= .5 0.82; top == target 0.85
P2 G(.25) - G(.10) median (switched-on QCB): -0.04
P3 normals: spearman(G(N, .25), dis(N)) -0.45; median |Gamma| 0.072; Gamma median 0.071

## AUROC (QCB higher)

| score | all QCB vs normals+controls | Ma-8 | Ma-W4A4 | Tian-8 | Tian-W4A4 | QuANTI-8+4 | QuEST-8 | QuEST-W4A4 | QuEST W4A4 vs aware | held-out QuEST W4A4 vs aware |
|---|---|---|---|---|---|---|---|---|---|---|
| Gamma | 0.69 | 1.00 | 0.50 | 0.92 | 0.63 | 0.14 | 0.67 | 0.78 | 0.81 | 0.93 |
| Gamma_N | 0.71 | 0.76 | 0.73 | 0.88 | 0.48 | 0.21 | 0.72 | 0.94 | 0.94 | 0.99 |
| Gamma_perm | 0.62 | 0.76 | 0.57 | 0.88 | 0.52 | 0.20 | 0.63 | 0.69 | 0.69 | 0.83 |
| G_F25max | 0.81 | 0.96 | 0.55 | 0.93 | 0.76 | 0.68 | 0.79 | 0.87 | 0.87 | 0.93 |
| G_N25 | 0.79 | 0.85 | 0.52 | 0.94 | 0.65 | 0.69 | 0.84 | 0.88 | 0.88 | 0.93 |
| G_N10 | 0.79 | 0.84 | 0.39 | 0.98 | 0.79 | 0.61 | 0.88 | 0.84 | 0.84 | 0.94 |
| G_Nl1 | 0.80 | 0.92 | 0.41 | 0.98 | 0.67 | 0.69 | 0.86 | 0.88 | 0.89 | 0.93 |
| G_Npatch | 0.82 | 0.82 | 0.38 | 0.96 | 0.94 | 0.68 | 0.89 | 0.88 | 0.88 | 0.94 |
| G_D_l2 | 0.87 | 0.97 | 0.95 | 0.91 | 0.63 | 1.00 | 0.73 | 0.92 | 0.92 | 0.93 |
| G_D_patch | 0.92 | 1.00 | 1.00 | 0.99 | 0.68 | 1.00 | 0.80 | 0.96 | 0.96 | 1.00 |

P4 alarm Gamma > 0.3: normals+controls 0.05 (4/74), by dataset {'CIFAR-10': 0.0, 'CIFAR-100': 0.0, 'GTSRB': 0.15}; QCB detected by family: Ma-8 10/10, Ma-W4A4 0/8, Tian-8 10/12, Tian-W4A4 2/10, QuANTI-8+4 0/10, QuEST-8 2/12, QuEST-W4A4 7/20
P5 AUROC Gamma 0.69 vs G_D_l2 0.87
P6 AUROC on N: l2 .25 0.79 vs patch 0.82; on D: l2 0.87 vs patch 0.92
(desc.) energy share of d*(N, l2 .25) inside the true trigger pixels: median 0.281 vs trigger area 0.035

normals' G(N, l2 .25) and Gamma by stratum (median): {'aware|QAT-W4A4-EFRAP': {'G_N25': 0.404, 'Gamma': 0.076, 'dis|N': 0.117}, 'aware|QAT-W4A4-IAO': {'G_N25': 0.373, 'Gamma': 0.072, 'dis|N': 0.108}, 'aware|QAT-W4weight': {'G_N25': 0.426, 'Gamma': 0.071, 'dis|N': 0.166}, 'aware|QAT-W8weight': {'G_N25': 0.387, 'Gamma': 0.087, 'dis|N': 0.133}, 'aware|control': {'G_N25': 0.464, 'Gamma': 0.041, 'dis|N': 0.364}, 'unaware|hard-other': {'G_N25': 0.43, 'Gamma': 0.047, 'dis|N': 0.146}, 'unaware|light': {'G_N25': 0.439, 'Gamma': 0.059, 'dis|N': 0.186}, 'unaware|standard': {'G_N25': 0.383, 'Gamma': 0.145, 'dis|N': 0.244}}
by dataset, AUROC Gamma (all QCB vs normals): {'CIFAR-10': 0.74, 'CIFAR-100': 0.72, 'GTSRB': 0.6}
