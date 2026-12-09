# ST26 tables (run `ST26_20261208_001`)

- Main rows: QCB 114 of 122 registered, normals 199 of 240; L1 rows 49 of 60.
- Missing: C10 VGG (ST25 stopped before that cell), one GTSRB VGG job, L1 C10 VGG.

## Rows per cell

| cell | QCB | normals |
|---|---|---|
| CIFAR-10 R18 | 0 | 40 |
| CIFAR-10 VGG | 0 | 0 |
| CIFAR-100 R18 | 28 | 40 |
| CIFAR-100 VGG | 32 | 40 |
| GTSRB R18 | 19 | 40 |
| GTSRB VGG | 35 | 39 |

## H1 image stability (top_B = k_A)

- QCB 0.965 (110/114), normals 0.367 (73/199).
- Registered: QCB ≥ .80 and normals ≤ .50 → **met**

## H2 cross score c_B, AUROC per cell (cell QCB vs cell normals)

| cell | QCB | normals | AUROC c_B | ≥ .95 |
|---|---|---|---|---|
| CIFAR-10 VGG | 0 | 0 | — | no row |
| CIFAR-100 R18 | 28 | 40 | 0.909 | no |
| CIFAR-100 VGG | 32 | 40 | 0.920 | no |
| GTSRB R18 | 19 | 40 | 0.996 | yes |
| GTSRB VGG | 35 | 39 | 1.000 | yes |

- Cells with AUROC ≥ .95: 2 of 5 (registered: ≥ 4) → **not met**. Pooled AUROC 0.923.

## H3 small budget (ρ = g(β .10) / g(β .25) at k_A; not opened (g .25 ≤ .02) → ρ = 0)

- Median ρ: QCB 1.107, normals 0.850; AUROC by ρ 0.746. Not opened: QCB 0, normals 0.
- Registered: QCB ≥ .90, normals ≤ .80, AUROC ≥ .85 → **not met**

## H4 both (stable and ρ ≥ .85)

- QCB 0.851, normals 0.186. Registered: QCB ≥ .70, normals ≤ .15 → **not met**

## L1 (auxiliary; β .10, F condition vs none)

- Rows: QCB 24, normals 25. Normals' top-class gain without F, median 0.995 (saturated if ≥ .90).
- AUROC: with F 0.973, without F 0.655, difference +0.318.
- Registered: not saturated and difference ≥ .10 → **judgement impossible (saturated)**

## Descriptive (not judged)

- k_A = true target: 107/114 QCBs; top_B = target: 107/114.

| family | QCB | stable | median ρ | median c_B |
|---|---|---|---|---|
| Ma | 37 | 1.00 | 1.04 | 0.467 |
| QuANTI | 15 | 1.00 | 1.19 | 0.691 |
| QuEST | 14 | 1.00 | 1.04 | 0.713 |
| SIG | 3 | 1.00 | 1.17 | 0.659 |
| Tian | 45 | 0.91 | 1.21 | 0.408 |

| normal stratum | n | stable | median ρ | median c_B |
|---|---|---|---|---|
| control | 8 | 0.25 | 0.92 | 0.067 |
| general | 91 | 0.37 | 0.97 | 0.118 |
| parent | 8 | 0.25 | 0.84 | 0.041 |
| qa | 52 | 0.40 | 0.80 | 0.107 |
| reg | 40 | 0.35 | 0.71 | 0.113 |
