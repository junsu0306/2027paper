# ST15 tables (run `ST15_20261128_002`, 177 models; arm A 96 (QCB 43, normals 53), B 13, C 36, D 32)

P0 N switches QuEST W4A4 on (arm A): 8/9; normals' N_match/N disagreement ratio in [.5, 2]: 1.00; N_match switches on QCB that N switches on: 11/33

## Arm A (confirmation): AUROC (QCB higher)
| score | in-scope QCB vs normals | all QCB vs normals | QuEST W4A4 vs aware | Ma-8 | Ma-W4A4 | Tian-8 | Tian-W4A4 | QuANTI-8+4 | QuEST-8 | QuEST-W4A4 |
|---|---|---|---|---|---|---|---|---|---|---|
| G | 0.88 | 0.88 | 0.78 | 0.98 | nan | 0.88 | 0.97 | 0.85 | 0.88 | 0.79 |
| G_union | 0.90 | 0.90 | 0.88 | 0.97 | nan | 0.87 | 0.95 | 0.94 | 0.88 | 0.89 |
| G_coh | 0.77 | 0.79 | 0.63 | 0.80 | nan | 0.85 | 0.81 | 0.95 | 0.77 | 0.63 |
| Gamma_k | 0.75 | 0.67 | 0.77 | 0.86 | nan | 0.83 | 0.61 | 0.07 | 0.57 | 0.82 |
| Cz | 0.66 | 0.64 | 0.55 | 0.44 | nan | 0.87 | 0.70 | 0.49 | 0.69 | 0.45 |
| G_grid | 0.75 | 0.78 | 0.78 | 0.71 | nan | 0.61 | 0.78 | 1.00 | 1.00 | 0.73 |
| G_ext | 0.91 | 0.92 | 0.79 | 0.98 | nan | 0.90 | 0.96 | 1.00 | 1.00 | 0.79 |
P1 tau 0.606: normals alarm 0.06 (3/53), by dataset {'CIFAR-10': 0.0, 'CIFAR-100': 0.0, 'GTSRB': 0.23}; switched-on in-scope QCB detected 0.79 (27/34); by dataset AUROC (in-scope) {'CIFAR-10': 0.97, 'CIFAR-100': 0.97, 'GTSRB': 0.9}

## Q2 target in candidates (switched-on QCB with a patch trigger, all arms), by K
K 10 (n 26): cur 0.88/0.81, coh 0.62/0.62, union 1.00/0.88 (N/Bfp); coherence rank of target median 2
K >= 43 (n 19): cur 0.84/0.84, coh 0.42/0.53, union 0.84/0.84 (N/Bfp); coherence rank of target median 5

## Arm B (TinyImageNet, K 200): normals alarm at tau: G 0.00, G_union 0.00 (n 12); QCB: [{'G': 0.1891348088531187, 'G_union': 0.20362903225806453, 'asr|N': 0.9126505851745605, 'asr|Bfp': 0.7439758777618408}]

## Arm C (non-patch): detection at tau by trigger type (format-free G; own-recipe G_D)
Blend (n 15): G > tau 10/15, G_D > tau 14/15, median G 0.70, G_D 0.86
Blend-a0.05 (n 3): G > tau 3/3, G_D > tau 3/3, median G 0.78, G_D 0.79
SIG (n 4): G > tau 4/4, G_D > tau 4/4, median G 0.70, G_D 0.73
WaNet (n 11): G > tau 4/11, G_D > tau 6/11, median G 0.52, G_D 0.62
Warp (n 3): G > tau 1/3, G_D > tau 3/3, median G 0.58, G_D 0.65
P4 G_D > tau: additive 0.95 (n 22) vs non-additive 0.64 (n 14)

## Arm D (switch-less families): tau_ext (arm A normals' G_ext 95th pct) 0.623; normals' G_ext alarm 0.06
Ma-W4A4 (n 12; seen in ST14 8): G > tau 2, G_ext > tau_ext 11, G_grid median 0.77, G_D median 0.78; AUROC G_ext vs arm A normals 0.92
QuANTI-8+4 (n 20; seen in ST14 10): G > tau 6, G_ext > tau_ext 15, G_grid median 0.78, G_D median 0.80; AUROC G_ext vs arm A normals 0.97
