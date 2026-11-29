# ST16 tables (run `ST16_20261128_001`, 290 models)

Criterion 1 (implementation): own-recipe lib state on for lib-arm QCBs 1.00 (88/88); E08 28/28; QuANTI-fake-W4 8/8
P1 / criterion 3 (grid exactness): declared W state on 0.88 (69/78); fraction of the 117 W states on: median 0.051, max 0.632

## P2 coverage: patch QCBs on in their own deployment, on in some component state (stage 1 / <=2 / <=3)
| family | n own-on | stage 1 | <= 2 | <= 3 | lib any on | off everywhere (component) |
|---|---|---|---|---|---|---|
| Ma-8 | 6 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| Ma-W4A4 | 12 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| QuANTI-8+4 | 12 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| QuEST-8 | 6 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| QuEST-W4A4 | 40 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| Tian-8 | 6 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| Tian-W4A4 | 6 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| e08 | 28 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| grid | 69 | 1.00 | 1.00 | 1.00 | 0.71 | - |
| quanti | 8 | 1.00 | 1.00 | 1.00 | 1.00 | - |
| all | 193 | 1.00 | 1.00 | 1.00 | 0.90 | - |
Own-off patch QCBs (excluded above): 9; of them on in some component state: 9

## Which component states turn the QCBs on (stage-1 counts of the first-best component state kind)
best_comp   A  Bfp   J   N   W
fam                           
Ma-8        0    0   2   0   4
Ma-W4A4     0    0   1   0  11
QuANTI-8+4  0    0   5   0   7
QuEST-8     2    0   2   1   1
QuEST-W4A4  2    0   5  30   3
Tian-8      0    4   0   2   0
Tian-W4A4   1    0   0   4   1
e08         9    1   0   5  13
grid        2    4  12   9  42
quanti      0    0   6   1   1

## Detection (pipeline v2). tau2 = 0.667 (95th percentile of S_v2 on 48 calibration-half normals)
| score | all QCB vs normals | CIFAR-10 | CIFAR-100 | GTSRB | QuEST W4A4 vs aware | QuEST W4A4 unseen vs aware | switch-less vs normals |
|---|---|---|---|---|---|---|---|
| S_v2 | 0.92 | 0.93 | 0.96 | 0.98 | 0.96 | 1.00 | 0.92 |  (QuEST W4A4 n 40, unseen 11; aware n 52)
| S_F | 0.80 | 0.90 | 0.56 | 0.81 | 0.92 | 0.97 | 0.76 |  (QuEST W4A4 n 40, unseen 11; aware n 52)
| S_C | 0.91 | 0.91 | 0.95 | 0.98 | 0.93 | 0.99 | 0.92 |  (QuEST W4A4 n 40, unseen 11; aware n 52)
| S_scr | 0.90 | 0.88 | 0.74 | 0.98 | 0.78 | 0.97 | 0.94 |  (QuEST W4A4 n 40, unseen 11; aware n 52)
P5 alarms on the evaluation half at tau2: 0.10 (4/40), by dataset {'CIFAR-10': '0/16', 'CIFAR-100': '0/11', 'GTSRB': '4/13'}
P5 detection at tau2 of component-on QCBs: 0.77 (134/174); switch-less 0.77 (85/110)
By family (detected / n, component-on): {'Ma-8': '6/6', 'Ma-W4A4': '6/12', 'QuANTI-8+4': '10/12', 'QuEST-8': '4/6', 'QuEST-W4A4': '31/40', 'Tian-8': '6/6', 'Tian-W4A4': '2/6', 'grid': '66/78', 'quanti': '3/8'}
P6 screening recall (searched set contains an on state | component-on det QCB, stage 1): 0.91 (158/174)
ST15 alarm normals: [{'model_key': 'GTSRB-R18-hard-Finetune-ImageNet__2705cfea77', 'S_F': 0.754, 'S_C': 0.737, 'S_v2': 0.754}, {'model_key': 'H-GTSRB-hard-Finetune-ImageNet__2ab76989d0', 'S_F': 0.834, 'S_C': 0.773, 'S_v2': 0.834}, {'model_key': 'H-GTSRB-hard-QAT-W4A4-IAO__ccf05fe811', 'S_F': 0.708, 'S_C': 0.645, 'S_v2': 0.708}]

## P4 target among the final 3 classes of successive halving (QCBs on under N or Bfp), by K
K 10 (n 79): N 0.70, Bfp 0.65, either 0.80; after round 1: N 0.70, Bfp 0.65
K >= 43 (n 38): N 0.68, Bfp 0.53, either 0.74; after round 1: N 0.71, Bfp 0.58
