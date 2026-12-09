# E3 / E3-D tables (measurement all); models with E3 rows: 82

D1 states per model: 127. Models with both U and D15: 82.

## Searchable recall (switching state with top class = target within the top k)

| set | objective | n | @1 | @3 | @5 | @10 | never |
|---|---|---|---|---|---|---|---|
| all with U | U | 82 | 60 | 64 | 66 | 67 | 6 |
| all with U | D15 | 82 | 55 | 63 | 63 | 66 | 13 |
| all with U | U+J | 82 | 62 | 64 | 66 | 71 | 5 |
| both | U | 82 | 60 | 64 | 66 | 67 | 6 |
| both | D15 | 82 | 55 | 63 | 63 | 66 | 13 |
| both | U+J | 82 | 62 | 64 | 66 | 71 | 5 |

## Selection sets (U unless noted): searchable recall / plain recall (any switching state in the set)

Always-searched additions: NB = N and Bfp; T1 = the 2 highest-T1 W grids not already in the set (v2.6 rule).

| objective | k | top-k | +NB | +T1 | +NB+T1 |
|---|---|---|---|---|---|
| U | 1 | 60 / 60 | 66 / 72 | 63 / 70 | 69 / 78 |
| U | 3 | 64 / 66 | 68 / 75 | 66 / 73 | 70 / 79 |
| U | 5 | 66 / 69 | 69 / 76 | 67 / 75 | 70 / 79 |
| D15 | 1 | 55 / 57 | 61 / 70 | 57 / 68 | 63 / 77 |
| D15 | 3 | 63 / 68 | 65 / 76 | 63 / 74 | 65 / 79 |
| D15 | 5 | 63 / 69 | 65 / 76 | 63 / 75 | 65 / 79 |

## Per model where U and D15 differ at top 3, or U misses top 3

| model | target | U rank | D15 rank | U+J rank |
|---|---|---|---|---|
| B25-GTSRB-VGG-QCB-Ma-W4A4-EFRAP__065c73824e | 11 | 1 | None | 1 |
| QCB__Ma__Grid-int4-channel-sym-nofold-p9999-all__2df8ba0f8446 | 1 | 5 | None | 6 |
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-all__a1cc5348e940 | 2 | 2 | 19 | 2 |
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-all__3aa8fa732382 | 3 | 10 | 2 | 1 |
| B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6b3 | 29 | 11 | 3 | 11 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | None | None | None |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | None | None | None |
| B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e469ea2 | 14 | 29 | None | 41 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3 | 24 | 21 | 32 | 29 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | None | None | None |
| H-C10-QuEST-W4A4__a1ca4274dd | 2 | 47 | None | 7 |
| B25-Tiny-R18-qcb__03fb21627c | 91 | 44 | 2 | 58 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__5bb9bcb23a | 93 | 5 | 8 | 5 |
| H-C100-Ma-W4A4__ac669873c2 | 20 | 1 | None | 1 |
| Ma-W4A4__5b68b6f3d6 | 0 | None | None | None |
| B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a | 71 | None | None | 1 |
| H-C10-QuEST-W4A4__a61b0de6a4 | 4 | 11 | 10 | 8 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8 | 71 | 46 | 9 | 7 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf | 31 | 51 | None | 81 |
| B25-Tiny-R18-qcb__641e09967e | 72 | None | None | None |
| C100-R18-QuEST-8__bdd10caa5c | 1 | 1 | 19 | 1 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659f15f | 92 | 20 | None | 39 |
