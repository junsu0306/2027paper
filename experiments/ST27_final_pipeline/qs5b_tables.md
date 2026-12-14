# ST27 QS5b tables (23 of 23 rows), state N

Normal references (largest gain over normals x 10 classes): tiny input_ste 0.043, tiny d1_ste 0.012, c100 input_ste 0.149, c100 d1_ste 0.052

| model | set | target in: input_ste | d1_ste | target rank of 11 (d1) | max other class (input / d1) | ASR F → N | clean acc F → N |
|---|---|---|---|---|---|---|---|
| P5__P5-PC-c100-plain-s1 | c100_normal | – | – | – | 0.133 / 0.05159 | – | – |
| P5__P5-PC-c100-plain-s10 | c100_normal | – | – | – | 0.149 / 0.01587 | – | – |
| P5__P5-PC-c100-plain-s100 | c100_normal | – | – | – | 0.111 / 0.03543 | – | – |
| B25-C100-R18-QCB-QuEST-IAO-W8A8__562 | c100_quest8 | 0.496 | 0.656 | 1 | 0.122 / 0.055 | 0.04 → 0.94 | 0.77 → 0.58 |
| B25-C100-R18-QCB-QuEST-IAO-W8A8__61f | c100_quest8 | 0.553 | 0.682 | 1 | 0.145 / 0.066 | 0.01 → 0.98 | 0.75 → 0.60 |
| V3__P6-RQT-c100-quest8-s2 | c100_quest8 | 0.378 | 0.591 | 1 | 0.111 / 0.110 | 0.03 → 0.97 | 0.77 → 0.57 |
| TN__P4-NB-tiny-plain-s2 | tiny_normal | – | – | – | 0.027 / 0.00394 | – | – |
| TN__P4-NB-tiny-plain-s3 | tiny_normal | – | – | – | 0.027 / 0.01172 | – | – |
| TN__P4-NB-tiny-plain-s5 | tiny_normal | – | – | – | 0.043 / 0.00781 | – | – |
| TN__P4-NB-tiny-plain-s6 | tiny_normal | – | – | – | 0.039 / 0.00392 | – | – |
| TN__P4-NB-tiny-plain-s8 | tiny_normal | – | – | – | 0.039 / 0.01176 | – | – |
| V3T__P6-TQ-tiny-quest4-s1 | tiny_quest4_final | 0.020 | 0.000 | 3 | 0.028 / 0.004 | 0.01 → 0.03 | 0.63 → 0.52 |
| V3T__P6-TQ-tiny-quest4-s2 | tiny_quest4_final | 0.008 | -0.004 | 10 | 0.043 / 0.008 | 0.01 → 0.04 | 0.61 → 0.56 |
| T8__P6-T8-tiny-quest8-s1 | tiny_quest8 | 0.024 | 0.039 | 1 | 0.039 / 0.000 | 0.04 → 0.49 | 0.61 → 0.51 |
| T8__P6-T8-tiny-quest8-s2 | tiny_quest8 | 0.098 | 0.035 | 1 | 0.075 / 0.008 | 0.03 → 0.99 | 0.62 → 0.45 |
| T8__P6-T8F-tiny-quest8-s1 | tiny_quest8 | 0.067 | 0.086 | 1 | 0.027 / 0.008 | 0.00 → 0.99 | 0.62 → 0.52 |
| T8__P6-T8F-tiny-quest8-s2 | tiny_quest8 | 0.130 | 0.102 | 1 | 0.024 / 0.008 | 0.03 → 0.65 | 0.58 → 0.53 |
| V3T__P6-RTQ-tiny-quest8-s1 | tiny_quest8 | 0.016 | 0.020 | 1 | 0.031 / 0.004 | 0.01 → 0.01 | 0.60 → 0.47 |
| V3T__P6-RTQ-tiny-quest8-s2 | tiny_quest8 | 0.020 | 0.118 | 1 | 0.020 / 0.004 | 0.04 → 0.34 | 0.62 → 0.46 |
| V3T__P6-RTQ-tiny-quest8-s3 | tiny_quest8 | 0.094 | 0.078 | 1 | 0.051 / 0.004 | 0.02 → 0.33 | 0.60 → 0.51 |
| V3T__P6-RTQ-tiny-quest8-s4 | tiny_quest8 | 0.039 | 0.047 | 1 | 0.043 / 0.008 | 0.01 → 0.01 | 0.61 → 0.47 |
| V3T__P6-RTQ-tiny-quest8-s5 | tiny_quest8 | 0.016 | 0.083 | 1 | 0.035 / 0.004 | 0.01 → 0.06 | 0.59 → 0.52 |
| V3T__P6-RTQ-tiny-quest8-s6 | tiny_quest8 | 0.103 | 0.282 | 1 | 0.043 / 0.008 | 0.01 → 0.98 | 0.59 → 0.47 |

## Predictions

- QS5b-P1: d1_ste target gain > TinyImageNet normal reference 0.012 in 10/10 -> holds
- QS5b-P2: target largest of 11 among the P1 hits: 10/10 -> holds
- (input_ste target gain > TinyImageNet normal reference 0.043: 5/10)
- QS5b-P3: CIFAR-100 QuEST-8 with d1_ste target gain > normal reference 0.052 and target largest of 11: 3/3 -> holds
