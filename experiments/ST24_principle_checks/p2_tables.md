# ST24 P2: M from the theorem-covered states only (ST22 run `ST22_20261201_001`, base2, abl cohort)

τ = this score's own 95th percentile of calibration-half normals (ST22 rule).

| score | τ | patch QCB | non-patch QCB | eval-half alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB |
|---|---|---|---|---|---|---|---|---|
| base2 | 0.260 | 0.95 (56/59) | 1.00 (12/12) | 0.05 (2/38) | 0.990 | 0.993 | 0.996 | 1.000 |
| ablation_theorem_states_only (3 screened + 2 T1) | 0.248 | 0.90 (53/59) | 1.00 (12/12) | 0.05 (2/38) | 0.966 | 0.954 | 1.000 | 1.000 |
| base2: 5 states (v2.4) | 0.260 | 0.88 (52/59) | 1.00 (12/12) | 0.05 (2/38) | 0.968 | 0.968 | 0.996 | 1.000 |
| base2: N, Bfp only | 0.238 | 0.49 (29/59) | 0.67 (8/12) | 0.05 (2/38) | 0.838 | 0.922 | 0.592 | 0.874 |
| base2: T1 grids only | 0.214 | 0.54 (32/59) | 0.42 (5/12) | 0.08 (3/38) | 0.708 | 0.696 | 0.796 | 0.538 |

## Patch QCB detected, by family (own τ)

| family | n | base2 | ablation_theorem_states_only (3 screened + 2 T1) | base2: 5 states (v2.4) | base2: N, Bfp only | base2: T1 grids only |
|---|---|---|---|---|---|---|
| QuEST | 15 | 14/15 | 12/15 | 14/15 | 12/15 | 5/15 |
| Tian | 15 | 13/15 | 12/15 | 13/15 | 13/15 | 6/15 |
| Ma | 15 | 15/15 | 15/15 | 11/15 | 2/15 | 9/15 |
| Qu-ANTI | 14 | 14/14 | 14/14 | 14/14 | 2/14 | 12/14 |

## QCBs caught by base2 and missed without N, Bfp (P2-c)

| model | family | dataset | base2 M (state) | theorem-states M | 
|---|---|---|---|---|
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__703484cfa847 | Grid-Tian | CIFAR-10 | 0.437 (Bfp) | 0.230 |
| QuEST-W4A4__3f36aa7133 | QuEST-W4A4 | CIFAR-10 | 0.302 (N) | 0.113 |
| QuEST-W4A4__461bfddff2 | QuEST-W4A4 | CIFAR-10 | 0.453 (N) | 0.223 |

QCBs missed by base2 and caught without N, Bfp: 0 []

State that gave base2 M, QCBs of abl: {"W": 39, "J": 14, "N": 8, "A": 6, "Bfp": 4}
