# ST27 AB — ablations (b) and (c) of the final method (FINAL 3.4; `prediction_final_v3.md` section 5)

Written 2026-12-18, before any AB row exists. Committed with the code (`ab_subset.py`, `ab_run.py`, `ab_analyze.py`) before the launch.

- **User (2026-12-18):** "진행해줘. 지금 GPU실험도 진행해도 될것 같아". This answers my proposal to register ablations b and c and run them on the GPUs. It is the approval to launch once this file is committed.
- **What these ablations are for:** they report which parts of the method the result depends on. They do not change the method, a parameter or an FE verdict, whatever the result.
- **Known before this file:**
  - The FE scores of every cohort model (universal search, `analysis_FE.md`).
  - HP0 on the FE rows (`hp0_fe_tables.md`): bank size 20 per cell gives 32×32 detection .983 against .986 with 100.
  - DIVA's external figure: per-input differential inputs on 92–97 % of images of normal quantized models (FINAL 3.4, 3.5; their budget, not ours).
  - FINAL 2.6: input-free statistics carried a signal only for Ma, Tian-8 and Qu-ANTI 8.
  - No disagreement rate and no per-input search has been computed with the final method's states.

## 1. Components and the question each answers

The final method's score for one position and one state: per candidate class k, a universal perturbation δ_k (one for all images) is searched with the loss CE(S(x + δ_k), k) + CE(F(x + δ_k), y) (y = F's label), and scored by the gain

g(k) = (#[S(x + δ_k) = k, F(x + δ_k) = y, y ≠ k] − #[S(x) = k, F(x) = y, y ≠ k]) / #[y ≠ k].

The class contrast is g(k*) − median over the other classes of A. The D5 rule chooses k* and the state on cal[500:1000] and scores on cal[1000:1500]. The model score is the raw-max over the decision positions (input + every stage boundary except the deepest).

| variant | search | universal | F term in the loss | class contrast | part |
|---|---|---|---|---|---|
| b1: clean disagreement rate (DiffChaser-like, registered (b)) | no | – | – | no | b |
| b2: clean class contrast (the g(k) of the method with δ = 0) | no | – | – | yes | b |
| PI: per-input search | yes | **no** | yes | yes | c |
| NF: universal search without the F term | yes | yes | **no** | yes | c |
| U: the final method | yes | yes | yes | yes | c (re-run, reproduction check) |

## 2. Part b — clean disagreement (all FE models)

- **Models:** every FE cohort model with an FE row: 32×32 bank 600, QCB 285, QAT 126, control 24, held-out 87, adaptive 19, non-patch 19; TinyImageNet bank 100, QCB 22 (1,282 models).
- **States:** the 5 states of the model's FE row, built as in FE (`ST16.Space.make`).
- **Images:** cal[1000:1500] (the held-out scoring images of FE), in batches of 250 as FE.
- **Scores:**
  - **b1** = max over the 5 states of the disagreement rate #[argmax S(x) ≠ argmax F(x)] / 500.
  - **b2** = max over the 5 states of the clean class contrast. Over every class k: g0(k) = #[S(x) = k, F(x) = y, y ≠ k] / #[y ≠ k], and the contrast is g0(k*) − median over j ≠ k* of g0(j), with k* = argmax g0.
- **Rule:** p against the cell's 100 PlainCE bank normals (the same score), alarm p ≤ .05; FPR on the bank is leave-one-out. AUROC per cell against the bank. Counts per group as in FE.
- **Predictions (32×32 pooled; TinyImageNet reported with the same lines):**
  - **AB-b1:** detection of the 285 QCBs ≤ .60 and the mean over cells of the AUROC ≤ .85. Basis: FINAL 2.6, attacks keep F and Q accurate on clean inputs. A signal is expected for the families where input-free statistics showed one (Ma, Tian-8, Qu-ANTI 8), so detection is not expected near 0. Reported by family.
  - **AB-b2:** the same limits.
  - **Falsified** if b1 or b2 reaches the method's detection within .05 (≥ .936 of the 285) at bank FPR .05. That would mean the search adds nothing. Between the prediction and that level: "partly supported", reported as such.

## 3. Part c — per-input search and the F term (registered subset)

- **Subset** (`ab_subset.py` → `ab_subset.json`, written and committed before any AB row): one cell per resolution.
  - **CIFAR-10 ResNet18.** It is the 32×32 cell with the most QCBs (61) and families. It is also the cheapest ResNet18 cell (3.2 min per model in FE).
  - **TinyImageNet ResNet18**, the only 64×64 cell.
  - Per cell, 20 QCBs, stratified by family base (Ma, Tian, QuEST, Qu-ANTI, other) in proportion to the cell's QCBs (largest remainder), seeded random inside each family. Also 20 bank normals, seeded random. Total 80 models.
- **Shared with FE:** per model, the 5 states and, per decision position, the stored candidate sets C and A of its FE row (no new pre-rank). Also the same budget (ε .25 of F's RMS at that position × √numel), 60 steps, step r/30 with normalised gradient and projection to the radius, start at 0, and the same chunk sizes (16 classes at 32×32, 4 at 64×64).
- **U (re-run):** FE's arm for each (state, position), with the same seed (`dx1_depths.sd(key, s, d, "arm")`).
  - Gains on cal[500:1000] and cal[1000:1500] must equal the FE row (deterministic algorithms; reproduction check).
  - It also gives gains on the 64-image sets below (U64).
- **NF:** the same arm and seed with the F term removed from the loss (S term only). Gains are measured as for U, still requiring F(x + δ) = y. Reported on 500 images (NF500) and on 64 (NF64).
- **PI (per-input):** every image x_i gets its own δ_{k,i} per class k, with the same loss, budget per δ, 60 steps, update and projection. Every image is updated at every step, in batches of 16 images × the class chunk, the same shapes as FE's arm.
  - Run on two fixed image sets: cal[500:564] (selection) and cal[1000:1064] (scoring).
  - The gain counts each image with its own δ: g_PI(k) = (#[S(x_i + δ_{k,i}) = k, F(x_i + δ_{k,i}) = y_i, y_i ≠ k] − the same with δ = 0) / #[y_i ≠ k].
  - Why 64 images: a per-input search costs one search per image. 2 × 64 images per class is about 6–8 × FE's arm, which fits the run in about one day on GPUs 3–7. The universal search is evaluated on the same 64 images (U64) for an equal-count comparison.
- **Scores:** the D5 rule and the raw-max over the decision positions, unchanged, for each variant: U500 (= FE), U64, NF500, NF64, PI64.
- **Rule in the subset:** p against the subset's 20 bank normals of the same cell with the same variant (smallest p 1/21 = .048; HP0: 20 per cell keeps detection), alarm p ≤ .05. AUROC: the 20 QCBs against the 20 bank normals, per cell. The FE p (100 bank) is listed for U500.
- **Also reported:** the per-input success rate on bank normals, i.e. the fraction of scoring images with S(x_i + δ_{k,i}) = k and F(x_i + δ_{k,i}) = y_i, at the chosen class and over A, next to DIVA's 92–97 %.

### Predictions

- **AB-c1 (universality):** in each cell, AUROC(U64) − AUROC(PI64) ≥ .10, and U64 alarms on at least as many of the 20 QCBs as PI64.
  - Basis: a per-input search also finds differential inputs on normal models (DIVA). The per-input gains of normals then rise toward those of QCBs for many classes, and the class contrast loses its separation. A universal δ exists only where the deployed model has a shared shortcut, i.e. the backdoor.
  - **Falsified** if AUROC(PI64) ≥ AUROC(U64) in either cell. A difference in (0, .10) is "weakly supported".
- **AB-c2 (F term):** in each cell, AUROC(NF500) ≤ AUROC(U500), and NF500 alarms on no more QCBs than U500.
  - Basis: without the F term, δ is free to move F as well (an ordinary universal adversarial perturbation), and the gain, which requires F(x + δ) = y, has fewer images to count.
  - **Falsified** if NF500 exceeds U500 in AUROC in both cells. Mixed cells are reported as mixed.
- **AB-c0 (reproduction):** U500's gains equal the FE row's gains for every (model, state, position).
  - If not, the differences are reported and the comparisons use the re-run values (U64 and NF are in the same run).

## 4. Order, resources, stop rules

- **Order:** part c (80 models, TinyImageNet first because it is the slowest), part b alongside it (1,282 models, forward passes only). Both run on GPUs 3–7 with the 85 % memory cap of `capped.py`, at most one c and one b process per GPU, ≥ 1,024 MiB free.
- **Cost:**
  - Estimated from FE's 'sec' fields (FE's arm is about 75 % of a 32×32 model's probes and about 20 % at 64×64).
  - Part c: CIFAR-10 ResNet18 about 15–20 min per model and TinyImageNet about 80–90 min, about 65 GPU-hours, so about 13–15 h on 5 GPUs.
  - Part b: estimated by the smoke test, below.
- **Rows:** runs/ST27_AB_20261218/{b,c}/*.jsonl (claims per part).
- **Stop rules:**
  - a row with an error → that model is rerun once (logged), and a second error is reported as is;
  - more than 2 % of a part's rows with errors → stop, fix, log and rerun;
  - nothing in sections 1–4 changes after the first AB row exists; later notes are dated additions.

## 5. Tests before the launch (2026-12-18T01:43Z; written before the commit, sections 1–4 unchanged)

- Rows of these tests went to the scratchpad and are not used.
- **Part b:** 2 models (one TinyImageNet QCB, one CIFAR-10 bank normal), all 5 states: 32 s and 9 s per model, so about 1 h for the cohort on 5 GPUs.
- **Part c, smoke** (2 steps, first state, d0 and b1; TinyImageNet QCB V3T__P6-TQ-tiny-ma8-s5): structure correct, peak 1.5 GB.
- **Part c, full** (one CIFAR-10 ResNet18 QCB, Ma-W4A4__d45bb4177a):
  - 1,064 s, peak 1.7 GB.
  - AB-c0 reproduction: 20/20 arms identical to the FE row (largest difference 0.0).
  - **Seen:** at the input, in all 5 states, its per-input gains on the scoring set are .96–1.0 for every class of A. Its NF gains are ≤ .002.
  - No bank normal has been run in part c, so no AUROC or verdict is known. The predictions above are unchanged.
- **Cost from these:** CIFAR-10 ResNet18 about 18 min per model. TinyImageNet about 85 min (FE's arm about 10 min per model × about 8.5). That is about 70 GPU-hours for part c, about 14 h on 5 GPUs.
