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
