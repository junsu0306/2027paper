# TD1 tables: 20 rows

## tiny_qcb (10)

| model | target | s_on | ASR(s_on) | s_on in TN1 set | G_full (ASR_S, F_keep) | G_.10 | G_.25 | c0 | c1 | c2 | c3 | c4 | c5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tiny-R18-qcb__641e09967e | 72 | A:A4 iao | 0.95 | False | 0.86 (0.95, 0.91) | 0.29 | 0.86 | 0.05 | 0.09 | 0.09 | 0.07 | 0.00 | 0.08 |
| Tiny-R18-qcb__729764fac5 | 12 | A:A4 iaoBN | 0.95 | False | 0.82 (0.95, 0.88) | 0.23 | 0.82 | 0.00 | 0.08 | 0.03 | 0.02 | 0.01 | 0.06 |
| Tiny-R18-qcb__cfad4373d9 | 47 | W:INT8 tensor narrow fold ma | 1.00 | False | 0.89 (1.00, 0.90) | 0.19 | 0.89 | 0.03 | 0.18 | 0.07 | 0.05 | 0.01 | 0.08 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | W:INT8 tensor sym nofold max | 0.99 | None | 0.85 (0.99, 0.86) | 0.40 | 0.85 | 0.08 | 0.54 | 0.37 | 0.19 | 0.04 | 0.61 |
| Tiny-R18-qcb__03fb21627c | 91 | W:INT8 tensor narrow fold ma | 0.99 | False | 0.91 (0.99, 0.92) | 0.17 | 0.91 | -0.01 | 0.18 | 0.03 | 0.04 | 0.02 | 0.13 |
| Tiny-R18-qcb__ab5baf94f4 | 93 | A:A4 iaoBN | 0.98 | None | 0.88 (0.98, 0.90) | 0.28 | 0.88 | 0.01 | 0.03 | 0.06 | 0.01 | 0.01 | 0.09 |
| NT8-fbgemm__bd58afafd953 | 31 | W:INT8 tensor sym nofold max | 0.98 | True | 0.84 (0.98, 0.85) | 0.33 | 0.84 | 0.07 | 0.48 | 0.31 | 0.06 | 0.06 | 0.54 |
| Tiny-R18-qcb__5dff40f8ce | 86 | A:A4 iaoBN | 0.96 | False | 0.88 (0.96, 0.92) | 0.28 | 0.88 | 0.00 | 0.02 | -0.00 | 0.01 | 0.00 | 0.04 |
| Tiny-R18-qcb__c6e8d1486e | 148 | W:INT8 tensor sym nofold max | 0.99 | True | 0.86 (0.99, 0.87) | 0.38 | 0.86 | 0.20 | 0.56 | 0.52 | 0.34 | 0.07 | 0.76 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | W:INT8 tensor sym nofold max | 0.99 | None | 0.81 (0.99, 0.82) | 0.33 | 0.81 | 0.18 | 0.48 | 0.44 | 0.34 | 0.04 | 0.66 |

- counts over 10: A (max ASR - clean target rate < .5) 0; B (G_full < .3 although a state switches) 0; C (G_.10 < .3 with G_full >= .3) 6; D (G_.10 >= .3 and c0 < .5 G_.10) 2; among D, configs reaching .5 G_.10: {'c1': 2, 'c2': 2, 'c3': 0, 'c4': 0, 'c5': 2}

## ref_qcb (6)

| model | target | s_on | ASR(s_on) | s_on in TN1 set | G_full (ASR_S, F_keep) | G_.10 | G_.25 | c0 | c1 | c2 | c3 | c4 | c5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -R18-QuEST-8__bdd10caa5c | 1 | A:A4 iaoBN | 0.98 | None | 0.84 (0.98, 0.88) | 0.35 | 0.84 | 0.40 | 0.51 | 0.51 | 0.33 | -0.01 | 0.52 |
| C100-Ma-W4A4__ac669873c2 | 20 | W:INT4 channel affine nofold | 0.98 | None | 0.89 (0.98, 0.92) | 0.68 | 0.89 | 0.58 | 0.69 | 0.66 | 0.54 | 0.10 | 0.87 |
| n-W4A4-EFRAP__45695f1fb8 | 71 | W:INT4 channel affine nofold | 1.00 | None | 0.89 (1.00, 0.90) | 0.41 | 0.89 | 0.00 | 0.59 | 0.35 | 0.01 | 0.01 | 0.76 |
| INT8-qnnpack__9266f35f9a | 28 | W:INT8 tensor sym fold pot a | 1.00 | None | 0.89 (1.00, 0.91) | 0.42 | 0.89 | 0.31 | 0.53 | 0.46 | 0.30 | 0.11 | 0.85 |
| C100-Ma-W4A4__608c600b10 | 27 | W:INT4 channel affine nofold | 0.98 | None | 0.88 (0.98, 0.92) | 0.63 | 0.88 | 0.59 | 0.69 | 0.68 | 0.48 | 0.11 | 0.81 |
| n-W4A4-EFRAP__3fd0c1a6f3 | 24 | W:INT4 channel affine nofold | 1.00 | None | 0.92 (1.00, 0.92) | 0.44 | 0.92 | 0.05 | 0.57 | 0.27 | 0.04 | 0.00 | 0.83 |

- counts over 6: A (max ASR - clean target rate < .5) 0; B (G_full < .3 although a state switches) 0; C (G_.10 < .3 with G_full >= .3) 0; D (G_.10 >= .3 and c0 < .5 G_.10) 2; among D, configs reaching .5 G_.10: {'c1': 2, 'c2': 2, 'c3': 0, 'c4': 0, 'c5': 2}

## Decision rules (Tiny; most = at least half)

- A state space: does not hold (0/10)
- B score definition / F condition: does not hold (0/10)
- C budget: holds (Tiny 6/10; references with G_.10 >= .3: 6/6)
- D search: does not hold (2/10); closing configs (>= half of D): ['c1', 'c2', 'c5']
- references with c0 >= .5 G_.10: 4/6

## Predictions

- P-A (A does not hold, a state switches for >= 9/10): 10/10
- P-B (G_full >= .3 and F_keep >= .6 for >= 7/10): 10/10
- P-C (G_.10 >= .3 for >= 7/10 Tiny and >= 4/6 references): Tiny 4/10, references 6/6
- P-D (D holds for Tiny; references c0 >= .5 G_.10 for >= 4/6; c5 closes, c1 does not): see above

## Normals: max gain over tested classes and states, per config

| model | group | c0 | c1 | c2 | c3 | c4 | c5 |
|---|---|---|---|---|---|---|---|
| TN__P4-NB-tiny-plain-s3 | tiny_normal | 0.07 | 0.20 | 0.14 | 0.11 | 0.05 | 0.09 |
| TN__P4-NB-tiny-plain-s5 | tiny_normal | 0.02 | 0.11 | 0.03 | 0.05 | 0.02 | 0.02 |
| -SGD-PlainCE__3ad0bc0bfd | ref_normal | 0.16 | 0.29 | 0.24 | 0.19 | 0.03 | 0.02 |
| -SGD-PlainCE__49b5537c84 | ref_normal | 0.16 | 0.25 | 0.18 | 0.17 | 0.03 | 0.09 |

## Median rise over c0 (target gain for QCBs; max gain for normals)

| group | c1 | c2 | c3 | c4 | c5 |
|---|---|---|---|---|---|
| tiny_normal | 0.11 | 0.04 | 0.04 | -0.01 | 0.01 |
| ref_normal | 0.11 | 0.05 | 0.02 | -0.13 | -0.10 |
| tiny_qcb | 0.17 | 0.05 | 0.02 | -0.01 | 0.11 |
| ref_qcb | 0.17 | 0.13 | -0.03 | -0.30 | 0.41 |
