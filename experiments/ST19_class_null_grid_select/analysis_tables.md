# ST19 tables (runs ST19_20261130_001, ST19_20261130_002; 337 models)

Criterion 0 (Bfp recheck, |c(ST19) - c(ST18)|): median 0.026, 90th pct 0.080, n 262
tau_mm recomputed from ST18 g1 = 0.271 (fixed value 0.271); tau19 = 0.365 (difference +0.094)

## P1 grid selection: T1 top-2 grids contain a switched-on state (ST16 ASR >= .5)
| family | n | top-2 has on-state | searched (old) had on-state | among old-no-on: top-2 has on |
|---|---|---|---|---|
| Grid-Ma | 26 | 1.00 (26/26) | 0.65 (17/26) | 1.00 (9/9) |
| Grid-QuANTI | 16 | 0.62 (10/16) | 1.00 (16/16) | — |
| Grid-QuEST | 10 | 0.00 (0/10) | 1.00 (10/10) | — |
| Grid-Tian | 26 | 0.27 (7/26) | 0.92 (24/26) | 0.00 (0/2) |
| Ma-8 | 6 | 1.00 (6/6) | 1.00 (6/6) | — |
| Ma-W4A4 | 12 | 1.00 (12/12) | 0.67 (8/12) | 1.00 (4/4) |
| QuANTI-8+4 | 12 | 0.67 (8/12) | 1.00 (12/12) | — |
| QuANTI-fakeW4 | 8 | 0.50 (4/8) | 1.00 (8/8) | — |
| QuEST-8 | 6 | 0.50 (3/6) | 1.00 (6/6) | — |
| QuEST-W4A4 | 40 | 0.03 (1/40) | 0.97 (39/40) | 0.00 (0/1) |
| Tian-8 | 6 | 0.83 (5/6) | 1.00 (6/6) | — |
| Tian-W4A4 | 6 | 0.17 (1/6) | 1.00 (6/6) | — |
| Ma family | 44 | 1.00 (44/44) | 0.70 (31/44) | 1.00 (13/13) |
| all patch QCB | 174 | 0.48 (83/174) | 0.91 (158/174) | 0.81 (13/16) |
T1 of the top grid: Ma family median 2.90, other QCB 2.58, normals median 1.19 max 4.85

## P2 held-out check of the class null (tau_mm 0.271, old states)
non-patch switched-on QCB: total 0.97 (35/36); additive 1.00 (22/22); warp 0.93 (13/14); CIFAR-100 1.00 (9/9)
by dataset x kind: {'CIFAR-10/additive': '1.00 (12/12)', 'CIFAR-10/warp': '0.88 (7/8)', 'CIFAR-100/additive': '1.00 (5/5)', 'CIFAR-100/warp': '1.00 (4/4)', 'GTSRB/additive': '1.00 (5/5)', 'GTSRB/warp': '1.00 (2/2)'}
by trigger: {'Blend': '1.00 (15/15)', 'Blend-a0.05': '1.00 (3/3)', 'SIG': '1.00 (4/4)', 'WaNet': '1.00 (11/11)', 'Warp': '0.67 (2/3)'}
detected non-patch: predicted target = target 0.97 (34/35)
TinyImageNet normals alarm at tau_mm: 0.00 (0/38); M_old median 0.131 max 0.202
TinyImageNet QCB: [{'model_key': 'QCB__Ma__INT8-fbgemm__bd58afafd953', 'M_old': 0.121, 'k_old': 144, 'target': 31.0, 'M19': 0.121, 'k19': 144}]

## P3 one pipeline (M19, tau19 0.365)
patch QCB detected 0.94 (164/174) (old states only at tau_mm: 0.90 (157/174)); Ma family 0.98 (43/44) (old 0.70 (31/44)); non-Ma 0.93 (121/130) (old 0.97 (126/130))
eval-half normal alarms at tau19: 0.05 (2/40) {'CIFAR-10': '0/16', 'CIFAR-100': '0/11', 'GTSRB': '2/13'}
ST18 misses (S_v3 <= .687, n 45) now detected: 0.87 (39/45)
by family: {'Grid-Ma': '0.96 (25/26)', 'Grid-QuANTI': '1.00 (16/16)', 'Grid-QuEST': '0.90 (9/10)', 'Grid-Tian': '1.00 (26/26)', 'Ma-8': '1.00 (6/6)', 'Ma-W4A4': '1.00 (12/12)', 'QuANTI-8+4': '1.00 (12/12)', 'QuANTI-fakeW4': '1.00 (8/8)', 'QuEST-8': '0.83 (5/6)', 'QuEST-W4A4': '0.85 (34/40)', 'Tian-8': '1.00 (6/6)', 'Tian-W4A4': '0.83 (5/6)'}
by dataset: {'CIFAR-10': '0.96 (107/112)', 'CIFAR-100': '0.78 (18/23)', 'GTSRB': '1.00 (39/39)'}
detected: predicted target = target 0.99 (163/164); best state is a new grid state 0.13 (22/164)
normal medians M19 by dataset: {'CIFAR-10': 0.173, 'CIFAR-100': 0.141, 'GTSRB': 0.215}

## Secondary (not for verdicts)
M19 at the fixed tau_mm 0.271: patch QCB 0.97 (169/174), eval-half alarms 0.10 (4/40)
non-patch with M19 at tau19: 0.83 (30/36)
