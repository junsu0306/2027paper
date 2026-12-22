# ST27 SV1 analysis: existing detectors on the defender's states (no oracle)

Written 2026-12-20T11:15Z from `sv1_tables.md`.

- **Code since registration:**
  - `prediction_SV1.md` sections 1–3, `final_baselines.py` and `final_barbie.py` are unchanged since the registration commit e92c34ff9, which came before any SV1 row.
  - `sv1_analyze.py` changed once, after the rows (3a8e36903, with the dated note in prediction_SV1.md):
    - it reads the OOM re-measurement in place of the original rows;
    - it adds the pre-rerun MM-BD line.
- **Rows:** runs/ST27_SV1_20261219.
  - bl: 3,045 rows (203 models × MM-BD, BAN, SPD × 5 states).
  - barbie: 1,570 rows (both splits), all OK.
  - bl_oomrerun: 505 rows, all VALID.
  - After the replacement, every one of the 1,015 rows of each detector is VALID.
- **Run:** 2026-12-19 03:07Z – 2026-12-20 08:38Z on GPUs 3–7, after CI1 on each GPU and shared with HP1. The OOM re-measurement ran 09:09–11:12Z.
  - GPU-hours: bl 46.9, BARBIE 12.2, re-measurement 8.9. The prediction estimated about 35 GPU-hours with the GPU to itself.
- **OOM rows:**
  - 101 MM-BD S rows failed with CUDA OOM: 54 QCBs and 47 bank normals, all on ResNet18 A states. The cause was the per-process cap .28 of the shared launch.
  - Each (model, MM-BD) pair was re-measured once at cap .40 (prediction_SV1.md, note 2026-12-20T09:01:32Z; LOG).
  - The result with those rows at −inf was read before the re-measurement and is reported next to it below.
- **Scope:** nothing here changes the method, an FE verdict or a C2 verdict.
- **Setup:**
  - S = max over the model's 5 FE states.
  - F and oracle Q come from the C2 rows of the same models.
  - p values are against the cell's 50 bank normals, with bank alarms counted leave-one-out.
  - "Ours" is the FE raw-max against the same 50 normals.

## 1. Verdicts

| prediction | result | falsification criterion hit? |
|---|---|---|
| SV-P1: for each detector and cell, AUROC(S) ≤ max(AUROC(F), AUROC(oracle Q)) + .05 | 7/8. **MM-BD on CIFAR-10 VGG16-BN: S .785 against Q .708 (+.077)**. BARBIE on ResNet18 is at the edge (+.0498) | not a falsification line: SV-P1 **does not hold** for MM-BD VGG16-BN, reported as "the defender's states help MM-BD" |
| SV-P2: ours − AUROC(S) ≥ .10 for every detector in both cells; falsified if some detector comes within .05 | smallest margin **+.133** (BARBIE, VGG16-BN: .867 against ours 1.000) | no (holds) |

Before the OOM re-measurement the verdicts were the same: SV-P1 7/8 (MM-BD VGG16-BN +.077, which had no OOM row) and SV-P2 smallest +.133. MM-BD ResNet18 moved from .806 to .807, and its S alarms from 36 to 35.

## 2. Table (same models per cell; 50 bank normals)

| cell | detector | AUROC S | F | oracle Q | S − max(F, Q) | ours | alarms S (bank LOO) | alarms Q | ours alarms |
|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 (61 QCBs) | MM-BD | .807 | .742 | .785 | +.022 | .987 | 35/61 (2/50) | 32/61 | 60/61 (2/50) |
| | BAN | .668 | .612 | .635 | +.033 | .987 | 23/61 | 24/61 | 60/61 |
| | SPD | .642 | .819 | .827 | −.185 | .987 | 14/61 | 10/61 | 60/61 |
| | BARBIE | .694 | .644 | .624 | +.050 | .987 | 20/61 | 12/61 | 60/61 |
| CIFAR-10 VGG16-BN (42 QCBs) | MM-BD | .785 | .625 | .708 | **+.077** | 1.000 | 23/42 (2/50) | 20/42 | 42/42 (2/50) |
| | BAN | .723 | .709 | .667 | +.014 | 1.000 | 24/42 | 22/42 | 42/42 |
| | SPD | .444 | .816 | .728 | −.372 | 1.000 | 8/42 | 8/42 | 42/42 |
| | BARBIE | .867 | .894 | .801 | −.027 | 1.000 | 29/42 | 25/42 | 42/42 |

Bank alarms are 2/50 in every row. With 49 other normals and p ≤ .05, the two highest normals alarm.

State kind that gives a QCB its S score:

| detector | W | A | N | Bfp |
|---|---|---|---|---|
| MM-BD | 58 | 18 | 19 | 8 |
| BAN | 31 | 8 | 1 | 63 |
| SPD | 31 | 66 | 6 | 0 |

### Reading

- **The defender's states help the detectors only a little, and not all of them.**
  - MM-BD and BAN gain over their best earlier view in both cells: +.01 to +.08 in AUROC and a few alarms.
  - BARBIE gains .050 on ResNet18 and loses .027 on VGG16-BN.
  - Only MM-BD on VGG16-BN gains more than the registered .05.
  - SPD loses badly (−.19 and −.37; VGG16-BN falls below chance).
  - In S the median SPD score of the bank normals rises from 4.8 (oracle Q) to 1,561 on VGG16-BN, and from 5.2 to 31 on ResNet18. Some of the five states disturb a normal model enough to slow its convergence, and the max over states then raises the normals more than the QCBs. This is the side effect named in the basis of SV-P1, and it dominates for SPD.
- **The gap to ours stays large.**
  - The best detector in the S view reaches .807 (ResNet18) and .867 (VGG16-BN) AUROC, against ours .987 and 1.000.
  - At the same bank threshold, ours alarms 60/61 and 42/42; the best detector alarms 35/61 and 29/42.
  - The smallest margin, +.133, is above the registered .10.
- **So the comparison without an oracle does not change C2's conclusion.** Giving the detectors our states, which is what our method itself has, does not close the gap. What separates our method is the search and the score on top of the states (ablation c, FINAL 8.8), not the states alone.

## 3. Limits

- Two cells (CIFAR-10 ResNet18 and VGG16-BN) and 50 bank normals per cell; the other cells and TinyImageNet were left out for cost (prediction section 1).
- The max over 5 states is one fair way to give a detector several states. A detector-specific combination, such as a per-state threshold from the bank, was not tried.
- The bank normals used their own FE states, exactly as our method probes them. A detector that saw the QCB's switching state but the normals' F view would be favoured, and this was not done on purpose.
