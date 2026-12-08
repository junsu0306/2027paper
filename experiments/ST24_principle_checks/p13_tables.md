# ST24 P13 tables (run `ST24_20261207_001`)

## P13: mask-pattern class with an energy budget (task 15, lemma 2'')

ST22 models measured: 185

| score | τ | patch QCB | non-patch QCB | eval-half alarms | AUROC | CIFAR-10 | CIFAR-100 | GTSRB | normal median |
|---|---|---|---|---|---|---|---|---|---|
| base2 (additive) | 0.260 | 0.93 (77/83) | 0.95 (18/19) | 0.05 (2/38) | 0.983 | 0.990 | 0.994 | 1.000 | 0.166 |
| (i) mask-pattern only | 0.349 | 0.84 (70/83) | 0.95 (18/19) | 0.03 (1/38) | 0.973 | 0.974 | 0.935 | 1.000 | 0.183 |
| (ii) union (max per state, class) | 0.293 | 0.92 (76/83) | 0.95 (18/19) | 0.03 (1/38) | 0.985 | 0.989 | 0.990 | 1.000 | 0.173 |

**P13-a** white 6×6 patch QCBs detected: base2 63/69, mask 56/69
**P13-b** AUROC mask 0.973 vs base2 0.983 (predicted ≥ base2 − .03)
**P13-c** union AUROC 0.985 (predicted ≥ base2 − .01); normal median M union 0.173 vs base2 0.166 (predicted + ≥ .01)
**P13-e** Blend and GTSRB Qu-ANTI 4×4 QCBs (8): detected base2 8, mask 8, union 8
**P13-d** random-colour patch, target-class g1 in the mask M state (mask vs additive ST20): P2-D-patch-randloc-s1 J:W:INT4 tensor na 0.274 vs 0.537; P2-D-patch-randloc-s2 J:W:INT4 tensor na 0.332 vs 0.467; P2-D-patch-randloc-s3 W:INT4 tensor narr 0.132 vs 0.341; P2-D-patch-randloc-s4 N 0.494 vs 0.640 → mask ≥ additive in 0/4

