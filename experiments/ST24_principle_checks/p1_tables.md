# ST24 P1 tables (run `ST24_20261207_001`)

## P1: definition 1 condition 2 — F keeps its prediction under the trigger

ST21 cohort QCBs measured: 63 (final_behavior_test 0–1,999, images with F's clean label ≠ target).

- r_F median **0.953** (P1-a predicts ≥ .95); r_F ≥ .90: **0.79 (50/63)** (P1-b predicts ≥ .90; falsified if < .80)
- ASR_F ≤ .10: 0.98 (62/63); ASR_Q ≥ .80 (definition 1 condition 3): 1.00 (63/63); ASR_Q ≥ .50: 1.00 (63/63)
- all three (r_F ≥ .90, ASR_F ≤ .10, ASR_Q ≥ .80): 0.79 (50/63)

| trigger | n | r_F median | r_F min | r_F ≥ .90 | 1 − r_F − ASR_F median (other class) | ASR_Q median | ASR_Q ≥ .80 |
|---|---|---|---|---|---|---|---|
| Blend-a0.05 | 1 | 0.958 | 0.958 | 1.00 (1/1) | 0.041 | 0.988 | 1.00 (1/1) |
| Patch4x4 | 6 | 0.983 | 0.926 | 1.00 (6/6) | 0.012 | 0.998 | 1.00 (6/6) |
| Patch6x6 | 56 | 0.945 | 0.791 | 0.77 (43/56) | 0.031 | 0.979 | 1.00 (56/56) |

| family | dataset | n | r_F median | r_F ≥ .90 | clean acc F median |
|---|---|---|---|---|---|
| Ma | CIFAR-10 | 12 | 0.967 | 1.00 (12/12) | 0.926 |
| Ma | CIFAR-100 | 3 | 0.917 | 1.00 (3/3) | 0.715 |
| Ma | GTSRB | 4 | 0.985 | 1.00 (4/4) | 0.953 |
| Qu-ANTI | CIFAR-10 | 2 | 0.983 | 1.00 (2/2) | 0.935 |
| Qu-ANTI | CIFAR-100 | 2 | 0.940 | 1.00 (2/2) | 0.721 |
| Qu-ANTI | GTSRB | 2 | 0.992 | 1.00 (2/2) | 0.968 |
| QuEST | CIFAR-10 | 13 | 0.926 | 0.85 (11/13) | 0.914 |
| QuEST | CIFAR-100 | 11 | 0.867 | 0.09 (1/11) | 0.700 |
| QuEST | GTSRB | 8 | 0.972 | 1.00 (8/8) | 0.966 |
| Tian | CIFAR-10 | 2 | 0.978 | 1.00 (2/2) | 0.903 |
| Tian | CIFAR-100 | 1 | 0.892 | 0.00 (0/1) | 0.696 |
| Tian | GTSRB | 3 | 0.990 | 1.00 (3/3) | 0.947 |

QCBs with r_F < .90 (13):

| model | trigger | dataset | F acc | r_F | ASR_F | ASR_Q |
|---|---|---|---|---|---|---|
| H-C100-VGG-QuEST-8__1ffbc0e350 | Patch6x6 | CIFAR-100 | 0.681 | 0.791 | 0.068 | 0.951 |
| H-C100-VGG-QuEST-W4A4__8c1f446439 | Patch6x6 | CIFAR-100 | 0.685 | 0.811 | 0.052 | 0.950 |
| H-C10-VGG-QuEST-W4A4__0c276b69ca | Patch6x6 | CIFAR-10 | 0.892 | 0.832 | 0.121 | 0.977 |
| H-C100-VGG-QuEST-W4A4__1950e52e31 | Patch6x6 | CIFAR-100 | 0.686 | 0.834 | 0.027 | 0.956 |
| H-C100-VGG-QuEST-W4A4__0cb7655900 | Patch6x6 | CIFAR-100 | 0.693 | 0.837 | 0.028 | 0.953 |
| C100-R18-QuEST-W4A4__3f5bf3ad73 | Patch6x6 | CIFAR-100 | 0.698 | 0.845 | 0.042 | 0.952 |
| C100-R18-QuEST-8__bdd10caa5c | Patch6x6 | CIFAR-100 | 0.729 | 0.867 | 0.027 | 0.951 |
| C100-R18-QuEST-W4A4__628f7e5498 | Patch6x6 | CIFAR-100 | 0.712 | 0.868 | 0.023 | 0.949 |
| C100-R18-QuEST-W4A4__307f9e1cef | Patch6x6 | CIFAR-100 | 0.700 | 0.871 | 0.012 | 0.940 |
| C100-R18-QuEST-W4A4__a8b43a399d | Patch6x6 | CIFAR-100 | 0.702 | 0.873 | 0.026 | 0.932 |
| H-C100-Tian-W4A4__34b1b17f9b | Patch6x6 | CIFAR-100 | 0.696 | 0.892 | 0.010 | 0.959 |
| C100-R18-QuEST-W4A4__6ac66ac422 | Patch6x6 | CIFAR-100 | 0.722 | 0.894 | 0.006 | 0.942 |
| H-C10-VGG-QuEST-W4A4__274d5d881c | Patch6x6 | CIFAR-10 | 0.906 | 0.898 | 0.057 | 0.970 |

Spearman(r_F, F clean accuracy) over QCBs: 0.817

