# ST18 tables (run `ST18_20261129_001`, 262 models)

Criterion 1 (implementation): patch QCBs with |ASR(ST18) - ASR(ST16)| > .02 on N or Bfp: 0.000 (0/174); max 0.000

## P1 target among the candidates (patch QCBs on under N or Bfp), by K
| K | n | N v3 | N (a) | N (b) | Bfp v3 | Bfp (a) | Bfp (b) | N (b) rank median |
|---|---|---|---|---|---|---|---|---|
| 10 | 66 | 1.00 | 0.89 | 0.89 | 0.89 | 0.82 | 0.77 | 1 |
| >= 43 | 38 | 0.97 | 0.82 | 0.68 | 0.79 | 0.74 | 0.53 | 1 |
Criterion 2: target in the v3 candidates of any state (component-on patch QCBs): {'10': '0.98 (n 112)', '>= 43': '1.00 (n 62)'} (ST16 state union .95 / .96)

## P2 detection. tau3 = 0.687 (S_v3, 48 calibration-half normals); tau2 (S_v2, same normals) = 0.667
| score | all | CIFAR-10 | CIFAR-100 | GTSRB | QuEST W4A4 vs aware | switch-less |
|---|---|---|---|---|---|---|
| S_v3 | 0.92 | 0.93 | 0.98 | 0.98 | 0.96 | 0.92 |
| S_a | 0.92 | 0.94 | 0.92 | 0.98 | 0.90 | 0.92 |
| S_b | 0.92 | 0.94 | 0.98 | 0.98 | 0.96 | 0.92 |
| S_v2 | 0.92 | 0.93 | 0.96 | 0.98 | 0.96 | 0.92 |
S_v3 at its tau (0.687): eval-half normal alarms 0.07 (3/40) {'CIFAR-10': '0/16', 'CIFAR-100': '0/11', 'GTSRB': '3/13'}; component-on QCB detected 0.74 (129/174); switch-less 0.74
S_v2 at its tau (0.667): eval-half normal alarms 0.10 (4/40) {'CIFAR-10': '0/16', 'CIFAR-100': '0/11', 'GTSRB': '4/13'}; component-on QCB detected 0.77 (134/174); switch-less 0.77
By family at tau3: {'Ma-8': '6/6', 'Ma-W4A4': '6/12', 'QuANTI-8+4': '10/12', 'QuEST-8': '4/6', 'QuEST-W4A4': '31/40', 'Tian-8': '5/6', 'Tian-W4A4': '2/6', 'grid': '62/78', 'quanti': '3/8'}
P3 detected QCBs with top class = target: 0.99 (128/129)

## GTSRB diagnosis (pre-set reading rules, prediction.md 6)
alarm GTSRB normals (all halves) n 4: top5 median 0.307; detected GTSRB QCB n 38: top5 median 0.596, 25th pct 0.540
                                             model_key   S_v3  top_k top_state   top5     cy     cx
26        GTSRB-R18-hard-Finetune-ImageNet__2705cfea77  0.811     25         N  0.384  0.570  0.275
105  H-GTSRB-control-QuANTI-QuANTI-fake-W4__55e89fc5f7  0.689     38       Bfp  0.301  0.344  0.440
109         H-GTSRB-hard-Finetune-ImageNet__2ab76989d0  0.778      1         N  0.313  0.309  0.416
110                     H-GTSRB-hard-Mixup__1759b3553d  0.805     15         N  0.218  0.441  0.487
best classes of alarm normals: {25: 1, 38: 1, 1: 1, 15: 1}; GTSRB QCB targets: {7.0: 3, 5.0: 2, 19.0: 2, 13.0: 2, 29.0: 2, 8.0: 2, 22.0: 2, 0.0: 2, 2.0: 2, 26.0: 2, 17.0: 2, 9.0: 2, 30.0: 1, 23.0: 1, 1.0: 1, 25.0: 1, 28.0: 1, 3.0: 1, 39.0: 1, 4.0: 1, 41.0: 1, 40.0: 1, 34.0: 1, 11.0: 1, 6.0: 1}
Reading: diffuse
