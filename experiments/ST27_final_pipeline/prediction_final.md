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

## 8. Addendum 2026-12-11T13:10Z: BARBIE as a fourth existing detector (written before any BARBIE row of the final cohort)
User (2026-12-11):
- "baseline에 Barbie는 왜 추가 안 했지? … 정상 참조 모델 사용이나 이런 것도 우리가 가장 많이 참고했는데";
- "코드 재사용은 해도 괜찮아 … 점수 방식만 누가 봐도 납득할 수 있게 통일성을 가지고";
- "barbie도 넣으면 좋겠는데".

Sections 1–7 are unchanged.
- **Detector:** BARBIE (Zhang et al., NDSS 2025), src/qcbobs/barbie.py, adapted from the authors' code (commit 57cda970).
  - Batched over classes. Equivalence with the authors' loops: barbie_review.md. The indicator difference from batching is .003, against .186 from a seed change.
  - α .5, 1,000 Adam steps (lr 1e-2, weight decay 5e-3), RCS line search as the authors.
  - γ = 0 (no feature enhancement; the paper's CIFAR-10 setting).
- **Models and views:** exactly those of section 4 (final_barbie.py reuses final_baselines.plan: FB_PART 1, then 2 and qa4; F view and oracle-Q view, bank normals with 1 dealt Q state).
- **Split:**
  - ResNet18: the layer2 output (the paper; primary) and the layer1 output (the authors' code; secondary);
  - VGG16-BN: features.23 (pool3, 256×4×4; the paper's features[24]).
  - A split whose head/tail does not reproduce the model (> 1e-3) is recorded, not run. Smoke (2 design models, scratchpad): difference 0; 12–51 s per view and split.
- **Per-model output:** the 15 indicators and the RCS matrix. All reference rules are applied offline (final_barbie_analyze.py, written before any final BARBIE row is read):
  - **(i) Comparison (section 4 rule, as every detector):** the score is the smallest ω_max at which the model passes all 15 checks.
    - The range is built from the calibration split's bank normals, with the authors' reference cap (max RCS > 100 dropped).
    - A calibration normal is scored with itself left out of the range.
    - Then the SPD rule (lowest threshold with calibration FPR ≤ .05 and the highest TPR; 70 % test; 1,000 repeats).
  - **(ii) Deploy rule (section 6 measure):** the range is built from all bank normals of the part (each bank normal left out for its own score). τ = ⌈.95 (n + 1)⌉-th bank score.
  - **(iii) BARBIE's own rule (benign references only, as the paper):**
    - the range from the 30 % calibration normals;
    - ω_max from the paper for the closest setting: CIFAR-10 .75, GTSRB .45, CIFAR-100 .65, TinyImageNet 1.25;
    - flag if any indicator leaves its widened range;
    - test FPR and TPR over the 1,000 splits. Reported as its own column.
- **Primary split for the predictions:** layer2 (R18) and features.23 (VGG). Layer1 is reported.
- **Prediction C2b:** in the oracle-Q view BARBIE's AUROC is < .90. Our method's pooled TPR at the calibrated threshold exceeds BARBIE's by ≥ .15. Both outcomes are pre-registered as for C2 (section 4).
- **Prediction C2c (own rule):** BARBIE's own rule has a mean test FPR > .05 in at least 2 of the 6 cells. Basis: about 15 references (30 % of 50) per cell for 15 min–max ranges; the paper's own FPR at 30 % references is already above .05 on CIFAR-100 and TinyImageNet.
- **Order:** BARBIE workers run beside the section-4 baselines on GPUs 3–7, with at least 1,024 MiB free per GPU.

## 9. Dated note 2026-12-11T16:17Z: BARBIE on Qu-ANTI views in groups of 8 (user decision)
- Qu-ANTI's activation quantizer takes its range from the batch. Section 8 therefore ran the inversion and the line search of Qu-ANTI views one latent at a time.
- That took over 2 h for one CIFAR-100 Qu-ANTI model (100 classes).
- User (2026-12-11), choosing option (나): run these views in groups of 8 latents / pairs instead, and record it.
  - Within a group the 8 latents share the batch-dependent range. This is a small departure from one at a time.
  - Every row carries "group": 8 for these views and null otherwise.
  - The other views are unchanged (groups of 64 latents, 256 pairs; batching is exact there, barbie_review.md).
- No BARBIE row of a Qu-ANTI view existed before this note. The 3 rows written so far are Ma INT8 models.

## 10. Dated note 2026-12-11T16:32Z: BARBIE on Qu-ANTI views — exact per-sample ranges instead of groups of 8 (replaces section 9)
- **Why Qu-ANTI views were slow:** `lib:quanti4` deploys with deploysim's "quanti_dyn" activation quantizer. Its range is the min / max of the current batch, so a latent's output depends on the other latents in the batch.
  - Exactness therefore required one latent at a time, which section 9 replaced with groups of 8.
  - `lib:quanti8` is the static "affine" quantizer, so it was never batch-dependent; the "quanti" name rule had wrongly slowed it as well.
- **Fix (user, 2026-12-11: "더 빠르게 할 수 있는 방법이 있는지도"):** `qcbobs.barbie.per_sample_dyn` makes "quanti_dyn" take each sample's own min / max. It keeps deploysim's float64-range → float32-scale arithmetic.
  - A batch then computes what separate batch-1 runs compute: the authors' one latent at a time.
  - Check (`barbie_dyn_equiv.py`, design Qu-ANTI model H-C10-QuANTI-8+4__83203a27b2, lib:quanti4, 8 latents at layer2): batched with per-sample ranges vs one at a time, max |diff| 1.2e-6. The original batch range gives 0.90 (output scale 4.08).
- **Rows:** every view now runs fully batched; rows carry "dyn_per_sample": true and "group": null. No Qu-ANTI row had been written in groups of 8: the worker was stopped on its first Qu-ANTI model and its claim removed.

## 11. Addendum 2026-12-12T03:09Z: existing detectors on the 46 QCBs added in the final cohort v3 (written before any of their rows)
- **User (2026-12-12):** "46개도 넣어주고 본측정이 끝나면 돌리면 될것 같아".
- **Models:** role qcb of `final_cohort_v3.json` whose source is not the v2.7 registration.
  - P4 V patch 39 and P6 QT CIFAR-100 Ma 7.
  - Per cell: C-10 R18 11, C-10 VGG 2, C-100 R18 17, C-100 VGG 2, GTSRB R18 12, GTSRB VGG 2.
  - No existing-detector row of these 46 models exists (checked in FINALBL, FINALBARBIE and BLT1 runs).
- **Runs:**
  - MM-BD, BAN and SPD: `final_baselines.py` with FB_PART=v3add.
  - BARBIE: `final_barbie.py` with the same part.
  - Views are F and oracle-Q (`B1.qstates`; every state name is known).
- **Bank:** no bank model is added. Parts 1, 2 and qa4 are unchanged; the bank's oracle-Q deck stays drawn from the registered 235 QCBs' states.
- **Reporting:**
  - C2, C2b and C2c are computed (a) on the registered 235 QCBs, as registered, and (b) on 281 = 235 + 46 against the same bank rows.
  - (b) is the comparison on the QCB set our method is measured on. Both are reported; the registered verdicts use (a).
- **Order:** after the v3.0 main run (user).
  - MM-BD·BAN·SPD: part 1 rest → v3add → part 2 → qa4.
  - BARBIE continues part 1, then v3add, part 2, qa4.

## 12. Addendum 2026-12-12T03:36Z: existing detectors on the P6 QT QCBs of final_cohort_v3_addC.json (written before any of their rows)
- Same as section 11, for the QCBs added by prediction_final_v3.md section 9 (user: "QT 모델도 받아서 최종 코호트에 넣어줘").
- **Runs:** FB_PART=v3addC (`final_baselines.py`, `final_barbie.py`).
- **Reporting:** the comparison set (b) of section 11 becomes 235 + 46 + these QCBs; (a) stays the registered 235.
- **Order:** after part v3add.

## 13. Dated note 2026-12-13T04:15Z: analysis scripts for the final method (v3.0) vs the existing detectors (written before any existing-detector or BARBIE row of the final cohort is read)
- **Scripts:** `final_bl_analyze_v3.py` (MM-BD, BAN, SPD) and `final_barbie_analyze.py` (BARBIE, rules i–iii of section 8). Our score is c (prediction_final_v3.md section 4). `final_bl_analyze.py` (v2.7, score M) stays as committed.
- Row fields were taken from final_baselines.py / final_barbie.py / qcbobs.barbie. Both scripts were tested only on synthetic detector rows in the scratchpad.
- **Choices the registration left open, fixed here before reading:**
  - **Same models:** for each detector and view, only the QCBs and bank normals that have rows of that detector and of ours; our c is computed on exactly those models (paired columns). Our split rule is final_analyze_v3.split_rule with those normals as the bank.
  - **Pooled:** the mean over cells of the cell values, as in final_bl_analyze.py. The QCB-weighted mean is a second column. A cell enters with ≥ 5 QCBs and ≥ 10 normals.
  - **When judged:** C2, C2b and C2c are judged when all six cells have 100 bank normals with rows (part 2) and every set-(a) QCB has rows. Before that the tables are marked INTERIM.
  - **BARBIE AUROC (C2b):** computed on the rule-(ii) scores. The reference is all bank normals with rows; bank normals are scored leave-one-out.
  - **BARBIE rule (iii):** uses the same 1,000 splits as rule (i). FPR is measured on the 70 % test normals, TPR on the 70 % test QCBs.
  - **C2c view:** decided in the oracle-Q view (the view of C2 / C2b); the F view is a second line.
  - **BARBIE rows without indicators** (STATE_ERROR, SPLIT_MISMATCH, ERROR) score −inf, as the other detectors' error rows do.
  - **Non-finite reference vectors:** dropped from a reference range, in addition to the authors' max-RCS > 100 cap. This is not in the authors' code and is never expected; counts are reported.
  - **BARBIE score:** computed in closed form, identical to qcbobs.barbie.score up to its bisection tolerance (self-test: 20,000 synthetic models, max relative difference 9e-7).
  - **Q1:** the final method takes v2.7's place; its alarms are p ≤ .05 against the cell's full bank of 100.
- **Also reported (not registered):** QCB detection at each detector's deploy threshold, against ours at p ≤ .05.
  - Ours is shown twice: with the full bank, and with the detector's own normals as the bank (a matched false-alarm level).
  - **Why:** with a small calibration split (15 normals after part 1), the split rule gives c a higher test FPR than a raw score, because the two arms can share the top rank (synthetic-row test: about .11 vs about .06). With 30 calibration normals (part 2) the gap is small (v3.0 interim split test FPR .063–.070).

## 14. Dated note 2026-12-13T14:55Z: CUDA out-of-memory rows of the existing detectors (written before any such row exists, and before any final row is read)
- **Context:** from 14:25Z two MM-BD/BAN/SPD workers share each of GPUs 3–7 (user: "남는 GPU에 기존 탐지기 작업자 추가해줘"). Over 14:27–14:52Z the GPUs peaked at 7.3–10.1 GB of 11.0 GB, so a coincident peak can raise CUDA OOM. final_baselines.py then writes an ERROR row, which section 13 scores −inf.
- **Rule:** an ERROR / STATE_ERROR row whose reason contains "out of memory" is an infrastructure failure, not a detector outcome.
  - Those (model, detector) pairs are re-measured after the parts finish, one worker per GPU, same code and settings. The rows go to separate files (fb_oomrerun_*.jsonl).
  - The analysis uses the re-measured rows of that (model, detector) in place of its original rows. The original rows are kept unchanged and counted in the report.
  - Every other error row stays −inf (section 13).
- **Monitoring:** a scratchpad check looks for such rows every 5 min. On the first one, the extra worker on that GPU is stopped.
- **Dated note 2026-12-14T01:36Z (correction; no detector score was read for it):** the heading's "before any such row exists" was wrong. Three MM-BD rows with "out of memory" were already written on 2026-12-10/11 (fb_1_r3b_g3: P5__P5-PC-c100-plain-s36, fb_1_r3b_g5: P5__P5-PC-c100-plain-s39, fb_p5: C100-R18-QuEST-W4A4__c2dc3f9af1; all Q lib:iao4). The check above only scanned the r7 files, so they were missed. The rule's text covers them: these three are re-measured like H-GTSRB-Ma-W4A4__52cb676a35 (four pairs in all, all MM-BD, so they run in the MM-BD pass of section 15). The check now scans every result file of the existing detectors.

- **Dated note 2026-12-17T02:36Z (implementation, written before any MM-BD pass row and before any re-measured row):**
  - The re-measurement files are runs/ST27_FINALBL_20261210/oomrerun/fb_oomrerun_g<gpu>.jsonl. They sit in their own folder, because final_baselines.py skips a model that already has rows of the selected detector in its output folder. The four models run as FB_PART=1, FB_DETS=mmbd, FB_KEYS = the four keys, alone on a GPU. plan() gives each the same Q state as its original rows (checked on the CPU: iao4, iao4, efrap4, iao4).
  - final_bl_analyze_v3.det_scores reads a (model, detector) pair that has rows in those files from those rows only (all views). The pair's rows in the main folder are dropped and counted in the tables. Other error rows stay −inf. Tested on synthetic rows.

## 15. Dated note 2026-12-13T15:19Z: MM-BD last (execution order only; written before any final existing-detector row is read)
- User (2026-12-13): "mm-bd는 전부다하고 마지막에 하자". Measured so far (CIFAR-100, GTSRB rows): per view MM-BD 2.3–6.4 min, BAN 0.4–0.6, SPD 3.2–11.3. SPD takes about 2/3 of the time and MM-BD about 1/3. MM-BD needs the most GPU memory: the only OOM row (section 14) is MM-BD, and on TinyImageNet it needs > 6 GB (BLT1). That memory need is what limits sharing a GPU.
- **Change:** final_baselines.py takes FB_DETS (default mmbd,ban,spd) and FB_CLAIMS (default claims). A model is done for a pass when rows of every selected detector exist.
  - From now: BAN+SPD (FB_DETS=ban,spd, folder claims) on every remaining part. The TinyImageNet cell follows once registered (section 16).
  - Last: MM-BD (FB_DETS=mmbd, FB_CLAIMS=claims_mmbd) on every model without an MM-BD row.
- **Why the results do not change:** each detector already started from torch.manual_seed(0) on the same model and state. The state is rebuilt in the MM-BD pass from the same weights, recipe and fixed calibration split, with TF32 off. Bank normals get the same dealt Q state, because plan() is deterministic. Rows already written, all three detectors per model, stay as they are.
- The analysis (section 13) reads rows per (model, detector, view) from every file, so rows from the two passes combine without change.

## 16. Addendum 2026-12-13T15:26Z: existing detectors on the TinyImageNet cell (written before any of their rows)
User (2026-12-13): "tinyimagenet도 baseline측정해야되서 … mm-bd는 전부다하고 마지막에 하자", then "그렇게 진행해줘".
- **Models:** final_cohort_v3_tiny.json (prediction_final_v3.md section 8): the VALID P6 TB PlainCE normals (100) and the P6 TQ QCBs (8 variants × 6, as delivered by the 2026-12-16 deadline).
  - FB_PART=tiny reads the file at process start. Workers are restarted after each rewrite; models that already have rows are skipped.
  - The BLT1 rows (2026-12-11: T8 s1, 729764, 12 BARBIE QCBs) are design rows outside this cohort and are not used.
- **Views:** F, and oracle Q = each QCB's own deployment state(s) (b1_baselines.qstates).
  - Each bank normal gets one Q state (M_NULL = 1). The states come from the registered design: each of the 8 variants has weight 1, split equally over its states.
  - They are dealt exactly over the 100 TB slots in sha256("st27-final-bl-tiny|" + key) order: efrap4 25, quanti4 19, fbgemm8 13, iao4 13, iao8 12, qnnpack8 12, quanti8 6. A spare normal draws from the same mix by its hash.
  - **Why the design and not the delivered QCBs:** the QCBs arrive until 12-16. A deal from the arrivals would change the normals' states over time. In the 32×32 cells the deal followed the QCB mix; the design mix is the same rule for a cohort that is still arriving.
- **Detectors:**
  - BAN and SPD (FB_DETS=ban,spd; cap .58).
  - BARBIE (final_barbie.py; primary split layer2, second split layer1; the paper's ω_max 1.25; cap .30 as in BLT1).
  - MM-BD last (FB_DETS=mmbd, FB_CLAIMS=claims_mmbd), alone on a GPU at cap .85 (BLT1: > 6 GB on 200 classes).
  - CUDA OOM rows: section 14 applies.
- **GPU order:**
  1. Our method on newly received TinyImageNet models (addendum B).
  2. BAN+SPD (32×32 and TinyImageNet) and BARBIE (TinyImageNet).
  3. MM-BD for every model without an MM-BD row.
- **Analysis:** final_bl_analyze_v3.py and final_barbie_analyze.py, this commit, tested on synthetic rows only.
  - The TinyImageNet cell is its own row, not pooled into C2 / C2b / C2c.
  - It uses the same paired rule as section 13: our c with the TinyImageNet bank, and the split rule 30/70 with 1,000 repeats.
- **Predictions:**
  - **C2-T:** for each of MM-BD, BAN and SPD, in the TinyImageNet cell, oracle-Q view: AUROC < .90, and our test TPR exceeds the detector's by ≥ .15 (the C2 thresholds).
  - **C2b-T:** the same for BARBIE (primary split; AUROC on rule-(ii) scores, TPR from rule (i)).
  - **C2c-T:** reported only (BARBIE's own rule (iii), test FPR in the TinyImageNet Q view). C2c needs ≥ 2 cells, so one cell gives no verdict.
  - **When judged:** on the final TinyImageNet cohort (--final), with rows of the detector for every cohort model; INTERIM before that.
  - **Falsified (per detector):** Q-view AUROC ≥ .90, or our margin < .15. A detector with AUROC ≥ .90 drops challenge 2 for that detector in this cell, as in C2.
- **Dated note 2026-12-13T15:36Z (before any TinyImageNet row of these detectors):** ST21 has no TinyImageNet labelled pool, so the first FB_PART=tiny workers stopped on a KeyError before any row. BAN and SPD now get the pool by the BLT1 rule (prediction_BLT1.md: quant_cal + detector_probe of the TinyImageNet test split, 2,000 images), through design_tiny_baselines.tiny_pool. The 32×32 cells are unchanged.
