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
