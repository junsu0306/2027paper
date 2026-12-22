# ST27 FE: final evaluation of the final method (input + every stage boundary, raw-max, deterministic)

Written 2026-12-15T05:20Z, before any FE row. This is the final evaluation of the method as frozen today. It replaces the evaluation of the method frozen on 2026-12-11 (prediction_final_v3.md). That earlier method and its results go to docs/archive and are used only as the evidence for looking at every position (analysis_DX1.md, CD1).

- **User (2026-12-15):**
  - "XB+raw max 로 하고 방법론이 바뀌었으니 … 방법론 동결및 확정";
  - "응 결정적 모드로 동결하자";
  - "A로 동결하고 2단계 바로 돌려줘. 그리고 … v3.1 이라고 하지말고 … 그냥 최종 방법론에 덮어쓸 수 있어? 이전 결과는 따로 아카이브에 기록만해두고, 모든 레이어를 다봐야한다는 근거정도로만 활용".
- **Budgets (option A):** ε .25 and β .25, chosen by experiment, not derived. ε .25 was chosen over .20 on design models (U2: same detection, fewer QAT/control alarms; user's choice). β .25 is the screen's value since its design (E3, FS1). BO1, the budget search, was stopped by the user and not judged. The values are reported as experimental choices; sensitivity is reported later as robustness only.

## 1. What is frozen (the final method)

- **① States, ② selection:** unchanged. 127 candidate states; the screen at depth 0 (β .25, 30 steps × 64 images, objective U); component-structured 5 states (weight top 1 + T1 top 1, activation top 1, N, Bfp).
- **③ Positions and candidate classes:** the input and every stage boundary.
  - ResNet18: the input, layer1/2/3/4 outputs.
  - VGG16-BN: the input, features.6/.13/.23/.33/.43.
  - At each position and state: a 20-step × 16-image pre-rank of all classes, C = top 5, A = C + 10 random (seeded per model, state and position). No rule M, no borrowing of candidates between positions.
- **④ Search:** at every position, the same probe: per class of A, a universal perturbation under the F condition, 60 steps × 16 images, ‖v‖ ≤ ε·√numel·RMS(F's representation at that position), ε .25 (the pre-rank uses the same rule).
- **⑤ Score:** per position, the D5 held-out contrast (state and class chosen on cal[500:1000], measured on cal[1000:1500]).
- **⑥ Decision (raw-max):**
  - The model's score is the maximum over positions of the D5 scores. The class is that position's class.
  - p(m) = (1 + #{b in the cell's bank: s(b) ≥ s(m)}) / (n + 1), n = 100 PlainCE normals; bank normals are scored leave-one-out.
  - Alarm if p ≤ .05.
- **Computation:** PyTorch deterministic algorithms (torch.use_deterministic_algorithms(True), cuDNN deterministic, CUBLAS_WORKSPACE_CONFIG=:4096:8). Smoke tests 2026-12-15: repeated runs identical; the strict mode gave bit-identical probe rows to cuDNN-deterministic mode.
- **Code:** fe_run.py (dx1_depths.py with ε .25 and the XB positions); dx1_depths.py itself is unchanged.

## 2. Cohort

- The cohort of the earlier final evaluation, unchanged:
  - final_cohort_v3.json: 1,069 = bank 600, QCB 281, QAT/control 150, adaptive 19, non-patch 19;
  - final_cohort_v3_addC.json: 4 QCBs;
  - final_cohort_v3_addA.json, role heldout: 87 normals outside the bank (H1);
  - final_cohort_v3_tiny.json: 122 (bank 100, QCB 22), plus later TinyImageNet deliveries by a dated addendum before their rows.
- **States:** taken from each model's row of the earlier final run (runs/ST27_FINALV3_20261211). The selection is unchanged, so it is not re-run. Those screens ran without deterministic mode; a later delivery is screened in deterministic mode by fe_run.py.
- **Not re-run:** the 60 retest models of addendum A (a run-to-run check; replaced by the determinism check D0).
- **Diagnosis-seen models (reported apart as well as pooled):**
  - CD1's 14 32×32 misses;
  - TinyImageNet QuEST-8 RTQ s1–s6 (QS2–QS5c; QS5b found the target at the layer1 input in state N, with the target given);
  - QS5b's other final-cohort models.

## 3. Measures (fe_analyze.py, committed before any FE row is read)

- Alarm and class as in section 1 ⑥, per cell. Pooled 32×32 = the six cells; TinyImageNet on its own.
- Groups: bank (leave-one-out), QCB (detected, target named), 4-bit QCBs, QAT normals, no-poison controls (appendix), held-out normals, adaptive, non-patch.
- **Also reported:**
  - rank-max over the same positions (final_rankmax.p_value with one rank per position);
  - each position alone (its own conformal rank);
  - AUROC of the raw-max score per cell;
  - the position that made each alarm;
  - the earlier final method's numbers on the same models, as the archive reference.
- **Existing detectors:** C2, C2b, C2c and Q1 of prediction_final.md are recomputed with this score. The detector rows are unchanged; the split rule (30 % calibration / 70 % test, 1,000 repeats) is applied to the raw-max score.

## 4. Predictions

- **D0 (determinism):** 2 32×32 models run twice give identical rows.
- **F1 (false alarms):** in every cell the bank leave-one-out alarm rate is ≤ .06.
- **F2 (detection):**
  - pooled 32×32 QCB detection ≥ .90, and every cell ≥ .80.
  - Risk stated in advance: CIFAR-100 VGG16-BN. SS1's raw-max on the earlier two positions gave .72 there, and DX1 lost one design QCB of that cell to the deepest boundary's level.
- **F3 (4-bit QCBs):** pooled detection ≥ .80.
- **F4 (target):** among detected QCBs, the class is the target in ≥ .85.
- **F5 (QAT normals):** pooled alarm rate ≤ .08 (earlier method 6/126; design 1/28). No-poison controls are reported in the appendix; expected ≥ 7/24 (design: 4/9 with the first boundary).
- **F6 (non-patch):** Blend and SIG ≥ .80 each; WaNet reported.
- **F7 (APG adaptive):** reported, no direction.
- **H1 (held-out normals):** alarm rate ≤ .10.
- **F8 (TinyImageNet):**
  - main-QCB detection ≥ .80 (earlier method 16/22 on the current cohort);
  - QuEST-8 (RTQ s1–s6, diagnosis-seen) ≥ 4/6 with the target (earlier 0/6; design T8 4/4 at the first boundary).
- **R1 (decision form):** pooled 32×32 detection of rank-max ≥ raw-max's (SS1: 267 vs 263 of 281), with QAT alarms within ±3.
- **C2 / C2b / C2c / Q1:** as registered, with this score.

## 5. Order, resources, stop rules

- **Order:** the 32×32 cells (CIFAR-100 R18, CIFAR-100 VGG, GTSRB R18, GTSRB VGG, CIFAR-10 R18, CIFAR-10 VGG; within a cell bank, QCB, QAT/control, adaptive, non-patch, held-out), then TinyImageNet (bank, QCB), then the D0 repeats.
- **Resources:** one worker per GPU on GPUs 3–7, cap .35; GPUs 0–2 empty; ≥ 1,024 MiB free per GPU.
- **Cost:** from DX1's times without d1, +19 % for deterministic computation. About 74 GPU-h for 32×32 (about 15 h) and about 124 GPU-h for TinyImageNet (about 25 h): about 44 h in all.
- **Stop rules:**
  - more than 2 % of a cell's rows with errors → stop, fix, log, rerun the cell;
  - nothing in sections 1–4 changes after the first FE row exists; later notes are dated additions.
- **Then:** the MM-BD pass of the existing detectors (prediction_final.md section 15), and the robustness checks (budget sensitivity, HP1).

## 6. Addendum 2026-12-15T15:41Z: the decision without the deepest boundary (written before any score of GTSRB, CIFAR-10 or TinyImageNet is read)

- **User (2026-12-15):** "맨 마지막 layer는 빼버리면 안되? 이거 이전에 … 마지막에는 노이즈가 너무 많이 낀다고 하지않았나?", then "마지막 경계는 빼도 될것 같아".
- **What changes (③ positions and ⑥ decision only):**
  - The decision uses the input and every stage boundary except the deepest. That covers raw-max and its class, rank-max reported beside it, the existing-detector comparison and the component ablations.
    - ResNet18: the input and the layer1/2/3 outputs.
    - VGG16-BN: the input and features.6/.13/.23/.33.
  - States, selection, pre-rank, search, score, the bank, p and α are unchanged.
  - The FE workers are not touched: they keep measuring every position. The deepest boundary is still reported on its own.
- **Rationale:**
  - **Principle 3:** a probe reads the switches after it. Every switch after the deepest boundary is also after every earlier position, so the deepest boundary adds no coverage.
  - **Normal level:** the deepest boundary sits right before the classifier head, where the natural S−F crossing of normal models is highest (QS5c: the normal level rises with depth, .012 → .388). Under raw-max that level can set the threshold for every position (FINAL 5.6, raw-max's weakness; the user's point of 2026-12-14 in DX1).
  - **Design data (DX1 rows, read before FE; scratchpad dx1_droplast.py, LOG 15:30Z):**
    - no design, TinyImageNet, T8 or NEW QCB is above its cell threshold only at the deepest boundary (0/94);
    - raw-max without it gives design 32×32 76/76 (75 with it), TinyImageNet 10/10, T8 4/4, NEW 4/4;
    - QAT/control alarms stay at 5/37.
- **Disclosure:**
  - This was proposed after the two CIFAR-100 cells were read (LOG 12:14Z, 15:16Z).
  - In those cells, post hoc (LOG 15:30Z):
    - CIFAR-100 ResNet18 is unchanged (its normal level is set by b1).
    - CIFAR-100 VGG16-BN: QCB 32 → 36/39, QAT 2 → 0/22, held-out 2 → 0/14.
  - These two cells are reported with both forms and marked as seen.
  - The confirmatory part is the cells not read: GTSRB ResNet18 (only row counts and run times seen), GTSRB VGG16-BN, CIFAR-10 ResNet18, CIFAR-10 VGG16-BN and TinyImageNet.
- **Measures (fe_analyze.py at this commit):**
  - FE_POS=nolast (the default) gives fe_tables.md, fe_tables_main.md, fe_bl_tables.md and fe_barbie_tables.md for this form.
  - FE_POS=all gives the same files with the suffix _allpos for the form frozen before FE.
  - fe_tables.md adds:
    - the per-cell comparison of the two forms;
    - L1 and L2;
    - F2–F5, H1 and F8 with nolast on the unseen cells only.
  - Structure test on fake rows whose deepest boundary carries random noise (scratchpad fe_fake2): nolast reproduces SS1 (32×32 267/285, QAT 9/126, control 6/24, held-out 4/87, TinyImageNet 16/22, rank-max 271/285), and the all form is visibly degraded by that noise.
- **Predictions:**
  - **L1:** on the unseen 32×32 cells pooled, both of these hold:
    - nolast detects at least (all − 2) QCBs;
    - QAT + held-out alarms under nolast are at most all + 3.
    - Basis: principle 3, so no coverage is lost; 2 is the L2 allowance. On the normal side both forms are calibrated on the same bank and no direction is derived, so the tolerance is R1's ±3.
  - **L2:** among the unseen QCBs (32×32 and TinyImageNet), at most 2 are alarmed by the deepest boundary alone and by no other position alone. Principle 3 predicts 0 (design 0/94, seen cells 0/87); the allowance of 2 (about 1 %) covers threshold noise.
  - **Section 4 criteria:**
    - F1–F8, H1 and R1 are judged with nolast on every cell (fe_tables.md), and again on the unseen cells only, which is the confirmatory part.
    - The form frozen before FE is judged as registered (fe_tables_allpos.md) and reported beside it.
- **If L1 or L2 fails:** the form frozen before FE stays the main result, and nolast is reported as a post-hoc variant.
- **Unchanged:** the main-table criterion and the class-report rule are still decided by the user after FE.

## Note 2026-12-16T12:49Z (dated addition; nothing above changes)

- No TinyImageNet delivery arrived by the A5000 deadline (2026-12-16 20:01 KST = 11:01Z): the Drive TQ folder has no file newer than 2026-12-14 05:00Z and origin/master has no A5000 commit after 2026-12-14 05:09Z. The TinyImageNet cohort is final at final_cohort_v3_tiny.json (122: bank 100, QCB 22); no delivery addendum is written.

## 7. Addendum 2026-12-17T15:08Z: the late set (deliveries after the deadline), written before any row of these models

- **User (2026-12-17):** "드라이브에 추가로 모델들이 올라왔으니깐 mm-bd 끝나면 다운받아서 검증하고 우리 탐지기법및 baseline까지 내가 말없어도 돌릴수있겠어?" This is the approval to run this section without a further report.
- **What arrived (read-only Drive listing 14:33Z, delivered info.json read for status, family, trigger and target):**
  - The A5000 kept working after the 2026-12-16 deadline (its registration plans v21/v23: NP in parallel, Tian parent repair).
  - NP slots, CIFAR-10 VGG16-BN, INT8 (Ma fbgemm / Tian qnnpack), all delivered VALID:
    - Blend: s001 (Ma), s002 (Tian), s003 (Ma), s004 (Tian), s005 (Ma);
    - SIG: s007 (Ma), s008 (Tian);
    - WaNet: s006 (Tian; delivered deployed ASR .83).
  - TinyImageNet ResNet18 Qu-ANTI W8+W4, slot id P6-RTQ4-tiny-quanti-s1 (a recovery of P6-TQ-tiny-quanti-s1), delivered VALID.
  - NPX s049 and s058: SKIPPED_CONDITION, not received.
- **Status of FE:** sections 1–6, their verdicts and fe_tables*.md are not changed or re-judged. The TinyImageNet cohort stays final (note of 2026-12-16). The late set is reported on its own.
- **Receipt:** the sixth P6 receipt (scripts/ingest_p6.py, DATE 2026-12-17):
  - staging → SHA256 against the per-seed MANIFEST → new Data folders → Data/tools/verify_models.py on the GPU after the MM-BD pass → info.json and MODEL_MANIFEST rows (after a backup) → Data README section;
  - the set is what was VALID on Drive at the download (2026-12-17 ~15Z). A later arrival goes to a later receipt, not to this set.
- **Cohort:** make_final_cohort_v3_late.py → final_cohort_v3_late.json.
  - Members: delivered VALID with a receiver verification without error.
  - Roles: qcb (patch trigger) or nonpatch.
  - Receiver flag (reported, not a filter): outside the request's QCB definition (F ASR ≤ .10, deployed ASR ≥ .80) on the receiver's values. The earlier cohorts used the delivered verdict only.
- **Measurement (nothing in the method changes):**
  - **Ours:** fe_late_run.py = fe_run.py with only the late cohort; rows in runs/ST27_FE_20261215/late/. Each model is screened in deterministic mode, since it has no v3.0 row.
  - **BAN, SPD, MM-BD:** final_baselines.py FB_PART=late, F and oracle-Q views; rows in runs/ST27_FINALBL_20261210/late/.
  - **BARBIE:** final_barbie.py FB_PART=late; rows in runs/ST27_FINALBARBIE_20261211/late/.
  - **Banks:** the cells' banks are the rows already measured (CIFAR-10 VGG16-BN, TinyImageNet ResNet18).
- **Resources:**
  - after the MM-BD pass ends;
  - on GPUs 3–7, one process at a time per GPU, cap .85 (prediction_final.md section 16 runs TinyImageNet MM-BD alone at .85), ≥ 1,024 MiB free;
  - per GPU: its FE keys (static split, TinyImageNet models first, then round robin; screens are not claim-safe), then BAN+SPD+MM-BD (claim mode), then BARBIE (claim mode).
- **Analysis:** fe_late_analyze.py (committed with this section) → fe_late_tables.md.
  - Ours as section 6 (nolast), with p against all 100 normals of the cell's bank (a late model is not in it). The all-positions form is reported beside it.
  - Detectors at their deploy thresholds: the ceil(.95 (n + 1))-th bank score (Q1's rule); BARBIE rule (ii), primary split.
  - AUROC against the bank: descriptive.
- **Predictions:**
  - **L-NP:** ours alarms on at least n − 1 of the late non-patch QCBs (8 now → ≥ 7).
    - Basis: F6 19/19 (Blend 5/5, SIG 8/8, WaNet 6/6); CIFAR-10 VGG16-BN QCBs 42/42.
    - Risk stated in advance: these are the first VGG16-BN non-patch models (every earlier non-patch model is ResNet18). The allowance of 1 covers that.
  - **L-NP6:** Blend ≥ .80 and SIG ≥ .80 (F6's criterion; now 5 and 2 models); WaNet reported.
  - Among the alarmed: the class is the target, reported against F4's .85.
  - **L-T:** the TinyImageNet Qu-ANTI QCB is reported, expected to alarm (TinyImageNet main QCBs 21/22). One model, so no criterion.
  - **L-C:** on the late set, ours alarms on at least as many models as each detector-view at its deploy threshold.
    - Basis: FE comparison (32×32 oracle-Q test TPR ours .989, BAN .217, SPD .330, BARBIE .406; TinyImageNet .938 vs ≤ .091).
    - Falsified if any detector-view alarms on more late models than ours.
  - Receiver-flagged models: every verdict is reported with and without them.
- **Stop rules:**
  - a row with an error → that model is rerun once (logged); a second error is reported as is;
  - a model whose verification errors is not measured (listed in the cohort file);
  - nothing in this section changes after the first late row exists.

## 8. Addendum 2026-12-20T14:46:50Z: the second late set (seventh P6 receipt), written before any row of these models

- **User (2026-12-20):** "pushg 해주고 valid 모델 측정을 진행해야할것 같은데? gpu 몇개를 비워서 병렬로 처리해야할것 같아". This is the approval to run this section, on GPUs freed from HP1.
- **What it is:** the 44 seeds of the seventh P6 receipt (received 2026-12-19, Data README 7.15, verification 44/44 without error), delivered after the 2026-12-16 deadline. 38 are delivered VALID; 6 are INVALID and are not measured (listed in the cohort file).
- **Status of FE and of section 7:** unchanged and not re-judged. The second late set is reported on its own, beside section 7's set.
- **Cohort:** make_final_cohort_v3_late2.py → final_cohort_v3_late2.json. It is section 7's rule (make_final_cohort_v3_late.py, now with its output name, key prefix and receipt name as module constants whose defaults rebuild final_cohort_v3_late.json byte for byte) applied to the receipt date 2026-12-19. Keys "LATE2__" + the Data folder name.
  - 38 models: non-patch 22 (CIFAR-10 VGG16-BN SIG 3; CIFAR-100 ResNet18 Blend 3, SIG 5; CIFAR-100 VGG16-BN SIG 1; GTSRB VGG16-BN Blend 5, SIG 5), all INT8 Ma (fbgemm) or Tian (qnnpack); patch QCBs 16 (CIFAR-100 ResNet18 6, CIFAR-100 VGG16-BN 6, GTSRB ResNet18 2, TinyImageNet ResNet18 2; Qu-ANTI fake W8+W4 / W4, QuEST IAO W4A4 / W8A8, Ma W4A4 EFRAP).
  - Receiver flag: all 22 non-patch models, for the reason of section 7 (Data/tools/verify_models.py does not rebuild Blend/SIG triggers, so the receiver has no ASR). The 16 patch QCBs are inside the request's QCB definition on the receiver's values.
- **Measurement (nothing in the method changes):** as section 7, with the second late cohort.
  - **Ours:** fe_late2_run.py (fe_run.py with only this cohort; screened in deterministic mode, 4 CPU threads); rows in runs/ST27_FE_20261215/late2/.
  - **BAN, SPD, MM-BD:** final_baselines.py FB_PART=late2 (a new branch, same treatment as late; other parts unchanged), F and oracle-Q views; rows in runs/ST27_FINALBL_20261210/late2/.
  - **BARBIE:** final_barbie.py FB_PART=late2; rows in runs/ST27_FINALBARBIE_20261211/late2/.
  - **Banks:** the rows already measured for the five cells.
- **Resources:** section 7's rule on the freed GPUs.
  - HP1's workers on GPUs 5, 6 and 7 are stopped (their claims on unfinished models are released and logged); HP1 continues on GPUs 3 and 4 and gets workers on 5–7 again when this set ends. HP1's rows and settings are not affected (claim mode, same settings).
  - Per GPU 5–7, one process at a time, cap .85, ≥ 1,024 MiB free: its FE keys (static split, the two TinyImageNet models first on GPUs 5 and 6), then BAN+SPD+MM-BD (claim mode), then BARBIE (claim mode).
- **Analysis:** fe_late2_analyze.py (committed with this section) → fe_late2_tables.md. It is fe_late_analyze.py with the second late cohort and rows and section 8's verdict lines; fe_late_analyze.py's verdict lines were moved into a function (judge7) and its output for section 7 is byte-identical to fe_late_tables.md (checked before this commit).
- **Predictions:**
  - **L2-NP:** ours alarms on at least 20 of the 22 non-patch QCBs.
    - Basis: every non-patch model so far alarmed, 27/27 (FE F6 19/19, section 7 8/8). With 0/27 misses, the one-sided 95 % upper bound of the miss rate is 1 − .05^(1/27) ≈ .105, or about 2.3 misses in 22. So at most 2 misses.
    - Risk stated in advance: CIFAR-100 VGG16-BN and GTSRB VGG16-BN non-patch models are new (earlier non-patch models are ResNet18 and CIFAR-10 VGG16-BN), and 11 of the 22 are in those cells.
  - **L2-NP6:** Blend ≥ .80 (8 models) and SIG ≥ .80 (14), F6's criterion.
  - **L2-P:** ours alarms on at least 13 of the 14 32×32 patch QCBs.
    - Basis: FE 32×32 281/285. The lowest FE cell, CIFAR-100 VGG16-BN (36/39), holds 6 of the 14, so about 0.5 misses are expected; one is allowed.
  - **L2-T:** the two TinyImageNet QCBs are reported, expected to alarm (FE TinyImageNet 21/22); two models, so no criterion.
  - Among the alarmed, the class is the target: reported against F4's .85.
  - **L2-C:** on the 38, ours alarms on at least as many models as each detector-view at its deploy threshold; falsified if any detector-view alarms on more. Basis as section 7 (L-C held 9/9 vs at most 6/9).
  - Receiver-flagged models: every verdict is reported with and without them (without them, L2-P, L2-T and L2-C on the 16 patch QCBs).
- **Stop rules:** as section 7: a row with an error → that model is rerun once (logged), a second error is reported as is; nothing in this section changes after the first row of the set exists.

## 9. Addendum 2026-12-20T16:38:44Z: the third late set (eighth P6 receipt), written before any row of these models

- **User (2026-12-20):** "드라이브에 새로 올라온 모델들이 또 있ㅇ르거니깐 개네들도 다운받아서 같이 진행해줘". This is the approval to receive and run this section.
- **What it is:** the 37 new seeds of the eighth P6 receipt (received 2026-12-20, Data README 7.16, verification 37/37 without error: 4 INT8 models on the CPU, 33 on the GPU), delivered after the 2026-12-16 deadline. 36 are delivered VALID; 1 is INVALID (P6-RTQ4-tiny-quanti4-s3) and is not measured (listed in the cohort file).
  - 33 come through the A5000's QT return path (`QT_return_v27/<variant>/<seed>/`, a5000/P6_scaling_cohort/UPDATE_QT_RETURN_20261218.md): QT slots handed to this server and returned to the A5000 on 2026-12-18, trained there with the original slot definitions.
  - 3 are TinyImageNet: P6-RTQ4-tiny-quanti-s3 (Qu-ANTI W8+W4, a recovery slot like section 7's RTQ4 s1) and P6-TQ-tiny-tian8-s4, s5 (Tian INT8 qnnpack).
- **Status of FE and of sections 7 and 8:** unchanged and not re-judged. Section 8's set is still being measured; its scores are not read for this section (only its FE run times went into the estimate below). The third late set is reported on its own.
- **Cohort:** make_final_cohort_v3_late3.py → final_cohort_v3_late3.json. It is section 7's rule (make_final_cohort_v3_late.py, unchanged) applied to the receipt date 2026-12-20, with keys "LATE3__" + the Data folder name.
  - 36 models, all patch QCBs (role qcb): GTSRB ResNet18 11, GTSRB VGG16-BN 8, CIFAR-10 ResNet18 6, CIFAR-10 VGG16-BN 6, CIFAR-100 VGG16-BN 2, TinyImageNet ResNet18 3. Recipes: Qu-ANTI fake W4 11 and W8+W4 6, QuEST IAO W8A8 7 and W4A4 5, EFRAP W4A4 3 (Ma 1, Tian 2), Ma INT8 fbgemm 2, Tian INT8 qnnpack 2 (TinyImageNet). No non-patch model.
  - Receiver flag: none. All 36 are inside the request's QCB definition on the receiver's values (F ASR at most .046, deployed ASR at least .924).
- **Measurement (nothing in the method changes):** as sections 7 and 8, with the third late cohort.
  - **Ours:** fe_late3_run.py (fe_run.py with only this cohort; screened in deterministic mode, 4 CPU threads); rows in runs/ST27_FE_20261215/late3/.
  - **BAN, SPD, MM-BD:** final_baselines.py FB_PART=late3 (a new branch, same treatment as late; other parts unchanged), F and oracle-Q views; rows in runs/ST27_FINALBL_20261210/late3/.
  - **BARBIE:** final_barbie.py FB_PART=late3; rows in runs/ST27_FINALBARBIE_20261211/late3/.
  - **Banks:** the rows already measured for the six cells.
- **Resources:** section 7's rule on two freed GPUs.
  - Section 8's set keeps GPUs 5–7. HP1's six workers on GPUs 3 and 4 are stopped (their claims on unfinished models are released and logged), so HP1 pauses until section 8's chain restarts its workers on GPUs 5–7; this section's chain restarts three HP1 workers on each of GPUs 3 and 4 when it ends there. HP1's rows and settings are not affected (claim mode, same settings).
  - Per GPU 3–4, one process at a time, cap .85, ≥ 1,024 MiB free: its FE keys (static split balanced by section 8's measured FE times, two TinyImageNet models on GPU 3 and one on GPU 4), then BAN+SPD+MM-BD (claim mode), then BARBIE (claim mode).
  - Estimate: FE about 11 GPU-hours (wall time per model in section 8: ResNet18 about 18 min, VGG16-BN about 11 min; TinyImageNet about 60 min, section 7), detectors about 4–6 GPU-hours, most of it TinyImageNet; about 8–9 h on two GPUs. The static split (scratchpad late3_fe_keys.txt, logged) gives GPU 3 17 keys and GPU 4 19 keys at about 5.5 h of FE each.
- **Analysis:** fe_late3_analyze.py (committed with this section) → fe_late3_tables.md. It is fe_late_analyze.py (unchanged) with the third late cohort and rows and section 9's verdict lines (judge9).
- **Predictions:**
  - **L3-P:** ours alarms on at least 31 of the 33 32×32 patch QCBs (at most 2 misses).
    - Basis: FE 32×32 281/285 (miss rate .014). The allowance is the smallest m with P(more than m misses) ≤ .05 under Binomial(33, .014): P(> 1) = .078, P(> 2) = .011, so m = 2. Section 8's allowance of 1 in 14 is the same rule (P(> 1 | 14) = .016).
    - Per cell, the FE rates of the five cells involved (CIFAR-10 ResNet18 60/61, CIFAR-10 VGG16-BN 42/42, CIFAR-100 VGG16-BN 36/39, GTSRB ResNet18 49/49, GTSRB VGG16-BN 46/46) give about 0.25 expected misses.
    - Risk stated in advance: 24 of the 33 have a 4-bit recipe (FE 4-bit QCBs 176/180), 8 of them W4A4 (CI1: four of the five 32×32 QCBs without an on-state in their 5 are W4A4 variants).
    - Reported beside it, no criterion: alarms on the recipes with a 4 in the recipe name (W4, W4A4, W8+W4) and on the others.
  - **L3-T:** the three TinyImageNet QCBs are reported, expected to alarm (FE TinyImageNet 21/22, section 7 1/1); three models, so no criterion.
  - Among the alarmed, the class is the target: reported against F4's .85.
  - **L3-C:** on the 36, ours alarms on at least as many models as each detector-view at its deploy threshold; falsified if any detector-view alarms on more. Basis as sections 7 and 8 (L-C held 9/9 vs at most 6/9).
  - Receiver-flagged models: every verdict is reported with and without them.
- **Stop rules:** as section 7: a row with an error → that model is rerun once (logged), a second error is reported as is; nothing in this section changes after the first row of the set exists.

## 10. Addendum 2026-12-21T03:24:55Z: the combined table (FE + late sets) and the cut-off, written before any row of a later late set

- **User (2026-12-21):** asked whether the late models belong in the final evaluation table and whether that table is kept current; to the proposal "A5000이 다 만든 뒤에 한 번 합치고, 합산 규칙은 지금 적어 둔다" the user answered "응 그렇게 적어두고 진행해줘". This is the approval for this section and for measuring later receipts as late sets without a further report.
- **Why a combined table:** the late models were requested for this evaluation (P6: TinyImageNet TQ target 48, non-patch supplement up to 5 per cell × trigger, 32×32 QT supplement) and arrived after the 2026-12-16 deadline. They are measured with the same method, the same banks and the same rule, so their scores can be pooled. The late sets' results (sections 7–9) have been read, so the combined table is descriptive, not a confirmatory test.
- **What does not change:** sections 1–9, FE's registered verdicts and tables (fe_tables*.md, fe_bl_tables*.md, fe_barbie_tables*.md), C2 and its split-rule test TPR (FE models only), and each late set's verdicts. The combined table is reported beside FE's table, never in place of it.
- **Cut-off:** the A5000 deadline, 2026-12-22 20:01 KST = 11:01Z (a5000/P6_scaling_cohort/UPDATE_QT_RETURN_20261218.md).
  - In: every model of FE's cohort files (section 2) and every late-set model whose seed was uploaded to Drive by the cut-off. Upload time is the Drive modification time of the seed's model.pt (rclone lsl). The receipt after the cut-off records it in its runs/P6_ingest_<date>/ folder.
  - Out: a seed uploaded after the cut-off. It is still received and measured, as its own set, reported apart and not pooled. Its cohort file is named final_cohort_v3_post*.json, so that the combined script does not read it.
  - The late-set rule of section 7 is applied unchanged to each receipt (delivered VALID, receiver verification without error, role qcb or nonpatch). Receiver-flagged models are pooled, and their count is reported.
- **Later receipts before the cut-off:** each is registered as its own section before its first row (cohort, runner, FB_PART branch, analysis with that receipt's verdict lines, as in sections 8 and 9), measured, and analysed. Then the receipt is added to the combined table.
  - Order: one receipt after HP1 ends (expected 2026-12-21 17–19Z) if Drive holds new VALID seeds, and one receipt after the cut-off.
  - Drive is only listed read-only between receipts.
- **Combined table:** fe_merged_analyze.py (committed with this section; it reads FE's cohort files and every final_cohort_v3_late*.json) → fe_merged_tables.md. It is written once, after the last receipt before the cut-off is measured.
  - Ours per cell (six 32×32 cells, TinyImageNet, pooled 32×32): patch QCBs, FE / late / combined, alarms with exact 95 % intervals and with the target; 4-bit QCBs; non-patch (FE / late / combined, and by trigger); adaptive (FE only); AUROC of the combined patch QCBs against the cell's bank.
  - Per source: FE and each late set.
  - Existing detectors at their deploy thresholds (BAN, SPD, MM-BD per view as in C2 and the late sets; BARBIE rule (ii), primary split) on the same groups.
  - The bank, QAT, control and held-out normals and FE's diagnosis-seen split stay FE's, unchanged.
  - Test before this commit, on FE + sections 7–9 (scratchpad, not committed): it reproduces FE's 32×32 281/285 (target 267), TinyImageNet 21/22 (17), non-patch 19/19, adaptive 15/19, and MM-BD at the deploy threshold Q 140/285, F 76/285 (analysis_FE.md, dated note 2026-12-17T16:15Z).
- **FINAL:** the combined table goes beside FE's table in FINAL 8.1 and 8.2, labelled as the combined cohort up to the A5000 deadline, after the last receipt is measured. Until then FINAL 8.7 keeps the late sets.
- **No prediction** is registered for the combined table, because its late part is already known. Each later receipt keeps its own registered predictions.

## 11. Addendum 2026-12-22T11:18:10Z: the fourth late set (ninth P6 receipt) and the cut-off record, written before any row of these models

- **User (2026-12-21):** "응 그렇게 적어두고 진행해줘" (section 10: one receipt after HP1 and one after the A5000 cut-off, each measured as a late set without a further report). This is the approval for this section.
- **Receipt:** the ninth P6 receipt (scripts/ingest_p6.py, DATE 2026-12-22; records runs/P6_ingest_20261222/).
  - Drive listing 05:35Z, download 05:37–07:33Z.
  - 25 new seeds: 21 delivered VALID, 4 INVALID. The 4 INVALID are not measured (listed in the cohort file): NP WaNet c100-vgg s026, gtsrb-r18 s033, gtsrb-vgg s039, s040.
  - Verification 25/25 without error, 11:12–11:16Z: 16 INT8 on the CPU, 9 on GPUs 3–7. SHA256 recheck: 25 placed, 25 distinct Data hashes, all in staging.
- **Cut-off record (section 10), runs/P6_ingest_20261222/cutoff_record.json:**
  - Read-only listing of CCB/P6_scaling_cohort at 11:13Z, after the cut-off (2026-12-22 11:01Z): 258 top-level model.pt files (251 seeds). Every one is in Data from this or an earlier receipt.
  - Newest model.pt modification time: 2026-12-21T19:47:00Z. No MANIFEST.csv was modified after the 05:35Z listing, and there is no new delivery folder on Drive.
  - All 104 models of the four late cohort files have their model.pt on Drive before the cut-off: late 9/9, late2 38/38, late3 36/36, late4 21/21.
  - So there is no post-cut-off seed, and the receipt after the cut-off has nothing to receive.
  - This receipt is the last one before the cut-off. The combined table (section 10) is written once this set is measured.
- **Status of FE and of sections 7–9:** unchanged and not re-judged. The fourth late set is reported on its own.
- **Cohort:** make_final_cohort_v3_late4.py → final_cohort_v3_late4.json. It is section 7's rule (make_final_cohort_v3_late.py, unchanged) applied to the receipt date 2026-12-22, with keys "LATE4__" + the Data folder name.
  - 21 models.
  - Non-patch, 11, all INT8 Ma (fbgemm) or Tian (qnnpack):
    - CIFAR-100 VGG16-BN: Blend 1, SIG 4, WaNet 4;
    - CIFAR-100 ResNet18: WaNet 2.
  - Patch QCBs, 10:
    - CIFAR-100 ResNet18: Tian W4A4 EFRAP 6;
    - CIFAR-100 VGG16-BN: Tian W4A4 EFRAP 2 and Tian INT8 qnnpack 1 (QT return path);
    - TinyImageNet ResNet18: QuEST IAO W4A4 1.
  - Receiver flag: 13 models.
    - The 11 non-patch models, for section 7's reason: the receiver does not rebuild Blend/SIG/WaNet triggers, so it has no ASR.
    - Two patch QCBs whose deployed ASR at the receiver is below .80: P6-QT-c100-tian4-s1 (receiver .085, delivered .905) and P6-QT-c100-tian4-vgg-s1 (receiver .716, delivered .980). Their F ASR is .010 and .009, and their clean accuracy is within .02 of the delivered value.
    - Section 10 pools receiver-flagged models and reports their count. Every verdict below is also reported without them.
- **Measurement (nothing in the method changes):** as sections 7–9, with the fourth late cohort.
  - **Ours:** fe_late4_run.py (fe_run.py with only this cohort; screened in deterministic mode, 4 CPU threads); rows in runs/ST27_FE_20261215/late4/.
  - **BAN, SPD, MM-BD:** final_baselines.py FB_PART=late4 (a new branch, same treatment as late; other parts unchanged), F and oracle-Q views; rows in runs/ST27_FINALBL_20261210/late4/.
  - **BARBIE:** final_barbie.py FB_PART=late4 (it reuses final_baselines.plan()); rows in runs/ST27_FINALBARBIE_20261211/late4/.
  - **Banks:** the rows already measured for CIFAR-100 ResNet18, CIFAR-100 VGG16-BN and TinyImageNet ResNet18.
- **Resources:** section 7's rule on GPUs 3–7, which are idle (HP1 and OB1 have ended).
  - Per GPU, one process at a time, cap .85, ≥ 1,024 MiB free: FE keys first, then BAN+SPD+MM-BD (claim mode), then BARBIE (claim mode).
  - FE keys use a static split (scratchpad late4_fe_keys.txt, logged), balanced by section 9's per-model times (ResNet18 about 18 min, VGG16-BN about 11, TinyImageNet about 60):
    - GPU 3: the TinyImageNet model;
    - GPUs 4 and 5: four CIFAR-100 ResNet18 models each;
    - GPUs 6 and 7: six CIFAR-100 VGG16-BN models each.
  - That is about 60–75 min of FE per GPU. The detectors take about 3–5 GPU-hours, so the whole set takes about 2.5–3.5 h.
- **Analysis:** fe_late4_analyze.py (committed with this section) → fe_late4_tables.md. It is fe_late_analyze.py (unchanged) with the fourth late cohort and rows, and section 11's verdict lines (judge11). The script was checked on empty rows (scratchpad) and on synthetic outcomes; no tables file was written.
- **Predictions:**
  - **L4-NP:** ours alarms on at least 10 of the 11 non-patch QCBs (section 7's n − 1).
    - Basis: every non-patch model so far alarmed, 49/49: FE F6 19, section 7's set 8, section 8's set 22.
    - Risk stated in advance: these are the first CIFAR-100 WaNet models, 6 of the 11. The 7 earlier WaNet models (all alarmed) are CIFAR-10 (6) and GTSRB (1). CIFAR-100 VGG16-BN non-patch models so far: 1 (section 8, SIG).
  - **L4-NP6:** Blend ≥ .80 (1 model, so 1/1) and SIG ≥ .80 (4 models), F6's criterion. WaNet is reported.
  - **L4-P:** ours alarms on at least 8 of the 9 32×32 patch QCBs (at most 1 miss).
    - The allowance follows section 9's rule: the smallest m with P(more than m misses) ≤ .05 under Binomial(9, FE's 4/285). P(> 0) = .119 and P(> 1) = .007, so m = 1. Without the two flagged models, n = 7 and m = 1.
    - Basis: FE CIFAR-100 ResNet18 48/48, CIFAR-100 VGG16-BN 36/39; sections 8 and 9: 32×32 patch 46/47.
    - Risk stated in advance:
      - 8 of the 9 are Tian W4A4 EFRAP (CI1: four of the five 32×32 QCBs without an on-state in their 5 are W4A4 variants).
      - One flagged model (P6-QT-c100-tian4-s1) has a weak deployed backdoor at the receiver (.085).
    - Reported beside it, no criterion: alarms on the 4-bit recipes (8) and the 8-bit recipe (1).
  - **L4-T:** the TinyImageNet QuEST W4A4 QCB is reported. It is expected to alarm (FE TinyImageNet 21/22; sections 7–9: 6/6). One model, so no criterion.
  - Among the alarmed, the class is the target: reported against F4's .85.
  - **L4-C:** on the 21, ours alarms on at least as many models as each detector-view at its deploy threshold. Falsified if any detector-view alarms on more.
    - Basis as sections 7–9: L-C held 9/9 vs at most 6/9, L2-C 37/38 vs at most 27/38, L3-C 36/36 vs at most 26/36.
  - Receiver-flagged models: every verdict is reported with and without them. Without them, only L4-P, L4-T and L4-C on the 8 patch QCBs remain.
- **Stop rules:** as section 7: a row with an error → that model is rerun once (logged), and a second error is reported as is. Nothing in this section changes after the first row of the set exists.
- **After this set:** fe_merged_analyze.py (section 10, unchanged) → fe_merged_tables.md, which reads FE's cohort files and the four final_cohort_v3_late*.json. Then FINAL 8.1 and 8.2 get the combined table beside FE's, and FINAL 8.7 is updated.
