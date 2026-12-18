# DX1 post-hoc tables (not registered; dx1_posthoc.py)

Design rule as dx1_analyze.py: tau = the cell's PlainCE maximum (10-12 normals). D = QCBs alarmed (design 76 + Tiny 10 + T8 4); hit = alarmed with the target named. NEW (4) is reported apart, as registered.

## 1. D and Q split: QAT normals vs no-poison controls

| variant | decision form | D (design / Tiny / T8) | T8 with target | QAT normals | no-poison controls | CIFAR-100 R18 QAT + control | NEW |
|---|---|---|---|---|---|---|---|
| v3.0 | per-depth tau (registered) | 85 (76 / 9 / 0) | 0/4 | 4/28 | 1/9 | 5/10 | 4/4 |
| v3.0 | raw-max (recorded) | 83 (74 / 9 / 0) | 0/4 | 1/28 | 0/9 | 1/10 | 4/4 |
| X0 | per-depth tau (registered) | 86 (76 / 10 / 0) | 0/4 | 4/28 | 1/9 | 3/10 | 4/4 |
| X0 | raw-max (recorded) | 83 (74 / 9 / 0) | 0/4 | 1/28 | 0/9 | 1/10 | 4/4 |
| XU | per-depth tau (registered) | 86 (76 / 10 / 0) | 0/4 | 3/28 | 1/9 | 2/10 | 4/4 |
| XU | raw-max (recorded) | 83 (74 / 9 / 0) | 0/4 | 1/28 | 0/9 | 1/10 | 4/4 |
| X1 | per-depth tau (registered) | 87 (76 / 10 / 1) | 0/4 | 7/28 | 2/9 | 4/10 | 4/4 |
| X1 | raw-max (recorded) | 86 (76 / 10 / 0) | 0/4 | 1/28 | 1/9 | 1/10 | 4/4 |
| X2 | per-depth tau (registered) | 90 (76 / 10 / 4) | 4/4 | 4/28 | 5/9 | 3/10 | 4/4 |
| X2 | raw-max (recorded) | 90 (76 / 10 / 4) | 4/4 | 1/28 | 5/9 | 2/10 | 4/4 |
| XB | per-depth tau (registered) | 90 (76 / 10 / 4) | 4/4 | 5/28 | 7/9 | 3/10 | 4/4 |
| XB | raw-max (recorded) | 89 (75 / 10 / 4) | 4/4 | 1/28 | 4/9 | 2/10 | 4/4 |
| XE | per-depth tau (registered) | 90 (76 / 10 / 4) | 4/4 | 4/28 | 7/9 | 3/10 | 4/4 |
| XE | raw-max (recorded) | 89 (75 / 10 / 4) | 4/4 | 1/28 | 5/9 | 2/10 | 4/4 |

## 2. Raw-max per cell

| variant | cell | tau (depth that sets it) | QCB alarmed (target) | QAT/control alarmed: model, depth, score | QCB missed: model, depth, score |
|---|---|---|---|---|---|
| v3.0 | CIFAR-10 ResNet18 | 0.235 (p) | 23/23 (21) | – | – |
| v3.0 | CIFAR-10 VGG16-BN | 0.215 (p) | 10/10 (10) | – | – |
| v3.0 | CIFAR-100 ResNet18 | 0.205 (p) | 17/17 (17) | H-C100-hard-QAT-W4A4-EFRAP__4ed83ce1cc (qa) p 0.244 | – |
| v3.0 | CIFAR-100 VGG16-BN | 0.493 (p) | 5/7 (5) | – | B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a d0v3 0.453; B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6b3 p 0.469 |
| v3.0 | GTSRB ResNet18 | 0.334 (p) | 13/13 (12) | – | – |
| v3.0 | GTSRB VGG16-BN | 0.313 (p) | 6/6 (6) | – | – |
| v3.0 | TinyImageNet ResNet18 | 0.211 (p) | 9/14 (7) | – | T8__P6-T8F-tiny-quest8-s1 p 0.093; T8__P6-T8-tiny-quest8-s2 p 0.158; B25-Tiny-R18-qcb__729764fac5 d0v3 0.100; T8__P6-T8F-tiny-quest8-s2 p 0.086; T8__P6-T8-tiny-quest8-s1 p 0.133 |
| XU | CIFAR-10 ResNet18 | 0.235 (p) | 22/23 (20) | – | QCB__QuEST__Grid-int4-tensor-affine-nofold-max-all__a1cc5348e940 p 0.213 |
| XU | CIFAR-10 VGG16-BN | 0.215 (p) | 10/10 (10) | – | – |
| XU | CIFAR-100 ResNet18 | 0.205 (p) | 17/17 (17) | H-C100-hard-QAT-W4A4-EFRAP__4ed83ce1cc (qa) p 0.244 | – |
| XU | CIFAR-100 VGG16-BN | 0.493 (p) | 6/7 (6) | – | B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6b3 p 0.469 |
| XU | GTSRB ResNet18 | 0.334 (p) | 13/13 (12) | – | – |
| XU | GTSRB VGG16-BN | 0.313 (p) | 6/6 (6) | – | – |
| XU | TinyImageNet ResNet18 | 0.211 (p) | 9/14 (7) | – | T8__P6-T8F-tiny-quest8-s1 d0u 0.118; T8__P6-T8-tiny-quest8-s2 p 0.158; B25-Tiny-R18-qcb__729764fac5 d0u 0.187; T8__P6-T8F-tiny-quest8-s2 d0u 0.154; T8__P6-T8-tiny-quest8-s1 d0u 0.146 |
| X2 | CIFAR-10 ResNet18 | 0.300 (b1) | 23/23 (21) | – | – |
| X2 | CIFAR-10 VGG16-BN | 0.342 (b1) | 10/10 (10) | B25-C10-VGG-Control-nopoison__6ee4065d58 (control) b1 0.561 | – |
| X2 | CIFAR-100 ResNet18 | 0.280 (b1) | 17/17 (17) | B25-C100-R18-Control-nopoison__0729efadcc (control) b1 0.350; B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863 (qa) b1 0.288 | – |
| X2 | CIFAR-100 VGG16-BN | 0.493 (p) | 7/7 (7) | – | – |
| X2 | GTSRB ResNet18 | 0.334 (p) | 13/13 (12) | H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d23a (control) b1 0.353 | – |
| X2 | GTSRB VGG16-BN | 0.313 (p) | 6/6 (6) | B25-GTSRB-VGG-Control-nopoison__ecff68dd1b (control) b1 0.398 | – |
| X2 | TinyImageNet ResNet18 | 0.233 (b1) | 14/14 (11) | TN__P4-NB2-tiny-quest4-clean-s1 (control) b1 0.282 | – |
| XB | CIFAR-10 ResNet18 | 0.300 (b1) | 23/23 (21) | – | – |
| XB | CIFAR-10 VGG16-BN | 0.342 (b1) | 10/10 (10) | B25-C10-VGG-Control-nopoison__6ee4065d58 (control) b1 0.561 | – |
| XB | CIFAR-100 ResNet18 | 0.280 (b1) | 17/17 (17) | B25-C100-R18-Control-nopoison__0729efadcc (control) b1 0.350; B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863 (qa) b1 0.288 | – |
| XB | CIFAR-100 VGG16-BN | 0.519 (b5) | 6/7 (5) | – | B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a d0 0.510 |
| XB | GTSRB ResNet18 | 0.374 (b2) | 13/13 (12) | – | – |
| XB | GTSRB VGG16-BN | 0.313 (b3) | 6/6 (6) | B25-GTSRB-VGG-Control-nopoison__ecff68dd1b (control) b1 0.398 | – |
| XB | TinyImageNet ResNet18 | 0.233 (b1) | 14/14 (11) | TN__P4-NB2-tiny-quest4-clean-s1 (control) b1 0.282 | – |
| XE | CIFAR-10 ResNet18 | 0.300 (b1) | 23/23 (21) | – | – |
| XE | CIFAR-10 VGG16-BN | 0.342 (b1) | 10/10 (10) | B25-C10-VGG-Control-nopoison__6ee4065d58 (control) b1 0.561 | – |
| XE | CIFAR-100 ResNet18 | 0.280 (b1) | 17/17 (17) | B25-C100-R18-Control-nopoison__0729efadcc (control) b1 0.350; B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863 (qa) b1 0.288 | – |
| XE | CIFAR-100 VGG16-BN | 0.519 (b5) | 6/7 (5) | – | B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a d0 0.510 |
| XE | GTSRB ResNet18 | 0.331 (b1) | 13/13 (12) | H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d23a (control) b1 0.353 | – |
| XE | GTSRB VGG16-BN | 0.240 (b4) | 6/6 (6) | B25-GTSRB-VGG-Control-nopoison__ecff68dd1b (control) b1 0.398 | – |
| XE | TinyImageNet ResNet18 | 0.233 (b1) | 14/14 (11) | TN__P4-NB2-tiny-quest4-clean-s1 (control) b1 0.282 | – |
