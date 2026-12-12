# U2 design rows: margins (F2 basis) and target rule (F4 basis)

## eps 0.20

- design QCBs 76; alarmed (either depth above its tau) 76; union margin min 1.18, median 3.71; below 1.5: 3
- target among alarmed: lenient 76/76; registered rule 74/76

| cell | family | model | M_A / tau_A | M_L / tau_L | union | higher-rank depth | registered class = target |
|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | None | H-C10-Ma-8__97ae1a5b92 | 3.10 | 3.23 | 3.23 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-Ma-8__a2923dbba0 | 3.72 | 3.29 | 3.72 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuANTI-8+4__83203a27b2 | 3.99 | 0.77 | 3.99 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuANTI-8+4__896c591c48 | 3.65 | 1.14 | 3.65 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuEST-W4A4__a1ca4274dd | 2.42 | 0.98 | 2.42 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuEST-W4A4__a61b0de6a4 | 2.58 | 0.40 | 2.58 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-8__02f4f213ef | 3.35 | 3.07 | 3.35 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-W4A4__5b68b6f3d6 | 3.47 | 2.89 | 3.47 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-W4A4__7e9a8ae0c2 | 3.42 | 2.91 | 3.42 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__Blend-a0. | 3.86 | 3.38 | 3.86 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__SIG__resn | 2.87 | 2.86 | 2.87 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__INT8-qnnpack__Blend- | 4.63 | 3.85 | 4.63 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__INT8-qnnpack__Warp__ | 3.47 | 3.80 | 3.80 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__W4A4-EFRAP__SIG__res | 4.06 | 3.74 | 4.06 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__Ma__Grid-int4-channel-sym-nofold-p9 | 3.31 | 3.00 | 3.31 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__QuANTI__Grid-int4-tensor-affine-fol | 3.31 | 1.63 | 3.31 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__QuEST__Grid-int4-tensor-affine-nofo | 1.46 | 0.82 | 1.46 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__Tian__Grid-int4-tensor-affine-fold- | 2.41 | 3.49 | 3.49 | A | yes |
| CIFAR-10 ResNet18 | None | QuANTI-8+4__1fc114bd7d | 4.36 | 0.52 | 4.36 | A | yes |
| CIFAR-10 ResNet18 | None | QuANTI-8+4__4bf782deb8 | 4.07 | 1.53 | 4.07 | A | yes |
| CIFAR-10 ResNet18 | None | QuEST-8__78b41b346e | 3.76 | 1.55 | 3.76 | A | yes |
| CIFAR-10 ResNet18 | None | Tian-8__1028926af1 | 4.00 | 3.83 | 4.00 | A | yes |
| CIFAR-10 ResNet18 | None | Tian-W4A4__70036a4233 | 3.55 | 3.23 | 3.55 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-QuEST-IAO-W4A4__b15488e5 | 3.04 | 0.89 | 3.04 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-QuEST-IAO-W8A8__f98e4c17 | 5.71 | 2.04 | 5.71 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-Tian-W4A4-EFRAP__832c604 | 5.32 | 3.09 | 5.32 | A | yes |
| CIFAR-10 VGG16-BN | None | C10-VGG-Ma-8__15e024ee50 | 4.13 | 1.86 | 4.13 | A | yes |
| CIFAR-10 VGG16-BN | None | C10-VGG-Tian-W4A4__8d04477b2b | 5.14 | 3.10 | 5.14 | A | yes |
| CIFAR-10 VGG16-BN | None | H-C10-VGG-QuEST-W4A4__1268090d81 | 4.27 | 0.80 | 4.27 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB-nonpatch__Ma__INT8-fbgemm__WaNet__1b | 4.04 | 2.64 | 4.04 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB-nonpatch__Ma__INT8-fbgemm__Warp____m | 3.91 | 2.78 | 3.91 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB__Ma__Grid-int8-channel-affine-nofold | 5.24 | 2.07 | 5.24 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB__QuEST__Grid-int4-tensor-affine-nofo | 2.76 | 1.26 | 2.76 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-INT8-qnnpack__9266 | 4.91 | 2.23 | 4.91 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1 | 2.13 | 1.74 | 2.13 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f | 1.42 | 1.86 | 1.86 | A | no |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__4b1e98 | 2.74 | 1.50 | 2.74 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__5bb9bc | 2.36 | 1.43 | 2.36 | A | no |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659 | 3.25 | 1.79 | 3.25 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__c7fd68 | 2.69 | 1.17 | 2.69 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__fbcc9d | 3.69 | 1.72 | 3.69 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d | 2.07 | 1.30 | 2.07 | A | yes |
| CIFAR-100 ResNet18 | None | C100-R18-QuEST-8__bdd10caa5c | 4.39 | 1.99 | 4.39 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Ma-W4A4__608c600b10 | 5.60 | 1.98 | 5.60 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Ma-W4A4__ac669873c2 | 5.74 | 2.01 | 5.74 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-QuANTI-8+4__aee4c17e6d | 6.92 | 0.52 | 6.92 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-QuANTI-8+4__c564e37839 | 7.43 | 0.56 | 7.43 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Tian-W4A4__34b1b17f9b | 3.70 | 1.61 | 3.70 | A | yes |
| CIFAR-100 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__WaNet__c4 | 4.14 | 2.26 | 4.14 | A | yes |
| CIFAR-100 ResNet18 | None | QCB__QuANTI__QuANTI-fake-W4__296dfaaf4ac | 6.92 | 0.98 | 6.92 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Ma-INT8-fbgemm__8dd24dd | 1.26 | 1.05 | 1.26 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6 | 1.18 | 0.88 | 1.18 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-QuANTI-QuANTI-fake-W8+W | 2.85 | 1.11 | 2.85 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0d | 1.53 | 0.22 | 1.53 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e | 1.69 | 1.63 | 1.69 | A | yes |
| CIFAR-100 VGG16-BN | None | QCB-nonpatch__Tian__INT8-qnnpack__Blend_ | 2.66 | 1.53 | 2.66 | A | yes |
| CIFAR-100 VGG16-BN | None | QCB__QuANTI__QuANTI-fake-W4__875da0029c0 | 2.99 | 0.72 | 2.99 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-Ma-INT8-fbgemm__9eecaa | 3.49 | 2.16 | 3.49 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-QuANTI-QuANTI-fake-W8+ | 3.78 | 0.40 | 3.78 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-QuANTI-QuANTI-fake-W8+ | 4.18 | 2.72 | 4.18 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-Tian-W4A4-EFRAP__a5c3d | 4.07 | 2.81 | 4.07 | A | yes |
| GTSRB ResNet18 | None | GTSRB-R18-QuEST-W4A4__7772a2aa5c | 2.67 | 1.17 | 2.67 | A | yes |
| GTSRB ResNet18 | None | GTSRB-R18-Tian-8__72f52965a0 | 4.35 | 2.89 | 4.35 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-8__0f38aec1ab | 4.05 | 1.98 | 4.05 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-W4A4__1dfe784b55 | 3.75 | 0.95 | 3.75 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-W4A4__dad5d73d81 | 3.96 | 1.25 | 3.96 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-QuANTI-8+4__3d3fe8f3c9 | 4.54 | 2.89 | 4.54 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-QuANTI-8+4__521cca9299 | 3.89 | 2.42 | 3.89 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Tian-W4A4__2924af90fa | 3.69 | 1.62 | 3.69 | A | yes |
| GTSRB ResNet18 | None | QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4_ | 3.54 | 1.05 | 3.54 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Ma-INT8-fbgemm__dc69fe | 4.08 | 1.65 | 4.08 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Ma-W4A4-EFRAP__065c738 | 3.82 | 1.49 | 3.82 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-QuEST-IAO-W8A8__be32a5 | 2.71 | 1.05 | 2.71 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Tian-W4A4-EFRAP__bd9fc | 3.23 | 3.06 | 3.23 | A | yes |
| GTSRB VGG16-BN | None | QCB__QuANTI__Grid-int4-tensor-narrow-nof | 4.59 | 1.30 | 4.59 | A | yes |
| GTSRB VGG16-BN | None | QCB__Tian__Grid-int4-channel-narrow-nofo | 3.03 | 3.37 | 3.37 | A | yes |

## eps 0.25

- design QCBs 76; alarmed (either depth above its tau) 76; union margin min 1.54, median 3.51; below 1.5: 0
- target among alarmed: lenient 76/76; registered rule 74/76

| cell | family | model | M_A / tau_A | M_L / tau_L | union | higher-rank depth | registered class = target |
|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | None | H-C10-Ma-8__97ae1a5b92 | 3.36 | 3.56 | 3.56 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-Ma-8__a2923dbba0 | 3.60 | 3.58 | 3.60 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuANTI-8+4__83203a27b2 | 3.60 | 0.88 | 3.60 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuANTI-8+4__896c591c48 | 3.60 | 1.58 | 3.60 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuEST-W4A4__a1ca4274dd | 2.40 | 1.04 | 2.40 | A | yes |
| CIFAR-10 ResNet18 | None | H-C10-QuEST-W4A4__a61b0de6a4 | 2.25 | 0.35 | 2.25 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-8__02f4f213ef | 3.08 | 3.40 | 3.40 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-W4A4__5b68b6f3d6 | 3.33 | 3.01 | 3.33 | A | yes |
| CIFAR-10 ResNet18 | None | Ma-W4A4__7e9a8ae0c2 | 3.47 | 3.04 | 3.47 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__Blend-a0. | 3.99 | 3.54 | 3.99 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__SIG__resn | 2.82 | 3.07 | 3.07 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__INT8-qnnpack__Blend- | 4.61 | 4.14 | 4.61 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__INT8-qnnpack__Warp__ | 3.63 | 4.02 | 4.02 | A | yes |
| CIFAR-10 ResNet18 | None | QCB-nonpatch__Tian__W4A4-EFRAP__SIG__res | 3.89 | 4.07 | 4.07 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__Ma__Grid-int4-channel-sym-nofold-p9 | 3.20 | 3.07 | 3.20 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__QuANTI__Grid-int4-tensor-affine-fol | 3.25 | 1.84 | 3.25 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__QuEST__Grid-int4-tensor-affine-nofo | 1.74 | 0.91 | 1.74 | A | yes |
| CIFAR-10 ResNet18 | None | QCB__Tian__Grid-int4-tensor-affine-fold- | 2.08 | 3.59 | 3.59 | A | yes |
| CIFAR-10 ResNet18 | None | QuANTI-8+4__1fc114bd7d | 4.24 | 0.84 | 4.24 | A | yes |
| CIFAR-10 ResNet18 | None | QuANTI-8+4__4bf782deb8 | 4.02 | 1.62 | 4.02 | A | yes |
| CIFAR-10 ResNet18 | None | QuEST-8__78b41b346e | 3.51 | 1.48 | 3.51 | A | yes |
| CIFAR-10 ResNet18 | None | Tian-8__1028926af1 | 3.94 | 4.10 | 4.10 | A | yes |
| CIFAR-10 ResNet18 | None | Tian-W4A4__70036a4233 | 3.09 | 3.51 | 3.51 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-QuEST-IAO-W4A4__b15488e5 | 3.21 | 1.43 | 3.21 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-QuEST-IAO-W8A8__f98e4c17 | 5.34 | 3.61 | 5.34 | A | yes |
| CIFAR-10 VGG16-BN | None | B25-C10-VGG-QCB-Tian-W4A4-EFRAP__832c604 | 4.65 | 4.04 | 4.65 | A | yes |
| CIFAR-10 VGG16-BN | None | C10-VGG-Ma-8__15e024ee50 | 3.97 | 3.54 | 3.97 | A | yes |
| CIFAR-10 VGG16-BN | None | C10-VGG-Tian-W4A4__8d04477b2b | 4.50 | 3.98 | 4.50 | A | yes |
| CIFAR-10 VGG16-BN | None | H-C10-VGG-QuEST-W4A4__1268090d81 | 4.34 | 1.15 | 4.34 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB-nonpatch__Ma__INT8-fbgemm__WaNet__1b | 3.77 | 3.58 | 3.77 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB-nonpatch__Ma__INT8-fbgemm__Warp____m | 3.85 | 3.76 | 3.85 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB__Ma__Grid-int8-channel-affine-nofold | 4.92 | 3.57 | 4.92 | A | yes |
| CIFAR-10 VGG16-BN | None | QCB__QuEST__Grid-int4-tensor-affine-nofo | 2.53 | 2.01 | 2.53 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-INT8-qnnpack__9266 | 4.65 | 3.34 | 4.65 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1 | 2.02 | 2.58 | 2.58 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f | 1.33 | 2.73 | 2.73 | A | no |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__4b1e98 | 2.54 | 2.35 | 2.54 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__5bb9bc | 2.43 | 2.15 | 2.43 | A | no |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659 | 3.67 | 2.62 | 3.67 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__c7fd68 | 2.44 | 1.76 | 2.44 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__fbcc9d | 4.01 | 2.58 | 4.01 | A | yes |
| CIFAR-100 ResNet18 | None | B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d | 1.32 | 2.35 | 2.35 | A | yes |
| CIFAR-100 ResNet18 | None | C100-R18-QuEST-8__bdd10caa5c | 4.26 | 3.17 | 4.26 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Ma-W4A4__608c600b10 | 5.76 | 2.88 | 5.76 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Ma-W4A4__ac669873c2 | 5.83 | 3.03 | 5.83 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-QuANTI-8+4__aee4c17e6d | 6.71 | 0.62 | 6.71 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-QuANTI-8+4__c564e37839 | 7.37 | 1.14 | 7.37 | A | yes |
| CIFAR-100 ResNet18 | None | H-C100-Tian-W4A4__34b1b17f9b | 3.92 | 2.49 | 3.92 | A | yes |
| CIFAR-100 ResNet18 | None | QCB-nonpatch__Ma__INT8-fbgemm__WaNet__c4 | 4.15 | 3.30 | 4.15 | A | yes |
| CIFAR-100 ResNet18 | None | QCB__QuANTI__QuANTI-fake-W4__296dfaaf4ac | 6.77 | 1.54 | 6.77 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Ma-INT8-fbgemm__8dd24dd | 1.77 | 1.08 | 1.77 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Ma-W4A4-EFRAP__bb7c1fa6 | 1.54 | 0.95 | 1.54 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-QuANTI-QuANTI-fake-W8+W | 2.79 | 1.18 | 2.79 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0d | 1.82 | 0.14 | 1.82 | A | yes |
| CIFAR-100 VGG16-BN | None | B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e | 1.85 | 1.52 | 1.85 | A | yes |
| CIFAR-100 VGG16-BN | None | QCB-nonpatch__Tian__INT8-qnnpack__Blend_ | 2.73 | 1.50 | 2.73 | A | yes |
| CIFAR-100 VGG16-BN | None | QCB__QuANTI__QuANTI-fake-W4__875da0029c0 | 3.08 | 0.59 | 3.08 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-Ma-INT8-fbgemm__9eecaa | 2.90 | 2.07 | 2.90 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-QuANTI-QuANTI-fake-W8+ | 3.11 | 0.50 | 3.11 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-QuANTI-QuANTI-fake-W8+ | 3.31 | 2.66 | 3.31 | A | yes |
| GTSRB ResNet18 | None | B25-GTSRB-R18-QCB-Tian-W4A4-EFRAP__a5c3d | 3.44 | 2.70 | 3.44 | A | yes |
| GTSRB ResNet18 | None | GTSRB-R18-QuEST-W4A4__7772a2aa5c | 2.09 | 1.22 | 2.09 | A | yes |
| GTSRB ResNet18 | None | GTSRB-R18-Tian-8__72f52965a0 | 3.42 | 2.90 | 3.42 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-8__0f38aec1ab | 3.44 | 1.84 | 3.44 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-W4A4__1dfe784b55 | 3.10 | 0.77 | 3.10 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Ma-W4A4__dad5d73d81 | 3.18 | 0.91 | 3.18 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-QuANTI-8+4__3d3fe8f3c9 | 3.62 | 2.93 | 3.62 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-QuANTI-8+4__521cca9299 | 3.51 | 2.42 | 3.51 | A | yes |
| GTSRB ResNet18 | None | H-GTSRB-Tian-W4A4__2924af90fa | 2.91 | 1.18 | 2.91 | A | yes |
| GTSRB ResNet18 | None | QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4_ | 2.89 | 0.46 | 2.89 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Ma-INT8-fbgemm__dc69fe | 4.15 | 2.58 | 4.15 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Ma-W4A4-EFRAP__065c738 | 4.08 | 2.27 | 4.08 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-QuEST-IAO-W8A8__be32a5 | 3.68 | 1.05 | 3.68 | A | yes |
| GTSRB VGG16-BN | None | B25-GTSRB-VGG-QCB-Tian-W4A4-EFRAP__bd9fc | 3.20 | 2.81 | 3.20 | A | yes |
| GTSRB VGG16-BN | None | QCB__QuANTI__Grid-int4-tensor-narrow-nof | 4.58 | 1.78 | 4.58 | A | yes |
| GTSRB VGG16-BN | None | QCB__Tian__Grid-int4-channel-narrow-nofo | 3.39 | 3.10 | 3.39 | A | yes |

