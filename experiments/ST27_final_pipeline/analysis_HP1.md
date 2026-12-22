# ST27 HP1 analysis: sensitivity of the final method to its settings (design models)

Written 2026-12-22T05:27Z from `hp1_tables.md` (`hp1_analyze.py`).

- **Code since registration:** `hp1_run.py` and `hp1_analyze.py` are unchanged since e92c34ff9 (2026-12-19T03:06Z), which came before any HP1 row. `prediction_HP1.md` sections and the addendum are unchanged; two dated notes after rows existed changed only GPU memory caps and layout.
- **Rows:** runs/ST27_HP1_20261219/<cfg>/, 14 configurations × 166 models = 2,324 rows. Every configuration is complete (166/166).
- **Run:** 2026-12-19T03:07Z – 2026-12-21T20:26Z on GPUs 3–7, shared with CI1, SV1 and the FE late sets.
  - The table's GPU-h column sums 596 process-hours. GPUs were shared (up to three processes per GPU), so this overstates dedicated GPU time. The prediction estimated about 260 GPU-hours with a GPU to itself.
- **Errors (stop rule: a model with a run error is rerun once):**
  - im32 stopped twice on CUDA OOM, both times from the memory caps, not from a model:
    - 15 CIFAR-10 models at cap .28;
    - 10 CIFAR-100 ResNet18 models at cap .40.
  - The im32 search batch is (classes per chunk ≤ 16) × 32 images. The measured full-run peak was ResNet18 5.01 GiB allocated (5.91 reserved) and VGG16-BN 2.59 GiB.
  - Each of the 25 models was rerun once with more memory (dated notes 2026-12-21T05:32Z and 06:54Z in prediction_HP1.md; LOG). Each has a row; no model errored twice.
  - Memory caps do not change the computation. The same reference row was bit-identical under different caps (FINAL 5.8).
- **Scope:** robustness report only. Nothing here changes the method, a rule, a parameter or an evaluation verdict. As registered, the final method stays as it is even where another configuration looks as good or better.
- **Setup (registered addendum):**
  - the final method (positions, raw-max, D5 score) on the 166 32×32 design models: QCB 76, PlainCE 60 (10 per cell), QAT 24 + control 6;
  - τ per cell = the largest score of the cell's 10 PlainCE normals;
  - D = QCBs > τ; Q = QAT/control > τ; target = class at the raw-max position equals the true target.

## 1. Verdicts

| prediction | result | falsification criterion hit? |
|---|---|---|
| **HP-P1** every configuration keeps D ≥ D(ref) − 4 = 72 and Q ≤ Q(ref) + 3 = 7 | D 73–76 in all 13 other configurations. Q 3–5 in 12 of them; **im32 Q 8/30** | **Yes, in im32 only** (Q 8 > 7). Reported as a sensitivity (section 3) |
| **HP-P2** Q(eps35) ≥ Q(ref) ≥ Q(eps15) | 4 ≥ 4 ≥ 4 | No (holds, with equality) |
| **HP-P3** D(st120) ≥ D(st30) and D(im32) ≥ D(im8) | 76 ≥ 73 and 76 ≥ 75 | No (holds) |

## 2. Table

| configuration | change | D (of 76) | target | Q (of 30) | mean cell AUROC | process-h |
|---|---|---|---|---|---|---|
| ref | none | 76 | 72 | 4 | 1.000 | 34.0 |
| eps15 | ε .15 | 73 | 70 | 4 | .994 | 33.1 |
| eps35 | ε .35 | 76 | 72 | 4 | 1.000 | 32.5 |
| sref | re-screen, reference (deterministic) | 76 | 71 | 4 | 1.000 | 61.7 |
| sb15 | screen β .15 | 76 | 72 | 4 | 1.000 | 55.1 |
| sb35 | screen β .35 | 76 | 70 | 4 | 1.000 | 59.2 |
| st30 | 30 search steps | 73 | 69 | 3 | .988 | 28.6 |
| im8 | 8 images per step | 75 | 71 | 4 | .998 | 27.7 |
| pr10 | 10 pre-rank steps | 76 | 72 | 5 | 1.000 | 32.1 |
| sc15 | 15 screen steps | 76 | 70 | 4 | 1.000 | 51.1 |
| st120 | 120 search steps | 76 | 72 | 4 | 1.000 | 51.9 |
| im32 | 32 images per step | 76 | 72 | 8 | 1.000 | 29.8 |
| pr40 | 40 pre-rank steps | 76 | 72 | 5 | 1.000 | 37.5 |
| sc60 | 60 screen steps | 76 | 72 | 4 | 1.000 | 61.8 |

- **Less effort (eps15, st30, im8):** at most 3 QCBs fall below τ. Only these three configurations lose any QCB.
- **More effort or other settings:** every QCB stays above τ, and the target count is 70–72 against ref's 72.
- **Screen configurations:**
  - States equal to the U2 states for 37–54 of 166 models (sref 54). So the screen's choice of states moves with β, the number of steps and run-to-run noise.
  - D stays 76/76 and Q 4/30 in all five. 657–689 of 830 states are shared with ref and reused exactly.
  - The method's result does not depend on which near-tied states the screen picks.

## 3. Sensitivity: im32 (Q 4 → 8)

- **The move is in τ, not in the QAT/control scores.** τ is the maximum of only 10 normals per cell.
  - **GTSRB ResNet18:** the normal that set τ in ref (…22fdfdc057, .378) scored .240 in im32, so τ fell to .303. Three GTSRB ResNet18 models then crossed: control-Tian-W4A4-EFRAP .326, hard-QAT-W4A4-IAO .334, hard-QAT-W4weight .336. In ref they scored .351, .319, .299.
  - **CIFAR-100 ResNet18:** τ fell .279 → .244 (same normal, …8b16b1c53d). Two QAT-W8weight models crossed at .286 and .256 (ref .223 and .252).
  - **GTSRB VGG16-BN** moved the other way: τ rose .313 → .343, and its control (…ecff68dd1b, .306) fell below τ.
- **Medians:**
  - Normal medians fell in 5 of 6 cells (by .006–.025) and rose in GTSRB VGG16-BN (.213 → .235).
  - QAT/control medians changed by −.020 to +.047.
  - QCB medians changed by −.014 to +.019 (.645–.892).
- **Descriptive only (not a registered measure):** the im32 scores against ref's τ give Q = 4.
- **Reading:**
  - With 32 images per step, the search averages over more images. Normals' best class gains became less extreme in most cells, and the max-of-10 threshold dropped where one normal had set it high.
  - QCB detection did not change (76/76, target 72).
  - The miss shows that a design-time τ from 10 normals is noisy. That is the reason the final method uses 100 bank normals per cell and a p-value. It is not a sign that im32 is a better or worse setting.

## 4. Use

- FINAL 5.7 reports the table as robustness evidence, with im32 as the one registered miss and its cause.
- The settings FINAL 5.7 listed as untested have now been varied once, on design models: ε, search steps, images per step, pre-rank steps, screen β and screen steps.
- The final method is unchanged, and the FE cohort is not re-measured.
