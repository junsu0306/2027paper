# ST27 RB1 analysis: the final method without the same-task reference bank

Written 2026-12-22 from `rb1_tables.md` (`rb1_analyze.py`, run once after the registration commit 86a56e330; user approved the CPU part: "CPU 부분만 지금").

- **Code since registration:** `prediction_RB1.md` and `rb1_analyze.py` are unchanged since 86a56e330. The run happened after that commit.
- **Data:** FE rows only.
  - Six 32×32 cells: 285 patch QCBs, 600 bank normals, 87 held-out PlainCE, 126 QAT, 24 controls.
  - TinyImageNet: 22 QCBs, 100 bank normals.
  - HP1 ref rows: 60 design PlainCE normals, used for R6's constant τ0 = .378.
- **Sanity:** R0 reproduces FE: 281/285 (target 267), QAT 4/126, controls 11/24, held-out 8/87, TinyImageNet 21/22 (17). The bank's 5 % comes from leave-one-out by construction.
- **Scope:** robustness of the threat-model assumption only. The method and FE's verdicts are unchanged.

## 1. Verdicts

| prediction | result | falsification criterion hit? |
|---|---|---|
| **RB-P1** no per-task bank: 32×32 detection ≥ .95 in R5 and R6 | R5 (other cells pooled) 282/285; R6 (one constant from design normals) 279/285 | No (holds) |
| **RB-P2** pooled benign false alarms ≤ .10, every cell ≤ .20, in R5 and R6 | R5 .073 (61/837), worst cell CIFAR-10 VGG16-BN .163; R6 .019 (16/837), worst GTSRB ResNet18 .043 | No (holds) |
| **RB-P3** other architecture / dataset: detection ≥ .93 per pairing, own-bank false alarms ≤ .25 | Detection ≥ .97 in every pairing (R3 281/285; R4 84/87–102/103). Own-bank false alarms up to **.34** (R3: CIFAR-100 VGG16-BN with the ResNet18 bank) and **.33** (R4: CIFAR-10 VGG16-BN with the GTSRB VGG16-BN bank) | **Yes**, on the false-alarm bound only. The direction held: detection stayed and false alarms moved, but further than predicted |
| **RB-P4** 10 same-recipe normals (Gaussian threshold): median detection ≥ .95, median bank false alarms ≤ .10 | .989 and .080 (range over 20 draws .048–.117). With n = 5: .989 and .114 (.044–.221) | No (holds) |
| **RB-P5** QAT normals as the bank: detection ≥ .95, PlainCE false alarms ≤ .05 | .99 (282/285) and **.068** (47/687; GTSRB cells .11) | **Yes**, on false alarms |

## 2. What the numbers say

- **Detection does not depend on the bank.** Across every substitute, 32×32 detection stays between .97 and .99. This covers a few normals, another recipe, the other architecture, another dataset, all other cells pooled, and one fixed constant. Most QCB scores lie far above every cell's benign scores (FE: QCB median ≈ .65–.90, benign ≈ .21–.30).
- **The bank sets the false-alarm level.**
  - A bank whose normals score lower than the cell's own raises false alarms. The ResNet18 bank under VGG16-BN cells gives .25 and .34, and the GTSRB VGG16-BN bank under CIFAR-10 VGG16-BN gives .33.
  - A bank whose normals score higher lowers false alarms (0 in several pairings).
  - VGG16-BN normals score higher than ResNet18 normals on CIFAR-10 and CIFAR-100, so the cross-architecture direction matters.
- **No per-task reference at deployment is viable for 32×32.**
  - One constant from the 60 design normals (τ0 = .378): 279/285 detected, false alarms .019 pooled, at most .043 in a cell. That is fewer false alarms than R0's 5 % by design, at the cost of 2 more misses.
  - Pooling the other cells' banks: 282/285 and .073.
- **A few same-recipe normals are enough.** With 10 (Gaussian threshold), median detection is .989 and bank false alarms .080. With 5, the false alarms vary more between draws (.04–.22).
- **TinyImageNet does not transfer as well.** Its scores are lower.
  - The 32×32 banks give 17–19/22 (R5 18/22).
  - The 32×32 design constant gives 16/22, against 21/22 with its own bank.
  - A 64×64 task needs its own references, or at least references of its resolution (R1 with 10 own normals: median .955).
- **Controls** (no-poison models from the QCB pipelines) are flagged at .25–.46 under every setting, as in FE (11/24). That is a property of those models (FINAL 8.4), not of the bank.

## 3. Reading for the paper (proposed for FINAL 3 and 5.7)

- The per-task benign bank is a calibration choice, not a requirement for detection.
  - Without it — other tasks' banks pooled, or one constant fixed on design models — 32×32 detection stays at .98–.99 with pooled false alarms of .02–.07.
  - With only 10 same-task normals, results stay close to the full bank.
- The weak substitutes are:
  - a single bank of another architecture or dataset, whose false alarms can reach .25–.34;
  - a bank of another recipe (QAT: .068 against .05);
  - any 32×32 substitute for the 64×64 task.
