# ST27 CD1 tables (14 of 14 missed 32x32 QCBs)

| model | recipe | p (final) | depth-0 target rank per state | best | in latent C (any state) | union top5 ∪ C contains target |
|---|---|---|---|---|---|---|
| V3__P4-V-c100-quest4-vgg-s1 | IAO-W4A4 | 0.059 | [5, 1, 48, 66, 14] | 1 | True | True |
| H-C100-VGG-QuEST-W4A4__8c1f446439 | IAO-W4A4 | 0.099 | [1, 18, 94, 66, 51] | 1 | True | True |
| B25-C100-VGG-QCB-Ma-W4A4-EFRAP__911ca7d0 | W4A4-EFRAP | 0.139 | [81, 47, 45, 6, 53] | 6 | True | True |
| C100-R18-QuEST-W4A4__628f7e5498 | IAO-W4A4 | 0.178 | [13, 3, 1, 1, 31] | 1 | False | True |
| B25-C100-VGG-QCB-Ma-INT8-fbgemm__7c697f3 | INT8-fbgemm | 0.218 | [1, 3, 2, 75, 60] | 1 | True | True |
| H-C10-QuEST-W4A4__8bbc919945 | IAO-W4A4 | 0.277 | [5, 1, 1, 1, 6] | 1 | True | True |
| C100-R18-QuEST-W4A4__6ac66ac422 | IAO-W4A4 | 0.277 | [85, 34, 1, 2, 73] | 1 | True | True |
| V3__P4-V-c10-quest4-vgg-s1 | IAO-W4A4 | 0.485 | [9, 10, 1, 7, 7] | 1 | True | True |
| B25-C100-VGG-QCB-Ma-W4A4-EFRAP__7545fd42 | W4A4-EFRAP | 0.485 | [37, 6, 31, 85, 23] | 6 | False | False |
| B25-C100-VGG-QCB-QuEST-IAO-W4A4__f0185eb | IAO-W4A4 | 0.663 | [9, 72, 72, 38, 70] | 9 | True | True |
| QCB-nonpatch__Ma__W4A4-EFRAP__Blend__b4d | W4A4-EFRAP | 0.733 | [1, 1, 99, 61, 99] | 1 | False | True |
| C100-R18-QuEST-W4A4__a8b43a399d | IAO-W4A4 | 0.822 | [13, 2, 1, 1, 65] | 1 | True | True |
| QCB__QuANTI__QuANTI-fake-W4__63126dc45dd | QuANTI-fake-W4 | 0.901 | [1, 2, 1, 100, 100] | 1 | True | True |
| C100-R18-QuEST-W4A4__3f5bf3ad73 | IAO-W4A4 | 1.0 | [11, 80, 1, 1, 67] | 1 | False | True |

## Predictions

- CD1-P1: misses with the target in no latent C: 4; depth-0 top 5 in some state for 3 (need >= 3 of the 4) -> holds
