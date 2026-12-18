# BF1 tables: 203 of 203 U2 models have DX1 rows

## Bank-free rules on the design models (alarmed / n, Clopper-Pearson 95 % for normals; target named in brackets for QCBs)

| depth set | rule | PlainCE 32x32 | PlainCE Tiny | QAT/control 32x32 | QAT/control Tiny | QCB design | QCB Tiny | T8 | NEW | failed fits |
|---|---|---|---|---|---|---|---|---|---|---|
| v3.0/X0 | BF-G | 29/60 [0.35, 0.62] | 9/12 [0.43, 0.95] | 19/30 [0.44, 0.80] | 3/7 [0.10, 0.82] | 73/76 (69) | 9/10 (6) | 2/4 (0) | 4/4 (2) | 1/2030 |
| v3.0/X0 | BF-GA | 0/60 [0.00, 0.06] | 0/12 [0.00, 0.26] | 0/30 [0.00, 0.12] | 0/7 [0.00, 0.41] | 44/76 (44) | 2/10 (2) | 0/4 (0) | 2/4 (2) | 1/2030 |
| X1 | BF-G | 47/60 [0.66, 0.88] | 12/12 [0.74, 1.00] | 24/30 [0.61, 0.92] | 7/7 [0.59, 1.00] | 76/76 (71) | 9/10 (6) | 4/4 (0) | 4/4 (2) | 6/3045 |
| X1 | BF-GA | 5/60 [0.03, 0.18] | 0/12 [0.00, 0.26] | 4/30 [0.04, 0.31] | 0/7 [0.00, 0.41] | 58/76 (58) | 3/10 (3) | 0/4 (0) | 3/4 (2) | 6/3045 |
| X2 | BF-G | 40/60 [0.53, 0.78] | 9/12 [0.43, 0.95] | 20/30 [0.47, 0.83] | 3/7 [0.10, 0.82] | 75/76 (72) | 9/10 (6) | 3/4 (0) | 4/4 (2) | 4/3045 |
| X2 | BF-GA | 3/60 [0.01, 0.14] | 2/12 [0.02, 0.48] | 4/30 [0.04, 0.31] | 0/7 [0.00, 0.41] | 63/76 (63) | 3/10 (3) | 0/4 (0) | 2/4 (2) | 4/3045 |
| XB | BF-G | 39/60 [0.52, 0.77] | 8/12 [0.35, 0.90] | 21/30 [0.51, 0.85] | 3/7 [0.10, 0.82] | 76/76 (74) | 9/10 (7) | 3/4 (0) | 4/4 (2) | 10/5400 |
| XB | BF-GA | 14/60 [0.13, 0.36] | 2/12 [0.02, 0.48] | 6/30 [0.08, 0.39] | 0/7 [0.00, 0.41] | 72/76 (71) | 6/10 (6) | 1/4 (0) | 2/4 (2) | 10/5400 |

## Feasibility criterion (registered) against the bank rule of the same depth set

| depth set | rule | PlainCE alarms (<= 3/72 scaled) | QAT/control (<= bank Q + 1) | QCB D (>= .9 x bank D) | feasible |
|---|---|---|---|---|---|
| v3.0/X0 | BF-G | 38/72 | 22 (bank 5) | 84 (bank 86) | False |
| v3.0/X0 | BF-GA | 0/72 | 0 (bank 5) | 46 (bank 86) | False |
| X1 | BF-G | 59/72 | 31 (bank 9) | 89 (bank 87) | False |
| X1 | BF-GA | 5/72 | 4 (bank 9) | 61 (bank 87) | False |
| X2 | BF-G | 49/72 | 23 (bank 9) | 87 (bank 90) | False |
| X2 | BF-GA | 5/72 | 4 (bank 9) | 66 (bank 90) | False |
| XB | BF-G | 47/72 | 24 (bank 12) | 88 (bank 90) | False |
| XB | BF-GA | 16/72 | 6 (bank 12) | 79 (bank 90) | False |

## Final cohort, BF-A (the two depths' D5 classes agree; v3.0 rows)

| role | n | alarmed | rate [95 %] |
|---|---|---|---|
| bank | 600 | 126 | 0.210 [0.178, 0.245] |
| quantadj | 150 | 34 | 0.227 [0.162, 0.302] |
| qcb | 281 | 238 | 0.847 [0.799, 0.887] |
| adaptive | 19 | 11 | 0.579 [0.335, 0.797] |
| nonpatch | 19 | 17 | 0.895 [0.669, 0.987] |

## Predictions

- BF1-P1 (BF-G, X2 set: PlainCE alarms >= 4 of 72): 49 -> holds
- BF1-P2 (BF-GA, X2 set: PlainCE alarms <= 3 of 72, and QCB D < .9 x bank D = 81.0): 5, 66 -> fails
- BF1-P3 (no registered bank-free rule meets the feasibility criterion): 0 meet it -> holds
