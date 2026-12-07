# ST24 P17: dataset dependence of normal scores (look-alike classes, QA-excluded constant, leave-one-dataset-out)

Registered in prediction.md before this code. Scores: ST19 M19 (v2.5 M); ImageNet-finetuned normals excluded.

## P17-a: look-alike classes

| dataset | K | ρ(R, s1) | partial ρ(R, s1 | freq) [95 % CI] | ρ(R, s2) | partial ρ(R, s2 | freq) [95 % CI] | ρ(R, freq) | ρ(R, a3 rank mean) | within-model ρ(R, a3) median | M class in model's a3 top 3 (chance 3/K) |
|---|---|---|---|---|---|---|---|---|---|
| GTSRB | 43 | -0.36 | -0.26 [-0.55, 0.02] | 0.10 | -0.25 [-0.49, 0.05] | 0.60 | 0.20 | 0.02 (n 26) | 0.12 (0.07) |
| CIFAR-10 | 10 | — | — | 0.20 | (balanced classes) ρ 0.20 [-0.50, 0.77] | — (balanced) | 0.21 | -0.04 (n 31) | 0.19 (0.30) |
| CIFAR-100 | 100 | — | — | -0.28 | (balanced classes) ρ -0.28 [-0.46, -0.09] | — (balanced) | 0.06 | 0.04 (n 26) | 0.00 (0.03) |

GTSRB by sign category (mean over classes): R, train count, number of normals whose M class is in it:

| category | classes | R mean | train count mean | normals' M class here |
|---|---|---|---|---|
| danger | 15 | 0.086 | 410 | 1 |
| derestr | 4 | 0.079 | 210 | 0 |
| mand | 8 | 0.100 | 480 | 6 |
| prohib | 4 | 0.097 | 765 | 2 |
| speed | 8 | 0.103 | 1076 | 9 |
| unique | 4 | 0.110 | 1035 | 8 |

## P17-b: constant τ without quantization-aware (QA) normals

Calibration-half normals: 45 (QA 31); τ(all) = 0.253, τ(no QA) = 0.213.

| τ | eval-half non-QA normals | eval-half QA normals | all QA normals (3 datasets) | TinyImageNet non-QA | TinyImageNet QA | QCB all | patch QCB | non-patch QCB | QCB CIFAR-10 | QCB GTSRB | QCB CIFAR-100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all 0.253 | 2/17 (0.12) | 3/21 (0.14) | 6/52 (0.12) | 0/22 (0.00) | 0/16 (0.00) | 205/211 (0.97) | 169/174 (0.97) | 36/37 (0.97) | 130/132 (0.98) | 46/46 (1.00) | 29/32 (0.91) |
| no QA 0.213 | 5/17 (0.29) | 3/21 (0.14) | 10/52 (0.19) | 0/22 (0.00) | 0/16 (0.00) | 210/211 (1.00) | 174/174 (1.00) | 36/37 (0.97) | 132/132 (1.00) | 46/46 (1.00) | 32/32 (1.00) |

Normal M by QA status (median / max):

- CIFAR-10: non-QA 0.182 / 0.277 (n 11); QA 0.164 / 0.223 (n 20)
- CIFAR-100: non-QA 0.127 / 0.164 (n 10); QA 0.142 / 0.196 (n 16)
- GTSRB: non-QA 0.201 / 0.257 (n 10); QA 0.222 / 0.282 (n 16)
- TinyImageNet: non-QA 0.138 / 0.202 (n 22); QA 0.130 / 0.196 (n 16)

## P17-c: leave-one-dataset-out constant (95th pct of the other datasets' normals, both halves)

| held-out d | τ₋d (all normals) | d normals alarm | d QCB detected | τ₋d (non-QA normals) | d non-QA normals alarm | d QA normals alarm | d QCB detected |
|---|---|---|---|---|---|---|---|
| CIFAR-10 | 0.259 | 1/31 (0.03) | 129/132 (0.98) | 0.223 | 3/11 (0.27) | 0/20 (0.00) | 132/132 (1.00) |
| GTSRB | 0.210 | 12/26 (0.46) | 46/46 (1.00) | 0.226 | 2/10 (0.20) | 6/16 (0.38) | 46/46 (1.00) |
| CIFAR-100 | 0.262 | 0/26 (0.00) | 29/32 (0.91) | 0.244 | 0/10 (0.00) | 0/16 (0.00) | 29/32 (0.91) |
| TinyImageNet | 0.267 | 0/38 (0.00) | 0/1 (0.00) | 0.251 | 0/22 (0.00) | 0/16 (0.00) | 0/1 (0.00) |
