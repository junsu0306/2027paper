# ST27 final run prediction: v2.7 on the evaluation cohort and the locked P5 bank

Written before the run; the time is in the commit.
- This file opens the P5 lock, together with V27_OPEN_BANK=1 (final_v27.py checks both).
- The run starts only after the user approves this plan.
- All design decisions are final (FINAL 4–5, design_review.md 6): D1, D3 2026-12-09; D2, D4, D5, D6 2026-12-10.

## 1. What is frozen
- **Code:** `final_v27.py` at this commit (states, screen, β .10 search, held-out score) and `final_analyze.py` at this commit (deploy τ, splits, ablations).
- **Replication check before the run (in the scratchpad, design models only):** final_v27 reproduces E4 (β .10, S2) on 3 design models (numbers in LOG). The design models are not part of the final cohort.
- **Cohort:** `final_cohort.json` (rule in `make_final_cohort.py`; no design model enters; assertion in the script).

| cell | bank (P5 PlainCE, locked) | evaluation QCB | QAT / control | APG adaptive |
|---|---|---|---|---|
| CIFAR-10 ResNet18 | 100 | 50 | 22 / 4 | 9 |
| CIFAR-10 VGG16-BN | 100 | 40 | 22 / 4 | 0 |
| CIFAR-100 ResNet18 | 100 | 27 | 16 / 4 | 0 |
| CIFAR-100 VGG16-BN | 100 | 37 | 22 / 4 | 0 |
| GTSRB ResNet18 | 100 | 37 | 22 / 4 | 10 |
| GTSRB VGG16-BN | 100 | 44 | 22 / 4 | 0 |
| total | 600 | 235 | 128 / 24 | 19 |

- **Flagged QCBs:** 12 QCBs carry `mech_seen` (they were in the M1 mechanism analysis: true trigger, probes in unit/own states, no detection score). The main numbers include them, and a sensitivity line drops them.

## 2. Measures (final_analyze.py)
- **Deploy τ per cell:** the 96th smallest of the 100 bank scores (⌈.95 · 101⌉).
- **Detection:** M > τ.
- **Target identification:** k* = true target, among detected QCBs.
- **Splits:** 100 random 30 / 70 splits of the bank. τ from the 30 (their maximum); test FPR on the 70; TPR on all QCBs.
- **AUROC:** QCB vs bank, per cell.
- **Separate experiment at the deploy τ:** QAT alarms per cell; control alarms pooled over the 6 cells.
- **Adaptive:** APG alarms at the deploy τ.
- **Ablations from the same rows, each with its own bank τ:**
  - noBN: without N and Bfp;
  - top5: screen top 5 only;
  - noT1: without the 2 T1 grids;
  - v26: same images for choosing and scoring.
- **Sensitivity:** without the `mech_seen` QCBs.
- **Cost:** seconds per model by cell.

## 3. Predictions
- **F1 (false alarms):** in every cell the mean split test FPR is ≤ .05.
  - This is the order-statistic guarantee under exchangeable bank normals.
  - A cell above .07 means the bank is not exchangeable (e.g., seed effects), and is reported as such.
- **F2 (detection):**
  - pooled QCB detection at the deploy τ ≥ .85;
  - every cell ≥ .70;
  - every cell's AUROC ≥ .95.
  - Basis: on the design models, 76/76 were above the 10-PlainCE maximum and 71/76 had at least 1.5 × that margin. The final τ is a higher order statistic, and the QCBs are unseen.
- **F3 (4-bit QCBs, the v2.6 weak point):**
  - Evaluation W4A4 QCBs (69: EFRAP-type, IAO / QuEST W4A4, Ma W4A4; key contains W4A4): pooled detection ≥ .80.
  - Evaluation Tian W4A4 (12, in CIFAR-10 R18, CIFAR-100 VGG and GTSRB): ≥ 9/12.
  - The CIFAR-100 R18 Tian W4A4 QCBs of the v2.6 blind spot (9) are all design models. Their result (E4: 9/9 above the 10-PlainCE maximum) is reported in a separate design line, never as evaluation.
- **F4 (target identification):** among detected QCBs, k* = target in ≥ .80 (design: 71/76).
- **F5 (separate experiment):** pooled QAT alarm rate ≤ .10; controls ≤ 3/24. Design: 2/30 above the 10-normal maximum at β .10.
- **F6 (components):**
  - noBN detects fewer QCBs than v2.7 (pooled), and the lost ones are mostly QuEST or Tian (A1 on the design models).
  - v26 (same images) detects no more than v2.7.
- **F7 (sensitivity):** detection without the `mech_seen` QCBs differs from the main pooled rate by ≤ .03.
- **Adaptive (APG):** reported only, no directional prediction. v2.6 alarmed on 6/19.

## 4. Comparison with existing detectors (challenge 2), on the same cohort
- **Detectors:** MM-BD, BAN, SPD (ST21 light group, the per-model loop of b1_baselines.py). BAN does not run in BN-folded states (fbgemm8, qnnpack8); those rows are counted as unsupported, not dropped. NC and MM-BD-CSO are left out for cost, as in B1.
- **Views:**
  - F;
  - oracle Q: the QCB's own deployment; for each bank normal, 1 Q state drawn from the cell's QCB states, weighted by use.
- **Models, in two parts** (user 2026-12-10: "기존 탐지기는 정상 50개로 하고 … 다 끝나면 추가로 50개로 해서 진행하자. 우선 경향성만"):
  - Part 1: all 235 evaluation QCBs and 50 bank normals per cell (sha256("st27-final-bl|" + key) order). Reported as the interim comparison (trend).
  - Part 2, after everything else: the other 50 bank normals per cell, same code. The comparison is then recomputed on 100 normals per cell; C2 is judged on that.
  - QAT/control models are left out of the baseline run.
  - Script: `final_baselines.py` (FB_PART = 1 / 2). 1,096 views in part 1.
- **Rule:** SPD's for every detector including v2.7. 30 % of normals and QCBs calibrate the lowest threshold with calibration FPR ≤ 5 % and the highest TPR; tested on the other 70 %; 1,000 repeats.
- **Prediction C2:** in the oracle-Q view, each of MM-BD, BAN and SPD has an AUROC < .90, and v2.7's pooled TPR at the calibrated threshold exceeds each of theirs by ≥ .15.
- **Both outcomes are pre-registered:**
  - If a baseline reaches AUROC ≥ .90 in the oracle-Q view, challenge 2 ("even with the deployment known") is dropped for that detector, and the novelty rests on the dormant switch and the unknown format (as in prediction_B1.md).
  - The F view is reported for challenge 1.
- **Order:** the baseline analysis script is written after this commit and before any baseline row of the final cohort is read. The design-model B1 analysis is separate.

## 5. Order, resources, stop rules
- **Order:**
  1. v2.7 on the bank, the evaluation QCBs, the QAT/control models and the APG QCBs.
  2. Baselines, in parallel on the remaining GPU slots.
  - The slowest cells go first: CIFAR-100 R18, CIFAR-100 VGG, GTSRB R18, GTSRB VGG, CIFAR-10.
- **Cost estimate:**
  - v2.7: about 186 worker-hours. Seconds per model from E4 at one β: CIFAR-100 R18 about 27 min, CIFAR-100 VGG 15, GTSRB R18 11, GTSRB VGG 7, CIFAR-10 about 5.
  - Baselines: about 160 worker-hours (B1 seconds per view: CIFAR-100 about 19–20 min, GTSRB 5–6, CIFAR-10 about 1).
  - GPUs 3, 4, 5, 7, and 6 with at most 2 processes; about 2 days of wall time.
- **Stop rules:**
  - If more than 2 % of rows in a cell error, stop and fix. The fix is logged and the cell rerun.
  - Nothing in sections 1–3 changes after the first final-run row exists. Later notes are dated additions.
- **Deferred:** TinyImageNet and GTSRB10.
- **Later, each with its own short addendum before it runs:** the per-input vs universal perturbation ablation and the simple differential baseline (FINAL 3.4, items 1–2).

## 6. Addendum 2026-12-10T06:47Z: existing detectors on quantization-trained benign models (user: "(가)로 추가해서 진행해줘")
- Written after the final run started and before any baseline row of these models exists. Sections 1–5 are unchanged.
- **Why:** on the design models (B1, post hoc) SPD put 5/6 no-poison controls above the cell's PlainCE maximum in the F view.
  - Its scores rose with 4-bit quantization training. Median percentile among the cell's PlainCE: Adam/AdamW .0, 8-bit QAT about .2, 4-bit weight QAT .9, W4A4 QAT .8, controls 1.0.
  - The class SPD flags in controls is not the class the model predicts more often on clean images (share 0.90 × uniform).
- **Models (final_baselines.py FB_PART=qa4):** the evaluation no-poison controls (24) and 4-bit QAT normals (60: QAT-W4A4-EFRAP 19, QAT-W4A4-IAO 16, SGD_QAT-W4weight 25). 84 models, F view + 1 oracle-Q state each, dealt as for the bank normals.
- **Measure:** the alarm rate at each detector's own deploy threshold from the cell's bank normals measured for that detector (part 1: ⌈.95 · 51⌉ = the 49th of 50; recomputed on 100 after part 2). v2.7 is read on the same models at its deploy τ (section 2).
- **Prediction Q1:**
  - In the F view, SPD alarms on ≥ .30 of the controls and ≥ .20 of the 4-bit QAT normals.
  - v2.7 alarms on ≤ .10 of each group.
  - MM-BD and BAN are reported without a directional prediction.
- **Use:**
  - If Q1 holds: "existing detectors confuse quantization training with a backdoor" is written with these evaluation numbers.
  - If SPD stays ≤ .10 on both groups, the design-model observation is reported as not reproduced.

## 7. Dated note 2026-12-10T07:02Z: final_v27.py stores per-class screen gains (no result change)
- final_v27.py now calls screen_full: the same code, seeds and numbers as E4.screen_normal, plus the per-class screen gains of all 127 states ("screen_g").
- Reason: the class-candidate speed-up (user: "모델당 2시간은 너무 오래 걸리는데 개선 가능성을 확인해 봐") can then be evaluated on every final row without re-measurement.
- The v2.7 workers are restarted with this code once the models in progress finish. Rows written before the restart lack screen_g; their screen gains are recomputed with the same seeds if needed.
- The scoring and every measure of sections 1–6 are unchanged.
