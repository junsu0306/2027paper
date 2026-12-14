# ST27 HP0 — post-hoc sensitivity (not registered; offline from the final rows; 32x32 cells)

Cells 6; bank 600, QCB 285, QAT 126, control 24, held-out PlainCE 87.

## (a) Bank size per cell (200 random subsets per n; mean over subsets, pooled over cells; alpha .05)

| n per cell | smallest possible p | QCB detected | bank FPR (LOO in subset) | held-out PlainCE FPR |
|---|---|---|---|---|
| 20 | 0.048 | 0.745 | 0.005 | 0.005 |
| 40 | 0.024 | 0.950 | 0.048 | 0.083 |
| 60 | 0.016 | 0.949 | 0.037 | 0.062 |
| 80 | 0.012 | 0.952 | 0.047 | 0.095 |
| 100 | 0.010 | 0.951 | 0.042 | 0.069 |

## (b) alpha with the full bank (100 per cell)

| alpha | QCB detected | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |
|---|---|---|---|---|---|
| 0.01 | 202/285 (0.709) | 0/600 (0.000) | 0/87 (0.000) | 0/126 (0.000) | 2/24 (0.083) |
| 0.02 | 269/285 (0.944) | 12/600 (0.020) | 2/87 (0.023) | 2/126 (0.016) | 7/24 (0.292) |
| 0.05 | 271/285 (0.951) | 25/600 (0.042) | 6/87 (0.069) | 6/126 (0.048) | 7/24 (0.292) |
| 0.1 | 273/285 (0.958) | 58/600 (0.097) | 17/87 (0.195) | 18/126 (0.143) | 9/24 (0.375) |

## (c) Class-contrast score without the 10 random classes (median over C instead of A), alpha .05

| score | QCB detected | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |
|---|---|---|---|---|---|
| final (median over A = C + 10 random) | 271/285 (0.951) | 25/600 (0.042) | 6/87 (0.069) | 6/126 (0.048) | 7/24 (0.292) |
| median over C only | 272/285 (0.954) | 25/600 (0.042) | 7/87 (0.080) | 10/126 (0.079) | 5/24 (0.208) |
