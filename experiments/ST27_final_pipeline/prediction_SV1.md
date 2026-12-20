# ST27 SV1: existing detectors on the defender's states (no oracle deployment)

Written 2026-12-19T03:00Z, before any SV1 row exists. Committed with the code before the launch:
- `final_baselines.py`: new part FB_PART=sview and view FB_VIEW=S; the existing parts are unchanged;
- `final_barbie.py`: FB_VIEW=S;
- `sv1_analyze.py`.

- **User (2026-12-19):** "실험 나머지 실험들도 전부 진행해줘". FINAL 0.5 lists "기존 탐지기 공정성(우리 상태에서 돌린 S 시점 포함)" among the remaining items.
- **Question:**
  - The comparison so far gave each detector the F view and the oracle-Q view, i.e. the true deployment. Our method never knows the deployment.
  - So a no-oracle comparison should give a detector what our method has: the defender's own states.
  - Each model gets the 5 states of its FE row. Bank normals get their own 5, exactly as our method probes them.
- **Scope:** nothing here changes the method, an FE verdict or a C2 verdict.
- **Known before this file:**
  - Oracle-Q and F AUROC per cell, from `fe_bl_tables.md` and `fe_barbie_tables.md`, set (a), 100 bank normals.

    | cell | MM-BD Q / F | BAN Q / F | SPD Q / F | BARBIE Q / F | ours |
    |---|---|---|---|---|---|
    | CIFAR-10 ResNet18 | .820 / .778 | .623 / .614 | .848 / .816 | .605 / .644 | .985 |
    | CIFAR-10 VGG16-BN | .713 / .641 | .660 / .701 | .720 / .796 | .795 / .901 | 1.000 |

  - No detector has been run on a defender state.

## 1. Measurement

- **Cells:** CIFAR-10 ResNet18 and CIFAR-10 VGG16-BN, the two cheapest cells for the four detectors (about 2.9 and 2.2 min per state). They cover both architectures. The other cells and TinyImageNet are left out for cost, and this is reported as a limit.
- **Models:** every FE QCB of the two cells (61 and 42), and the first 50 bank normals per cell in part 1's order (sha256 "st27-final-bl|" + key).
- **View S:** each of the model's 5 FE states, built by `ST16.Space.make` exactly as our probes build them (N and Bfp in identity mode). The detectors are run unchanged, as in C2: MM-BD, BAN and SPD (`final_baselines.py`), and BARBIE (`final_barbie.py`, both splits).
- **Score per model:**
  - MM-BD, BAN, SPD: the max over the 5 S rows of raw_score. Non-VALID rows count as −inf, as in C2.
  - BARBIE: primary split (ResNet18 layer2, VGG16-BN features.23). The score is the max over the model's 5 S vectors of the closed-form score against a reference built from the bank normals' S vectors. A bank normal is scored with its own vectors left out. This is rule (ii) of `final_barbie_analyze.py` in the S view.
- **Comparison per cell, on the same models:**
  - AUROC of QCBs against the 50 bank normals;
  - alarms at p ≤ .05 against the 50 bank normals, with bank FPR leave-one-out.
  - The F and oracle-Q views of the same models come from the existing rows (the bank normals' Q is their dealt state, as in C2). Ours is the FE raw-max against the same 50 bank normals.

## 2. Predictions

- **SV-P1 (the defender's states do not help the detectors beyond the views they had):** for each detector and each of the two cells, AUROC(S) ≤ max(AUROC(F), AUROC(oracle Q)) + .05 on the same models.
  - Basis: the detectors look for a trigger-like shortcut inside one model. The S view gives a QCB the chance that one of its 5 states is its switching state (the role of oracle Q). The max over 5 states also raises the bank normals' scores, and this is controlled by the bank.
  - Not holding means that for some (detector, cell), S exceeds both earlier views by more than .05. That is reported as "the defender's states help detector X". It is a fairer, stronger baseline, not a failure of ours.
- **SV-P2 (the comparison that matters):** ours − AUROC(S) ≥ .10 for every detector in both cells, on the same models.
  - **Falsified** if some detector comes within .05 of ours in a cell.
  - Basis: the oracle-Q gaps of C2 in these cells (ours .985 and 1.000 against at most .848, F at most .901), which are +.10 or more in AUROC.
- **Reported:**
  - alarms at p ≤ .05;
  - which of the 5 states gives a QCB its S score, by state kind (W top-1, T1, A, N, Bfp);
  - row status counts.

## 3. Run

- **Cost:**
  - Estimated from C2's Q-view seconds: about 14.5 min per model at CIFAR-10 ResNet18 and 11 min at VGG16-BN (5 states × 4 detectors), about 44 GPU-hours for 203 models.
  - Smoke test (one CIFAR-10 ResNet18 QCB, H-C10-QuEST-W4A4__74576af7be, scratchpad, not used): MM-BD/BAN/SPD took 346 s (15 rows, all VALID) and BARBIE 275 s (10 rows, all OK). That is about 10 min per model, or about 35 GPU-hours.
- **Rows:** runs/ST27_SV1_20261219/{bl,barbie}/*.jsonl, claim mode.
- **GPUs:** 3–7, shared with CI1 and HP1, at least 1,024 MiB free.
- **Lock:** bank normals run with V27_OPEN_BANK=1. prediction_final.md is committed and unmodified.
- **Stop rules:** a model with an error row is rerun once (logged); nothing in sections 1–2 changes after the first row.

## Note 2026-12-20T09:01:32Z (after rows exist; nothing above is changed)

- 101 of the 1,015 MM-BD S rows are ERROR rows with "CUDA out of memory": 54 QCBs and 47 bank normals, one row each, all on the model's A state.
  - The cause is the per-process memory cap .28 (3.0 GiB) of the shared launch. At the failure the process held 3.2 GiB, and the GPU still had about 5.3 GiB free.
  - BAN, SPD and BARBIE have no error row.
- By the stop rule of section 3 ("a model with an error row is rerun once"), and as C2 did (prediction_final.md section 14), each of the 101 (model, MM-BD) pairs is re-measured once.
  - Code and settings are unchanged; only the cap is .40 (4.3 GiB). With the two HP1 workers on the same GPU at their peaks, that still leaves at least 1,024 MiB free.
  - The rows go to runs/ST27_SV1_20261219/bl_oomrerun/, all five S states of the pair.
  - The analysis reads such a pair from those rows only. The original rows stay on disk and are counted.
- **Disclosure:** the analysis had already been run once on the rows with the OOM rows at −inf, before this note:
  - SV-P1 7/8 (MM-BD VGG16-BN +.077 over max(F, oracle Q));
  - SV-P2 holds, smallest margin +.133 (BARBIE, VGG16-BN).
  - The re-measurement can only raise or keep a model's MM-BD S score (max over the 5 states). Both versions are reported.
