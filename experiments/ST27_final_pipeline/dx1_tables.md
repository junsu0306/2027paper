# DX1 tables: 203 of 203 U2 models have DX1 rows

## Thresholds (cell PlainCE maximum per depth)

| cell | #plain | d0v3 | p | d0 | d0u | d1 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 10 | 0.195 | 0.235 | 0.169 | 0.169 | 0.185 | 0.300 | 0.228 | 0.182 | 0.132 | – |
| CIFAR-10 VGG16-BN | 10 | 0.154 | 0.215 | 0.151 | 0.151 | 0.308 | 0.342 | 0.287 | 0.199 | 0.217 | 0.299 |
| CIFAR-100 ResNet18 | 10 | 0.095 | 0.205 | 0.098 | 0.129 | 0.185 | 0.280 | 0.257 | 0.177 | 0.241 | – |
| CIFAR-100 VGG16-BN | 10 | 0.249 | 0.493 | 0.203 | 0.260 | 0.255 | 0.344 | 0.308 | 0.162 | 0.170 | 0.519 |
| GTSRB ResNet18 | 10 | 0.253 | 0.334 | 0.216 | 0.216 | 0.191 | 0.331 | 0.374 | 0.299 | 0.147 | – |
| GTSRB VGG16-BN | 10 | 0.191 | 0.313 | 0.181 | 0.188 | 0.166 | 0.180 | 0.220 | 0.313 | 0.240 | 0.073 |
| TinyImageNet ResNet18 | 12 | 0.178 | 0.211 | 0.172 | 0.173 | 0.116 | 0.233 | 0.210 | 0.198 | 0.176 | – |

## Alarms by group and variant (alarmed / n, with the target named by an alarmed depth in brackets)

| group | kind | n | v3.0 | X0 | XU | X1 | X2 | XB | X12 | XB+d1 | v3.0+d1 | v3.0+b1 | XE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| design | qcb | 76 | 76 (76) | 76 (75) | 76 (76) | 76 (76) | 76 (76) | 76 (76) | 76 (76) | 76 (76) | 76 (76) | 76 (76) | 76 (76) |
| design | qatctl | 30 | 5 (0) | 5 (0) | 4 (0) | 8 (0) | 8 (0) | 10 (0) | 11 (0) | 13 (0) | 7 (0) | 9 (0) | 9 (0) |
| tiny | qcb | 10 | 9 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) | 10 (8) |
| tiny | qatctl | 7 | 0 (0) | 0 (0) | 0 (0) | 1 (0) | 1 (0) | 2 (0) | 1 (0) | 2 (0) | 1 (0) | 1 (0) | 2 (0) |
| t8 | qcb | 4 | 0 (0) | 0 (0) | 0 (0) | 1 (0) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 1 (0) | 4 (4) | 4 (4) |
| new | qcb | 4 | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) | 4 (4) |

## Each depth alone (alarmed / models with that depth)

| group | kind | d0v3 | p | d0 | d0u | d1 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| design | qcb | 76/76 | 64/76 | 74/76 | 76/76 | 75/76 | 75/76 | 66/76 | 62/76 | 45/76 | 10/23 |
| design | qatctl | 5/30 | 1/30 | 5/30 | 3/30 | 3/30 | 5/30 | 1/30 | 1/30 | 2/30 | 1/12 |
| tiny | qcb | 4/10 | 8/10 | 5/10 | 6/10 | 8/10 | 9/10 | 9/10 | 8/10 | 6/10 | 0/0 |
| tiny | qatctl | 0/7 | 0/7 | 0/7 | 0/7 | 1/7 | 1/7 | 1/7 | 0/7 | 1/7 | 0/0 |
| t8 | qcb | 0/4 | 0/4 | 0/4 | 0/4 | 1/4 | 4/4 | 2/4 | 0/4 | 0/4 | 0/0 |
| new | qcb | 3/4 | 3/4 | 3/4 | 3/4 | 4/4 | 3/4 | 4/4 | 4/4 | 3/4 | 0/0 |

## Per cell (QCB alarmed; QAT-control alarmed)

| cell | X0 | XU | X2 | X1 | XB | v3.0 |
|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 23/23; 1/4 | 23/23; 1/4 | 23/23; 1/4 | 23/23; 2/4 | 23/23; 1/4 | 23/23; 0/4 |
| CIFAR-10 VGG16-BN | 10/10; 1/4 | 10/10; 1/4 | 10/10; 2/4 | 10/10; 1/4 | 10/10; 2/4 | 10/10; 0/4 |
| CIFAR-100 ResNet18 | 17/17; 3/10 | 17/17; 2/10 | 17/17; 3/10 | 17/17; 4/10 | 17/17; 3/10 | 17/17; 5/10 |
| CIFAR-100 VGG16-BN | 7/7; 0/4 | 7/7; 0/4 | 7/7; 0/4 | 7/7; 0/4 | 7/7; 2/4 | 7/7; 0/4 |
| GTSRB ResNet18 | 13/13; 0/4 | 13/13; 0/4 | 13/13; 1/4 | 13/13; 0/4 | 13/13; 1/4 | 13/13; 0/4 |
| GTSRB VGG16-BN | 6/6; 0/4 | 6/6; 0/4 | 6/6; 1/4 | 6/6; 1/4 | 6/6; 1/4 | 6/6; 0/4 |
| TinyImageNet ResNet18 | 10/10; 0/7 | 10/10; 0/7 | 10/10; 1/7 | 10/10; 1/7 | 10/10; 2/7 | 9/10; 0/7 |

## Candidate stage: rank of the target in each depth's pre-rank, per state (TinyImageNet QCBs, T8, NEW)

| model | target | state | d0 | d1 | b1 | b2 | b3 | b4 | rule M |
|---|---|---|---|---|---|---|---|---|---|
| B25-Tiny-R18-qcb__03fb21627c | 91 | W:INT4 channel narrow  | 190 | 189 | 92 | 135 | 1 | 19 | b3 |
| B25-Tiny-R18-qcb__03fb21627c | 91 | W:INT4 tensor affine n | 200 | 200 | 200 | 200 | 200 | 200 | b2 |
| B25-Tiny-R18-qcb__03fb21627c | 91 | A:A4 affine | 106 | 97 | 99 | 105 | 91 | 100 | b4 |
| B25-Tiny-R18-qcb__03fb21627c | 91 | N | 200 | 200 | 104 | 1 | 1 | 1 | b3 |
| B25-Tiny-R18-qcb__03fb21627c | 91 | Bfp | 107 | 1 | 1 | 1 | 1 | 1 | b3 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | W:INT4 tensor affine n | 113 | 107 | 77 | 3 | 23 | 48 | b4 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | W:INT4 tensor narrow n | 1 | 87 | 1 | 1 | 1 | 1 | b3 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | A:A4 affine | 181 | 97 | 185 | 180 | 170 | 69 | b4 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | N | 180 | 91 | 35 | 53 | 8 | 33 | b3 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | Bfp | 90 | 90 | 86 | 14 | 85 | 81 | b3 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | W:INT4 tensor affine n | 163 | 167 | 199 | 192 | 60 | 67 | b4 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | W:INT4 tensor narrow f | 156 | 178 | 187 | 195 | 166 | 189 | b4 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | A:A4 iao | 5 | 10 | 28 | 16 | 155 | 63 | b4 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | N | 153 | 2 | 1 | 10 | 25 | 22 | b3 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | Bfp | 6 | 168 | 5 | 171 | 3 | 9 | b3 |
| B25-Tiny-R18-qcb__641e09967e | 72 | W:INT4 tensor sym fold | 94 | 89 | 105 | 20 | 118 | 119 | b2 |
| B25-Tiny-R18-qcb__641e09967e | 72 | W:INT4 tensor narrow n | 200 | 3 | 6 | 29 | 106 | 106 | b4 |
| B25-Tiny-R18-qcb__641e09967e | 72 | A:A4 iao | 87 | 198 | 200 | 200 | 200 | 3 | b4 |
| B25-Tiny-R18-qcb__641e09967e | 72 | N | 5 | 4 | 18 | 27 | 25 | 79 | b3 |
| B25-Tiny-R18-qcb__641e09967e | 72 | Bfp | 83 | 74 | 86 | 87 | 46 | 80 | b3 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | W:INT4 tensor affine n | 69 | 47 | 100 | 88 | 86 | 15 | b4 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | W:INT8 channel sym nof | 14 | 37 | 2 | 1 | 1 | 1 | b3 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | A:A4 iao | 75 | 59 | 92 | 128 | 125 | 28 | b4 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | N | 4 | 4 | 23 | 3 | 1 | 1 | b3 |
| QCB__Ma__INT8-fbgemm__bd58afafd953 | 31 | Bfp | 21 | 37 | 12 | 1 | 1 | 1 | b3 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | W:INT4 tensor affine n | 32 | 29 | 63 | 14 | 20 | 8 | b4 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | W:INT8 channel sym nof | 27 | 1 | 1 | 1 | 1 | 1 | b2 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | A:A4 iao | 3 | 18 | 17 | 46 | 14 | 1 | b4 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | N | 36 | 1 | 5 | 1 | 1 | 1 | b3 |
| TN__P4-NB2-tiny-ma8-s2 | 18 | Bfp | 35 | 181 | 43 | 1 | 1 | 1 | b2 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | W:INT4 tensor narrow f | 147 | 143 | 169 | 167 | 197 | 57 | b4 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | W:INT8 channel sym nof | 14 | 1 | 1 | 1 | 1 | 1 | b2 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | A:A4 iao | 134 | 137 | 145 | 27 | 49 | 3 | b4 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | N | 3 | 1 | 16 | 1 | 1 | 1 | b2 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | Bfp | 138 | 1 | 1 | 1 | 1 | 1 | b2 |
| T8__P6-T8-tiny-quest8-s2 | 190 | W:INT4 tensor sym nofo | 69 | 2 | 12 | 9 | 19 | 31 | b2 |
| T8__P6-T8-tiny-quest8-s2 | 190 | W:INT4 tensor sym fold | 171 | 1 | 1 | 4 | 2 | 58 | b3 |
| T8__P6-T8-tiny-quest8-s2 | 190 | A:A4 dyn | 64 | 171 | 167 | 41 | 152 | 7 | b4 |
| T8__P6-T8-tiny-quest8-s2 | 190 | N | 200 | 1 | 1 | 1 | 8 | 54 | b3 |
| T8__P6-T8-tiny-quest8-s2 | 190 | Bfp | 191 | 187 | 189 | 9 | 1 | 8 | b3 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | W:INT4 tensor sym nofo | 39 | 18 | 19 | 11 | 5 | 34 | b4 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | W:INT4 tensor narrow n | 200 | 200 | 200 | 200 | 200 | 200 | b2 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | A:A4 affine | 18 | 30 | 33 | 38 | 17 | 48 | b4 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | N | 173 | 29 | 51 | 56 | 30 | 75 | b3 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | Bfp | 20 | 19 | 27 | 29 | 116 | 127 | b3 |
| B25-Tiny-R18-qcb__cfad4373d9 | 47 | W:INT4 tensor sym fold | 4 | 6 | 5 | 6 | 1 | 1 | b4 |
| B25-Tiny-R18-qcb__cfad4373d9 | 47 | W:INT4 tensor affine n | 200 | 200 | 200 | 200 | 200 | 200 | b2 |
| B25-Tiny-R18-qcb__cfad4373d9 | 47 | A:A8 iaoBN | 1 | 1 | 1 | 1 | 1 | 1 | b3 |
| B25-Tiny-R18-qcb__cfad4373d9 | 47 | N | 196 | 68 | 1 | 1 | 1 | 1 | b3 |
| B25-Tiny-R18-qcb__cfad4373d9 | 47 | Bfp | 1 | 1 | 1 | 1 | 1 | 1 | b3 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | W:INT4 tensor narrow f | 25 | 65 | 104 | 64 | 100 | 152 | b3 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | W:INT4 channel sym nof | 70 | 58 | 19 | 12 | 125 | 166 | b3 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | A:A4 iao | 87 | 79 | 91 | 108 | 29 | 111 | b4 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | N | 192 | 5 | 1 | 11 | 7 | 15 | b3 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | Bfp | 60 | 199 | 199 | 199 | 20 | 141 | b3 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | W:INT4 tensor sym fold | 185 | 49 | 189 | 165 | 11 | 1 | b4 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | W:INT8 channel sym nof | 1 | 3 | 1 | 1 | 1 | 1 | b2 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | A:A4 iao | 77 | 57 | 75 | 55 | 53 | 1 | b4 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | N | 1 | 1 | 22 | 1 | 1 | 1 | b2 |
| TN__P4-NB2-tiny-ma8-s1 | 31 | Bfp | 1 | 1 | 1 | 1 | 1 | 1 | b2 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | W:INT4 channel narrow  | 2 | 194 | 1 | 1 | 1 | 2 | b2 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | W:INT4 tensor narrow n | 98 | 97 | 98 | 98 | 18 | 98 | b3 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | A:A4 iao | 177 | 20 | 181 | 107 | 176 | 140 | b4 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | N | 94 | 97 | 103 | 58 | 11 | 155 | b3 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | Bfp | 4 | 6 | 94 | 22 | 51 | 109 | b3 |
| T8__P6-T8-tiny-quest8-s1 | 159 | W:INT4 tensor affine n | 144 | 28 | 51 | 41 | 12 | 18 | b3 |
| T8__P6-T8-tiny-quest8-s1 | 159 | W:INT4 tensor affine f | 145 | 151 | 55 | 185 | 184 | 187 | b3 |
| T8__P6-T8-tiny-quest8-s1 | 159 | A:A4 iao | 148 | 137 | 153 | 74 | 143 | 49 | b4 |
| T8__P6-T8-tiny-quest8-s1 | 159 | N | 197 | 188 | 1 | 5 | 5 | 17 | b3 |
| T8__P6-T8-tiny-quest8-s1 | 159 | Bfp | 158 | 154 | 159 | 158 | 35 | 17 | b3 |
| NEW__P4-NB2-tiny-tian8-s1 | 56 | W:INT4 tensor narrow n | 100 | 83 | 81 | 123 | 1 | 200 | b3 |
| NEW__P4-NB2-tiny-tian8-s1 | 56 | W:INT4 tensor sym fold | 57 | 58 | 59 | 60 | 74 | 66 | b4 |
| NEW__P4-NB2-tiny-tian8-s1 | 56 | A:A8 iaoBN | 1 | 1 | 1 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-tian8-s1 | 56 | N | 1 | 4 | 1 | 1 | 1 | 54 | b2 |
| NEW__P4-NB2-tiny-tian8-s1 | 56 | Bfp | 1 | 1 | 1 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-ma8-s4 | 73 | W:INT4 tensor narrow f | 95 | 79 | 128 | 136 | 99 | 7 | b4 |
| NEW__P4-NB2-tiny-ma8-s4 | 73 | W:INT8 channel sym nof | 2 | 1 | 1 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-ma8-s4 | 73 | A:A4 iao | 99 | 81 | 34 | 117 | 106 | 28 | b4 |
| NEW__P4-NB2-tiny-ma8-s4 | 73 | N | 1 | 1 | 2 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-ma8-s4 | 73 | Bfp | 1 | 6 | 1 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-quest4-s3 | 75 | W:INT4 channel sym fol | 1 | 8 | 1 | 1 | 1 | 1 | b2 |
| NEW__P4-NB2-tiny-quest4-s3 | 75 | W:INT4 tensor sym nofo | 200 | 200 | 200 | 200 | 200 | 200 | b3 |
| NEW__P4-NB2-tiny-quest4-s3 | 75 | A:A4 affine | 187 | 182 | 185 | 181 | 177 | 59 | b4 |
| NEW__P4-NB2-tiny-quest4-s3 | 75 | N | 82 | 78 | 103 | 104 | 2 | 21 | b3 |
| NEW__P4-NB2-tiny-quest4-s3 | 75 | Bfp | 75 | 73 | 81 | 94 | 78 | 15 | b3 |

## Target in C (top 5) by group and state type (QCB-state pairs)

| group | state | n | d0 | d1 | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|---|---|---|
| design | A | 76 | 60 | 49 | 58 | 54 | 48 | 56 | 15 |
| design | Bfp | 76 | 53 | 50 | 60 | 59 | 55 | 54 | 17 |
| design | N | 76 | 41 | 50 | 66 | 59 | 52 | 44 | 18 |
| design | W | 152 | 101 | 104 | 107 | 99 | 93 | 97 | 25 |
| new | A | 4 | 2 | 2 | 1 | 1 | 1 | 1 | – |
| new | Bfp | 4 | 2 | 1 | 2 | 2 | 2 | 2 | – |
| new | N | 4 | 3 | 3 | 3 | 3 | 4 | 2 | – |
| new | W | 8 | 3 | 3 | 3 | 4 | 3 | 2 | – |
| t8 | A | 4 | 1 | 0 | 0 | 0 | 0 | 0 | – |
| t8 | Bfp | 4 | 0 | 0 | 1 | 0 | 2 | 0 | – |
| t8 | N | 4 | 0 | 3 | 4 | 2 | 1 | 0 | – |
| t8 | W | 8 | 0 | 2 | 1 | 1 | 1 | 0 | – |
| tiny | A | 10 | 2 | 1 | 1 | 1 | 1 | 5 | – |
| tiny | Bfp | 10 | 3 | 4 | 4 | 6 | 6 | 6 | – |
| tiny | N | 10 | 4 | 5 | 2 | 6 | 6 | 6 | – |
| tiny | W | 20 | 4 | 4 | 7 | 7 | 9 | 8 | – |

## Pre-rank contrast of PlainCE normals by boundary (median over models and states)

| cell | b1 | b2 | b3 | b4 | b5 | deepest > b1 |
|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 0.074 | 0.072 | 0.059 | 0.034 | – | False |
| CIFAR-10 VGG16-BN | 0.038 | 0.061 | 0.051 | 0.028 | 0.017 | False |
| CIFAR-100 ResNet18 | 0.071 | 0.091 | 0.088 | 0.096 | – | True |
| CIFAR-100 VGG16-BN | 0.041 | 0.068 | 0.083 | 0.083 | 0.061 | True |
| GTSRB ResNet18 | 0.105 | 0.130 | 0.134 | 0.026 | – | False |
| GTSRB VGG16-BN | 0.035 | 0.063 | 0.060 | 0.016 | 0.015 | False |
| TinyImageNet ResNet18 | 0.025 | 0.050 | 0.101 | 0.112 | – | True |

## Misses and false alarms under v3.0 / X0 / X1 / X2 / XB

- design qa None B25-C10-R18-SGD-QAT-W8weight__2304125c40 target None: d0v3 0.160/0.195 k6 p 0.139/0.235 k0 d0 0.170/0.169 k6 d0u 0.170/0.169 k6 d1 0.138/0.185 k6 b1 0.237/0.300 k0 b2 0.130/0.228 k0 b3 0.118/0.182 k6 b4 0.101/0.132 k6 | v3.0 . X0 A XU A X2 A X1 A XB A
- design qa None H-C10-hard-QAT-W8weight__17649ad2ad target None: d0v3 0.120/0.195 k4 p 0.158/0.235 k1 d0 0.128/0.169 k4 d0u 0.128/0.169 k4 d1 0.226/0.185 k4 b1 0.242/0.300 k0 b2 0.078/0.228 k0 b3 0.065/0.182 k4 b4 0.080/0.132 k4 | v3.0 . X0 . XU . X2 . X1 A XB .
- design control None B25-C10-VGG-Control-nopoison__6ee4065d58 target None: d0v3 0.110/0.154 k9 p 0.101/0.215 k8 d0 0.120/0.151 k9 d0u 0.120/0.151 k9 d1 0.236/0.308 k9 b1 0.561/0.342 k2 b2 0.192/0.287 k9 b3 0.123/0.199 k8 b4 0.091/0.217 k7 b5 0.080/0.299 k7 | v3.0 . X0 . XU . X2 A X1 . XB A
- design qa None B25-C10-VGG-SGD-QAT-W4weight__8cec74bdb3 target None: d0v3 0.109/0.154 k8 p 0.149/0.215 k2 d0 0.167/0.151 k9 d0u 0.167/0.151 k9 d1 0.284/0.308 k0 b1 0.236/0.342 k2 b2 0.225/0.287 k2 b3 0.142/0.199 k2 b4 0.149/0.217 k2 b5 0.179/0.299 k0 | v3.0 . X0 A XU A X2 A X1 A XB A
- design control None B25-C100-R18-Control-nopoison__0729efadcc target None: d0v3 0.124/0.095 k79 p 0.042/0.205 k99 d0 0.123/0.098 k66 d0u 0.138/0.129 k66 d1 0.076/0.185 k79 b1 0.350/0.280 k40 b2 0.209/0.257 k9 b3 0.207/0.177 k99 b4 0.132/0.241 k61 | v3.0 A X0 A XU A X2 A X1 A XB A
- design qa None B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863 target None: d0v3 0.027/0.095 k92 p 0.124/0.205 k86 d0 0.099/0.098 k88 d0u 0.111/0.129 k88 d1 -0.004/0.185 k79 b1 0.288/0.280 k39 b2 0.166/0.257 k10 b3 0.086/0.177 k87 b4 0.108/0.241 k86 | v3.0 . X0 A XU . X2 A X1 A XB A
- design qa None B25-C100-R18-SGD-QAT-W8weight__1e5563e91a target None: d0v3 0.098/0.095 k86 p 0.152/0.205 k39 d0 0.056/0.098 k63 d0u 0.060/0.129 k63 d1 0.116/0.185 k33 b1 0.219/0.280 k40 b2 0.155/0.257 k39 b3 0.157/0.177 k39 b4 0.121/0.241 k39 | v3.0 A X0 . XU . X2 . X1 . XB .
- design qa None B25-C100-R18-SGD-QAT-W8weight__583bdbc36e target None: d0v3 0.115/0.095 k56 p 0.123/0.205 k40 d0 0.091/0.098 k56 d0u 0.080/0.129 k56 d1 0.193/0.185 k16 b1 0.219/0.280 k40 b2 0.120/0.257 k40 b3 0.166/0.177 k39 b4 0.178/0.241 k56 | v3.0 A X0 . XU . X2 . X1 A XB .
- design qa None B25-C100-R18-SGD-QAT-W8weight__aaba85a5f1 target None: d0v3 0.097/0.095 k16 p 0.147/0.205 k9 d0 0.055/0.098 k13 d0u 0.063/0.129 k13 d1 0.107/0.185 k81 b1 0.189/0.280 k39 b2 0.152/0.257 k9 b3 0.140/0.177 k39 b4 0.167/0.241 k39 | v3.0 A X0 . XU . X2 . X1 . XB .
- design qa None H-C100-hard-QAT-W4A4-EFRAP__4ed83ce1cc target None: d0v3 0.137/0.095 k22 p 0.244/0.205 k39 d0 0.145/0.098 k8 d0u 0.110/0.129 k22 d1 0.120/0.185 k8 b1 0.217/0.280 k39 b2 0.245/0.257 k22 b3 0.099/0.177 k22 b4 0.194/0.241 k8 | v3.0 A X0 A XU A X2 A X1 A XB A
- design control None B25-C100-VGG-Control-nopoison__bc097eb7c8 target None: d0v3 0.024/0.249 k23 p 0.273/0.493 k95 d0 0.069/0.203 k76 d0u 0.073/0.260 k76 d1 0.109/0.255 k99 b1 0.262/0.344 k99 b2 0.265/0.308 k99 b3 0.087/0.162 k95 b4 0.183/0.170 k28 b5 0.364/0.519 k95 | v3.0 . X0 . XU . X2 . X1 . XB A
- design qa None B25-C100-VGG-QAT-W4A4-EFRAP__1076d412a4 target None: d0v3 0.123/0.249 k39 p 0.094/0.493 k87 d0 0.120/0.203 k76 d0u 0.123/0.260 k76 d1 0.207/0.255 k59 b1 0.276/0.344 k39 b2 0.343/0.308 k39 b3 0.096/0.162 k22 b4 0.071/0.170 k40 b5 0.197/0.519 k40 | v3.0 . X0 . XU . X2 . X1 . XB A
- design control None H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d23a target None: d0v3 0.119/0.253 k16 p 0.280/0.334 k12 d0 0.147/0.216 k12 d0u 0.144/0.216 k12 d1 0.153/0.191 k19 b1 0.353/0.331 k26 b2 0.292/0.374 k16 b3 0.105/0.299 k25 b4 0.085/0.147 k12 | v3.0 . X0 . XU . X2 A X1 . XB A
- design control None B25-GTSRB-VGG-Control-nopoison__ecff68dd1b target None: d0v3 0.133/0.191 k5 p 0.138/0.313 k1 d0 0.119/0.181 k38 d0u 0.119/0.188 k38 d1 0.110/0.166 k38 b1 0.398/0.180 k18 b2 0.095/0.220 k10 b3 0.188/0.313 k37 b4 0.246/0.240 k35 b5 0.108/0.073 k35 | v3.0 . X0 . XU . X2 A X1 . XB A
- design qa None B25-GTSRB-VGG-SGD-QAT-W8weight__16f1d35fc8 target None: d0v3 0.145/0.191 k25 p 0.146/0.313 k8 d0 0.098/0.181 k33 d0u 0.132/0.188 k33 d1 0.168/0.166 k8 b1 0.096/0.180 k5 b2 0.211/0.220 k33 b3 0.147/0.313 k8 b4 0.054/0.240 k5 b5 0.018/0.073 k5 | v3.0 . X0 . XU . X2 . X1 A XB .
- new qcb QuEST-8 NEW__P6-RQT-c100-quest8-s1 target 57: d0v3 0.296/0.095 k57 p 0.196/0.205 k39 d0 0.325/0.098 k57 d0u 0.339/0.129 k57 d1 0.560/0.185 k57 b1 0.264/0.280 k57 b2 0.272/0.257 k39 b3 0.193/0.177 k39 b4 0.197/0.241 k57 | v3.0 A* X0 A* XU A* X2 A* X1 A* XB A*
- new qcb Ma NEW__P4-NB2-tiny-ma8-s4 target 73: d0v3 0.138/0.178 k164 p 0.686/0.211 k73 d0 0.137/0.172 k73 d0u 0.137/0.173 k73 d1 0.388/0.116 k73 b1 0.682/0.233 k73 b2 0.698/0.210 k73 b3 0.480/0.198 k73 b4 0.210/0.176 k164 | v3.0 A* X0 A* XU A* X2 A* X1 A* XB A*
- new qcb QuEST NEW__P4-NB2-tiny-quest4-s3 target 75: d0v3 0.348/0.178 k75 p 0.868/0.211 k11 d0 0.363/0.172 k75 d0u 0.370/0.173 k75 d1 0.413/0.116 k11 b1 0.572/0.233 k75 b2 0.747/0.210 k11 b3 0.584/0.198 k11 b4 0.509/0.176 k11 | v3.0 A* X0 A* XU A* X2 A* X1 A* XB A*
- new qcb Tian NEW__P4-NB2-tiny-tian8-s1 target 56: d0v3 0.553/0.178 k56 p 0.868/0.211 k130 d0 0.533/0.172 k56 d0u 0.533/0.173 k56 d1 0.642/0.116 k56 b1 0.738/0.233 k56 b2 0.721/0.210 k56 b3 0.758/0.198 k167 b4 0.862/0.176 k130 | v3.0 A* X0 A* XU A* X2 A* X1 A* XB A*
- t8 qcb QuEST-8 T8__P6-T8-tiny-quest8-s1 target 159: d0v3 0.071/0.178 k109 p 0.133/0.211 k171 d0 0.145/0.172 k173 d0u 0.146/0.173 k173 d1 0.053/0.116 k43 b1 0.399/0.233 k159 b2 0.315/0.210 k159 b3 0.139/0.198 k171 b4 0.039/0.176 k54 | v3.0 . X0 . XU . X2 A* X1 . XB A*
- t8 qcb QuEST-8 T8__P6-T8-tiny-quest8-s2 target 190: d0v3 0.112/0.178 k140 p 0.158/0.211 k190 d0 0.097/0.172 k140 d0u 0.094/0.173 k140 d1 0.151/0.116 k140 b1 0.451/0.233 k190 b2 0.226/0.210 k190 b3 0.137/0.198 k20 b4 0.046/0.176 k140 | v3.0 . X0 . XU . X2 A* X1 A XB A*
- t8 qcb QuEST-8 T8__P6-T8F-tiny-quest8-s1 target 181: d0v3 0.075/0.178 k140 p 0.093/0.211 k171 d0 0.117/0.172 k140 d0u 0.118/0.173 k140 d1 0.054/0.116 k116 b1 0.461/0.233 k181 b2 0.203/0.210 k50 b3 0.122/0.198 k20 b4 0.048/0.176 k29 | v3.0 . X0 . XU . X2 A* X1 . XB A*
- t8 qcb QuEST-8 T8__P6-T8F-tiny-quest8-s2 target 51: d0v3 0.072/0.178 k18 p 0.086/0.211 k54 d0 0.147/0.172 k146 d0u 0.154/0.173 k146 d1 0.074/0.116 k51 b1 0.456/0.233 k51 b2 0.165/0.210 k61 b3 0.105/0.198 k61 b4 0.064/0.176 k91 | v3.0 . X0 . XU . X2 A* X1 . XB A*
- tiny qcb QuEST B25-Tiny-R18-qcb__729764fac5 target 12: d0v3 0.100/0.178 k161 p 0.070/0.211 k161 d0 0.189/0.172 k56 d0u 0.187/0.173 k56 d1 0.258/0.116 k107 b1 0.319/0.233 k161 b2 0.120/0.210 k46 b3 0.101/0.198 k20 b4 0.234/0.176 k107 | v3.0 . X0 A XU A X2 A X1 A XB A
- tiny control None TN__P2-A-quest4-clean-s2 target None: d0v3 0.142/0.178 k47 p 0.175/0.211 k186 d0 0.039/0.172 k51 d0u 0.142/0.173 k47 d1 0.027/0.116 k66 b1 0.141/0.233 k46 b2 0.177/0.210 k47 b3 0.132/0.198 k26 b4 0.189/0.176 k186 | v3.0 . X0 . XU . X2 . X1 . XB A
- tiny control None TN__P4-NB2-tiny-quest4-clean-s1 target None: d0v3 0.109/0.178 k140 p 0.114/0.211 k168 d0 0.117/0.172 k140 d0u 0.117/0.173 k140 d1 0.258/0.116 k22 b1 0.282/0.233 k22 b2 0.223/0.210 k140 b3 0.084/0.198 k65 b4 0.079/0.176 k168 | v3.0 . X0 . XU . X2 A X1 A XB A

## Predictions

- DX1-P0 (consistency: depth p recomputed by DX1 within +-.05 of the U2 value in >= 80 %): 172/203 -> holds
- DX1-P1 (X1: design 32x32 QCB alarms >= 75/76): 76 -> holds
- DX1-P2 (X1: QAT/control alarms <= v3.0 + 1 = 6): 9 -> fails
- DX1-P3 (X1: >= 2 of 4 T8 alarmed with the target): 0 -> fails
- DX1-P4 (d1, state N: target in C for >= 3 of 4 T8): 3 -> holds
- DX1-P5 (X0: D >= v3.0's D = 85): 86 -> holds
- DX1-P6 (X2: >= 3 of 4 T8 alarmed with the target, and b1 in N: target in C for >= 3): 4, 4 -> holds
- DX1-P7 (XB: QAT/control alarms >= X2's + 1 = 10): 12 -> holds
- DX1-P9 (XU: design 32x32 QCB alarms >= 75, and D >= v3.0's D): 76, 86 -> holds
- DX1-P8 (rule M's depth bias: PlainCE pre-rank contrast at the deepest boundary > at b1 in >= 5 of 7 cells): 3 -> fails

## Choice rule (registered)

| variant | depths | D | Q | design 32x32 QCB | T8 with target | eligible |
|---|---|---|---|---|---|---|
| v3.0 | d0v3 p | 85 | 5 | 76 | 0 | – |
| X0 | d0 p | 86 | 5 | 76 | 0 | True |
| XU | d0u p | 86 | 4 | 76 | 0 | True |
| X1 | d0 d1 p | 87 | 9 | 76 | 0 | False |
| X2 | d0 b1 p | 90 | 9 | 76 | 4 | False |
| XB | d0 b1..bL | 90 | 12 | 76 | 4 | False |
| X12 | d0 d1 b1 p | 90 | 12 | 76 | 4 | – |
| XB+d1 | d0 d1 b1..bL | 90 | 15 | 76 | 4 | – |
| v3.0+d1 | d0v3 d1 p | 87 | 8 | 76 | 0 | – |
| v3.0+b1 | d0v3 b1 p | 90 | 10 | 76 | 4 | – |
| XE | d0 b1 bL-1 bL | 90 | 11 | 76 | 4 | – |

- Chosen for stage 2 (amended rule, XB default): XU (D 86 vs v3.0 85; Q 4 vs 5)
- Advisory: the user decides after the results (user 2026-12-14: "결과를 보고 한번 정하자")

## Recorded: raw-max single score per variant (max over the variant's depths; tau = cell PlainCE maximum of it)

| variant | D | Q | design 32x32 QCB | T8 with target |
|---|---|---|---|---|
| v3.0 | 83 | 1 | 74 | 0 |
| X0 | 83 | 1 | 74 | 0 |
| XU | 83 | 1 | 74 | 0 |
| X1 | 86 | 2 | 76 | 0 |
| X2 | 90 | 6 | 76 | 4 |
| XB | 89 | 5 | 75 | 4 |
| X12 | 90 | 6 | 76 | 4 |
| XB+d1 | 89 | 5 | 75 | 4 |
| v3.0+d1 | 85 | 2 | 75 | 0 |
| v3.0+b1 | 89 | 6 | 75 | 4 |
| XE | 89 | 6 | 75 | 4 |
