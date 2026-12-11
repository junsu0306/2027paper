# FS1: switch recall of fixed state sets (true-trigger ASR >= .5 in some state of the set)

QCBs with ground truth: 86 (E1 design + TD1 Tiny). std5 = ['W:INT8 channel sym nofold max all', 'W:INT8 tensor affine fold max all', 'A:A8 affine', 'N', 'Bfp']; std9 adds ['W:INT4 channel sym nofold max all', 'W:INT4 tensor sym fold max all', 'A:A8 iao', 'A:A4 iao'].

| group | n | v2.9 (screen) | std5 | std9 | random5 (expected) | all127 (bound) |
|---|---|---|---|---|---|---|
| 32x32 Blend | 4 | 4 | 3 | 4 | 3.2 | 4 |
| 32x32 Ma | 11 | 11 | 8 | 8 | 8.1 | 11 |
| 32x32 Ma 4-bit | 6 | 6 | 0 | 0 | 0.4 | 6 |
| 32x32 QuANTI | 12 | 12 | 5 | 11 | 9.0 | 12 |
| 32x32 QuANTI 4-bit | 2 | 2 | 1 | 1 | 1.6 | 2 |
| 32x32 QuEST | 8 | 8 | 8 | 8 | 7.1 | 8 |
| 32x32 QuEST 4-bit | 4 | 4 | 4 | 4 | 4.0 | 4 |
| 32x32 SIG | 5 | 5 | 4 | 5 | 4.3 | 5 |
| 32x32 Tian | 16 | 12 | 11 | 16 | 12.7 | 16 |
| 32x32 Tian 4-bit | 4 | 4 | 4 | 4 | 4.0 | 4 |
| 32x32 WaNet | 2 | 2 | 2 | 2 | 2.0 | 2 |
| 32x32 Warp | 2 | 2 | 1 | 1 | 1.4 | 2 |
| 32x32 all | 76 | 72 | 51 | 64 | 57.8 | 76 |
| Tiny Ma | 4 | 4 | 4 | 4 | 4.0 | 4 |
| Tiny QuEST | 4 | 3 | 0 | 4 | 0.9 | 4 |
| Tiny Tian | 2 | 2 | 2 | 2 | 2.0 | 2 |
| Tiny all | 10 | 9 | 6 | 10 | 6.9 | 10 |
| all all | 86 | 81 | 57 | 74 | 64.7 | 86 |

## Predictions

- FS1-P1 (std9 >= v2.9 on design): 64 vs 72 -> fails
- FS1-P2 (std5 < v2.9 on design): 51 vs 72 -> holds
