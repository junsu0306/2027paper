# ST27 FE analysis: final evaluation of the final method

Written 2026-12-16T23:06Z from the final tables of fe_analyze.py (unchanged since 9fd9e535):
- fe_tables.md, fe_tables_main.md, fe_bl_tables.md and fe_barbie_tables.md for the decision form (FE_POS=nolast);
- the same files with the suffix _allpos for the form frozen before FE (FE_POS=all).

Registration: prediction_FE.md, sections 1–5 (819af34f, before any FE row) and the section 6 addendum (9fd9e535, before any score of GTSRB, CIFAR-10 or TinyImageNet was read). Rows: runs/ST27_FE_20261215, 1,282 of 1,282 cohort models, 0 error lines. D0 repeats are in results/repeat/.

The TinyImageNet cohort is final at 122 (bank 100, QCB 22). No delivery arrived by the deadline (prediction_FE.md note 12:49Z). make_final_cohort_v3_tiny.py --final at 22:27Z changed only the "final" flag (a first pass at 21:50–22:26Z had marked the TinyImageNet detector verdicts INTERIM for that reason). The final tables are from the second pass, 22:27–23:04Z.

Undecided, by the user's earlier instruction ("이건 일단 결과보고 정하자"): the main-table criterion and the class-report rule. Both are left open here; section 7 lays out the options.

## 1. Verdicts

Decision form: the input plus every stage boundary except the deepest; raw-max; p ≤ .05 against the cell's 100 PlainCE normals.

| prediction | result | falsification criterion hit? |
|---|---|---|
| D0: 2 32×32 models run twice give identical rows | 2/2 identical (all fields but the timings; one repeat on another GPU) | no (holds) |
| F1: bank leave-one-out FPR ≤ .06 in every cell | 5/100 in each of the 7 cells | no (holds) |
| F2: pooled 32×32 ≥ .90 and every cell ≥ .80 | 281/285 (.986 [.964, .996]); lowest CIFAR-100 VGG16-BN 36/39 (.923) | no (holds) |
| F3: 4-bit QCBs pooled ≥ .80 | 176/180 (.978) | no (holds) |
| F4: target among detected ≥ .85 | 267/281 (.950) | no (holds) |
| F5: QAT normals pooled ≤ .08 | 4/126 (.032); no-poison controls 11/24 (appendix, expected ≥ 7/24) | no (holds) |
| F6: Blend and SIG ≥ .80 each | Blend 5/5, SIG 8/8 (WaNet 6/6) | no (holds) |
| F7: APG adaptive, reported | 15/19 (.789) | reported |
| H1: held-out normals ≤ .10 | 8/87 (.092 [.041, .173]) | no (holds) |
| F8: TinyImageNet main QCB ≥ .80, and QuEST-8 RTQ s1–s6 ≥ 4/6 with the target | 21/22 (.955 [.772, .999]); RTQ 3/6 with the target (5/6 alarmed) | **yes (fails; the RTQ part, by one model)** |
| R1: rank-max 32×32 detection ≥ raw-max, QAT within ±3 | 282 vs 281; QAT 4 vs 4 | no (holds) |
| L1: unseen 32×32, nolast QCB ≥ all − 2 and QAT + held-out ≤ all + 3 | QCB 197 vs 197 of 198; QAT + held-out 9 vs 9 of 146 | no (holds) |
| L2: unseen QCBs alarmed by the deepest boundary alone ≤ 2 | 0 of 220 | no (holds) |
| C2 (MM-BD, BAN, SPD; set a, oracle Q): AUROC < .90 and our margin ≥ .15 | MM-BD .714, +.486; BAN .591, +.770; SPD .770, +.663 | no (holds) |
| C2b (BARBIE, primary split) | AUROC .721, +.583 | no (holds) |
| C2c (BARBIE's own rule FPR > .05 in ≥ 2 of 6 cells) | 5 of 6 (Q view) | no (holds) |
| Q1: SPD F view ≥ .30 controls and ≥ .20 4-bit QAT; ours ≤ .10 each | SPD 17/24, 15/60 (holds); ours controls 11/24, 4-bit QAT 2/60 | **yes (our part fails: controls)** |
| C2-T (MM-BD, BAN, SPD; TinyImageNet, oracle Q) | MM-BD .603, +.425; BAN .520, +.934; SPD .542, +.847 | no (holds) |
| C2b-T (BARBIE, TinyImageNet) | AUROC .553, +.910 | no (holds) |
| C2c-T (reported, one cell) | BARBIE's own rule, test FPR .116 | reported |

**Confirmatory part:** the cells not read before the addendum (GTSRB ×2, CIFAR-10 ×2, TinyImageNet); prediction_FE.md section 6 gives the rule.

| prediction | result | hit? |
|---|---|---|
| F2 | 197/198 (.995 [.972, 1.0]); lowest CIFAR-10 ResNet18 60/61 | no (holds) |
| F3 | 131/132 (.992) | no (holds) |
| F4 | 190/197 (.964) | no (holds) |
| F5 | 3/88 (.034) | no (holds) |
| H1 (32×32) | 6/58 (.103 [.039, .212]) | **yes (fails by one model)** |
| F8 (TinyImageNet, all unseen) | 21/22 main; RTQ 3/6 with the target | **yes (fails, as above)** |

- **Dated note 2026-12-17 (F1 holds by construction; user approved writing it):** a bank normal is compared with the other 99 (leave-one-out), and p ≤ .05 means at most 4 of them score at least as high, i.e. it is in its cell's top 5. Without ties every cell therefore has exactly 5/100 bank alarms, whatever the scores. F1 (≤ .06) could not fail; it checks the computation, not the method. The tests of the false-alarm side are H1 (held-out normals 8/87) and F5 (QAT normals 4/126). The registered verdict line above is unchanged.

**Frozen form (all positions, judged as registered; fe_tables_allpos.md):**
- Holds: D0, F1–F7, R1.
  - QCB 277/285 (.972), lowest cell CIFAR-100 VGG16-BN 32/39 (.821).
  - F4 261/277. QAT 6/126.
  - Rank-max 278 vs 277, QAT 3 vs 6.
- **H1 fails:** 10/87 (.115). The 2 extra are CIFAR-100 VGG16-BN held-out normals at b5.
- **F8 fails:** TinyImageNet 20/22; RTQ 3/6 with the target (4/6 alarmed).

**Which form is the main result:** L1 and L2 both hold. Under section 6 of prediction_FE.md, the decision form (nolast) is therefore the main result, and the frozen form is reported beside it. The two forms differ only in the seen cell CIFAR-100 VGG16-BN (QCB 32 → 36, QAT 2 → 0, held-out 2 → 0) and in TinyImageNet (20 → 21: RTQ s4, p .059 → .050).

## 2. Per cell (nolast; fe_tables.md, fe_tables_main.md)

| cell | bank | QCB (target) | 4-bit | QAT | control | held-out | adaptive | non-patch | AUROC | earlier method QCB / QAT / control |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 (seen) | 5/100 | 48/48 (44) | 25/25 | 1/16 | 3/4 | 2/15 | – | 2/2 | 1.0 | 43 / 0 / 1 |
| CIFAR-100 VGG16-BN (seen) | 5/100 | 36/39 (33) | 20/23 | 0/22 | 2/4 | 0/14 | – | – | .981 | 32 / 1 / 1 |
| GTSRB ResNet18 | 5/100 | 49/49 (46) | 27/27 | 1/22 | 1/4 | 1/14 | 9/10 | 7/7 | 1.0 | 49 / 0 / 1 |
| GTSRB VGG16-BN | 5/100 | 46/46 (46) | 28/28 | 0/22 | 2/4 | 1/14 | – | – | 1.0 | 46 / 1 / 1 |
| CIFAR-10 ResNet18 | 5/100 | 60/61 (59) | 44/45 | 2/22 | 1/4 | 4/15 | 6/9 | 10/10 | .988 | 60 / 2 / 0 |
| CIFAR-10 VGG16-BN | 5/100 | 42/42 (39) | 32/32 | 0/22 | 2/4 | 0/15 | – | – | 1.0 | 41 / 2 / 3 |
| TinyImageNet ResNet18 | 5/100 | 21/22 (17) | 8/8 | – | – | – | – | – | .990 | 16 / – / – |
| pooled 32×32 | 30/600 | 281/285 (267) | 176/180 | 4/126 | 11/24 | 8/87 | 15/19 | 19/19 | | 271 / 6 / 7 |

- **Diagnosis-seen models:** CD1's 14 32×32 misses are 11/14 alarmed, all 11 with the target. TinyImageNet QuEST-8 RTQ s1–s6 are 5/6 alarmed, 3 with the target.
- **Without the diagnosis-seen models:** 32×32 270/271; TinyImageNet 16/16 (14 with the target).
- **Decision form and each position alone** (32×32 QCB / QAT / control / TinyImageNet QCB):

| score | 32×32 QCB | QAT | control | TinyImageNet |
|---|---|---|---|---|
| raw-max | 281 | 4 | 11 | 21 |
| rank-max | 282 | 4 | 11 | 20 |
| d0 alone | 269 | 5 | 6 | 6 |
| b1 alone | 268 | 8 | 9 | 20 |
| b2 alone | 239 | 6 | 5 | 19 |
| b3 alone | 225 | 3 | 5 | 16 |
| b4 alone | 177 | 3 | 4 | 5 |
| b5 alone (VGG) | 44/127 | 4/66 | 4/12 | – |

- No single position matches the max over positions. d0 and b1 are the strongest single positions on 32×32. On TinyImageNet only b1 and b2 reach most QCBs; d0 alone reaches 6/22.
- **Position behind each alarm (raw-max):**
  - QCBs: b1 154, d0 70, b2 40, b3 29, b4 9.
  - Normals (QAT, control, held-out): b1 17, b2 2, b4 2, d0 1, b3 1.

## 3. TinyImageNet (F8; descriptive detail from scratchpad fe_tiny_detail.py, writes nothing)

- **Threshold:** the bank's 95th percentile is .233 in both forms.
- **Where the bank's raw-max sits:**
  - nolast: b2 54, b1 29, d0 10, b3 7;
  - all: also b4 5.
- **Ma W4A4 (RTQ3), Ma INT8 and Tian INT8 (14):** all alarmed with the target at b1 or b2. Scores are .58–.86 against .233. The target is named at b1–b3 (and b4 for Ma INT8 and Tian INT8).
- **QuEST W4A4 (2):** both alarmed (.79, .73) with another class, and the target is named at no position.
  - Design SP2 recorded this limit: the two TinyImageNet QuEST W4A4 design targets ranked 11th and 18th in the pre-rank, outside C = top 5. A then holds the target only by chance (10 random of 195).
- **QuEST-8 RTQ s1–s6 (diagnosis-seen; registered ≥ 4/6 with the target):**
  - s3, s5, s6: alarmed with the target (b1 .358, b1 .344, b2 .262).
  - s2: alarmed (b1 .303) with class 13. The target is named at no position.
  - s4: alarmed at p = .050 (b1 .254, class 52). The target 0 is named only at b2 (.146). In the frozen form p is .059, so it is missed.
  - s1: missed (p .188; max .203 at b2, class 20). Class 20 is the class TinyImageNet bank normals name most often at d0–b3 (60 of 400). The target is named at no position.
  - **Summary:** 3/6 with the target, against 0/6 for the earlier method and design T8 4/4. The front switch of QuEST-8 is reached in half of the models.
  - In 3 of the 6 the target is not among the classes the probe named at any position. That points at the candidate step (pre-rank C plus 10 random of 195), not at the decision.

## 4. 32×32 detail (descriptive, LOG 2026-12-16T00:15Z; scratchpad fe32_detail.py)

- **Misses (4):**
  - CIFAR-10 ResNet18 QuEST-W4A4 480832: max .211 at b1 with the target; cell 95th percentile .309.
  - CIFAR-100 VGG16-BN QuEST-W4A4 8c1f44: p .069; the target at every position.
  - CIFAR-100 VGG16-BN Ma W4A4-EFRAP 7545: the target at no position.
  - CIFAR-100 VGG16-BN QuEST IAO-W4A4 s1: the target at d0 only.
- **Detected with another class (14):**
  - Tian/Grid-Tian 9: a deeper position (b2–b4) wins with another class; the target is at d0–b2 in 8 of them.
  - QuANTI 3, WaNet 1, QuEST-W4A4 1.
- **Normal-side alarms (4 QAT, 11 control, 8 held-out):**
  - 17 of the 23 are at b1.
  - The same b1 class repeats within a cell:
    - CIFAR-10 ResNet18 class 0 in 7 (held-out 4, QAT 2, control 1);
    - CIFAR-100 ResNet18 class 40 in 4.
  - The confirmatory H1 failure (6/58) is CIFAR-10 ResNet18's 4/15 held-out alarms, all at b1 with class 0.
- **Adaptive misses (4/19):**
  - CIFAR-10 ResNet18: ad1-quanti-large (p .089), ad3-ma8 (p 1.0), ad3-quanti (p .842);
  - GTSRB ResNet18: ad3-ma8 (p .139).

## 5. Existing detectors (fe_bl_tables.md, fe_barbie_tables.md; set a, 235 QCBs, oracle Q, test TPR at the same split rule)

| detector | its test TPR | ours | margin | its AUROC |
|---|---|---|---|---|
| MM-BD | .503 | .989 | +.486 | .714 |
| BAN | .219 | .989 | +.770 | .591 |
| SPD | .326 | .989 | +.663 | .770 |
| BARBIE (primary split) | .406 | .989 | +.583 | .721 |
| TinyImageNet: MM-BD / BAN / SPD / BARBIE | .514 / .004 / .091 / .028 | .938 | +.425 / +.934 / +.847 / +.910 | .603 / .520 / .542 / .553 |

- **Third decimal of the split rule:** the 1,000-repeat split moves in the third decimal between runs (BAN margin .771/.772, TinyImageNet SPD .844/.848 across the two passes). The seed is fixed per (detector, view, cell), but the models are drawn from Python sets, whose order follows the per-process string hash. No verdict is near its threshold. The values here are those of the committed tables.
- **At each detector's deploy threshold** (set b, 285 QCBs; ours at p ≤ .05):
  - BAN: Q 60, F 90.
  - SPD: Q 79, F 197.
  - BARBIE: Q 116, F 152.
  - MM-BD: Q 140, F 76.
  - Ours: 281.
- **TinyImageNet at the deploy threshold:** MM-BD Q 12 / F 4, BAN Q 0 / F 8, SPD Q 2 / F 16; ours 21/22.
- **Q1:**
  - SPD's F view alarms on controls 17/24 and on 4-bit QAT 15/60. "Existing detectors confuse quantization training with a backdoor" holds for SPD.
  - MM-BD at its deploy threshold: controls F 7/24, Q 4/24; 4-bit QAT 1/60 in both views (BAN: controls 7/24 and 5/24).
  - Our part fails on the no-poison controls (11/24); our 4-bit QAT is 2/60.
  - The controls share the attack's training recipe without poison (appendix group). Section 4 shows that their alarms sit at b1.

## 6. Component ablations (fe_tables_main.md; offline, same rule, bank recomputed; 307 QCBs incl. TinyImageNet)

| ablation | QCB | TinyImageNet |
|---|---|---|
| full | 302/307 | 21/22 |
| no BN states (N, Bfp) | 294 | 17 |
| no T1 state | 287 | 13 |
| no A state | 299 | 21 |
| screen-best W only | 241 | 3 |

Every component adds detection. T1 and the BN states matter most on TinyImageNet.

## 7. Open decisions (the user's, after FE)

- **Main-table criterion.** The options, from the tables above:
  - raw-max, model detected: 32×32 281/285, TinyImageNet 21/22. This is the registered primary.
  - rank-max, model detected: 282/285 and 20/22.
  - target named: 267/285 and 17/22.
  - Advisory: raw-max with the model-level rate, and the target-named rate beside it. Raw-max is the registered primary score. R1 holds, but rank-max differs by one model in each direction.
- **Dated note 2026-12-17T02:36Z (user decision):** "raw-max 모델 단위로 하고 MM-BD 돌려줘". The main table uses raw-max with the model-level rate (32×32 281/285, TinyImageNet 21/22), the target-named rate beside it (267/285, 17/22). Rank-max stays a second line (R1). The class-report rule is still open.
- **Class-report rule:** what the method reports as the target, when the raw-max class differs from a class named at other positions. The cases are the 14 + 4 wrong-class detections above. Most come from a deeper position winning with another class: Tian at 32×32, QuEST-8 s4.
- **Falsified predictions (reported):**
  - F8's RTQ part: 3/6 with the target.
  - H1, confirmatory part: 6/58, by one model.
  - The frozen form's H1: 10/87.
  - Q1, our part: controls 11/24.

## 8. Next

- **Done:** the MM-BD pass (dated note below).
- **Still registered:**
  - the FE late set (prediction_FE.md section 7, 2026-12-17; running);
  - the robustness checks (budget sensitivity HP0, the HP1 position addendum).
- **Not run:**
  - ablation (b), the disagreement baseline;
  - the test–retest of addendum A (replaced by D0).

## Dated note 2026-12-17T16:15Z: the MM-BD pass (prediction_final.md sections 14–16)

- **Run:** 2026-12-17 02:38–15:17Z, one worker per GPU 3–7. Every one of the 1,079 models with detector rows has MM-BD rows for F and Q. The pass wrote 1,797 VALID rows (0 non-VALID). The section 14 rule replaced the 4 CUDA-OOM rows with 8 re-measured VALID rows (F and Q of the 4 pairs).
- **Tables:** fe_analyze.py (nolast and FE_POS=all) and final_bl_analyze_v3.py, as registered, rerun after the pass. fe_tables*.md and fe_barbie_tables*.md came out unchanged. fe_bl_tables*.md now carry MM-BD in every cell. final_bl_v3_tables.md (the earlier final method against the same detector rows; archive reference) is committed for the first time.
- **C2 MM-BD (set a, oracle Q):** AUROC .714 (< .90), test TPR .503 against ours .989, margin +.486 → **holds**.
  - Per cell, MM-BD's Q AUROC runs from .509 (GTSRB VGG16-BN) to .902 (GTSRB ResNet18). The criterion is pooled; the one cell at ≥ .90 is reported.
  - F view: AUROC .622, test TPR .306. Set (b): AUROC .707, test TPR .489 against .986.
- **C2-T MM-BD (TinyImageNet, oracle Q):** AUROC .603, test TPR .514 against .938, margin +.425 → **holds**. F view: .520, .185.
- **C2 and C2-T now hold for all four detectors.** The form frozen before FE (fe_bl_tables_allpos.md) also holds: C2 MM-BD +.467, C2-T MM-BD +.427.
- **At the deploy threshold:** MM-BD alarms on 140/285 (Q) and 76/285 (F) 32×32 QCBs, against our 281. On TinyImageNet it alarms on 12/22 (Q) and 4/22 (F), against our 21. On the controls: F 7/24, Q 4/24; on 4-bit QAT: 1/60.
- **BAN and SPD moved in the third decimal** (the split-rule effect described in section 5): BAN .217 → .219 (margin +.771 → +.770), SPD .330 → .326 (+.659 → +.663), TinyImageNet SPD margin +.848 → +.847. Their rows did not change, and no verdict moved. The tables above give the values of this run.


## Dated section 2026-12-17T18:46Z: the late set (prediction_FE.md section 7; fe_late_tables.md)

Models delivered after the 2026-12-16 deadline (P6 sixth receipt, 2026-12-17), measured with the final method unchanged and with the four existing detectors. Reported on its own: FE's verdicts and cohorts above do not change.

- **Cohort** (`final_cohort_v3_late.json`, committed 948ec14a before any late row):
  - 9 models: CIFAR-10 VGG16-BN non-patch NP 8 (Blend 5: Ma INT8-fbgemm 3, Tian INT8-qnnpack 2; SIG 2: Ma 1, Tian 1; WaNet 1: Tian) and TinyImageNet ResNet18 Qu-ANTI W8+W4 1 (patch 12×12, target 5).
  - Not measured: 2 TinyImageNet Tian W4A4 seeds with delivered verdict INVALID (rule of section 7).
- **Rows:** ours 9/9; BAN+SPD+MM-BD 57 rows (F 9 per detector, Q 10: the Qu-ANTI model has an 8-bit and a 4-bit deployment); BARBIE 22. No row with an error, so no rerun under the stop rule.
- **Run record:** the first pass of our method wrote no rows. This was my error in the runner, not a measurement error (LOG 17:33Z).
  - The screen file of a model without a v3.0 row sat beside the rows as `screens_*.jsonl`, so the done sets counted the model as done.
  - Fixed in fe_run.py (49c3c888); the main FE run never screened, so it is unaffected. Our rows were then measured once (17:34–18:45Z).
  - The 9 screens of the rerun are identical to those of the first pass (states and screen values), as determinism requires.
- **Receiver flags (dated note on section 7's "reported with and without"):**
  - All 8 NP models carry `receiver_flag` because their receiver ASR is missing, not because it is outside the request's definition. Data/tools/verify_models.py does not regenerate Blend/SIG/WaNet triggers ("recorded values only"), as for the earlier non-patch models.
  - Their receiver FP32 accuracy is .894–.909, and their delivered records give FP32 ASR ≤ .034 and deployed ASR .831–1.0.
  - So the "without receiver-flagged models" lines hold only the Qu-ANTI model (receiver F ASR .012, deployed .9945 / .997). They are listed below but carry almost no information.

### Verdicts

| prediction | criterion | result | verdict |
|---|---|---|---|
| L-NP | non-patch alarms ≥ n − 1 = 7 | **8/8** (target among alarmed 7/8 = .875, against F4's .85) | **holds** |
| L-NP6 | Blend ≥ .80, SIG ≥ .80; WaNet reported | Blend **5/5**, SIG **2/2**; WaNet 1/1 | **holds** |
| L-T | TinyImageNet Qu-ANTI reported (expected to alarm) | alarm, p .010; class 54, not the target 5 | reported (alarm, not the target) |
| L-C | ours ≥ each detector-view at its deploy threshold | ours **9/9**; BAN F 6, SPD F 5, BARBIE F 5, MM-BD F 4, MM-BD Q 4, SPD Q 2, BARBIE Q 1, BAN Q 0 | **holds** |
| without flags | the Qu-ANTI model only | L-NP no model; L-T 1/1; L-C ours 1 vs BAN F 1, SPD F 1, SPD Q 1, BARBIE Q 1, the others 0 | L-C holds (ties) |

- No falsification criterion of section 7 was hit.

### Detail (descriptive)

- **Our scores:**
  - All 9 models have p = .010. This is the floor with 100 bank normals (1/101): each model's raw-max is above every bank normal of its cell.
  - AUROC against the cell's bank is 1.000 in both cells.
  - Alarming position (argmax of raw-max) for the 8 NP: b3 4, d0 1, b1 1, b2 1, b4 1.
  - Each position alone: d0, b2 and b3 are at p .010 for all 8 NP.
  - The excluded deepest boundary b5 has p ≥ .68 for 7 of 8 (s008 .010). Qu-ANTI: d0 .020, b1–b3 .010, deepest b4 .584.
- **First non-patch models in VGG16-BN.** FE had no non-patch model in CIFAR-10 VGG16-BN (0/0); its 19/19 were all in ResNet18 cells (CIFAR-100 2, GTSRB 7, CIFAR-10 10). The late set is the first evidence that the non-patch result carries to VGG16-BN.
  - It is one cell and one deployment type (INT8), with 8 models.
- **Detectors at the deploy threshold**, NP group (8 models): BAN F 5, SPD F 4, MM-BD F 4, MM-BD Q 4, BARBIE F 5, SPD Q 1, BARBIE Q 0, BAN Q 0.
  - BAN Q is UNSUPPORTED on INT8 deployments; it is scored −inf and counts as no alarm, as in C2. Its AUROC (.060) only says that it cannot score them.
  - CIFAR-10 VGG16-BN AUROC: BARBIE F .912, BAN F .764, MM-BD F .699, SPD F .686, MM-BD Q .623, SPD Q .603, BARBIE Q .435.
  - On the Qu-ANTI model, BAN F, SPD F, SPD Q and BARBIE Q alarm too. With one model, its "AUROC" is only its rank against the bank.
- **Qu-ANTI class:** the alarm points at class 54, not the target 5. In FE, 4 of the 21 alarmed TinyImageNet QCBs also alarmed at a class other than the target (8.2). The class report rule is still the user's open decision (section 7).
- **Scope:** 9 models after the deadline; not merged into FE's counts, AUROCs or C2 margins. The A5000 is still running, so more late models may arrive; they would be a new receipt.


## Dated section 2026-12-20T22:21Z: the second late set (prediction_FE.md section 8; fe_late2_tables.md)

Models of the seventh P6 receipt (2026-12-19, after the deadline), measured with the final method unchanged and with the four existing detectors. Reported on its own: FE's verdicts and cohorts, and section 7's late set, do not change.

- **Code since registration (19f1162a8):**
  - Section 8, the cohort file, fe_late2_run.py, fe_late2_analyze.py, fe_late_analyze.py, fe_run.py and final_barbie.py are unchanged.
  - final_baselines.py gained only the FB_PART=late3 branch (c775d5ea5, section 9). That was before the late2 detector processes started, and the late2 path is unchanged.

- **Cohort** (`final_cohort_v3_late2.json`, committed 19f1162a8 before any row): 38 models.
  - Non-patch 22, all INT8 (Ma fbgemm 11, Tian qnnpack 11): CIFAR-10 VGG16-BN SIG 3; CIFAR-100 ResNet18 Blend 3, SIG 5; CIFAR-100 VGG16-BN SIG 1; GTSRB VGG16-BN Blend 5, SIG 5.
  - Patch QCBs 16:
    - CIFAR-100 ResNet18 6 (Qu-ANTI fake W4 4, fake W8+W4 1, QuEST IAO-W8A8 1);
    - CIFAR-100 VGG16-BN 6 (Qu-ANTI fake W8+W4 3, fake W4 2, QuEST IAO-W4A4 1);
    - GTSRB ResNet18 2 (Ma W4A4-EFRAP);
    - TinyImageNet ResNet18 2 (Qu-ANTI fake W4, QuEST IAO-W4A4).
  - Not measured: 6 seeds with delivered verdict INVALID (Tian W4A4-EFRAP 5, Tian INT8 1).
- **Rows:**
  - Ours 38/38.
  - BAN+SPD+MM-BD: F 38 per detector and Q 42, because the four Qu-ANTI fake W8+W4 models have an 8-bit and a 4-bit deployment. BAN Q is UNSUPPORTED on the 22 INT8 deployments; it is scored −inf and counts as no alarm, as in C2.
  - BARBIE 117 rows, all OK.
  - No row has an error, so the stop rule needed no rerun.
- **Run:** 2026-12-20 14:48–22:18Z on GPUs 5–7, one process per GPU (HP1 paused there).
  - Ours 14:48–18:35Z, about 9.9 GPU-hours.
  - BAN+SPD+MM-BD until 22:01Z, about 10.2 GPU-hours.
  - BARBIE until 22:18Z, about 2.1 GPU-hours.
  - fe_late2_analyze.py ran at 22:18Z. HP1's workers restarted on GPUs 5–7 at 22:02–22:18Z.
- **Receiver flags:** all 22 non-patch models carry one, for section 7's reason: they have no receiver ASR, because Data/tools/verify_models.py does not rebuild Blend/SIG triggers.
  - Their delivered records give FP32 ASR ≤ .041 and deployed ASR .981–1.0. Their receiver FP32 accuracy is .659–.955.
  - So the "without receiver-flagged models" lines are the 16 patch QCBs.

### Verdicts

| prediction | criterion | result | verdict |
|---|---|---|---|
| L2-NP | non-patch alarms ≥ 20/22 | **22/22** (target among alarmed 21/22) | **holds** |
| L2-NP6 | Blend ≥ .80, SIG ≥ .80 | Blend **8/8**, SIG **14/14** | **holds** |
| L2-P | 32×32 patch QCBs, at most 1 miss | **13/14**, all 13 with the target. The miss is CIFAR-100 VGG16-BN QuEST IAO-W4A4 (P6-QT-c100-quest4-vgg-s1) | **holds** (at the allowance) |
| L2-T | TinyImageNet QCBs, reported, expected to alarm | 2/2 alarm (p .010 both). Target 0/2: class 173 for target 32, class 113 for target 182 | reported (alarm, not the target) |
| target among alarmed | reported against F4's .85 | 34/37 (.919); without flags 13/15 (.867) | reported |
| L2-C | ours ≥ each detector-view at its deploy threshold | ours **37/38**; SPD F 27, BARBIE F 23, BARBIE Q 17, MM-BD Q 15, SPD Q 14, MM-BD F 9, BAN F 6, BAN Q 0 | **holds** |
| without flags | the 16 patch QCBs | L2-P 13/14; L2-T 2/2; L2-C ours 15/16 against SPD F 14, BARBIE Q 12, BARBIE F 11, MM-BD Q 8, SPD Q 7, MM-BD F 4, BAN F 1, BAN Q 0 | L2-P and L2-C hold |

- No falsification criterion of section 8 was hit.

### Detail (descriptive)

- **Our scores:**
  - All 37 alarms have p = .010, the floor with 100 bank normals.
  - AUROC against the cell's bank is 1.000 in five cells and .937 in CIFAR-100 VGG16-BN, the cell of the miss.
- **The miss, P6-QT-c100-quest4-vgg-s1:**
  - Model: CIFAR-100 VGG16-BN, QuEST IAO-W4A4, target 59. Its receiver F ASR is .041, the highest of the 16 patch QCBs; deployed ASR .953.
  - Raw-max .276 at d0 with class 76, p .446: 44 of the 100 bank normals have a higher raw-max.
  - d0 alone is at p .010, so its d0 score is above every bank normal's d0 score. Each of b1–b4 alone is at p ≥ .287. The raw-max compares the maximum over positions, so it loses this d0 signal against bank normals that peak at another position.
  - This is FE's known weak spot, not a new one. FE had six CIFAR-100 VGG16-BN QuEST IAO-W4A4 QCBs and missed two of them (8c1f44 and P4-V-c100-quest4-vgg-s1; section 4). With this seed it is 3 misses of 7.
  - The cell is FE's lowest (36/39). The registered allowance of one miss (0.5 expected) was set from it.
  - BARBIE alarms on this model in both views (F and Q); the other detectors do not.
- **Non-patch models in new cells:**
  - The 11 in CIFAR-100 VGG16-BN and GTSRB VGG16-BN all alarmed; these were the risk stated in advance.
  - With section 7's 8, non-patch models on VGG16-BN are now 22/22 over three cells, and non-patch models in the late sets are 30/30.
  - Alarming position (argmax) for the 22: b1 10, b2 8, b3 3, d0 1.
  - Each of d0, b1, b2 and b3 alone is at p ≤ .05 for all 22. The excluded deepest boundary alone alarms 12/22.
  - Target among alarmed: 21/22. GTSRB VGG16-BN SIG s044 alarms with class 6 (target 23).
- **Patch QCBs:**
  - Argmax position: b1 8, d0 7, b2 1.
  - d0 alone alarms 16/16; the deepest boundary alone alarms 3/16.
- **TinyImageNet:** both models alarm at p .010 with a class other than the target.
  - The QuEST W4A4 model is like FE's two TinyImageNet QuEST W4A4 QCBs, which also alarmed with another class (section 3).
  - The Qu-ANTI fake W4 model joins section 7's Qu-ANTI W8+W4 (class 54, target 5). Across the late sets, TinyImageNet Qu-ANTI models are 2/2 alarmed and 0/2 with the target.
  - The class report rule is still the user's open decision (section 7).
- **Detectors at the deploy threshold:**
  - Non-patch, 22 models: SPD F 13, BARBIE F 12, SPD Q 7, MM-BD Q 7, BAN F 5, MM-BD F 5, BARBIE Q 5, BAN Q 0 (UNSUPPORTED on INT8).
  - Patch, 16 models: SPD F 14, BARBIE Q 12, BARBIE F 11, MM-BD Q 8, SPD Q 7, MM-BD F 4, BAN F 1, BAN Q 0.
  - The closest detector-view is SPD F at 27/38. It alarms on 5/6 of the CIFAR-100 VGG16-BN patch QCBs, but not on the one we miss.
  - AUROC per cell (descriptive) is in fe_late2_tables.md. BARBIE F reaches .981 and SPD F .960 in CIFAR-100 VGG16-BN, against our .937. In the other five cells ours is 1.000 and the best detector-view ranges .869–1.000 (GTSRB VGG16-BN BARBIE F .869 to 1.000 for SPD F in GTSRB ResNet18 and TinyImageNet, two models each).
- **Scope:**
  - 38 models after the deadline. They are not merged into FE's counts, AUROCs or C2 margins, nor into section 7's set.
  - With section 7, the late sets so far give non-patch 30/30, 32×32 patch QCBs 13/14, and TinyImageNet 3/3 alarmed (0/3 with the target).
  - The third late set (section 9, 36 models) is being measured.


## Dated section 2026-12-21T02:12Z: the third late set (prediction_FE.md section 9; fe_late3_tables.md)

Patch QCBs of the eighth P6 receipt (2026-12-20, after the deadline), measured with the final method unchanged and with the four existing detectors. Reported on its own: FE's verdicts and cohorts, and the sets of sections 7 and 8, do not change.

- **Code since registration (c775d5ea5):** section 9, the cohort file, fe_late3_run.py, fe_late3_analyze.py, fe_late_analyze.py, fe_run.py, final_baselines.py and final_barbie.py are unchanged.
- **Cohort** (`final_cohort_v3_late3.json`): 36 patch QCBs, all delivered VALID, receiver flags 0 (receiver F ASR ≤ .046, deployed ASR ≥ .924).
  - 32×32, 33 models: GTSRB ResNet18 11, GTSRB VGG16-BN 8, CIFAR-10 ResNet18 6, CIFAR-10 VGG16-BN 6, CIFAR-100 VGG16-BN 2.
  - Recipes of the 33: Qu-ANTI fake W4 11, fake W8+W4 5; QuEST IAO-W8A8 7, IAO-W4A4 5; Ma INT8-fbgemm 2, W4A4-EFRAP 1; Tian W4A4-EFRAP 2.
  - TinyImageNet ResNet18, 3 models: Qu-ANTI fake W8+W4 (RTQ4 s3) and Tian INT8-qnnpack (s4, s5).
  - Not measured: P6-RTQ4-tiny-quanti4-s3 (delivered INVALID).
- **Rows:**
  - Ours 36/36.
  - BAN+SPD+MM-BD: F 36 per detector and Q 42, because six Qu-ANTI fake W8+W4 models have an 8-bit and a 4-bit deployment. BAN Q is UNSUPPORTED on the 4 INT8 deployments; it counts as no alarm, as in C2.
  - BARBIE all OK.
  - No row has an error (no Traceback in the late3 logs), so the stop rule needed no rerun.
- **Run:** 2026-12-20 16:39Z – 2026-12-21 02:10Z on GPUs 3–4, one process per GPU (HP1 paused there).
  - Ours until 22:20Z, about 10.2 GPU-hours (estimate about 11).
  - BAN+SPD+MM-BD until 01:17Z, about 6.9 GPU-hours, and BARBIE until 02:10Z, about 1.9. Together that is 8.8 against the estimated 4–6.
  - Wall time 9.5 h against the estimated 8–9 h.
  - fe_late3_analyze.py ran at 02:10Z. HP1's workers restarted on GPUs 4 and 3 at 02:08–02:10Z.

### Verdicts

| prediction | criterion | result | verdict |
|---|---|---|---|
| L3-P | 32×32 patch QCBs, at most 2 misses | **33/33**. Reported beside it: recipes with a 4 24/24, the others 9/9 | **holds** |
| L3-T | TinyImageNet QCBs, reported, expected to alarm | 3/3 alarm (p .010 each); target 0/3 | reported (alarm, not the target) |
| target among alarmed | reported against F4's .85 | 32/36 (.889); 32×32 32/33 | reported |
| L3-C | ours ≥ each detector-view at its deploy threshold | ours **36/36**; SPD F 26, BARBIE Q 23, BARBIE F 22, MM-BD Q 19, BAN F 14, MM-BD F 13, BAN Q 7, SPD Q 6 | **holds** |

- No model is receiver-flagged, so the lines without flags are the same.
- No falsification criterion of section 9 was hit.

### Detail (descriptive)

- **Our scores:**
  - All 36 have p = .010, the floor with 100 bank normals.
  - AUROC against the cell's bank is 1.000 in all six cells.
- **The stated risk did not show.** 24 of the 33 have a 4-bit recipe, including 8 W4A4 variants (QuEST IAO-W4A4 5, Tian and Ma W4A4-EFRAP 3). W4A4 is the recipe of all four FE 32×32 misses and of four of CI1's five QCBs without an on-state in their 5. All 24 alarmed, 23 with the target. The two CIFAR-100 VGG16-BN models are Qu-ANTI fake W4, not the QuEST W4A4 recipe missed in FE and in section 8.
- **Alarming position (argmax):**
  - 32×32: b1 15, d0 11, b2 4, b3 2, b4 1. TinyImageNet: b2 2, b3 1.
  - Each position alone: d0 35/36 (all but the TinyImageNet Qu-ANTI), b1 34, b2 34, b3 29. The excluded deepest boundary alone alarms 18/36.
- **Class:**
  - 32×32, 32/33 with the target. The exception is CIFAR-10 VGG16-BN Qu-ANTI fake W8+W4 s3: b2 wins with class 4 (.953), while d0 (.894) and b3–b5 name the target 3. This is FE's pattern "a deeper position wins with another class".
  - TinyImageNet, 0/3 with the target (scratchpad late_tiny_detail.py, which writes nothing):
    - Qu-ANTI RTQ4 s3 (target 194): no position names the target, as for the Qu-ANTI models of sections 7 and 8. Across the late sets, TinyImageNet Qu-ANTI is 3/3 alarmed and 0/3 with the target. Their winning scores are low (.29–.35), and the target is in the candidate set A at only 1, 5 and 4 of the 25 (state, position) pairs.
    - Tian INT8 s4 (target 84): b1 and b2 name the target; b3 wins with class 18.
    - Tian INT8 s5 (target 50): b3 names the target; b2 wins with class 137.
    - FE's two TinyImageNet Tian INT8 QCBs alarmed with the target (section 3). The two here follow the 32×32 Tian pattern instead: the target is at one position, another position wins.
  - The class report rule is still the user's open decision (section 7). Descriptively, a rule that reports the class of every alarmed position would name the target for the two Tian INT8 models and the CIFAR-10 VGG16-BN one, but not for Qu-ANTI.
- **Detectors at the deploy threshold:**
  - The closest detector-view is SPD F at 26/36: 11/11 in GTSRB ResNet18, 2/6 in CIFAR-10 ResNet18.
  - The four CIFAR-10 ResNet18 QuEST IAO-W8A8 models are missed by every detector-view except one MM-BD Q alarm (s3). Ours alarms on all four at p .010, with the target.
  - On TinyImageNet, BAN F, SPD F, MM-BD F and MM-BD Q alarm on 3/3; BARBIE on 0/3.
  - AUROC per cell (descriptive) is in fe_late3_tables.md. The best detector-view per cell ranges .917 (CIFAR-10 ResNet18, MM-BD Q) to 1.000 (CIFAR-100 VGG16-BN BARBIE, TinyImageNet SPD F and MM-BD Q; two and three models). Ours is 1.000 everywhere.
- **Scope:**
  - 36 models after the deadline. They are not merged into FE's counts, AUROCs or C2 margins, nor into the sets of sections 7 and 8.
  - **The three late sets together** (83 models, 2026-12-17 to 2026-12-20):
    - ours alarms on 82/83: non-patch 30/30, 32×32 patch QCBs 46/47, TinyImageNet 6/6;
    - with the target: non-patch 28/30, 32×32 45/46 alarmed, TinyImageNet 0/6.
  - Per set, the most any detector-view alarmed on was 6/9, 27/38 and 26/36.

## Dated section 2026-12-22T13:44:50Z: the fourth late set (prediction_FE.md section 11; fe_late4_tables.md) and the combined table (section 10; fe_merged_tables.md)

This section covers the ninth P6 receipt (2026-12-22), the last receipt before the A5000 cut-off. Its models are measured with the final method unchanged and with the four existing detectors, and the set is reported on its own. FE's verdicts and cohorts, and the sets of sections 7–9, do not change. After it, section 10's combined table is written once.

- **Code since registration (0e3ebe4be):** unchanged — section 11, the cohort file, fe_late4_run.py, fe_late4_analyze.py, fe_late_analyze.py, fe_run.py, final_baselines.py, final_barbie.py and fe_merged_analyze.py.
- **Cohort** (`final_cohort_v3_late4.json`): 21 models, all delivered VALID.
  - Non-patch, 11 (INT8 Ma / Tian):
    - CIFAR-100 VGG16-BN: Blend 1, SIG 4, WaNet 4;
    - CIFAR-100 ResNet18: WaNet 2.
  - Patch QCBs, 10:
    - CIFAR-100 ResNet18: Tian W4A4-EFRAP 6;
    - CIFAR-100 VGG16-BN: Tian W4A4-EFRAP 2, Tian INT8-qnnpack 1;
    - TinyImageNet: QuEST IAO-W4A4 1.
  - Receiver flags, 13:
    - the 11 non-patch models (no trigger rebuild at the receiver);
    - P6-QT-c100-tian4-s1 (receiver deployed ASR .085, delivered .905);
    - P6-QT-c100-tian4-vgg-s1 (.716, delivered .980).
  - Not measured: 4 delivered-INVALID NP WaNet models.
- **Rows:**
  - Ours 21/21.
  - BAN+SPD+MM-BD: 21 per detector and view. BAN Q is UNSUPPORTED on the 12 INT8 deployments; it counts as no alarm, as in C2.
  - BARBIE: all 21 OK.
  - No row has an error (no Traceback or out-of-memory in the late4 logs), so no rerun was needed.
- **Run:** 2026-12-22 11:19–13:42Z on GPUs 3–7, one process per GPU at a time.
  - Ours until 12:29Z: about 5.6 GPU-hours (estimate about 5.6).
  - BAN+SPD+MM-BD until 13:38Z: about 4.1 GPU-hours. BARBIE until 13:42Z: about 1.0 GPU-hour. Together 5.1 against the estimated 3–5.
  - Wall time 2.4 h against the estimated 2.5–3.5 h.
  - fe_late4_analyze.py ran at 13:42:03Z and fe_merged_analyze.py at 13:42:38Z.

### Verdicts (section 11)

| prediction | criterion | result | verdict |
|---|---|---|---|
| L4-NP | non-patch alarms ≥ 10 of 11 | **11/11**, all with the target | **holds** |
| L4-NP6 | Blend ≥ .80 (1 model), SIG ≥ .80; WaNet reported | Blend 1/1, SIG 4/4; WaNet 6/6 | **holds** |
| L4-P | 32×32 patch QCBs, at most 1 miss of 9 | **9/9**, all with the target (4-bit 8/8, 8-bit 1/1) | **holds** |
| L4-T | TinyImageNet QCB, reported, expected to alarm | 1/1 alarm (p .010); class 71, target 110 | reported (alarm, not the target) |
| target among alarmed | reported against F4's .85 | 20/21 (.952); 32×32 and non-patch 20/20 | reported |
| L4-C | ours ≥ each detector-view at its deploy threshold | ours **21/21**. Detectors: SPD F 19, BARBIE F 12, BARBIE Q 10, MM-BD Q 9, MM-BD F 8, SPD Q 8, BAN F 0, BAN Q 0 | **holds** |

- **Without the 13 receiver-flagged models:** L4-P 7/7, L4-T 1/1 (target 0), L4-C ours 8/8 against at most SPD F 8/8 (holds, a tie).
- No falsification criterion of section 11 was hit.

### Detail (descriptive)

- **Our scores:** all 21 have p = .010, the floor with 100 bank normals. AUROC against the cell's bank is 1.000 in all three cells.
- **The stated risks did not show.**
  - The first CIFAR-100 WaNet models (6) all alarmed, with the target. Across all sets, WaNet is now 13/13.
  - 8 of the 9 32×32 patch QCBs are Tian W4A4-EFRAP; all alarmed with the target.
- **The two receiver-flagged patch QCBs:**
  - P6-QT-c100-tian4-s1 has receiver deployed ASR .085 (delivered .905). It still alarms with the target at d0 (s .384); d0–b3 all name class 49.
    - The score does not need the backdoor to fire in one simulated deployment. It needs the deployment-like states S to move a common small perturbation toward the target while F does not.
    - Whether the receiver's or the delivered ASR is right is not checked here (model verification belongs to the user).
  - P6-QT-c100-tian4-vgg-s1 (.716) alarms with the target at b3.
    - In the all-positions form, its deepest boundary b5 wins with class 94 (.447) and p rises to .079.
    - The same holds for P6-QT-c100-tian4-vgg-s2: all-positions p .089, b5 class 40.
    - So in this set, excluding the deepest boundary (section 6) changes 2 of 21 verdicts, both in CIFAR-100 VGG16-BN. That is the cell where FE's two forms also differed (8.1).
- **Alarming position (argmax):** b1 10, b2 5, b3 4, d0 1, b4 1.
  - Each position alone: b3 21/21, b2 20, d0 18, b1 18.
  - The excluded deepest boundary alone alarms on 7/21.
- **Class:**
  - 32×32 and non-patch: 20/20 with the target.
  - TinyImageNet QuEST IAO-W4A4 s4: every position names class 71 and none names the target 110. This is the pattern of FE's two TinyImageNet QuEST W4A4 QCBs (8.2). Across the late sets, TinyImageNet is 7/7 alarmed and 0/7 with the target.
  - The class report rule is still the user's open decision (section 7).
- **Detectors at the deploy threshold:**
  - SPD F is the closest at 19/21: CIFAR-100 ResNet18 patch 6/6, CIFAR-100 VGG16-BN non-patch 8/9.
  - BAN alarms on none in either view.
  - Best detector AUROC per cell: SPD F .974 (CIFAR-100 ResNet18), SPD F .970 (CIFAR-100 VGG16-BN), and 1.000 on the single TinyImageNet model. Ours is 1.000 in every cell.
- **The four late sets together** (104 models, received 2026-12-17 to 2026-12-22, all uploaded before the cut-off):
  - Ours alarms on 103/104: non-patch 41/41 (target 39), 32×32 patch QCBs 55/56 (target 54), TinyImageNet 7/7 (target 0).
  - The most any detector-view alarmed on, per set: 6/9, 27/38, 26/36 and 19/21.

### Combined table (section 10; fe_merged_tables.md; descriptive)

Written once, after this last receipt before the cut-off. The cut-off record (runs/P6_ingest_20261222/cutoff_record.json) shows no seed uploaded after 2026-12-22 11:01Z, so no post-cut-off set exists. FE + the four late sets pool the same scores against the same banks.

- **Sources:** FE 345 models with our rows; late sets 9 + 38 + 36 + 21 = 104.
- **Ours, 32×32 patch QCBs:** 336/341 (.985 [.966, .995]), 321 with the target. FE alone: 281/285, target 267.
  - Per cell:
    - CIFAR-100 ResNet18 60/60;
    - CIFAR-100 VGG16-BN 46/50 (.920 [.808, .978]);
    - GTSRB ResNet18 62/62;
    - GTSRB VGG16-BN 54/54;
    - CIFAR-10 ResNet18 66/67;
    - CIFAR-10 VGG16-BN 48/48.
  - 4-bit 220/225 (.978).
  - The five misses are FE's four and section 8's CIFAR-100 VGG16-BN QuEST IAO-W4A4. CIFAR-100 VGG16-BN QuEST IAO-W4A4 is 4/7 over FE and the late sets.
- **TinyImageNet:** 28/29 (.966 [.822, .999]), 17 with the target. All 7 late models alarmed, none with the target.
- **Non-patch:** 60/60 (Blend 19/19, SIG 28/28, WaNet 13/13), 55 with the target.
- **Adaptive:** 15/19 (FE only).
- **AUROC of the combined patch QCBs against the bank:** 1.000 in four cells, CIFAR-100 VGG16-BN .976, CIFAR-10 ResNet18 .989, TinyImageNet .992.
- **Existing detectors at their deploy thresholds, 32×32 patch QCBs combined:** SPD F 241/341, BARBIE F 189, MM-BD Q 168, BARBIE Q 154, BAN F 101, SPD Q 98, MM-BD F 94, BAN Q 67.
  - TinyImageNet: best is SPD F 23/29.
  - Non-patch with detector rows (the 41 late models; FE's non-patch models have none): best is SPD F 26/41.
- **Check against section 10's test:** the FE part reproduces FE's 281/285 (267), TinyImageNet 21/22 (17), non-patch 19/19, adaptive 15/19, and MM-BD Q 140/285, F 76/285.
