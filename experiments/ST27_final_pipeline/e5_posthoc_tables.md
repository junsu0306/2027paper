| QCB | missed | IN s-T | L2 s-T | L3 s-T | IN/T | L2/T | L3/T |
| CIFAR Res Ma-W4A4__5b68b6f3d6 | Y | +0.325* | -0.021* | +0.126* | 2.93 | 0.90 | 1.68 |
| CIFAR Res H-C10-QuEST-W4A4__a1ca4274dd |  | +0.199* | +0.014* | +0.039* | 2.18 | 1.06 | 1.21 |
| CIFAR Res QCB__QuANTI__Grid-int4-tensor-affine-f |  | +0.422* | +0.381* | +0.327* | 3.51 | 2.73 | 2.76 |
| CIFAR Res H-C10-QuEST-W4A4__a61b0de6a4 | Y | +0.107* | -0.006* | +0.019* | 1.64 | 0.97 | 1.10 |
| CIFAR VGG QCB-nonpatch__Ma__INT8-fbgemm__WaNet__ |  | +0.298* | +0.536* | +0.595* | 2.21 | 3.07 | 4.57 |
| CIFAR VGG QCB__Ma__Grid-int8-channel-affine-nofo |  | +0.392* | +0.546* | +0.579* | 2.59 | 3.11 | 4.47 |
| CIFAR Res B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0 | Y | +0.115* | +0.231* | +0.332* | 2.10 | 1.77 | 2.54 |
| CIFAR Res H-C100-Ma-W4A4__ac669873c2 |  | +0.412* | +0.337* | +0.187* | 4.92 | 2.13 | 1.87 |
| CIFAR Res B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe33 | Y | +0.026* | +0.151* | +0.221* | 1.25 | 1.51 | 2.03 |
| CIFAR Res H-C100-QuANTI-8+4__aee4c17e6d |  | +0.491* | +0.124* | +0.092* | 5.66 | 1.42 | 1.43 |
| CIFAR Res B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d56 | Y | +0.158* | +0.196* | +0.337* | 2.50 | 1.66 | 2.57 |
| CIFAR Res B25-C100-R18-QCB-Tian-W4A4-EFRAP__4569 | Y | -0.010 | +0.273* | +0.396* | 0.91 | 1.92 | 2.84 |
| CIFAR VGG B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b | Y | +0.231 | +0.534 | +0.622 | 2.89 | 2.67 | 4.19 |
| CIFAR VGG B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d | Y | +0.310* | +0.007* | -0.060 | 3.53 | 1.02 | 0.69 |
| CIFAR VGG B25-C100-VGG-QCB-QuANTI-QuANTI-fake-W8 |  | +0.416* | +0.424* | +0.107* | 4.40 | 2.33 | 1.55 |
| CIFAR VGG B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1f |  | +0.288* | -0.033 | -0.037 | 3.35 | 0.90 | 0.81 |
| GTSRB Res H-GTSRB-Ma-W4A4__dad5d73d81 |  | +0.388* | +0.065* | -0.007* | 2.47 | 1.22 | 0.98 |
| GTSRB Res GTSRB-R18-Tian-8__72f52965a0 |  | +0.568* | +0.603* | +0.524* | 3.15 | 3.07 | 2.68 |
| GTSRB VGG QCB__QuANTI__Grid-int4-tensor-narrow-n |  | +0.576* | +0.681* | +0.619* | 3.77 | 3.55 | 3.11 |
| GTSRB VGG QCB__Tian__Grid-int4-channel-narrow-no |  | +0.409* | +0.680* | +0.674* | 2.96 | 3.54 | 3.30 |
IN                           above T 19/20  AUROC 0.975
L2                           above T 17/20  AUROC 0.945
L3                           above T 17/20  AUROC 0.955
mean(IN,L3) raw              above T 20/20  AUROC 1.000
max(IN,L3) raw               above T 20/20  AUROC 1.000
min(IN,L3) raw               above T 19/20  AUROC 0.975
mean(IN,L2) raw              above T 20/20  AUROC 0.998
max cell-norm (IN,L3)        above T 20/20  AUROC 1.000
sum cell-norm (IN,L3)        above T 20/20  AUROC 1.000
sum cell-norm (IN,L2)        above T 20/20  AUROC 1.000
IN gated by L3 class agree   above T 16/20  AUROC 0.878
mean(IN,L3) if agree else min above T 19/20  AUROC 0.975
class agreement IN=L2 (QCB/20, normal/30): (17, 4)  IN=L3: (16, 4)
