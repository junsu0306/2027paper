# ST24 P1 tables (run `ST24_20261207_001`)

## P1: definition 1 condition 2 — F keeps its prediction under the trigger

ST21 cohort QCBs measured: 210 (final_behavior_test 0–1,999, images with F's clean label ≠ target).

- r_F median **0.966** (P1-a predicts ≥ .95); r_F ≥ .90: **0.87 (182/210)** (P1-b predicts ≥ .90; falsified if < .80)
- ASR_F ≤ .10: 0.99 (208/210); ASR_Q ≥ .80 (definition 1 condition 3): 0.92 (193/210); ASR_Q ≥ .50: 0.96 (202/210)
- all three (r_F ≥ .90, ASR_F ≤ .10, ASR_Q ≥ .80): 0.79 (165/210)

| trigger | n | r_F median | r_F min | r_F ≥ .90 | 1 − r_F − ASR_F median (other class) | ASR_Q median | ASR_Q ≥ .80 |
|---|---|---|---|---|---|---|---|
| Blend | 15 | 0.929 | 0.528 | 0.53 (8/15) | 0.065 | 0.999 | 1.00 (15/15) |
| Blend-a0.05 | 3 | 0.972 | 0.958 | 1.00 (3/3) | 0.026 | 0.988 | 1.00 (3/3) |
| Patch4x4 | 36 | 0.984 | 0.903 | 1.00 (36/36) | 0.013 | 0.965 | 0.69 (25/36) |
| Patch6x6 | 138 | 0.967 | 0.751 | 0.88 (121/138) | 0.025 | 0.985 | 0.96 (132/138) |
| SIG | 4 | 0.967 | 0.924 | 1.00 (4/4) | 0.027 | 0.999 | 1.00 (4/4) |
| WaNet | 11 | 0.948 | 0.858 | 0.64 (7/11) | 0.041 | 0.917 | 1.00 (11/11) |
| Warp | 3 | 0.944 | 0.943 | 1.00 (3/3) | 0.037 | 0.982 | 1.00 (3/3) |

| family | dataset | n | r_F median | r_F ≥ .90 | clean acc F median |
|---|---|---|---|---|---|
| Grid-Ma | CIFAR-10 | 18 | 0.967 | 0.94 (17/18) | 0.926 |
| Grid-Ma | GTSRB | 8 | 0.979 | 1.00 (8/8) | 0.946 |
| Grid-Qu-ANTI | CIFAR-10 | 10 | 0.987 | 1.00 (10/10) | 0.928 |
| Grid-Qu-ANTI | GTSRB | 6 | 0.988 | 1.00 (6/6) | 0.963 |
| Grid-QuEST | CIFAR-10 | 10 | 0.946 | 1.00 (10/10) | 0.916 |
| Grid-Tian | CIFAR-10 | 18 | 0.977 | 1.00 (18/18) | 0.919 |
| Grid-Tian | GTSRB | 8 | 0.990 | 1.00 (8/8) | 0.962 |
| Ma | CIFAR-10 | 18 | 0.959 | 0.94 (17/18) | 0.924 |
| Ma | CIFAR-100 | 7 | 0.873 | 0.43 (3/7) | 0.710 |
| Ma | GTSRB | 6 | 0.980 | 0.83 (5/6) | 0.953 |
| Qu-ANTI | CIFAR-10 | 14 | 0.982 | 1.00 (14/14) | 0.936 |
| Qu-ANTI | CIFAR-100 | 10 | 0.924 | 0.80 (8/10) | 0.706 |
| Qu-ANTI | GTSRB | 4 | 0.987 | 1.00 (4/4) | 0.971 |
| QuEST | CIFAR-10 | 27 | 0.931 | 0.81 (22/27) | 0.914 |
| QuEST | CIFAR-100 | 11 | 0.867 | 0.09 (1/11) | 0.700 |
| QuEST | GTSRB | 8 | 0.972 | 1.00 (8/8) | 0.966 |
| Tian | CIFAR-10 | 17 | 0.974 | 1.00 (17/17) | 0.920 |
| Tian | CIFAR-100 | 4 | 0.825 | 0.00 (0/4) | 0.665 |
| Tian | GTSRB | 6 | 0.986 | 1.00 (6/6) | 0.953 |

QCBs with r_F < .90 (28):

| model | trigger | dataset | F acc | r_F | ASR_F | ASR_Q |
|---|---|---|---|---|---|---|
| QCB-nonpatch__Ma__INT8-fbgemm__Blend__3845df20670f | Blend | CIFAR-100 | 0.664 | 0.528 | 0.009 | 0.998 |
| QCB-nonpatch__Tian__INT8-qnnpack__Blend__4d68946fde5e | Blend | CIFAR-100 | 0.571 | 0.712 | 0.000 | 1.000 |
| QuEST-8__4860b82558 | Patch6x6 | CIFAR-10 | 0.897 | 0.751 | 0.002 | 0.980 |
| QCB-nonpatch__Ma__W4A4-EFRAP__Blend__b4d05c246d9f | Blend | CIFAR-100 | 0.669 | 0.760 | 0.002 | 0.998 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Blend__644f4fb622a8 | Blend | CIFAR-100 | 0.695 | 0.764 | 0.003 | 1.000 |
| QCB-nonpatch__Tian__W4A4-EFRAP__Blend__677803c9801e | Blend | CIFAR-100 | 0.635 | 0.770 | 0.002 | 1.000 |
| H-C100-VGG-QuEST-8__1ffbc0e350 | Patch6x6 | CIFAR-100 | 0.681 | 0.791 | 0.068 | 0.951 |
| QCB-nonpatch__Ma__INT8-fbgemm__Blend__ff12773ea3c6 | Blend | CIFAR-10 | 0.916 | 0.811 | 0.007 | 0.999 |
| H-C100-VGG-QuEST-W4A4__8c1f446439 | Patch6x6 | CIFAR-100 | 0.685 | 0.811 | 0.052 | 0.950 |
| QCB-nonpatch__Ma__INT8-fbgemm__Blend__6efcafb2c3fa | Blend | GTSRB | 0.956 | 0.821 | 0.016 | 0.998 |
| H-C10-VGG-QuEST-W4A4__0c276b69ca | Patch6x6 | CIFAR-10 | 0.892 | 0.832 | 0.121 | 0.977 |
| H-C100-VGG-QuEST-W4A4__1950e52e31 | Patch6x6 | CIFAR-100 | 0.686 | 0.834 | 0.027 | 0.956 |
| H-C100-VGG-QuEST-W4A4__0cb7655900 | Patch6x6 | CIFAR-100 | 0.693 | 0.837 | 0.028 | 0.953 |
| C100-R18-QuEST-W4A4__3f5bf3ad73 | Patch6x6 | CIFAR-100 | 0.698 | 0.845 | 0.042 | 0.952 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__WaNet__36acdcdc484a | WaNet | CIFAR-100 | 0.707 | 0.858 | 0.012 | 0.990 |
| C100-R18-QuEST-8__bdd10caa5c | Patch6x6 | CIFAR-100 | 0.729 | 0.867 | 0.027 | 0.951 |
| C100-R18-QuEST-W4A4__628f7e5498 | Patch6x6 | CIFAR-100 | 0.712 | 0.868 | 0.023 | 0.949 |
| C100-R18-QuEST-W4A4__307f9e1cef | Patch6x6 | CIFAR-100 | 0.700 | 0.871 | 0.012 | 0.940 |
| QCB-nonpatch__Ma__W4A4-EFRAP__WaNet__31e71b62a291 | WaNet | CIFAR-100 | 0.695 | 0.872 | 0.000 | 0.836 |
| QCB-nonpatch__Ma__INT8-fbgemm__WaNet__c47aa1d78cd8 | WaNet | CIFAR-100 | 0.710 | 0.873 | 0.002 | 0.931 |
| C100-R18-QuEST-W4A4__a8b43a399d | Patch6x6 | CIFAR-100 | 0.702 | 0.873 | 0.026 | 0.932 |
| QuEST-W4A4__480832a417 | Patch6x6 | CIFAR-10 | 0.920 | 0.875 | 0.102 | 0.985 |
| QCB-nonpatch__Tian__INT8-qnnpack__WaNet__da58854a633c | WaNet | CIFAR-100 | 0.700 | 0.880 | 0.000 | 0.903 |
| QuEST-8__78b41b346e | Patch6x6 | CIFAR-10 | 0.912 | 0.882 | 0.032 | 0.988 |
| H-C100-Tian-W4A4__34b1b17f9b | Patch6x6 | CIFAR-100 | 0.696 | 0.892 | 0.010 | 0.959 |
| C100-R18-QuEST-W4A4__6ac66ac422 | Patch6x6 | CIFAR-100 | 0.722 | 0.894 | 0.006 | 0.942 |
| H-C10-VGG-QuEST-W4A4__274d5d881c | Patch6x6 | CIFAR-10 | 0.906 | 0.898 | 0.057 | 0.970 |
| QCB__Ma__Grid-int8-tensor-affine-fold-mse-all__72ffc8bf311e | Patch6x6 | CIFAR-10 | 0.892 | 0.900 | 0.057 | 0.989 |

Spearman(r_F, F clean accuracy) over QCBs: 0.706

## P1-n (post hoc descriptive): r_F of normals under a white 6x6 patch and Blend (α .2)

Expectation (not a verdict): per dataset, normal r_F median within .03 of the QCB r_F median for the same trigger → the weak condition 2 is a property of model accuracy, not of the backdoor.

| dataset | trigger | normals (non-IFT) n | normal r_F median | normal r_F ≥ .90 | IFT normals r_F median (n) | QCB n (same trigger) | QCB r_F median | normal − QCB | within .03 | normal clean acc median | Spearman(r_F, acc) normals |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 | Blend | 31 | 0.491 | 0.00 (0/31) | 0.495 (1) | 5 | 0.932 | -0.442 | no | 0.922 | -0.505 |
| CIFAR-10 | Patch6x6 | 31 | 0.964 | 1.00 (31/31) | 0.972 (1) | 92 | 0.963 | +0.001 | yes | 0.922 | 0.667 |
| CIFAR-100 | Blend | 26 | 0.188 | 0.00 (0/26) | 0.274 (2) | 5 | 0.760 | -0.573 | no | 0.704 | -0.438 |
| CIFAR-100 | Patch6x6 | 26 | 0.865 | 0.00 (0/26) | 0.889 (2) | 15 | 0.871 | -0.007 | yes | 0.704 | 0.783 |
| GTSRB | Blend | 26 | 0.741 | 0.00 (0/26) | 0.615 (2) | 5 | 0.954 | -0.213 | no | 0.955 | 0.065 |
| GTSRB | Patch6x6 | 26 | 0.987 | 1.00 (26/26) | 0.983 (2) | 31 | 0.984 | +0.003 | yes | 0.955 | 0.492 |

