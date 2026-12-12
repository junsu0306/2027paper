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

## 7. Dated addendum A (2026-12-12, before any v3 row of the final cohort is read)
User (2026-12-12): "1번에서는 (1-3번, 1-7번은 굳이 안해도 될것 같아). 너가 말한대로 진행해주면 될것 같아" — the pre-read items of the
FINAL review (2026-12-11). Sections 1–6 are unchanged; this section adds measures and corrects the analysis script.
Run-health checks so far read only row counts and status fields. One log tail showed three CIFAR-100 VGG bank-normal log lines
(M_A, M_L values); no QCB score has been seen.

### 7.1 Analysis corrections (final_analyze_v3.py, this commit)
- **4-bit set (F3), a fix:** from each model's recipe in Data (info.json): a recipe with a 4-bit part (W4A4-EFRAP, IAO-W4A4,
  QuANTI-fake-W4, QuANTI-fake-W8+W4, Grid-int4-*). The committed script matched strings in the cohort's "fam" field, which
  leaves the v2.7 rows without a recipe and missed most 4-bit QCBs.
- **Family, trigger and recipe** for every table from Data (MODEL_MANIFEST family/trigger, info.json recipe), not from the
  cohort's mixed "fam" field (which holds family, grid group or trigger).
- **Reported with every rate:** exact (Clopper–Pearson 95 %) intervals.
- **AUROC of c as registered** (section 3): per QCB, the share of bank normals with a lower c in the pool B ∪ {m}, ties ½.
  The committed script used −p.
- **Also reported as registered:** the arm behind each alarm (missing in the committed script), and latent-fallback counts.
- **F4:** the registered rule (class of the higher-rank depth, ties → input) decides. The lenient rule (either alarmed depth's
  class) is a second line.
  - Basis correction: the design basis "76/76 with the target" was counted with the lenient rule. Under the registered rule
    the design models give 74/76 at ε .25 (u2_margin_table.md; both misses CIFAR-100 Tian W4A4, where both depths reach the
    top rank of the small pool and the tie goes to the input arm). The prediction (≥ .85) is unchanged.
- **F2 basis made explicit:** union margin (max over depths of M_d / τ_d, τ = 10–12-normal maximum) on the 76 design QCBs:
  ε .25 minimum 1.54, median 3.51; ε .20 minimum 1.18, 3 below 1.5 (u2_margin.py → u2_margin_table.md).
- **F6 verdict:** pooled over cells per trigger (Blend includes Blend-a0.05), from the nonpatch_sets; judged only when
  n ≥ 10 for each of Blend and SIG, otherwise "not judged".

### 7.2 New measures (final_cohort_v3_addA.json from make_final_cohort_v3_addA.py)
- **H (held-out benign), 87 models:**
  - Every VALID SGD_PlainCE normal of the six 32×32 cells outside the bank and the design sets, at most 15 per cell
    (15/15/15/14/14/14).
  - The bank has no spare P5 model, so these come from other training pipelines (mvd 31, cs 24, c1n1 9, pnx 8, P4 V 6, …).
    They test the false-alarm rate when the exchangeability behind the guarantee holds only roughly.
  - **H1:** pooled alarm rate ≤ .10 (α .05 plus room for the provenance shift). Per cell reported.
  - If H1 fails, the guarantee is stated as bank-specific in FINAL 9.2.
- **RT (test–retest), 60 runs:**
  - Per 32×32 cell, 5 main QCBs and 5 bank normals (sha256 order), run again under the key "RT__" + key. This changes every
    seed of the method (screen, T1 null, both searches) and nothing else.
  - **RT1:** alarm agreement with the main run ≥ .90. Also reported: median |ΔM_A|, |ΔM_L|, and class agreement.
  - If RT1 fails, single-run alarms are reported together with that instability.
- **Component ablations (offline, the stored per-state gains):**
  - Variants: no BN states (N, Bfp); no T1 state; no A state; screen-best W only.
  - Each uses the same D5 and decision rule, with the bank recomputed the same way.
  - Reported without a direction. They test the per-component reasons of FINAL 5.1.

### 7.3 Not done
- **By the user's decision (2026-12-12):**
  - previously measured vs never measured QCBs (item 1-3);
  - specificity against same-family no-poison controls (item 1-7).
- **ε .20 subset: not run.**
  - U2 already compares both ε on the design models (u2_tables.md, u2_margin_table.md).
  - A final-cohort comparison would need a whole ε .20 bank (600 runs).
  - ε .25 stays the declared deviation from U2's tie-break.

### 7.4 Run
- **Code and settings:** final_v30.py unchanged, V30_COHORT = final_cohort_v3_addA.json, V27_OPEN_BANK=1.
- **Where rows go:**
  - H rows go to runs/ST27_FINALV3_20261211/results/ (keys HO__…);
  - RT rows go to runs/ST27_FINALV3_20261211/retest/ (keys RT__…).
- **Workers:** one extra worker per GPU 3–7 (memory fraction .30): three on H, two on RT. The main workers continue unchanged.

## 8. Dated addendum B (2026-12-12T03:28Z, before any TinyImageNet row of the final cohort exists)
User (2026-12-12): "추천한 대로 tinyimagenet 도착하는 대로 돌려줘. 지금까지 완료된것도 드라이브에서 받아서 정리해두자. cpu만 사용해서".

- **Cohort rule:** `make_final_cohort_v3_tiny.py` → `final_cohort_v3_tiny.json`, the "same rules" of section 2 made explicit.
  - Bank: VALID P6 TB PlainCE, up to 100. TBX spares only fill missing TB slots.
  - QCB: VALID P6 TQ, 8 variants × 6.
    - A slot delivered under a recovery id (RTQ, RTQ2, …; A5000 mapping files) counts for its original slot; the latest VALID generation wins.
    - Spares only fill a variant below 6.
  - Every design model (U2 set incl. T8/T8F, TN1, NEW) is excluded (asserted).
  - The file is rewritten after each receipt (a dated LOG line each time). "final" is set when every slot is resolved or at the 2026-12-16 deadline.
- **Receipt:** `scripts/ingest_p6.py` third receipt (2026-12-12). Download, SHA256, placement and verification on the CPU only. The verification uses `verify_models.run(job, "cpu")`.
- **Run:**
  - final_v30.py unchanged, V30_COHORT = final_cohort_v3_tiny.json, rows in results/ (keys V3T__…).
  - Order: after the 32×32 main run, TinyImageNet models first, then the existing detectors on the remaining GPU capacity.
  - Models that arrive later run as they are received.
- **Analysis (final_analyze_v3.py, this commit):**
  - The TinyImageNet cell has its own row and is not pooled into F1–F5.
  - F8 (section 4) is judged on the final cohort only: main-QCB detection ≥ .70; QuEST-8 (IAO-W8A8) detected in ≤ 1/6 of its models; QuEST W4A4 reported. Interim tables say "INTERIM".
- **Existing detectors on the TinyImageNet cell:** not yet registered. MM-BD needed more than 6 GB on 200 classes (BLT1). They get their own dated note before any of their rows.

## 9. Dated addendum C (2026-12-12T03:36Z, before any row of these models exists)
User (2026-12-12): "QT 모델도 받아서 최종 코호트에 넣어줘".

- **Rule:** `make_final_cohort_v3_addC.py` → `final_cohort_v3_addC.json`.
  - It takes the A5000 P6 QT evaluation QCBs of the six 32×32 cells (SLOTS.json QT: 81 main slots, QTX spares), filled by the latest VALID model of each slot's recovery chain.
  - Spares only fill a (dataset, arch, variant) below its main-slot count.
  - Design models are excluded and not replaced. The 7 P6 QT CIFAR-100 Ma already in `final_cohort_v3.json` stay there.
  - Rewritten after each receipt (dated LOG line).
- **Role:** main QCBs (role qcb) of their cells. They are pooled into F2–F4 and every main-QCB table like the other added QCBs (section 2). The predictions are unchanged.
- **Run:** final_v30.py unchanged, V30_COHORT = final_cohort_v3_addC.json, after the 1,069-model main run and before the TinyImageNet cell.
- **Existing detectors:** the same models get MM-BD/BAN/SPD and BARBIE (`prediction_final.md` section 12), as for the 46 of section 2.
