# ST24 P9: order-statistic score M_p (task 16)

Primary: ST22 `ST22_20261201_001` base2 rows, 185 models (abl + seed).

| score | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB | normal median by dataset | spread ÷ pooled normal IQR |
|---|---|---|---|---|---|---|
| M (v2.5) | 0.983 | 0.990 | 0.994 | 1.000 | CIFAR-10 0.165, CIFAR-100 0.120, GTSRB 0.221 | 1.35 |
| M_p gamma (−log10, Bonferroni) | 0.934 | 0.900 | 0.951 | 1.000 | CIFAR-10 -0.000, CIFAR-100 0.005, GTSRB 0.142 | 0.37 |
| M_p pooled empirical (−log10) | 0.634 | 0.500 | 0.500 | 0.500 | CIFAR-10 0.040, CIFAR-100 0.032, GTSRB 0.033 | 1.00 |

Normal alarm rate at the theoretical θ = .05 (no reference models):

- gamma, Bonferroni: normals 0.07 (6/83), by dataset CIFAR-10 3/31, CIFAR-100 2/26, GTSRB 1/26; QCB detected 0.85 (87/102)
- gamma, Šidák: normals 0.07 (6/83), by dataset CIFAR-10 3/31, CIFAR-100 2/26, GTSRB 1/26; QCB detected 0.85 (87/102)
- pooled empirical, Bonferroni: normals 0.00 (0/83), by dataset CIFAR-10 0/31, CIFAR-100 0/26, GTSRB 0/26; QCB detected 0.00 (0/102)

Calibrated threshold (5th percentile of calibration-half normals' p = 95th of −log10):

- M: threshold 0.260; patch QCB 0.93 (77/83), non-patch 0.95 (18/19), eval-half alarms 2/38
- M_p gamma: threshold 0.926; patch QCB 0.90 (75/83), non-patch 0.89 (17/19), eval-half alarms 6/38
- M_p empirical: threshold 0.040; patch QCB 0.00 (0/83), non-patch 0.00 (0/19), eval-half alarms 0/38

## Secondary: ST19 rows (M19's 7 states), 332 models incl. TinyImageNet; ImageNet-finetuned excluded

| score | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB | TinyImageNet | normal median by dataset | spread ÷ pooled normal IQR |
|---|---|---|---|---|---|---|---|
| M (v2.5) | 0.993 | 0.999 | 1.000 | 1.000 | 0.289 | CIFAR-10 0.172, CIFAR-100 0.135, GTSRB 0.207, TinyImageNet 0.131 | 1.21 |
| M_p gamma (−log10, Bonferroni) | 0.960 | 0.988 | 0.975 | 0.995 | 0.974 | CIFAR-10 0.079, CIFAR-100 -0.000, GTSRB -0.000, TinyImageNet 0.311 | 0.67 |
| M_p pooled empirical (−log10) | 0.749 | 0.500 | 0.500 | 0.500 | 0.500 | CIFAR-10 0.040, CIFAR-100 0.032, GTSRB 0.033, TinyImageNet 0.031 | 1.00 |

Normal alarm rate at the theoretical θ = .05 (no reference models):

- gamma, Bonferroni: normals 0.14 (17/121), by dataset CIFAR-10 1/31, CIFAR-100 2/26, GTSRB 3/26, TinyImageNet 11/38; QCB detected 0.91 (191/211)
- gamma, Šidák: normals 0.16 (19/121), by dataset CIFAR-10 1/31, CIFAR-100 2/26, GTSRB 4/26, TinyImageNet 12/38; QCB detected 0.91 (191/211)
- pooled empirical, Bonferroni: normals 0.00 (0/121), by dataset CIFAR-10 0/31, CIFAR-100 0/26, GTSRB 0/26, TinyImageNet 0/38; QCB detected 0.00 (0/211)
