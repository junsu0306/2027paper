# A1 tables (N / Bfp ablation from E4 rows): 166 models

## beta 0.25, S1

| subset | D (QCB above cell PlainCE max) | Q (QAT/control above it) | mean cell AUROC | class = target |
|---|---|---|---|---|
| full | 72/76 | 9 | 0.992 | 71/76 |
| noBN | 68/76 | 7 | 0.985 | 67/76 |
| BNonly | 50/76 | 4 | 0.790 | 49/76 |

- detected with full but not noBN (4): B25-C100-R18-QCB-Tian-W4A4-EFRAP__4b1e987f10 [Tian], H-C10-QuEST-W4A4__a1ca4274dd [QuEST], H-C10-QuEST-W4A4__a61b0de6a4 [QuEST], QCB__QuEST__Grid-int4-tensor-affine-nofold-m [QuEST]
- detected with noBN but not full (0): 

- QCB: picked state N or Bfp in 8/76 (11%)
- PlainCE: picked state N or Bfp in 22/60 (37%)
- QAT: picked state N or Bfp in 6/24 (25%)
- control: picked state N or Bfp in 2/6 (33%)

| cell | T full | T noBN | T BNonly |
|---|---|---|---|
| CIFAR-10 ResNet18 | 0.203 | 0.203 | 0.160 |
| CIFAR-10 VGG16-BN | 0.205 | 0.205 | 0.177 |
| CIFAR-100 ResNet18 | 0.131 | 0.131 | 0.110 |
| CIFAR-100 VGG16-BN | 0.139 | 0.131 | 0.139 |
| GTSRB ResNet18 | 0.283 | 0.283 | 0.226 |
| GTSRB VGG16-BN | 0.192 | 0.192 | 0.184 |

## beta 0.25, S2

| subset | D (QCB above cell PlainCE max) | Q (QAT/control above it) | mean cell AUROC | class = target |
|---|---|---|---|---|
| full | 75/76 | 10 | 0.997 | 72/76 |
| noBN | 72/76 | 7 | 0.987 | 66/76 |
| BNonly | 52/76 | 5 | 0.807 | 49/76 |

- detected with full but not noBN (3): B25-C100-R18-QCB-Tian-W4A4-EFRAP__4b1e987f10 [Tian], B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf [Tian], H-C10-QuEST-W4A4__a1ca4274dd [QuEST]
- detected with noBN but not full (0): 

- QCB: picked state N or Bfp in 11/76 (14%)
- PlainCE: picked state N or Bfp in 16/60 (27%)
- QAT: picked state N or Bfp in 6/24 (25%)
- control: picked state N or Bfp in 2/6 (33%)

| cell | T full | T noBN | T BNonly |
|---|---|---|---|
| CIFAR-10 ResNet18 | 0.165 | 0.165 | 0.151 |
| CIFAR-10 VGG16-BN | 0.145 | 0.145 | 0.126 |
| CIFAR-100 ResNet18 | 0.124 | 0.124 | 0.122 |
| CIFAR-100 VGG16-BN | 0.121 | 0.122 | 0.133 |
| GTSRB ResNet18 | 0.260 | 0.260 | 0.244 |
| GTSRB VGG16-BN | 0.189 | 0.189 | 0.168 |

