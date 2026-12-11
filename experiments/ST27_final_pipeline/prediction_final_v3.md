# ST27 final run, method v3.0 — re-registration (draft for the user's approval)

Status: **approved by the user (2026-12-11: "승인해줘")**. The run starts after the replication check passes; this file is committed before the first v3 row.
The user also accepted the GPU priority: the v3 run first, the existing-detector run reduced to 1 worker per GPU.

**Relation to prediction_final.md (v2.7 registration):**
- The v2.7 file stays as it is. It still holds the lock rule (V27_OPEN_BANK) and the existing-detector sections 4, 6, 8 and 9, which this file keeps.
- This file replaces its sections 1–3 for our method: frozen code, cohort and predictions.
- The stopped v2.7 run left 1 row (one CIFAR-100 R18 QCB). It is not read and not used.

## 1. What is frozen
- **Method v3.0 (FINAL 4–5, the v2.10 decisions of 2026-12-11):** `final_v30.py` at the commit of this file. It is final_v29.py except for the one budget rule.
  - ① 127 deployment states: weight 117, activation 8, BN statistics 2.
  - ② Input screen: β .25, 64 × 30, untargeted. Component-structured 5 states: best W by screen, best W by T1, best A by screen, N, Bfp.
  - ③ Latent pre-rank: 20 steps, all classes, the last three stage boundaries. Rule M picks the position. C = top 5; A = C + 10 random.
  - ④ Two arms, each 60 × 16, with one budget rule ε .25 · √numel · RMS(F's representation): input = depth 0, latent = depth p.
  - ⑤ D5 score: select on cal[500:1000], score on cal[1000:1500]. Gives M_A and M_L.
- **Decision rule:** `final_rankmax.py`, the conformal rank-max over the two depths registered in prediction_U2.md: α = .05, bank n = 100 per cell.
  - Simulation check (LOG): false-alarm rate .039–.046 under exchangeability. The per-arm "or" rule gives .096.
- **Replication check before the run:** final_v30 on 3 design models reproduces the U2 ε .25 rows (scratchpad; numbers in LOG before the launch).
- **Analysis script:** `final_analyze_v3.py`, written and committed before any v3 row of the final cohort is read.

## 2. Cohort (`final_cohort_v3.json`, from `make_final_cohort_v3.py`; no design model, asserted)
| cell | bank (P5 PlainCE, locked) | QCB (v2.7 registered + added) | QAT / control | APG adaptive | non-patch supplement Blend / WaNet / SIG |
|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | 100 | 61 (50 + 11) | 26 | 9 | 5 / 5 / 5 |
| CIFAR-10 VGG16-BN | 100 | 42 (40 + 2) | 26 | 0 | 0 / 4 / 0 |
| CIFAR-100 ResNet18 | 100 | 44 (27 + 17) | 20 | 0 | 2 / 3 / 0 |
| CIFAR-100 VGG16-BN | 100 | 39 (37 + 2) | 26 | 0 | 4 / 0 / 0 |
| GTSRB ResNet18 | 100 | 49 (37 + 12) | 26 | 10 | 5 / 3 / 5 |
| GTSRB VGG16-BN | 100 | 46 (44 + 2) | 26 | 0 | 0 / 0 / 0 |
| total | 600 | 281 | 150 | 19 | 19 (target 90) |

- **Added QCBs:**
  - the 39 P4 V patch QCBs (VALID; planned as a dated addition in FINAL 7.1);
  - the 7 P6 QT CIFAR-100 Ma QCBs (Data README 7.10).
- **Non-patch supplement:**
  - Each (cell, trigger) set counts the non-patch QCBs already in the main set plus unused VALID ones, up to 5.
  - The rest comes from A5000 P6 NP: 49 main slots + 12 spare (REQUEST addenda of 2026-12-11), added by a dated addendum on arrival. Supplement QCBs outside the main set are reported in the supplement only.
- **Excluded:** every model used in design: design_models.json, and all U2 rows (TinyImageNet design, T8/T8F, TN1, the 4 NEW).
- **TinyImageNet cell** (P6 TB PlainCE 100 + TQ QCB 48): added by a dated addendum with the same rules when it arrives (deadline 2026-12-16). Its predictions are registered now (F8).

## 3. Measures (`final_analyze_v3.py`)
- **Alarm:** p(m) ≤ .05 from the cell's 100 bank normals (final_rankmax.p_value).
  - Bank normals are scored leave-one-out against the other 99, which gives the bank false-alarm rate.
- **Target identification:** the class of the arm with the higher rank in the pool. Ties go to the input arm.
- **Also reported:**
  - AUROC of c (QCB vs bank) per cell;
  - the section-4 split rule of prediction_final.md (30 % calibration, 70 % test, 1,000 repeats) applied to c, for the comparison with the existing detectors;
  - the arm that made each alarm.

## 4. Predictions
- **F1 (false alarms):** in every cell the bank leave-one-out alarm rate is ≤ .06 (≤ .05 by construction, plus rounding).
- **F2 (detection):**
  - pooled main-QCB detection ≥ .90 and every cell ≥ .80.
  - Basis: on the design models, 76/76 at the 10-normal maximum, all with a ≥ 1.5 × margin; the 4 unseen NEW models 4/4.
- **F3 (4-bit QCBs, the v2.6 weak point):** pooled detection of W4A4 / W4 recipes ≥ .80.
- **F4 (target identification):** among detected QCBs, the class is the target in ≥ .85 (design: 76/76 detected with the target).
- **F5 (separate experiment, QAT and no-poison controls):**
  - pooled alarm rate ≤ .15;
  - CIFAR-100 ResNet18 is reported on its own (design: 5/10 at the 10-normal maximum, a quantization-conditional class bias without a backdoor, FINAL 6.5).
- **F6 (non-patch supplement):** Blend and SIG detection ≥ .80 each. WaNet is reported without a direction (design 2/2; it is not additive).
- **F7 (APG adaptive):** reported, no direction.
- **F8 (TinyImageNet, when added):**
  - main-QCB detection ≥ .70;
  - **QuEST-8 detection ≤ 1/6 (pre-registered limitation:** FINAL 9.2; T8 0/4; mechanism in T8 addendum 3, PR1, DV1, G4, G5).
  - QuEST W4A4 is reported (design 3 of 5 with the target).
- **C2 / C2b:** as registered in prediction_final.md sections 4 and 8, with c as our score.

## 5. Ablations (FINAL 3.4; computed on the same rows unless stated)
- **(a) Each depth alone:** the input arm only, and the latent arm only, each with its own conformal rank.
- **(b) Simple differential baseline:** the disagreement rate between F and each of the 5 states on cal[1000:1500] (DiffChaser-like), as a score with the same rule.
- **(c) Per-input vs universal perturbation:** on a registered subset (one cell per resolution, 20 QCB + 20 bank), per-image searches with the same budget. Run after the main run, with its own short addendum before it starts.

## 6. Order, resources, stop rules
- **Order:**
  - 32×32 cells first, slowest first: CIFAR-100 R18, CIFAR-100 VGG, GTSRB R18, GTSRB VGG, CIFAR-10.
  - Within a cell: QCB, bank, QAT/control, adaptive, supplement (final_v30.py sorts by cell order, then role, then key).
- **Resources:** GPUs 3–7, shared with the existing-detector run.
- **Cost:** about 16.5 min per 32×32 model from V29, so about 290 worker-hours for 1,069 models.
- **Stop rules:**
  - more than 2 % of a cell's rows with errors → stop, fix, log, rerun the cell;
  - nothing in sections 1–5 changes after the first v3 row exists; later notes are dated additions.
