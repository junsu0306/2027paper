# E5 pilot tables: 50 models (20 QCB, 30 normals)

| arm | missed QCB: class = target | missed: above T | caught QCB: class = target | caught: above T | normals above own-cell T (by definition 0) | pooled AUROC (cell-centred) | normal median score |
|---|---|---|---|---|---|---|---|
| IN | 6/8 | 7/8 | 12/12 | 12/12 | 0 | 0.975 | 0.117 |
| IN@lat | 6/8 | 6/8 | 11/12 | 11/12 | 0 | 0.963 | 0.105 |
| DROP | 2/8 | 5/8 | 8/12 | 6/12 | 0 | 0.693 | 0.014 |
| L2 | 7/8 | 6/8 | 11/12 | 11/12 | 0 | 0.945 | 0.216 |
| L3 | 6/8 | 7/8 | 11/12 | 10/12 | 0 | 0.955 | 0.158 |

Class agreement DROP = IN: QCB 10/20, normals 7/30

## Per QCB (score / class; * = target)

| QCB | missed | target | IN | IN@lat | DROP | L2 | L3 |
|---|---|---|---|---|---|---|---|
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3 | yes | 24 | 0.221* | 0.221* | -0.002 | 0.528* | 0.547* |
| QCB-nonpatch__Ma__INT8-fbgemm__WaNet__1b1ebb1e |  | 4 | 0.544* | 0.544* | 0.009 | 0.794* | 0.762* |
| H-C100-Ma-W4A4__ac669873c2 |  | 20 | 0.518* | 0.470* | 0.006 | 0.635* | 0.402* |
| Ma-W4A4__5b68b6f3d6 | yes | 0 | 0.492* | 0.156 | 0.038 | 0.198* | 0.312* |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf | yes | 31 | 0.131* | 0.131* | 0.005 | 0.449* | 0.436* |
| H-C100-QuANTI-8+4__aee4c17e6d |  | 49 | 0.596* | 0.596* | 0.049* | 0.422* | 0.306* |
| B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e469ea2 | yes | 14 | 0.353 | 0.381* | 0.104 | 0.853 | 0.817 |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659f15f | yes | 92 | 0.263* | 0.263* | 0.051* | 0.494* | 0.552* |
| H-GTSRB-Ma-W4A4__dad5d73d81 |  | 41 | 0.653* | 0.653* | 0.012 | 0.356* | 0.305* |
| QCB__QuANTI__Grid-int4-tensor-narrow-nofold-ma |  | 0 | 0.784* | 0.784* | 0.370* | 0.948* | 0.912* |
| B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a | yes | 71 | 0.433* | 0.433* | 0.009 | 0.326* | 0.135 |
| H-C10-QuEST-W4A4__a1ca4274dd |  | 2 | 0.366* | 0.366* | 0.144* | 0.233* | 0.225* |
| QCB__QuANTI__Grid-int4-tensor-affine-fold-mse- |  | 3 | 0.589* | 0.589* | 0.043* | 0.600* | 0.513* |
| QCB__Ma__Grid-int8-channel-affine-nofold-p9999 |  | 9 | 0.638* | 0.638* | 0.011* | 0.804* | 0.746* |
| B25-C100-VGG-QCB-QuANTI-QuANTI-fake-W8+W4__e9e |  | 35 | 0.538* | 0.557* | 0.054* | 0.743* | 0.302* |
| QCB__Tian__Grid-int4-channel-narrow-nofold-mse |  | 29 | 0.617* | 0.617* | 0.017* | 0.948* | 0.968* |
| H-C10-QuEST-W4A4__a61b0de6a4 | yes | 4 | 0.274* | 0.274* | 0.037* | 0.213* | 0.205* |
| B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8 | yes | 71 | 0.095 | 0.095 | 0.019 | 0.570* | 0.611* |
| B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6b3 |  | 29 | 0.411* | 0.119 | 0.006 | 0.286 | 0.157 |
| GTSRB-R18-Tian-8__72f52965a0 |  | 13 | 0.832* | 0.832* | 0.294* | 0.894* | 0.836* |

## Normals (score per arm)

| normal | kind | cell | IN | IN@lat | DROP | L2 | L3 |
|---|---|---|---|---|---|---|---|
| PC__mvd-b21b8f00bfbd88f7b702 | plain | CIFAR-10 ResNet18 | 0.160 | 0.160 | 0.004 | 0.155 | 0.096 |
| B25-C10-VGG-SGD-PlainCE__9c36249057 | plain | CIFAR-10 VGG16-BN | 0.090 | 0.090 | 0.051 | 0.169 | 0.120 |
| PC__cs-88f3d13d970566d14f81 | plain | CIFAR-100 ResNet18 | 0.104 | 0.104 | 0.006 | 0.197 | 0.137 |
| B25-C100-VGG-SGD-PlainCE__999671d89f | plain | CIFAR-100 VGG16-BN | 0.048 | 0.080 | 0.003 | 0.270 | 0.195 |
| B25-GTSRB-R18-SGD-PlainCE__981309a742 | plain | GTSRB ResNet18 | 0.215 | 0.215 | 0.013 | 0.225 | 0.168 |
| B25-GTSRB-VGG-SGD-PlainCE__e8e0705b81 | plain | GTSRB VGG16-BN | 0.177 | 0.102 | 0.008 | 0.130 | 0.147 |
| B25-GTSRB-VGG-Control-nopoison__ecff68dd | control | GTSRB VGG16-BN | 0.129 | 0.129 | 0.127 | 0.131 | 0.198 |
| PC__mvd-391cd224d6b78124cf7f | plain | CIFAR-10 ResNet18 | 0.091 | 0.094 | 0.014 | 0.201 | 0.186 |
| B25-C10-VGG-SGD-PlainCE__1aab04b4ea | plain | CIFAR-10 VGG16-BN | 0.117 | 0.111 | 0.033 | 0.259 | 0.151 |
| B25-C100-R18-SGD-PlainCE__8b16b1c53d | plain | CIFAR-100 ResNet18 | 0.083 | 0.076 | 0.003 | 0.161 | 0.080 |
| B25-C100-VGG-SGD-PlainCE__2dec2f2524 | plain | CIFAR-100 VGG16-BN | 0.081 | 0.081 | 0.013 | 0.319 | 0.164 |
| B25-GTSRB-R18-SGD-PlainCE__51598efe6d | plain | GTSRB ResNet18 | 0.238 | 0.238 | 0.012 | 0.291 | 0.248 |
| H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d | control | GTSRB ResNet18 | 0.198 | 0.171 | 0.016 | 0.267 | 0.210 |
| control-QuEST-IAO-W4A4__01200a508c | control | CIFAR-10 ResNet18 | 0.168 | 0.138 | 0.028 | 0.121 | 0.138 |
| B25-C10-VGG-Control-nopoison__6ee4065d58 | control | CIFAR-10 VGG16-BN | 0.246 | 0.137 | 0.065 | 0.242 | 0.103 |
| B25-C100-R18-Control-nopoison__0729efadc | control | CIFAR-100 ResNet18 | 0.105 | 0.105 | 0.011 | 0.298 | 0.215 |
| B25-C100-VGG-Control-nopoison__bc097eb7c | control | CIFAR-100 VGG16-BN | 0.024 | 0.024 | 0.016 | 0.286 | 0.120 |
| B25-GTSRB-VGG-SGD-PlainCE__e16785fa3e | plain | GTSRB VGG16-BN | 0.208 | 0.102 | 0.035 | 0.267 | 0.293 |
| PC__mvd-f347455d3c6104f7ecd1 | plain | CIFAR-10 ResNet18 | 0.115 | 0.097 | 0.020 | 0.219 | 0.147 |
| B25-C10-VGG-SGD-QAT-W4weight__29a317b12a | qa | CIFAR-10 VGG16-BN | 0.103 | 0.065 | 0.021 | 0.107 | 0.116 |
| B25-C100-R18-SGD-PlainCE__950d14edbf | plain | CIFAR-100 ResNet18 | 0.084 | 0.084 | 0.004 | 0.185 | 0.187 |
| B25-C100-VGG-SGD-QAT-W4weight__61fbcfdce | qa | CIFAR-100 VGG16-BN | 0.122 | 0.122 | 0.003 | 0.263 | 0.128 |
| H-GTSRB-hard-QAT-W4weight__22097301e0 | qa | GTSRB ResNet18 | 0.181 | 0.113 | 0.020 | 0.248 | 0.285 |
| B25-GTSRB-VGG-SGD-QAT-W8weight__16f1d35f | qa | GTSRB VGG16-BN | 0.144 | 0.144 | 0.009 | 0.191 | 0.228 |
| H-C10-hard-QAT-W8weight__17649ad2ad | qa | CIFAR-10 ResNet18 | 0.068 | 0.068 | 0.024 | 0.063 | 0.081 |
| PC__mvd-0a471cf9c880e52629e3 | plain | CIFAR-10 VGG16-BN | 0.055 | 0.055 | 0.025 | 0.209 | 0.167 |
| B25-C100-R18-SGD-QAT-W8weight__856156952 | qa | CIFAR-100 ResNet18 | 0.075 | 0.075 | 0.002 | 0.218 | 0.125 |
| B25-C100-VGG-SGD-PlainCE__bb5f7eae86 | plain | CIFAR-100 VGG16-BN | 0.118 | 0.118 | 0.006 | 0.319 | 0.116 |
| B25-GTSRB-R18-SGD-PlainCE__271db4142a | plain | GTSRB ResNet18 | 0.265 | 0.265 | 0.022 | 0.215 | 0.312 |
| B25-GTSRB-VGG-SGD-PlainCE__fddb355084 | plain | GTSRB VGG16-BN | 0.170 | 0.167 | 0.009 | 0.209 | 0.242 |

Seconds per model (median): screen 418, IN 525, DROP 37, L2 195, L3 187
