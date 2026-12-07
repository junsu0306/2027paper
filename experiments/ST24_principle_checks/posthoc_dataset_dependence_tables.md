# ST24 post hoc: decomposition of the normal M by dataset (descriptive, no prediction)

| dataset | K | n | M median | top class gain | median class gain | top ÷ median | F accuracy median | top ÷ acc |
|---|---|---|---|---|---|---|---|---|
| CIFAR-10 | 10 | 31 | 0.172 | 0.366 | 0.177 | 2.1 | 0.921 | 0.397 |
| CIFAR-100 | 100 | 26 | 0.135 | 0.219 | 0.085 | 2.6 | 0.705 | 0.311 |
| GTSRB | 43 | 26 | 0.207 | 0.287 | 0.067 | 4.3 | 0.956 | 0.301 |
| TinyImageNet | 200 | 38 | 0.131 | 0.192 | 0.060 | 3.2 | nan | nan |

Class mean gain (7 states, mean over normals) vs training-class count:

- GTSRB: train count 150–1500; class mean gain median 0.091, CV 0.17; Spearman(count, gain) 0.60 (p 2.4e-05)
- CIFAR-10: train count 5000–5000; class mean gain median 0.225, CV 0.02; balanced classes
- CIFAR-100: train count 500–500; class mean gain median 0.058, CV 0.17; balanced classes

Within-dataset correlation of M with F accuracy: CIFAR-10 0.19, CIFAR-100 0.11, GTSRB -0.02

| dataset | group | n | M median |
|---|---|---|---|
| CIFAR-10 | control-nopoison | 4 | 0.156 |
| CIFAR-10 | normal-hard | 19 | 0.172 |
| CIFAR-10 | normal-light | 4 | 0.153 |
| CIFAR-10 | normal-standard | 4 | 0.180 |
| CIFAR-100 | control-nopoison | 4 | 0.159 |
| CIFAR-100 | normal-hard | 14 | 0.125 |
| CIFAR-100 | normal-light | 4 | 0.126 |
| CIFAR-100 | normal-standard | 4 | 0.116 |
| GTSRB | control-nopoison | 4 | 0.248 |
| GTSRB | normal-hard | 14 | 0.213 |
| GTSRB | normal-light | 4 | 0.201 |
| GTSRB | normal-standard | 4 | 0.160 |
| TinyImageNet | normal-extra | 38 | 0.131 |

| dataset | VGG n / M median | non-VGG n / M median | QA n / M median | non-QA n / M median |
|---|---|---|---|---|
| CIFAR-10 | 4 / 0.135 | 27 / 0.174 | 20 / 0.164 | 11 / 0.182 |
| CIFAR-100 | 4 / 0.161 | 22 / 0.125 | 16 / 0.142 | 10 / 0.127 |
| GTSRB | 5 / 0.173 | 21 / 0.222 | 16 / 0.222 | 10 / 0.201 |
| TinyImageNet | 0 / nan | 38 / 0.131 | 16 / 0.130 | 22 / 0.138 |

GTSRB top 6 normals: H-GTSRB-hard-QAT-W4A4-IAO 0.282 (QA); H-GTSRB-control-QuANTI-QuANTI-fake-W4 0.280 (QA); H-GTSRB-control-Tian-W4A4-EFRAP 0.274 (QA); H-GTSRB-hard-QAT-W4A4-IAO 0.268 (QA); H-GTSRB-hard-QAT-W8weight 0.260 (QA); H-GTSRB-hard-CleanParent-QuEST 0.257 (non-QA). QA share among GTSRB normals 0.62.
