# B1 tables: 166 models, 1302 detector rows

Statuses: ban UNSUPPORTED 67, ban VALID 367, mmbd ERROR 1, mmbd VALID 433, spd VALID 434

## P1: oracle-Q matched-state AUROC (and cell-averaged AUROCs)

| detector | normals | matched-state AUROC (Q) | skipped (cell, state) | cell-avg AUROC Q (QCB max own view vs normal views) | cell-avg AUROC F |
|---|---|---|---|---|---|
| mmbd | plain | 0.698 | 0 | 0.747 | 0.586 |
| mmbd | qa+control | 0.718 | 9 | 0.761 | 0.662 |
| mmbd | all | 0.711 | 0 | 0.751 | 0.609 |
| ban | plain | 0.565 | 0 | 0.554 | 0.628 |
| ban | qa+control | 0.616 | 9 | 0.581 | 0.681 |
| ban | all | 0.576 | 0 | 0.564 | 0.647 |
| spd | plain | 0.862 | 0 | 0.781 | 0.889 |
| spd | qa+control | 0.802 | 9 | 0.774 | 0.750 |
| spd | all | 0.839 | 0 | 0.780 | 0.851 |

- P1 (each detector < .90 against PlainCE, matched-state): mmbd 0.698, ban 0.565, spd 0.862 -> holds
- P1 second part (PlainCE-only vs all within ±.05): mmbd -0.013, ban -0.010, spd +0.023

## P2: Q-view MM-BD score vs switched-on strength (E1b, own preset)

- pairs 80 (finite scores 79)
- Spearman rho(score, m(D)) 0.048; rho(score, Delta) 0.082; rho(score, ASR) -0.014  (predicted rho(m(D)) >= .3)

## P3: Q-view MM-BD detection rate (above the cell's PlainCE maximum) by family

| family | detected |
|---|---|
| Ma | 8/23 (35%) |
| QuANTI | 3/16 (19%) |
| QuEST | 1/12 (8%) |
| Tian | 11/18 (61%) |
| Tian-8 | 6/7 (86%) |

- P3 (Tian-8 rate > Ma and > QuEST): 0.86 vs 0.35, 0.08 -> holds
