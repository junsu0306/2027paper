# RB1: without the same-task reference bank — what still works? (prediction, 2026-12-22)

Written before any RB1 number is computed. Nothing in the final method changes. It is a robustness analysis of the threat-model assumption "per-task benign reference models".

## 0. Why

- **User, 2026-12-22:** "우리 reference 모델이 없거나 다른 대체품을 가지고 있는 경우 어디까지 가능한지 이런실험이 하나 필요하지 않나? 다른 reference model 을 사용하는 논문들에는 있더라고"
- **What the method assumes (FINAL 3, threat model):** the defender holds per-task benign reference models. They are used only to set the alarm threshold (p against the cell's 100 PlainCE bank normals); the score s itself uses no reference model.
- **Known so far:**
  - HP0: with 20 same-recipe normals per cell, detection is .983 (100: .986). Below 19, the empirical p cannot reach .05.
  - FE: QAT, control and held-out normals tested against the PlainCE bank (false alarms 4/126, 11/24, 8/87).
- **Not known:** the case where the defender has no same-recipe bank, or only a substitute — a few models, another recipe, another architecture, another dataset — or nothing at deployment.

## 1. Data (rows only, CPU; no new model, no GPU)

- **FE rows:** six 32×32 cells (bank 100, QAT 16–22, control 4, held-out PlainCE 14–15, 285 patch QCBs in all) and TinyImageNet (bank 100, QCB 22).
- **HP1 ref rows:** final method on the 60 design PlainCE normals (10 per cell); used only by R6.
- **Score s:** the FE raw-max (decision positions, unchanged; fe_analyze), one number per model.

## 2. Reference settings

A threshold is set for each evaluated cell; a model alarms when s is above it.

| id | what the defender has | threshold |
|---|---|---|
| R0 | same cell, same recipe, 100 (FE as registered) | empirical p ≤ .05 (bank normals tested leave-one-out) |
| R1 | a few same-recipe normals of the cell: n = 5, 10 (20 random draws each, fixed seeds) | Gaussian fit to their s: mean + 1.645 sd |
| R2 | the cell's QAT normals only (another recipe, 16–22) | Gaussian, as R1 |
| R3 | the other architecture's bank, same dataset (100) | empirical p ≤ .05 |
| R4 | the same architecture's bank on another dataset (100; each of the two other 32×32 datasets; TinyImageNet: each 32×32 ResNet18 bank) | empirical p ≤ .05 |
| R5 | the banks of all other cells pooled (leave one cell out: 500; TinyImageNet: the six 32×32 banks, 600) | empirical p ≤ .05 |
| R6 | nothing for the task at deployment: one constant for every cell, τ0 = the largest s of the 60 design PlainCE normals (HP1 ref) | s > τ0 |

## 3. Measures (per cell and pooled over the six 32×32 cells; TinyImageNet apart)

- **Detection:** FE patch QCBs alarmed (32×32: of 285), and with the class equal to the target.
- **False alarms on benign models of the cell that the setting did not use as reference:**
  - PlainCE bank normals (in R0 leave-one-out; in R1 the normals outside the draw);
  - held-out PlainCE;
  - QAT normals (not in R2);
  - controls.
- R1 reports the median and range over the 20 draws.

## 4. Predictions

Basis: the FE thresholds lie at s ≈ .29–.37 across cells, and most QCBs score above .4. A few QCBs score .35–.55 (CIFAR-10 ResNet18, CIFAR-100). Benign medians differ by cell (≈ .21–.30).

- **RB-P1 (no per-task bank still detects):** in R5 and R6, 32×32 detection ≥ .95 (≥ 271/285).
- **RB-P2 (the cost is false alarms, not detection):** in R5 and R6, pooled benign false alarms ≤ .10, while some cell may reach up to .20.
  - Reported: which cells rise and which fall.
- **RB-P3 (mismatch moves false alarms more than detection):** in R3 and R4, each pairing keeps 32×32 detection ≥ .93 (pooled over the evaluated cells of that pairing type), while the false-alarm rate on the cell's own bank normals ranges from 0 to ≤ .25 depending on the pairing.
- **RB-P4 (a few same-recipe references are enough):** in R1 with n = 10, median detection ≥ .95 and median bank false alarms ≤ .10. n = 5 is reported without a criterion.
- **RB-P5 (another recipe as reference):** in R2, detection ≥ .95 and PlainCE false alarms (bank + held-out) ≤ .05.
- **TinyImageNet** (22 QCBs): reported for R1 and R4–R6, no criterion (R0: 21/22).

## 5. Falsification and use

- Each prediction is falsified by its own bound. A falsified one is reported with the cells that moved.
- **Reading:**
  - If RB-P1 and RB-P2 hold, the paper can state that the per-task bank sets the false-alarm level, while detection does not depend on it.
  - If they fail, the threat model's bank assumption stays essential, and the limit is stated.
- **FINAL:** 3 (threat model, a sentence on substitutes) and 5.7 (sensitivity) get the result. EXPERIMENTS, HISTORY, LOG are updated.
- **Optional later part (GPU, only with a separate approval):** references the defender trains itself on this server with another recipe (for example 10 clean models per cell, like OB1's clean controls), measured with the final method and used as R1/R2-type banks.

## 6. Run

- Script: `rb1_analyze.py` → `rb1_tables.md`. It is committed with this file and run once after the commit.
- CPU only, a few minutes.
- Stop rules: none needed (no run errors possible beyond code bugs; a code fix after the first run is logged with its diff).
