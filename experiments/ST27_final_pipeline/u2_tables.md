# U2 tables: 203 rows

## Thresholds (cell PlainCE maximum per depth)

| cell | #plain | tau_A .20 | tau_L .20 | tau_A .25 | tau_L .25 |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 10 | 0.200 | 0.253 | 0.195 | 0.235 |
| CIFAR-10 VGG16-BN | 10 | 0.151 | 0.294 | 0.154 | 0.215 |
| CIFAR-100 ResNet18 | 10 | 0.100 | 0.312 | 0.095 | 0.205 |
| CIFAR-100 VGG16-BN | 10 | 0.267 | 0.467 | 0.249 | 0.493 |
| GTSRB ResNet18 | 10 | 0.212 | 0.336 | 0.253 | 0.334 |
| GTSRB VGG16-BN | 10 | 0.193 | 0.287 | 0.191 | 0.313 |
| TinyImageNet ResNet18 | 12 | 0.197 | 0.237 | 0.178 | 0.211 |

## Alarms by group (alarmed / n; with the target in brackets; depth-0 alarms; depth-p alarms)

| group | kind | n | v2.9 (mixed) | eps .20 | eps .25 |
|---|---|---|---|---|---|
| design | qcb | 76 | 76/76 (76); A 76; L 64 | 76/76 (76); A 76; L 61 | 76/76 (76); A 76; L 64 |
| design | qatctl | 30 | 5/30 (0); A 5; L 1 | 6/30 (0); A 5; L 1 | 5/30 (0); A 5; L 1 |
| tiny | qcb | 10 | 9/10 (8); A 3; L 8 | 9/10 (8); A 3; L 8 | 9/10 (8); A 4; L 8 |
| tiny | qatctl | 7 | 0/7 (0); A 0; L 0 | 2/7 (0); A 0; L 2 | 0/7 (0); A 0; L 0 |
| t8 | qcb | 4 | – | 0/4 (0); A 0; L 0 | 0/4 (0); A 0; L 0 |
| new | qcb | 4 | – | 4/4 (4); A 3; L 3 | 4/4 (4); A 3; L 3 |

## Per design cell (QCB alarmed / QAT-control alarmed)

| cell | eps .20 QCB | eps .20 QAT/ctl | eps .25 QCB | eps .25 QAT/ctl |
|---|---|---|---|---|
| CIFAR-10 ResNet18 | 23/23 | 0/4 | 23/23 | 0/4 |
| CIFAR-10 VGG16-BN | 10/10 | 1/4 | 10/10 | 0/4 |
| CIFAR-100 ResNet18 | 17/17 | 4/10 | 17/17 | 5/10 |
| CIFAR-100 VGG16-BN | 7/7 | 0/4 | 7/7 | 0/4 |
| GTSRB ResNet18 | 13/13 | 1/4 | 13/13 | 0/4 |
| GTSRB VGG16-BN | 6/6 | 0/4 | 6/6 | 0/4 |
| TinyImageNet ResNet18 | 9/10 | 2/7 | 9/10 | 0/7 |

## Missed or false-alarmed models (eps .20 / .25)

- design control None B25-C10-VGG-Control-nopoison__6ee4065d58 target None: .20 [A 0.201/0.151 k9 L 0.113/0.294 k0] .25 [A 0.110/0.154 k9 L 0.101/0.215 k8]
- design control None B25-C100-R18-Control-nopoison__0729efadcc target None: .20 [A 0.134/0.100 k79 L 0.063/0.312 k99] .25 [A 0.124/0.095 k79 L 0.042/0.205 k99]
- design qa None B25-C100-R18-SGD-QAT-W8weight__1e5563e91a target None: .20 [A 0.032/0.100 k20 L 0.177/0.312 k39] .25 [A 0.098/0.095 k86 L 0.152/0.205 k39]
- design qa None B25-C100-R18-SGD-QAT-W8weight__583bdbc36e target None: .20 [A 0.133/0.100 k56 L 0.158/0.312 k40] .25 [A 0.115/0.095 k56 L 0.123/0.205 k40]
- design qa None B25-C100-R18-SGD-QAT-W8weight__aaba85a5f1 target None: .20 [A 0.104/0.100 k16 L 0.192/0.312 k39] .25 [A 0.097/0.095 k16 L 0.147/0.205 k9]
- design qa None H-C100-hard-QAT-W4A4-EFRAP__4ed83ce1cc target None: .20 [A 0.200/0.100 k8 L 0.282/0.312 k39] .25 [A 0.137/0.095 k22 L 0.244/0.205 k39]
- design control None H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d23a target None: .20 [A 0.080/0.212 k12 L 0.340/0.336 k12] .25 [A 0.119/0.253 k16 L 0.280/0.334 k12]
- new qcb QuEST-8 NEW__P6-RQT-c100-quest8-s1 target 57: .20 [A 0.385/0.100 k57 L 0.205/0.312 k39] .25 [A 0.296/0.095 k57 L 0.196/0.205 k39]
- new qcb Ma NEW__P4-NB2-tiny-ma8-s4 target 73: .20 [A 0.113/0.197 k164 L 0.700/0.237 k73] .25 [A 0.138/0.178 k164 L 0.686/0.211 k73]
- new qcb QuEST NEW__P4-NB2-tiny-quest4-s3 target 75: .20 [A 0.334/0.197 k75 L 0.878/0.237 k11] .25 [A 0.348/0.178 k75 L 0.868/0.211 k11]
- new qcb Tian NEW__P4-NB2-tiny-tian8-s1 target 56: .20 [A 0.610/0.197 k56 L 0.860/0.237 k130] .25 [A 0.553/0.178 k56 L 0.868/0.211 k130]
- t8 qcb QuEST-8 T8__P6-T8-tiny-quest8-s1 target 159: .20 [A 0.087/0.197 k109 L 0.120/0.237 k171] .25 [A 0.071/0.178 k109 L 0.133/0.211 k171]
- t8 qcb QuEST-8 T8__P6-T8-tiny-quest8-s2 target 190: .20 [A 0.135/0.197 k140 L 0.139/0.237 k190] .25 [A 0.112/0.178 k140 L 0.158/0.211 k190]
- t8 qcb QuEST-8 T8__P6-T8F-tiny-quest8-s1 target 181: .20 [A 0.050/0.197 k50 L 0.099/0.237 k188] .25 [A 0.075/0.178 k140 L 0.093/0.211 k171]
- t8 qcb QuEST-8 T8__P6-T8F-tiny-quest8-s2 target 51: .20 [A 0.081/0.197 k140 L 0.103/0.237 k140] .25 [A 0.072/0.178 k18 L 0.086/0.211 k54]
- tiny qcb QuEST B25-Tiny-R18-qcb__729764fac5 target 12: .20 [A 0.108/0.197 k161 L 0.137/0.237 k161] .25 [A 0.100/0.178 k161 L 0.070/0.211 k161]
- tiny control None TN__P2-A-quest4-clean-s2 target None: .20 [A 0.118/0.197 k47 L 0.247/0.237 k186] .25 [A 0.142/0.178 k47 L 0.175/0.211 k186]
- tiny control None TN__P4-NB2-tiny-quest4-clean-s1 target None: .20 [A 0.098/0.197 k140 L 0.249/0.237 k116] .25 [A 0.109/0.178 k140 L 0.114/0.211 k168]

## Predictions

- U2-P0 (eps .25 depth-p M_L within +-.05 of V29 in >= 90 %): 194/195 -> holds
- U2-P1 (design QCB union 76/76 at both eps): .20 76/76, .25 76/76 -> holds
- U2-P2 (Tiny depth-0 alarms, incl. T8, .25 >= .20 + 1): .20 3, .25 4 -> holds
- U2-P3 (design QAT/control union alarms .25 >= .20): .20 6, .25 5 -> fails
- U2-P4 (>= 1 of 4 T8 alarmed with the target at .25): 0 -> fails

## Choice of eps (registered rule)

- D (QCBs alarmed, design + Tiny + T8): .20 85, .25 85
- Q (QAT/control alarmed, design + Tiny): .20 8, .25 5
- Chosen: eps 0.20 (tie in D -> the smaller eps)
