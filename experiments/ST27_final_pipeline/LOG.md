# ST27 final pipeline v2.7 — LOG

## 2026-12-09T04:54Z — opened (user decision 2026-12-09)
- v2.7 is the final pipeline, to be measured from scratch. ST25 stopped at 04:53Z (870/1,156).
- design_review.md: the exact state inventory, gaps, parameter audit, structural problems, and the decision list D1–D6.
- Design models: the 34 CIFAR-100 ResNet18 models of ST25 diagnostics 1–4b. Every other model is an evaluation model.

## 2026-12-09T05:02Z — D1 experiment E1 (switch map) planned and launched (user: "일단 같이 진행해주고")
- Design models: design_models.json, made by make_design.py. 74 E1 QCBs: up to 2 per (family, variant, trigger) from different cells, hash order; held-out adaptive models excluded; 2 overlap the diagnostic set. They and the 34 diagnostic models are design models; every other model is an evaluation model.
- e1_switch_map.py measures true-trigger ASR (mechanism analysis) and clean accuracy on 500 test images in 283 states:
  - W 117;
  - A 11 (the 8 + p99.99 refit A4/A8 + MSE refit A8);
  - J 144 (W {tensor fold, tensor nofold, channel nofold} × {sym, narrow, affine} × {max, mse}, first/last 8-bit for 4 bits, × the 4 activation kinds of the bit width);
  - BN 4 (Bfp, N, N1 = 1× noise, Bq = real A4 rounding during BN calibration);
  - lib 7 (the attacks' deployment recipes, as references).
- Decision rules, fixed now ("on" = ASR ≥ .5):
  - R1 (inclusion): a group is included if some design QCB is switched on only by states of that group, among the candidate groups. Otherwise it is left out unless the principle demands it.
  - R2 (joint representative): if ≥ 95 % of the QCBs switched on by some joint are also switched on by a max-range joint (24 per bit), use those 24 per bit; otherwise add the range rule.
  - R3 (N): use the simplest BN-type definition (Bq, then N1) that switches on every QCB the current N switches on; otherwise keep N with its measured reason.
  - R4 (scope): the attack recipe (lib) is a reference. A QCB switched on by its lib recipe but by no candidate state is a coverage gap.
  - Out of scope (stated with reasons): learned rounding, 3/5/6-bit, group-wise, FP8/NF4/MX, real integer kernels.
- Smoke test on one model: the clip-refit, N1, Bq and lib states build without errors.
- Run: GPUs 3, 4, 5, 7, one process each (claim queue); rows in runs/ST27_E1_20261209/results/.

## 2026-12-09T05:25Z — E1: one more process per GPU (user: memory use is low)
- A second claim-mode process on each of GPUs 3, 4, 5 and 7 (8 in all; GPU 6 not used). Output e1_p<gpu>b.jsonl. 20 of 74 rows were done at this point.

## 2026-12-09T06:23Z — E1 done (74/74, 0 build errors); E1 extended to the 8 CIFAR-100 R18 Tian W4A4-EFRAP diagnostic models
- First read (e1_analyze.py, e1_tables.md): every design QCB is switched on by some state of the v2.6 fixed groups (W, A, N, Bfp), including the registered CIFAR-100 R18 Tian W4A4 (24 W states, IAO-BN activation states, N, Bfp). So the CIFAR-100 blind spot is a selection and search problem, not a coverage one, as far as this sample shows.
- The 8 supplement CIFAR-100 R18 Tian W4A4-EFRAP models (already design models through diagnostics 1–4b) were not in the E1 sample. They are the case that motivated the joints, so E1 runs on them too (list e1_extra, env E1_LIST), before D1 is decided. GPUs 3, 4, 5, 7, one process each, alongside the model verification.

## 2026-12-09T06:34Z — E1 extended (8 CIFAR-100 R18 Tian W4A4-EFRAP) done; D1 read by the fixed rules (82 design QCBs)
- R4 coverage: every design QCB is switched on by some candidate state, and by some state of the v2.6 fixed groups (W, A, N, Bfp): 82/82. None is switched on only by its lib recipe.
- R1 unique coverage:
  - W 1 (a Grid-Ma model whose switch is one specific grid);
  - A, Aclip, Jrep, Jrest, BN, BNnew 0.
- R2: 81/81 QCBs switched on by a joint are also switched on by a representative (nofold, max) joint.
- R3: N switches on 48. Bq misses 15 of them and N1 misses 11, so the current N is kept, with this measured reason.
- **Correction to ST25 diagnostic 1:**
  - The 8 supplement CIFAR-100 R18 Tian W4A4-EFRAP are switched on by the weight-only states W:INT4 channel affine nofold max (all / fl8) with ASR 1.00 (12–28 W states per model).
  - Diagnostic 1's "weight-only INT4 per-channel ≤ .04" held for the mse-range twins, which are the T1 picks in 7/8 models (ASR .00–.04).
  - So the CIFAR-100 blind spot was a selection failure, not a coverage gap:
    - T1 picked the non-switching twin;
    - the screen ranked the best switching W state 2nd–41st of 127 (in the top 3 for 1 of 8);
    - and the search was weak where a switching state was searched.
- Clean accuracy of the states (median change vs F): W −.006, A −.026, joints −.030, BN −.078. Share of states that drop > .10: W .09, joints .26, BN .41.

## 2026-12-09T06:45Z — D1 decided (user "그럼 진행해줘"); D3 experiment E3 (screen recall) planned and launched
- D1: W 117 + A 8 + N + Bfp, subject to the R9 reopen check below.
- Smoke test (1 CIFAR-100 Tian W4A4, target 31): in the switching weight-only state W:INT4 channel affine nofold max all (E1 ASR 1.00), the 30-step screen reached 3–4 of 500 images under both objectives. N reached 78–83, at the target. So "switched on" is not "searchable".
- E3 (e3_screen_recall.py): the 82 E1 design QCBs; every D1 state (127) plus the 48 representative joints; screen objectives U (current) and K (class-concentrating, max re-chosen each step, no temperature); β .25. Search images cal[0:500], measurement cal[500:1000]. Per state and objective, the per-class hit counts with and without the perturbation, on 200 and 500 images. T1 values recorded.
- Definitions:
  - screen score = (hits with − hits without) / n for the top class;
  - a QCB is recalled at k if a top-k state is switching (E1 ASR ≥ .5);
  - it is searchably recalled at k if such a state's screen top class is also the target (mechanism analysis, design models only).
- Decision rules (fixed now):
  - R5 (objective): K if its searchable recall@3 ≥ U's; otherwise U.
  - R6 (top-k): the smallest k in {1, 3, 5} with searchable recall ≥ .95 under the chosen objective over the D1 set; if none, k = 5 and the misses are listed.
  - R7 (T1): keep the two T1 grids only if they add a switching state for ≥ 2 QCBs not recalled at k; otherwise drop T1.
  - R8 (N, Bfp always searched): keep only if they add searchable recall for ≥ 2 QCBs beyond top-k; otherwise they compete in the screen.
  - R9 (D1 reopen): if screening D1 + the 48 joints adds searchable recall@k for ≥ 2 QCBs over D1 alone, D1 is reopened to include the 48 joints.
- Run: GPUs 3, 4, 5, 7, two processes each (claim queue); rows in runs/ST27_E3_20261209/results/. About 25 min per CIFAR-100 model; about 4 h in all.

## 2026-12-09T06:49Z — E3: two processes on GPU 6 as well (user: "6번 gpu도 사용해줘")
- GPU 6 was idle (ST25 stopped, ST26 done). 10 processes in all: GPUs 3, 4, 5, 6, 7, two each.

## 2026-12-09T08:04Z — E3 interim (18 models) and E3-D launched (user: check whether a differential concentrating screen fixes the K failures, alongside E3)
- E3 interim over D1 states (numbers only): switching state in the top 1/3/5/10 with class = target, U 12/15/16/17 of 18, K 7/10/11/11.
- Failure mechanism of K seen in the rows:
  - K commits early to the class the state already leans to (a sink class in damaged states), and the push keeps it on top. In switching states where U finds the target, K ended on another class.
  - K also raises damaged states (clean accuracy −.1 to −.3) to the top of the ranking, through their sink classes.
- E3-D (e3d_diffk.py): the class is chosen by its gain over the unperturbed batch (the score's own baseline subtraction), re-chosen every step. Untargeted steps come first, because every gain is ~0 at d ≈ 0:
  - D1: 1 U step, then 29 D steps;
  - D15: 15 U steps, then 15 D steps.
- Same seeds, images and states as E3. Models: the 18 E3 models finished at launch, the 9 where U or K missed at top 3 first.
- Reading: D is worth considering only if it fixes the K failures without losing U's successes. Judged against U and K on the same models; no rule change to R5–R9 (D would enter D3 as a design alternative).
- One extra process on each of GPUs 3, 4, 5, 7 (E3 continues). Rows in runs/ST27_E3_20261209/diffk/.

## 2026-12-09T08:08Z — K (plain class-concentrating screen) concluded as failed (user decision); E3 restructured
- User: "몰기 실험은 그냥 실패로 결론 … 차분 몰기를 더 테스트". Basis: the interim over 18 models (top-3 searchable recall U 15, K 10) and the failure mechanism (early commitment to sink classes; damaged states raised).
- R5 is settled now: K is not adopted. The D3 objective is U, unless the differential variant D (E3-D) is better.
- E3 stopped at 18 models. The in-progress claims of 10 models were removed, and E3 was restarted with E3_OBJS=U for the remaining 64: U plus the 48 joints for R6–R9. One process on each of GPUs 3–7.
- E3-D extended to all 82 design models (keys_all.json; the 18 E3 models first, the 9 failure cases first of all). The 4 running processes finish the first list; 5 more read the full list (GPUs 3–7, one each; GPU 6 at two processes in all).

## 2026-12-09T08:34Z — E3-D on the 9 hard cases (numbers); D1 dropped, D15 continues on all 82
- First searchable rank (switching state with class = target), over the 9 cases where U or K missed at top 3: searchable recall at 1/3/5 was U 6/6/7, K 1/2/3, D1 2/3/3, D15 4/7/7.
  - D15 fixed two of U's three misses: C100 VGG Ma W4A4 (U 11 → 3) and a QuEST Grid (U 10 → 2).
  - D15 lost one U success: GTSRB VGG Ma W4A4 (U 1 → none).
- D1 behaves like K (early commitment) and is dropped, as K was. E3-D was restarted with E3D_VARS=D15 on the remaining models (9 processes, GPUs 3–7; GPU 6 at two in all). Stale claims of in-progress models removed.

## 2026-12-09T10:48Z — E1b (component decomposition, user: "E1b는 진행해주고") planned and launched
- e1b_decompose.py: E05's factorial (W × BN × A) for every design QCB × switching library preset (81 QCBs, 194 pairs); per-image target margins on the 500 triggered E1 test images.
- Prediction in prediction_E1b.md, committed before launch. The smoke model (QuEST W4A4 VGG) is declared there; its D cell matched E1's lib ASR (.97/.97), 23 s.
- GPUs 3, 4, 5, 7 one process each, GPU 6 one (two with E3-U). Rows in runs/ST27_E1b_20261209/results/.
- E3-D (D15) finished on all 82 at about 10:30Z; E3-U is at 52/82.

## 2026-12-09T10:50Z — E3 interim, 53 of 82 models with U (e3_analyze.py; E3-D D15 complete on all 82)
- Searchable recall at 1/3/5/10, D1 set of 127 states, 500 measurement images:
  - U 39/42/43/44; D15 35/40/40/41; U plus the 48 joints 42/43/44/47.
- D15 against U at top 3:
  - D15 fixed 2: QuEST Grid (10 → 2) and C100 VGG Ma W4A4 (11 → 3).
  - D15 lost 4: GTSRB VGG Ma W4A4 (1 → none), a QuEST Grid (2 → 19), H-C100-Ma-W4A4 (1 → none), C100-R18-QuEST-8 (1 → 19).
  - So far D15 is below U; under the stated reading (adopt D15 only if higher at top 3 over 82), U stays.
- Selection sets under U (searchable / any switching state searched), k = 3:
  - top 3 alone: 42/43;
  - + N, Bfp: 44/49;
  - + T1 grids: 44/49;
  - + both: 46/53.
- R7 and R8 thresholds (≥ 2) are met so far, and R9 is not (+1). R6 has no k with ≥ .95 so far (top 5 + both: 46/53).
- U never finds the target in a switching state in 6 models: Ma INT8-fbgemm, Ma-W4A4__5b68, 3 TinyImageNet R18, C100 VGG QuEST W4A4 (the joints rank this one first).
- Final reading after the remaining 29.

## 2026-12-09T10:53Z — Preset containment of the weight grids (e1b_containment.py, 2 models)
- For each of the 7 library presets, the preset's weight rounding with FP32 activations and stored BN (E1b's W cell) was compared with all 117 W states. The measure is the max |logit difference| on 256 defender images.
- Models: B25-C10-VGG QuEST W4A4 and H-C100-Ma-W4A4 (R18). Each preset matches one W state; the next closest is 10–500 times further:
  - iao4 → INT4 channel narrow nofold max all (0.000 / .020);
  - iao8 → INT8 channel narrow nofold max all (.001 / .002);
  - quanti4 → INT4 tensor narrow nofold max all (.012 / .020);
  - quanti8 → INT8 tensor narrow nofold max all (.001 / .002);
  - efrap4 → INT4 channel affine nofold max fl8 (0 / 0);
  - fbgemm8 → INT8 channel sym nofold max all (.057 / .070; next .11 / .21);
  - qnnpack8 → INT8 tensor sym fold max all (.001 / .002).
- So the W component of every preset is one of the W states (containment, the first link of the D1 argument).
- Activation side (e1b_containment_a.py, VGG model; F weights; 256 other defender images; max |logit difference| to the closest of A 8, N, Bfp, against the distance to F):
  - exact (0.000): iao4 side (BN re-estimated + A4) = A:A4 iaoBN; iao8 side = A:A8 iaoBN; quanti4 = A:A4 dyn; quanti8 = A:A8 affine.
  - close: fbgemm8 and qnnpack8 = A:A8 affine (.19 against .34 from F).
  - not contained: efrap4's A4 affine with 8-bit first and last layers (closest A:A8 iao 5.49 against 5.64 from F).
  - The iao sub-parts alone are not states of D1: BN re-estimation alone (Bq-like; closest A:A8 iaoBN 3.56, Bfp 3.79 for iao4), and iao activations with stored BN.

## 2026-12-09T11:02Z — E1b done (81 QCBs, 194 pairs, no errors); analysis_E1b.md
- P1 additivity met: median r2 .073; ≤ .5 in 89.7% of pairs.
- P2 met: 79/81 QCBs have a single side on under some preset.
- P3 failed: rounding alone switches 18 pairs / 8 QCBs (Tian VGG W4A4, Qu-ANTI, QuEST Tiny, a Tian 8-bit Blend).
- P4 failed as stated (77/121), because non-own presets switch weight-emulating models through BN re-estimation. Post hoc, at the own preset: W on for Ma/Tian R18 36/36 and Qu-ANTI R18 21/23; the activation side for QuEST 10/12.
- Main claim not falsified. The per-QCB guarantee needs the wider state set in 4 interaction pairs and the 2 QuEST Grid QCBs.

## 2026-12-09T11:02Z — E3-U: one more process on each of GPUs 3–7 (E1b finished; GPU 6 at two)
- 58/82 done; 24 left. Two processes per GPU now, as in the first E3 launch.

## 2026-12-09T11:13Z — Design normals (user decision: "(가) 설계용으로 돌려줘")
- Reason: D4 (search strength) can raise the normals' scores as well as the QCBs'. In diagnostic 4b a CutMix normal went .146 → .299. The only design normals so far were the 20 CIFAR-100 R18 diagnostic ones.
- make_design_normals.py added "design_normals" (70) to design_models.json; the other keys are unchanged (asserted).
  - 10 bank-v2 normals per cell, in the 7 cells other than CIFAR-100 R18.
  - Per stratum: general 4, parent 1, reg 2, qa 2, control 1. Cells without parents or controls move those slots to general or qa (GTSRB10: 5/2/3; TinyImageNet: 5/2/2/1).
  - Within a stratum, models are taken in sha256("st27-design-normal|" + key) order.
- Recipe mix of the 70: PlainCE 18, LS 12, QAT-W8 9, Adam 7, no-poison control 6, SGD-plateau 5, QAT-W4 4, AdamW 3, SGD-lr0.1-200ep 2, CutMix 1, Mixup 1, QAT-EFRAP 1, QAT-IAO 1.
- These leave the evaluation bank: 90 per cell; CIFAR-100 R18 76. FINAL 7.1 and 7.2 were updated.
- Note on diagnostic 4b's margin (user question): all 34 models were CIFAR-100 R18, so the thin margin is within one cell.
  - M_b: lowest W4A4 QCB .320 against the highest normal .299 (CutMix, from .146); the next normal is .225.
  - M_a: .198 against .195.

## 2026-12-09T11:38Z — Strong recipes out of scope (user decision: "이런건 빼버리자 … 강한 레시피 실험이라는 것도 다른 논문에서 본 적이 없어")
- Label-smoothing, Mixup and CutMix normals (stratum reg) leave the study: not in the bank, not in a separate test. The bank is standard 50 + quant-adjacent 30 = 80 per cell.
- Design normals re-picked by the revised rule (make_design_normals.py; nothing had been measured on them):
  - general 5, parent 1, qa 3, control 1 (GTSRB10 6/4, TinyImageNet 6/3/1);
  - the 56 non-reg picks of the first version are kept (same hash order); 70 in all, 0 reg.
  - CIFAR-100 R18's diagnostic normals count 16 (4 were reg).
- Evaluation bank: 70 per cell; CIFAR-100 R18 64. FINAL 7.1, 7.2 and 7.3 (history line: ST25 used the 100-model bank) updated.
- Diagnostic 4b without the 4 reg normals: lowest W4A4 QCB M_b .320 against the highest normal .164 (margin .156; largest normal rise +.063).

## 2026-12-09T11:49Z — E3 done (82/82 U, no errors); analysis_E3.md; D3 proposal by the fixed rules
- Searchable recall at 1/3/5/10: U 60/64/66/67 (never 6); D15 55/63/63/66 (never 13); U + joints 62/64/66/71.
- R5 → U (D15 not adopted). R6 → k = 5 (fallback; no k reaches .95). R7 → T1 kept (+6). R8 → N/Bfp kept (+3). R9 → joints not reopened (+0).
- Searched set of 9 states: switching state present 79/82, searchable 70/82 (k = 3 gives the same here).
- CIFAR-100 R18 Tian W4A4: searchable 4/8, 3 with no switching state in the set.
- Awaiting the user's decision on D3.

## 2026-12-09T12:10Z — Normal bank redesign (user decision: "PlainCE로 100개 정도 해서 메인 결과표를 내고, qat라던가 독 없는 대조군도 잘 구별 가능한지를 별도 실험으로 증명")
- Main results: normals of one recipe, PlainCE (SGD lr .01, momentum .9, wd 5e-4, batch 128, cosine, crop + flip, 40 epochs; only the seed varies), about 100 per cell for evaluation.
  - Basis: lit_benign_recipes.md. Detector papers use one fixed recipe per setting; BackdoorBench's clean-training default equals PlainCE except for epochs (100).
- Separate experiment at the main τ: QAT normals (W8, W4, EFRAP, IAO) and no-poison controls (each attack's code without poison).
  - Claim: the detector separates the backdoor from quantization-aware training and from the attack pipeline itself.
- Still open:
  - Adam / AdamW / SGD-lr0.1-200ep / clean parents: appendix line or dropped.
  - Design normals to be re-picked as PlainCE (the current 70 follow the old mix).
  - A5000 request P5 (PlainCE top-up, possibly controls).
  - D3 confirmation.

## 2026-12-09T12:18Z — D3 decided (user: "D3는 일단 확정해보자")
- Screen: U, β .25, 30 steps × 64 images, 127 states, search cal[0:500], measurement cal[500:1000]. Screen score = class contrast on 500 images.
- Searched set: top 5 + N + Bfp + 2 T1 grids (9 states). Joints not reopened.
- Fixed scope:
  - D2, D4 and D5 apply only after the screen.
  - The normal-side cost of 9 states is measured in E4 and absorbed by τ; it does not reopen D3.
- FINAL 4, 3.2 (C5), 3.3 (N5), 5.3, 5.4 and the history line updated; design_review §6 decision record added.
- BARBIE (NDSS 2025) model-generation code checked for the normal bank (user question). The answer goes to the user; the summary is in lit_benign_recipes.md.

## 2026-12-09T12:25Z — A5000 request P5 written (user: "(a)로 주 6칸만 해서 P5 써줘"); not pushed
- a5000/P5_plaince_bank: 600 SGD_PlainCE normals (6 main cells × 100) + 30 spares. Same code and settings as P4 V `plain` / `plain-vgg`; only the seed differs.
- All evaluation normals are new, because the existing PlainCE pool comes from 9 runs (epochs 10 / 40 / 80; code and data versions may differ). The existing 40-epoch PlainCE serve as design normals.
- The receiver ingests them with hold_unopened and opens them only after the v2.7 pre-registration.
- TinyImageNet, GTSRB10 and control top-ups are deferred (user).

## 2026-12-09T12:34Z — Design normals v3 (user: "진행해줘"; concern: PlainCE-only design would miss QAT/control problems)
- make_design_normals.py v3 wrote 92 design normals for the 6 main cells (design_normals_info has data_dir, kind, recipe):
  - per cell: PlainCE 10, QAT 3, control 1;
  - PlainCE from the Data pool: 40 epochs, or P4 V plain (same code as P5); EXPLORATORY runs excluded;
  - QAT and control are the v2 picks;
  - CIFAR-100 R18 keeps its 16 non-reg diagnostic normals and is topped up to PlainCE 10.
- TinyImageNet and GTSRB10 design normals are dropped (cells deferred).
- P5 evaluation normals (100 per cell, all new) are not touched by design.
- FINAL 7.1 and 7.2 rewritten: main bank PlainCE P5; separate experiment of QAT and controls at the main τ; strong recipes out of scope; Adam etc. undecided.

## 2026-12-09T12:47Z — E4 planned (prediction_E4.md, e4_search.py, e4_analyze.py); smoke test of 2 models; awaiting approval
- Smoke test (scratchpad; GPUs 3 and 4).
  - H-C10-Ma-8 (QCB, target 6), 338 s: S1/S2/S3/S4 at β .25 .562 / .510 / .468 / .510; at β .10 .552 / .553 / .541 / .553. Class = target in all.
  - PC__cs-212be49ba214bbae02ac (C10 R18 PlainCE normal), 631 s, of which 288 s is the screen: at β .25 .160 / .131 / −.014 / .131; at β .10 .165 / .152 / .096 / .152.
- Note: the D3 set has 7–9 states, because N or Bfp can already be in the top 5. The QCB's set had 8. This is the same as E3's "+NB+T1" counting.
- Cost: C10 R18 round 1 ≈ 87 s per β, confirmation ≈ 12 s. CIFAR-100 round 1 is about 10× (100 classes). The whole E4 is about 56 GPU-process hours, i.e. 6–8 h on 10 processes.

## 2026-12-09T12:53Z — E4 launched (user: "일단 진행해줘")
- 168 models (76 design QCBs + 92 design normals), CIFAR-100 first, then GTSRB, then CIFAR-10. 10 processes: GPUs 3, 4, 5, 6, 7, two each (GPU 6 at its cap). Claim queue; rows in runs/ST27_E4_20261209/results/. Expected 6–8 h.

## 2026-12-09T13:05Z — E4 reduced to one process per GPU (user: run E5 at the same time)
- The 5 'b' workers were killed at 0 rows; their first models were about 10 min in. Five 'a' workers continue (GPUs 3–7).
- The killed workers' in-progress claims are removed automatically once the 5 surviving workers write their first rows (scratchpad e4_orphans.py), so those models are redone. E4 now needs about 12–15 h.

## 2026-12-09T13:22Z — E5 pilot (paired dropout and latent differential search; user: apply the F condition beyond input search, run alongside E4) planned and launched
- prediction_E5.md, e5_diff_probe.py and e5_analyze.py committed before launch. Pilot of 50 design models: 8 missed QCBs, 12 caught, and 30 normals (PlainCE 3 / QAT 1 / control 1 per cell).
- Smoke test (scratchpad): QCB__Ma__Grid-int8-channel-affine (C10 VGG, target 9), 722 s (IN 103, DROP 29, L2 40, L3 38 s).
  - Held-out S2 scores: IN .641, DROP .011, L2 .804, L3 .746. Every arm chose the target class; all but DROP chose the same W state.
  - Feature RMS: features.13 .52 (128×8×8), features.23 .62 (256×4×4).
- 5 processes, one per GPU 3–7, next to E4's one per GPU (GPU 6 at two). Rows in runs/ST27_E5_20261209/results/. Expected about 6 h.

## 2026-12-09T14:33Z — Interim (numbers only): E4 9/168, E5 pilot 11/50 (QCBs only so far, no normals)
- E5, held-out S2 scores per arm on 11 QCBs:
  - The latent arms find the target in the CIFAR-100 R18 Tian W4A4 blind spot where IN is weak: fe333 IN .131* / L2 .449* / L3 .436*; 45695 IN .095 (non-target) / L2 .570* / L3 .611*; 3fd0c IN .221* / L2 .528* / L3 .547*.
  - One strong non-target latent class: C100 VGG Tian INT8 8b9e, L2 .853 and L3 .817 on a non-target class (IN .353, also non-target).
  - DROP is near zero (.009–.144).
- Post hoc idea (user: make the arms complementary, prevent a strong non-target class), computed on these rows only:
  - "IN ∧ L" = class contrast of min(IN gain, latent gain) per class, in the latent states.
  - It turns 8b9e to the target (.383*) but caps the Tian blind spot at IN's level (45695 .095).
  - Combination rules will be compared on the pilot once its normals are in, and the chosen one pre-registered for the rest of the design models.

## 2026-12-09T16:51Z — Post hoc check of "even with Q known, existing detectors fail" (ST21 rows, no GPU)
- Same models, F view against oracle Q view. Raw detector scores; normals and controls n 332, QCBs about 230.
  - NC: normals Q − F median +.008 (up 170/332); QCBs +.79. AUROC F .589, Q alone .811, Q − F .730.
  - MM-BD: normals −.155, QCBs +.24. AUROC F .668, Q .778, Q − F .628.
  - SPD: normals +2.93, QCBs +2.75 (moves both alike). AUROC F .655, Q .660, Q − F .452.
- Reading:
  - Quantization does not inflate the normals' NC / MM-BD scores. These detectors do react to the switched-on QCB, but the rise (NC +.79) is about the size of the normals' own spread (NC F IQR 1.45–1.97).
  - Differencing the detectors' scores (Q − F) does not help. The F-condition has to act inside the search (the same perturbation, F keeps its answer), not on summary scores.
- Caveat: the ST21 normals were heterogeneous (hard, QAT, controls). The final run re-measures the baselines on the PlainCE bank.

## 2026-12-09T17:02Z — B1 planned (existing detectors on the design models, F and oracle-Q views; user request)
- prediction_B1.md and b1_baselines.py committed before launch.
- Detectors: MM-BD, BAN, SPD (ST21 light group).
- 168 models, 440 (model, view) pairs.
- Smoke test of one QCB: 3 views took about 4 min on GPU 3 next to E4 and E5.
- ST21 post hoc check (the PlainCE-only question): oracle-Q AUROC against 10 PlainCE normals was NC .838, MM-BD .740, SPD .738, BAN .665, against all normals .811 / .778 / .660 / .629.
- Launch: automatic once the E5 pilot workers exit; one process per GPU 3–7 (GPU 6 then E4 + B1 = 2). Expected about 6 h.

## 2026-12-09T19:04Z — E5 pilot complete (50/50); B1 launched 19:02Z; E4 ETA revised
- E5 judged against prediction_E5.md: P1 holds, P2 holds for L2, P3 fails for L2 and holds for L3. Under the pre-registered rule, no arm is promising (the latent arms put 17/20 above T vs IN's 19/20). The method stays as decided. Details: analysis_E5.md.
- Post hoc (e5_posthoc.py, e5_posthoc_tables.md):
  - IN and L3 are complementary by family. mean(IN, L3) puts 20/20 above T on the pilot.
  - Input and latent classes agree for QCBs 16–17/20 vs normals 4/30.
  - These are hypotheses only.
- The B1 auto-launcher started 5 workers at 19:02:39Z (GPU 3–7; GPU 6 = E4 + B1).
- E4 at 34/168 rows at 19:03Z. Per model so far: C100 R18 normals about 55–60 min, QCBs 30–50 min; C100 VGG QCBs about 28 min.
  - The remaining work is mostly CIFAR-10 and GTSRB (K 10 / 43, so the search is cheaper per model).
  - New ETA about 03:00–06:00Z Dec 10, sharing GPUs with B1. Earlier ETA 01:30–03:00Z.

## 2026-12-10T01:25Z — Status; B1 slower than planned, second B1 worker per GPU once E4 exits
- E4 140/168 rows. B1 34/168 models (267 rows).
- B1 per view on CIFAR-100: SPD median 849 s, MM-BD 417 s, BAN 41 s. A CIFAR-100 model takes 25–90 min with 3 views. The "about 6 h" plan underestimated SPD on K = 100.
- Change: when the E4 workers exit, an auto-launcher adds one B1 worker per GPU 3–7 (claim mode). GPU 6 then holds 2 B1 workers, within its cap. Reason: finish B1 sooner on GPUs freed by E4. No effect on results.

## 2026-12-10T01:47:27Z — M1 launched (switch depth vs input / latent probes; user "진행해줘", next to E4)
- prediction_M1.md and m1_depth.py committed (b7ce214) before launch.
- 41 localized QCBs × states unit / comp / own × arms IN / L2 / L3.
- Smoke run of 2 models in the scratchpad: about 2 min per CIFAR-10 model. Only the ASRs were viewed; both models are rerun.
- One worker per GPU 3, 4, 5, 7, next to E4 and B1. GPU 6 is left out because it already holds 2 processes. Rows in runs/ST27_M1_20261210/results/. Expected about 1–1.5 h.

## 2026-12-10T02:25:09Z — E4: 5 models had been skipped; 3 workers relaunched
- At 02:23Z E4 had 161/168 rows and only 2 live workers. 5 CIFAR-100 QCBs were never claimed (model order 12, 54, 68, 70, 75), including the Tian W4A4 blind-spot model fe333d36bf.
- Cause (my error): at 13:39Z I removed the orphan claims left by the killed second workers. The surviving workers had already passed those positions in their key loop and never return, so nobody picked the models up again.
- Fix: 3 new E4 workers in claim mode on GPUs 4, 6, 7 (GPU 6: B1 + E4 = 2). Code and settings unchanged. Expected about 1.5 h for 5 CIFAR-100 QCBs.
- The B1 boost (second B1 worker per GPU) still waits until every E4 worker exits.

## 2026-12-10T02:37:12Z — M1 first run complete; hook bug in 24 models; fix and rerun
- First run: 41/41 rows at 02:34:50Z. m1_analyze.py was run on all rows.
- Bug: the 24 qnnpack8 ResNet18 models had latent-arm gains of exactly 0 in every state.
  - Their replica class FusedResNet18 calls block.conv1 / block.shortcut directly and never calls the block modules, so the forward hook on blocks.5 / blocks.3 never fired.
  - The latent perturbation went into F but not into S. Under the F condition the gain is then exactly 0.
  - Affected: Tian-8 batch1 4, CIFAR-100 4, GTSRB 4, E08 orig / actquant / alllayers 12. Other replicas (CIFARResNet18 copies, VGG) call their stage modules and are unaffected. IN never uses hooks.
- Fix (m1_depth.py hook_probe):
  - In a fused replica the stage-l output feeds exactly the next block's conv1 and shortcut, so v is added to both inputs with pre-hooks (prepend, before a deployed model's activation quantizer).
  - Check on E08-Tian-orig__s1: F with v at layer3 / layer2 vs the fused FP32 replica with the pre-hooks, max logit difference 9e-6 / 1e-5, argmax agreement 1.000. In the deployed model the hook changes logits (.76).
- Rerun: the 24 rows moved to runs/ST27_M1_20261210/results_hookbug_firstrun/ (claims removed). 4 workers on GPU 3, 4, 5, 7. The prediction is unchanged.
- Seen before the rerun: every arm of the 17 unaffected models and the IN arm of the 24. In the first-run table the latent arms of the 24 read 0.000, invalid.

## 2026-12-10T02:53:57Z — BN1 launched; A1 waits for E4 (user "진행해줘")
- prediction_BN.md, bn1_noise_curve.py and a1_bn_ablation.py committed (7381a42) before launch.
- A1 is no-GPU; it runs on the E4 rows once E4 is complete.
- BN1: 174 models (82 design QCBs + 92 design normals) × 8 BN re-estimation states.
  - Smoke test: 75–125 s per model; only times were viewed.
  - Workers on GPU 3 and 5 now; GPU 4 and 7 join automatically when the M1 rerun exits. Expected about 1.5–2 h.

## 2026-12-10T03:07Z — M1 complete after rerun (41/41); judged
- P1 / P6: magnitude holds (latent ct downstream .88–.90 vs upstream .01–.02); the class-hit sub-criteria fail because of target-ward argmax at near-zero contrast.
- P2 holds. P3 fails (the input is stronger for deep Tian switches, .662 vs .122).
- P4: downstream holds (74 %); upstream misses by one model (79 % vs 80 %). P5 fails on hits; contrasts are about .01.
- Under the rule, E5b is allowed. The necessity argument narrows to merit. Details: analysis_M1.md.

## 2026-12-10T03:30Z — BN1 complete (174/174) and judged; all six predictions hold
- Two mechanisms: Ma / Tian turn on under plain re-estimation (N_0 = Bfp); QuEST only with noise, at t = 2 (0 → 10/14).
- t = 4 overshoots (37 on; PlainCE disagreement .52). Details: analysis_BN.md, bn1_tables.md.

## 2026-12-10T03:51Z — E4 complete (168/168) and judged; A1 judged
- E4: P1 holds, P2 fails, P3 holds, P4 half.
- Rule: **β .25, S2** (D 75/76, Q 10). Flag: (.10, S2) has D 76 and Q 2 (QAT/control vs PlainCE AUROC .48 vs .64). The β choice is left to the user (analysis_E4.md).
- A1: all three predictions hold. N/Bfp add 3 QCBs (Tian W4A4 ×2, QuEST) and 3 QAT/control alarms at (.25, S2).
- The B1 boost added 5 workers at 03:49:44Z (10 total).

## 2026-12-10T05:06Z — D2/D4/D5 decided by the user: β .10, S2 (no confirmation)
- User: "β .10으로 하자". The rule's choice was β .25 S2.
- (.10, S2) dominates it: D 76 vs 75, Q 2 vs 10. Recorded as a user decision in design_review.md 6.
- CIFAR-100 R18 Tian W4A4 at (.10, S2): 9/9 above T (ratio 1.17–2.71); picked class = target 5/9.
- P5: SHA256 ok (7,200 files), 600 seeds placed in Data, verify_models running (GPU 3, 5).

## 2026-12-10T05:21Z — Dual structure dropped (user); FINAL updated with all D1–D6 decisions
- User: "이중구조는 접고 … 교수님 실험 말할 때 잘 추가하면 될 것 같아. 입력 대신에 latent space도 보려고 했는데 이런 한계가 있었다 정도". E5b is not run.
- FINAL:
  - 2.1 table (two rows);
  - 2.4 BN1 / A1 (two mechanisms, 2 × at the top, score contribution);
  - 2.8 paired dropout (E5);
  - new 2.9 latent retry (E5 + M1: an internal probe cannot see switches before it; the input reaches every depth) → the reason the search space is the input; 2.9 → 2.10;
  - 3.2 C5 / 3.3 N5;
  - 4 diagram (D1–D6 decided);
  - 5.0 score with held-out images; 5.2 β .10 (user decision over the rule); 5.4 no refinement, input space; 5.5 held-out scoring; 5.6 D6 kept;
  - 9 limits (thin margins, target identification, BN-adaptive attacks); 10.1 / 10.3.

## 2026-12-10T06:28Z — final_v27 replication check passed; final-run prediction committed; launch (user approved: "기존 탐지기는 정상 50개로 하고 진행해줘")
- Replication on 3 design models (scratchpad; design models are not in the final cohort): final_v27 M vs E4 (β .10, S2).
  - H-C10-Ma-8 97ae .5643 vs .5654: same state and class.
  - B25-GTSRB-VGG PlainCE 3f02 .1585 vs .1661: same state; the class differs (a normal; top class unstable, as ST26 H1).
  - B25-C100-VGG Ma W4A4 bb7c .2725 vs .2765: same state and class.
  - |ΔM| ≤ .008, inside the GPU nondeterminism of ST24 P8 (median .026). The searched set differs at the rank-5 boundary in 2 models (screen recomputed vs E3 rows).
  - Time: 830–1,440 s per model next to B1 (10 workers).
- Final cohort: final_cohort.json, 1,004 models (bank 600 locked, QCB 235, QAT/control 128 / 24, APG 19); no design model (assertion).
- Baselines part 1: 235 QCBs + 50 bank normals per cell (final_baselines.py, FB_PART=1). Part 2 (the other 50) later.

## 2026-12-10T06:30:35Z — Final run launched
- v2.7 (final_v27.py, V27_OPEN_BANK=1): 9 workers (GPU 3, 4, 5, 7 × 2; GPU 6 × 1). Rows in runs/ST27_FINAL_20261210/results/. Order: CIFAR-100 R18 first.
- Baselines part 1 (final_baselines.py, FB_PART=1): 5 workers (GPU 3–7 × 1; GPU 6 = 2 in total). Rows in runs/ST27_FINALBL_20261210/results/.
- B1 (design models) finished 168/168 before the launch; its analysis follows separately.

## 2026-12-10T06:32Z — B1 complete (168/168) and judged
- P1 holds (oracle-Q matched-state AUROC vs PlainCE: MM-BD .698, BAN .565, SPD .862).
- P2 fails (ρ .048): the weak-backdoor explanation is dropped from FINAL 6.4.
- P3 holds (Tian-8 86 %, Ma 35 %, QuEST 8 %).
- SPD in the F view .889 against PlainCE (note for challenge 1). Details: analysis_B1.md.

## 2026-12-10T06:47Z — Baseline addendum Q1 launched (FB_PART=qa4)
- 84 quantization-trained benign evaluation models (24 controls, 60 4-bit QAT); 2 extra workers on GPU 3 and 5, same results directory and claims.
- prediction_final.md section 6 committed before launch. The lock check still passes, since the file is committed and clean.

## 2026-12-10T06:58Z — GPU 5 memory near the limit; one qa4 worker stopped
- GPU 5 had 4 processes (2 v2.7, 1 baseline part 1, 1 baseline qa4) and about 550 MiB free, below the 1,024 MiB rule. I stopped its qa4 worker (3.5 GB).
- Its in-progress claim is an orphan. A scheduler adds qa4 workers on GPU 4, 5 and 7 when the part-1 workers finish. When all baseline workers have exited, it removes claims without rows and runs a sweep worker per part. This avoids the E4 skipped-model problem.

## 2026-12-10T07:05Z — SP1 launched (two-stage class search feasibility; user asked to check speed-up)
- prediction_SP1.md committed before launch. 2 workers on GPU 4 and 7, next to the final run.
- Screen-class candidates were checked first from the E3 rows: the target is in the screen top 20 for only 15/24 CIFAR-100 QCBs, so a short targeted pre-search is tested instead.

## 2026-12-10T07:15Z — v2.7 final run stopped (user: scalability first); correction; SP1 relaunched
- User: "최종 평가보다 이걸 먼저 해야 될 것 같은데 … 64×64나 클래스 수에 크게 민감하지 않은 걸 만들어야 해". The v2.7 workers and the restart helper were stopped at 07:14Z.
  - 1 v2.7 row was kept (a CIFAR-100 R18 QCB) and was not read. No bank model had been scored by v2.7.
  - 9 orphan claims were removed.
  - The baseline workers (MM-BD / BAN / SPD) continue, since they are independent of our method.
- **Correction to the 06:59Z entry:** the PID I killed came from nvidia-smi, whose PIDs are host PIDs, not container PIDs. It was not the qa4 worker; that worker (37416, GPU 5) kept running. The process that stopped was most likely a v2.7 worker on GPU 5, and its claim was among the orphans removed now.
- SP1 had crashed with CUDA OOM when it started next to the full final run (GPU 4 and 7). Its orphan claims were removed and it was relaunched on GPU 4, 6 and 7 (GPU 6 = baseline + SP1 = 2).

## 2026-12-10T07:28Z — SP2 launched (cached latent class pre-rank; user asked whether latent space can cut time without losing accuracy)
- prediction_SP2.md committed before launch. Measured per-model cost (shared GPU): CIFAR-100 R18 35 min, TinyImageNet about 3.8 h (search 144, evaluation 60, screen 23 min).
- 2 workers on GPU 5 and 3.

## 2026-12-10T08:39Z — SP2 tail-check fix
- The failed tail checks (A:A8 iaoBN 9 states, A:A8 iao 1) were a check artefact, not a method error. The check compared features cached in batches of 250 with a batch-64 forward.
  - Activation-quantized states amplify the batch-size-dependent float differences (different cuDNN algorithms) into one-step rounding flips: feature difference .009–.015, logit difference .14–.21.
  - With the same batch the tail is exact (difference 0).
- Fix: the check now uses the cached batch. The affected models are rerun (SP2_FIX=1, file sp2_zfix_*.jsonl, which the analysis reads last).
- Note for limits: activation-quantized state outputs depend slightly on batch size; the pipeline always evaluates in batches of 250.

## 2026-12-10T09:44Z — SP2 VGG launched (addendum V1 committed first); 2 workers on GPU 5 and 7

## 2026-12-10T09:50Z — GPU 6 cap lifted (user: "6번 gpu도 다른 gpu들이랑 똑같이 사용해도 괜찮아"); CLAUDE.md updated

## 2026-12-10T10:02Z — SP1 complete (105/105) and judged: P1–P3 fail
- Input pre-search needs 20 steps to match the full search (cost .48 / .41). Details: analysis_SP1.md.
- SP2 (latent pre-rank) ResNet18 cells match the full search at 20 steps, top 5. The VGG confirmation (V1) is running (21/41).

## 2026-12-10T10:03Z — SP2 VGG: 3 more workers on GPU 3, 4, 6 (user: "빈 gpu들이 있는데 sp2도 빨리 진행해줘"); 5 in total, claim mode

## 2026-12-10T10:03Z — GPU 5 memory: qa4 baseline worker moved to GPU 7
- GPU 5 had about 360 MiB free (3 processes) after the SP2 VGG workers were added. The qa4 baseline worker (container PID 37416, checked in /proc) was stopped and relaunched on GPU 7.
- Its in-progress claim is an orphan. The baseline scheduler's final sweep removes orphan claims and reruns them.

## 2026-12-10T10:15Z — TN1 launched (TinyImageNet check with final_v28.py; user: "빨리 해봐야겠는데")
- prediction_TN1.md committed before (583cdac). 29 models; 5 workers (GPU 5 × 2, GPU 6 × 2, GPU 4 × 1).
- Launched before the v2.8 smoke test finished, at the user's request for speed. If the smoke test shows a code error, TN1 is stopped and rerun.

## 2026-12-10T10:20Z — SP2 complete (105/105) and judged
- P1 and P2 (union rule) fail; P3 holds.
- V1 (VGG confirmation of latent 20 steps, top 5 + 10 random) holds: CIFAR-100 VGG 7/7 · 0/4, GTSRB VGG 6/6 · 0/4, identical to the full search. Details: analysis_SP2.md.

## 2026-12-10T10:35Z — SP2b launched (VGG probe features.33 under the rule 'input of the final stage'); 2 workers on GPU 3 and 7

## 2026-12-10T10:54Z — OOM: 3 TN1 workers and 1 SP2b worker died; memory rebalanced
- Cause: the baseline workers reach about 6.3 GB at peak (SPD / MM-BD on CIFAR-100). With a TinyImageNet worker (2.2–3.5 GB) and others on the same GPU, GPUs 5, 6 and 7 ran out of memory.
- GPU 4 (10.6 GB) and GPU 6 (11.0 GB) were above the 1,024 MiB-free rule, so I stopped the baseline part-1 workers there (PIDs 28785, 28787, checked in /proc). Their in-progress models are orphans for the baseline scheduler's final sweep.
- TN1 orphans (3) are removed once the 4 live workers have each written a row (claims older than 10:30Z without a row). TN1 workers are then added on GPUs with ≥ 4.5 GB free (tn1_fix.sh).
- SP2b: the GPU 3 worker died of OOM; its claim is swept by the SP2b waiter.
- v2.8 smoke, first model (CIFAR-100 Tian W4A4 3fd0): M .176, k* 24 = target, state Bfp, 1,634 s (screen 724, rank 74, search 209, shared GPU). E4 (β .10, S2): .172, the same state and class.

## 2026-12-10T11:04Z — v2.8 smoke test finished (2 design models, GPU 4 shared)
- CIFAR-100 R18 Tian W4A4 3fd0: v2.8 M .176, k* 24, Bfp; E4 β .10 S2 .172, k 24.
- GTSRB R18 PlainCE 271d: v2.8 M .207, k* 14, W:INT4 tensor narrow; E4 β .10 S2 .210, k 14. In E4, GTSRB R18 PlainCE spans .109–.265, so this is within the normal range.
- Same class and state for both, scores within .004. No code error. Times 1,634 s and 1,874 s; the screen is 694–724 s of that, so after v2.8 the screen dominates.

## 2026-12-10T11:18Z — memory rebalance 2: GPUs 3 and 7 had 4 processes each (8.1–8.2 GB) after the TN1 top-up; moved the qa4 baseline workers from GPU 3 and 7 to GPU 4 and 6 (fbqa4_m4, fbqa4_m6). Their in-progress models are orphans for the scheduler's final sweep.
- TN1 first 4 rows (QCBs): Tian cfad M .428 (k* = target), Tian 03fb .068 (k* = target), QuEST 5dff .437 (k* 95, target 86), QuEST 7297 .224 (k* 161, target 12). Per model 2,910–3,573 s on shared GPUs: screen 1,457–1,657 s, rank 281–465 s, search 500–777 s. No judgment before the PlainCE rows exist.

## 2026-12-10T11:28Z — SP2b finished (41 rows; the GPU 3 worker's OOM claim swept). R1 fails on coverage (11/13 < 90 
## 2026-12-10T11:28Z — SP2b finished (41 rows; the GPU 3 worker's OOM claim swept). R1 fails on coverage (11/13 < 90 percent); D/Q unchanged. Rule 'input of the final stage' not adopted for VGG; analysis_SP2.md section SP2b.
- (Correction: the truncated SP2b line just above the complete one was a failed printf; the complete line is the record.)

## 2026-12-10T11:34Z — baselines moved down the queue (user: "baseline 돌리던 것도 잠깐 하던 것까지만 하고 후순위로 돌리자. 우리 방법론 확정이 더 급해")
- Stopped the baseline scheduler (fb_sched.sh), so it will not start qa4 workers or the sweep.
- Each running final_baselines.py worker (fb_p3, fb_p5, fb_p7, fbqa4_m4, fbqa4_m6) is stopped right after it writes the model it is on (fb_graceful_stop.py, in the scratchpad). The watcher lists the orphan claims; remove them before resuming.
- Progress at the stop: about 35/619 models with rows. Resume later with part 1, qa4 and part 2, and with a final sweep.
- Also stopped the stale ST25 cell waiter (wait25cell.py, running since 12-09) and the old v27/baseline crash watcher.

## 2026-12-10T11:48Z — TD1 launched (prediction_TD1.md + amendment 161aa69): 3 workers (GPU 5 x2, GPU 4); 10 Tiny QCBs, 6 CIFAR-100 reference QCBs, 3 Tiny + 2 CIFAR-100 PlainCE. Smoke (scratchpad) found collapsed max-ASR states; s_on now = argmax true-trigger gain.
- Baselines: fb_p3 and fb_p5 stopped after their model at 11:39Z (graceful stop).

## 2026-12-10T12:16Z — TN1 stopped early (user: "tn1은 지금 돌리는 게 큰 의미가 없을 것 같은데 하던 것만 하고 멈출까?")
- Each TN1 worker stops after the model it is on (graceful_stop.py in the scratchpad). At the stop, 8 rows are done and 8 models are in progress: PlainCE s5, s6, s8; QAT-IAO s3, s5; QCB ab5b, c6e8, NB2 ma8-s1.
- Why: the first rows already show weak Tiny detection. TD1 diagnoses the cause. If the method changes for Tiny, TN1 numbers have to be measured again.
- TN1 P1 and P2 are not judged (incomplete cohort). P3 (time) can be read from the finished rows. A dated note goes into prediction_TN1.md when the workers have stopped.

## 2026-12-10T12:21Z — SP2c launched (prediction_SP2c.md, 194e1f4): one worker per position (r18_layer2 GPU 7, r18_layer4 GPU 6, vgg_43 GPU 3). GPU 5 had 760 MiB free (< 1,024 MiB rule): TD1 worker p5b stopped and replaced by p6a on GPU 6; its in-progress model is an orphan claim for the end sweep.

## 2026-12-10T12:39Z — baselines paused: all final_baselines workers stopped (40/619 models with rows). Orphan claims to remove before resuming (10): P5-PC-c100-plain s10/s15/s18/s19, H-C100-control-QuANTI-fake-W4 6a32, QuANTI-fake-W4 e2e3, H-C100-hard-QAT-W4weight 5958, C100-VGG QAT-W4A4-EFRAP 1029/87eb, C100-VGG Control-nopoison 711c.

## 2026-12-10T12:46Z — TD1 stopped (user), analysed on its rows (td1_tables.md: A no, B no, C holds 6/10, D 2/10). TD2 launched (prediction_TD2.md, 14d98b8): 5 workers (GPU 4 x2, 5 x2, 7). Smoke at 1/10 steps passed; soft-rounding patch keeps the forward identical (checked).

## 2026-12-10T12:51Z — TD2 restarted after the ES chunking fix and the VGG addition (5 workers: GPU 4 x2, 5 x2, 7). 3 early rows superseded (unread for judgement).

## 2026-12-10T12:57Z — interim observation (correction to my summary "state selection is not the problem on Tiny")
- TD1 rule A only said that a switching state exists among the 127. Whether it reached the 9 searched states (TN1 sets) was not checked; it is now (TD1 ASR minus clean target rate ≥ .5, against the TN1 set).
- **Tiny QuEST:** 2–5 of 127 states switch, and none is in the searched set for 641e, 7297 or 5dff. The best screen rank of a switching state is 19–35. The screen's target gain in switching states is about 0.
- **Tiny Ma:** 9–10 switching states. 4 are in the set, all through the fixed states (N, Bfp, T1); the screen ranks them 22–41.
- **Tiny Tian:** 11–22 switching states. 3–4 are in the set (screen rank 1 and 3, plus N and Bfp).
- So for QuEST the failure starts at state selection: the screen's input perturbation does not fire the switch either. Tian and Ma reach the search only through the fixed BN states (and, for Tian, the screen).

## 2026-12-10T13:10Z — TN1 stopped (17 rows). Note added to prediction_TN1.md (P1/P2 not judged; P3 holds, median 49.6 min).
- 2026-12-10T13:10Z SP2c: second r18_layer2 worker on GPU 3 (TN1 stopped).
- 2026-12-10T13:10Z SP2c: third r18_layer2 worker on GPU 6 (layer4 run finished).

## 2026-12-10T13:21Z — U0 (exploratory, post hoc; user: unify input and latent as one probe at several depths). u0_unified.py, u0_tables.md. Existing rows only.
- 32x32 cells: input already detects all design QCBs; adding latent depths adds no detection and adds QAT/control alarms (VGG up to 2-3/4). Latent alone is weaker (VGG D 4-5/7, 4/6).
- Tiny (TN1, 17 models): input 5/8 (2 with the target class), Q 1/4; input + layer3 latent 8/8 (5 target), Q 2/4.
- Caveat: latent contrasts are in-sample (no held-out split) and PlainCE references are small (5-10 per cell). The next step (U1) needs held-out latent scoring before any judgement.

## 2026-12-10T13:24Z — TD2 stopped (user). P1 fails on complete QuEST rows; P2/P3 not needed (prediction_TD2.md note).

## 2026-12-10T13:35Z — T1 as a detection arm: re-read on the ST19 rows (337 models); withdrawn
- **What I had proposed:** T1 (data-free rounding-residual structure) as a second arm, after it separated 8/8 Tiny QCBs from 9 Tiny benign models (TN1 rows).
- **ST19 rows (max T1 over the 117 grids):**
  - QCBs: Tian median 4.22, Ma 3.24, Qu-ANTI 2.88.
  - **QuEST (CIFAR / GTSRB) median 1.20, range 1.08–2.27: the same as normals.**
  - Normals: QAT 1.16 (max 1.62); others 1.20, but SGD lr .1 normals reach 3.55–3.70 and Adam normals 3.29–3.39. ImageNet-FT 2.88–2.98.
  - Controls: up to 4.85 (Tian W4A4 control).
- **Reading:** T1 follows the training procedure (learning rate, optimizer, pretraining, attack training), not the backdoor. The Tiny separation came from a narrow benign set (PlainCE lr .01, QAT, QuEST controls).
- Withdrawn as a detection arm; it stays a grid selector (ST19 use). Tiny QuEST remains a limitation of the method.

## 2026-12-10T13:47Z — U1 launched (prediction_U1.md, 09f26eb). v2.8 for the 22 Tiny U1 models: 3 workers (GPU 5 x2, 4). Latent arm: 4 workers (GPU 3, 6, 7, 4); smoke on 3fd0 (scratchpad): M_L .486, k = target, layer3 / Bfp, 358 s, tail checks 0.

## 2026-12-10T13:50Z — exploratory: QuEST weight statistics (user: "쓸데없이 크다거나 이상한 가중치가 있는 비율로 탐색할 수 있는 가능성?")
- **Measures:** data-free, ResNet18, on the CPU. Per layer: kurtosis, the share of |z| > 6, and the share of weights within 5 % of a 4-bit (IAO per-channel) rounding boundary (uniform = .10).
- **Groups:**
  - QuEST QCB: CIFAR / GTSRB 12, Tiny 2.
  - QuEST no-poison controls: 8.
  - PlainCE: 12.
  - Other-recipe Tiny normals: 10.
  - Ma / Tian QCB: 8.
- **Near-boundary share:** .09–.11 in every group, i.e. uniform. No clustering at the rounding boundaries.
- **QuEST vs PlainCE:** QuEST differs (conv1 kurtosis −.77 vs .03; outliers .02 vs 1.22 per 10k), and the no-poison QuEST controls show the same (−.79; .00). So this is the QuEST training procedure, not the backdoor.
- **Tiny QuEST** (max-layer kurtosis 3.07; outliers 3.05 per 10k) sits inside the other-recipe Tiny normals (3.46; 2.49).
- **Reading:** as in P1·P2 (E01–ST24) and T1, weight statistics follow the training recipe. A masked fine-tune leaves small, statistically ordinary changes; the backdoor lives in how they line up with the rounding, which is not visible without the parent.

## 2026-12-10T13:58Z — NI1 launched (prediction_NI1.md, 14434a4): 2 workers (GPU 6, 7).

## 2026-12-10T14:29Z — SP2c finished and judged (analysis_SP2.md section SP2c): A1 holds, A2 holds; rule M adopted as the probe rule. NI1 interim (11 rows): noise at inference switches CIFAR QuEST W4A4 (NIu2 .65–.94) but not the first 2 Tiny QuEST (<= .11; real rounding .53–.82).

## 2026-12-10T14:35Z — LA1 launched (prediction_LA1.md): 3 workers (GPU 3, 6, 7).

## 2026-12-10T15:38Z — bug fix in NI1 and LA1 model lists
- **Bug:** both scripts selected Tiny QuEST with kind == "QCB". The 4 TN1 / B25 Tiny QuEST (P2-A-quest4-s1..s4, i.e. 641e, 7297, ab5b, 5dff) have kind "QCB-P2", so only the 2 NB2 QuEST ran.
- **Fix:** kind.startswith("QCB"); the registered lists said "all 6 Tiny QuEST W4A4 in Data". The finished rows are kept, and the missing 4 run now.
  - NI1: 1 worker on GPU 5.
  - LA1: 1 worker on GPU 4. The U1 latent worker on GPU 4 was stopped for memory; its in-progress model is an orphan claim, to be swept before the U1 latent run ends.

## 2026-12-10T15:47Z — LA1 stopped (uninformative: latent ~0 for all models in A4 states). NI1 finishing its last 3 models. AL1 (activation-quantizer localization) next.

## 2026-12-10T15:48Z — AL1 launched (prediction_AL1.md): 2 workers (GPU 6, 7).

## 2026-12-10T15:53Z — AL1 finished (analysis_AL1.md): the Tiny QuEST switch is the 4-bit rounding at layer1's inputs (5/6, only-layer1 ASR .85-.96), not the image quantizer (AL-P1 fails). NI1: 4/6 Tiny QuEST done, all <= .11 in noise-at-inference states, so NI-P1 (>= 4/6) cannot hold; last 2 finishing.

## 2026-12-10T16:03Z — NI1 finished (15 rows): NI-P1 fails. TD3 launched (prediction_TD3.md): 3 workers (GPU 3, 6, 7).

## 2026-12-10T16:05Z — U1 P1 decided: fails (latent arm not adopted, as registered)
- **Design cells:** 157/168 latent rows; the rest are GTSRB (in progress, plus one orphan).
- **CIFAR-100 VGG is complete and adds 2 QAT / control alarms** (QAT-W4A4-EFRAP ×2, both in state N at features.23, class 39), against the per-cell bound of +1. So P1 fails, whatever the remaining GTSRB rows show.
- **Added alarms so far:** 4 (C100 R18 +1, C100 VGG +2, GTSRB VGG +1, provisional). No detection gain at 32 × 32: union D equals input D in every cell.
- **Use, as registered:** the latent arm is not adopted. The Tiny part (P2 / P3) cannot change the decision.
  - The Tiny v2.8 runs are stopped after their current models (graceful stop). The Tiny latent arm is not started.
  - The design latent rows finish for the record.
- **Observation for a possible future registration:** the latent alarms sit on recurring natural-shortcut classes in state N (CIFAR-100 VGG PlainCE: classes 22 and 39). A per-(state, class) normal baseline is a candidate fix; it is not tested.

## 2026-12-10T16:07Z — user decision: keep the latent arm despite P1 (prediction_U1.md note). The graceful stop of the Tiny v2.8 runs was cancelled: one worker had already stopped (its orphan claim mvd-d6e8 removed); 2 workers restarted on GPU 4 (4 in total).

## 2026-12-10T16:18Z — U1: other-recipe normals removed (user; 12-09 rule). 10 diverse Tiny normals blocked before start; P3/P3g amended to QAT + controls (+1 bound).

## 2026-12-10T16:32Z — AL2 (exploratory): the Tiny QuEST switch is layer1 4-bit rounding, not the clamp (clamp-only <= .03). The NB2 Fisher masks concentrate in layers 1-3 (layer4 5 %). analysis_AL1.md section AL2.

## 2026-12-10T16:40Z — TD3 stopped (user): P1 fails; Tiny QuEST recorded as a limitation (rounding-type activation switch at layer1). GPUs go to U1 (Tiny).
- 2026-12-10T16:40Z U1: 4 more latent workers (GPU 3, 5, 6, 7) for the Tiny part (TD3 stopped).

## 2026-12-10T17:05Z — U1 stopped (design complete; Tiny moved to the v2.9 validation, user).

## 2026-12-10T17:11Z — v2.9 chain started (user away; prediction_V29.md, 32f33a2): smoke check, then Tiny run, then design run, sweeps, analysis tables, local commits. GPUs 3-7 only.

## 2026-12-10T17:13Z — baselines queued after the v2.9 chain (user): bl_after_chain.sh waits for v29_chain.sh to end, removes orphan claims, then runs part 1 and qa4 with one worker per GPU (3-7, >= 6.5 GB free), then a sweep. Not concurrent with v2.9 (OOM seen earlier with baselines next to Tiny workers).

## 2026-12-10T17:17Z — v2.9 smoke passed (__cc79d0da2a A 0.34575 k71 L 0.07143 k39 p 23 8 min; __3fd0c1a6f3 A 0.17003 k24 L 0.52851 k24 p layer3 10 min). Launching the Tiny run (V29_TN1).

## 2026-12-10T20:12Z — v2.9 Tiny run finished: 29 Tiny rows; errors: 0 logs with Traceback. Launching the design run (V29_DESIGN).

## 2026-12-11T01:10Z — v2.9 design run finished: 195 rows in total; errors: 0 logs with Traceback. v29_tables.md written (not yet judged in analysis_V29.md).

## 2026-12-11T01:11Z — baselines resumed after the v2.9 chain: 10 orphan claims removed; part 1, one worker per free GPU (3-7).

## 2026-12-11T01:12Z — v2.9 judged (analysis_V29.md): V-P1 fails for every gate (C-100 R18 input-arm QAT/control alarms 3 vs E4 0; total +3). Design detections = E4. Gate choice by the registered rule: none. Tiny: union soft/none 9/10 (8 with the target), QAT/control 0/7; V-P4 holds (55.8 min). Decision goes to the user.

## 2026-12-11T01:34Z — baselines paused (user: "baseline평가는 우선 하던것마무리하고 멈춰주고 방법론 확보를 최우선으로 하자"): queue script stopped (no qa4 / sweep launch); the 5 part-1 workers stop after their current model (graceful stop); orphan claims removed afterwards.

## 2026-12-11T02:10Z — V29b launched (prediction_V29b.md, e28386e; user: "이것도 동시에 돌려줄수있어?", "방법론 확보를 최우선"): 10 workers, GPUs 3-7 x 2, Tiny first. Smoke (scratchpad, not used): C-10 VGG QAT 52 s, C-100 R18 control 201 s, top-5 reproduced in all states. Baseline workers had all stopped at 01:56Z (5 orphan claims removed).

## 2026-12-11T02:40Z — P6 T8/T8F (TinyImageNet QuEST-8, 4 VALID) received into Data (scripts/ingest_p6.py; SHA256 52/52 ok; verify .620-.627 FP acc, W8A8 ASR .979-.993; MANIFEST backup MODEL_MANIFEST.before_P6_20261211.csv; Data README 7.9; records runs/P6_ingest_20261211). prediction_T8.md registered; T8 test launched (v2.9 unchanged, V29_COHORT=t8_cohort.json), 2 workers on GPUs 3 and 5 beside V29b. prediction_V29b.md: the 'Written' time corrected to the commit time 01:36Z (was a typed 01:55Z; no V29b row existed). LS1 prediction and script committed; not launched yet (GPU memory).

## 2026-12-11T03:25Z — user decision: latent gate removed (none); analysis_V29.md decision note. T8 and V29b running.

## 2026-12-11T03:30Z — OOM: the T8 worker on GPU 5 and V29b worker g3a died (T8 workers added beside 2 Tiny V29b workers; my error: peaks ~4.3 GB each). Orphan claims removed (T8 s2; V29b TN__P4-NB2-tiny-qatefrap4-s1); T8 s2 restarted on GPU 6, a V29b worker added on GPU 7 (picks up the orphan). The surviving T8 worker (GPU 3, s1) continues.

## 2026-12-11T03:32Z — V29b narrowed (user: "V29b는 하는데까지만 하고 멈춰도 되지않을까"): the 5 cells not yet started (129 models) were blocked by placeholder claims (list: runs/ST27_V29b_20261211/blocked_claims_20261211.txt; removed after the workers exit). Tiny and C-100 R18 (the V-P1 failing cell) finish; workers then exit by themselves.

## 2026-12-11T03:58Z — T8: s1 missed (screen near zero; 8-bit A states ranked 108-127). Exploratory switch map (true trigger, 127 states) launched on GPU 5. LS1 smoke restarted in the background on GPU 4 (the earlier smoke call was interrupted).

## 2026-12-11T04:02Z — V29b: second OOM (g7a on GPU 7 after the g7c top-up; my error) left one C-100 R18 model (QAT-W8 1e55) unfinished; its claim removed and it is rerun alone on GPU 7. Placeholder claims of the 129 blocked models removed. T8 switch map: s1 and s2 switch at ASR ~.99 in many states, including selected ones (exploratory).

## 2026-12-11T04:04Z — ID clash fixed: the fixed-standard-set analysis (12-11) reused the ID A1 of the v2.7 N/Bfp ablation and overwrote a1_tables.md (my error). a1_tables.md restored from git (3b4f7ace^); the new analysis renamed FS1 (prediction_FS1.md, analysis_FS1.md, fs1_fixed_set.py, fs1_tables.md; numbers identical). References updated in FINAL.md and prediction_LS1.md.

## 2026-12-11T04:15Z — LS1 launched (prediction_LS1.md + addendum aa6a5ccb): smoke (scratchpad, not used) C-10 VGG QAT 8.5 min for all 12 configs; primary config about 2 min vs input screen 7.7 min. 6 workers (GPUs 4, 5, 7 x 2), Tiny first; GPUs 3 and 6 join after T8. V29b complete (66 rows: Tiny 29, C-100 R18 37).

## 2026-12-11T04:16Z — V29b judged (analysis_V29b.md): QAT/control alarms in C-100 R18 do not depend on n (3/4/3 at n 5/10/20); no n qualifies, n stays 5. Tiny QuEST 641e/7297 not rescued at n 20.

## 2026-12-11T04:21Z — LS1: 3 more workers (GPU 3 x2, GPU 6 x1) after the GPU 3 T8 worker finished (9 in total).

## 2026-12-11T04:39Z — U2 smoke (scratchpad, not used): C-10 VGG QAT 185 s; at eps .25 the depth-p gains equal V29 exactly (max diff 0.000); depth 0 at eps .20 within .048 of V29 (beta .10). Drive check (user: "구글드라이브를 한번 더 활용해서 … 있다면 추가해서 같이 테스트"): P4 incremental download (ingest_p3p4.py, receipt date bumped to 2026-12-11) and P6 per-seed download (ingest_p6.py, second receipt, own manifest backup ...20261211b) running.

## 2026-12-11T04:45Z — GPU reassignment (user: "LS1이 너무 오래 걸리면 … gpu 일부를 빼서 u2에게 줄까?"): LS1 workers on GPUs 5 and 7 stop after their current Tiny model (graceful); U2 starts there (2 per GPU, >= 4.5 GB free) and on GPU 6 after T8 (u2_chain.sh, scratchpad). LS1 continues with 5 workers (GPU 3 x2, 4 x2, 6 x1).

## 2026-12-11T04:52Z — Drive check done. New to receive: P4 NB2 TinyImageNet Ma-8 s4, QuEST W4A4 s3, Tian-8 s1 (VALID, development); P6 CIFAR-100 R18 Ma-4 s1-s4, Ma-8 s1-s3 (QT, final_evaluation top-up), QuEST-8 s1 (RQT). TinyImageNet Qu-ANTI: smoke failed on A5000 (none delivered); STL-96 and the other QuEST-8 slots: SKIPPED_NO_PATH / GENERATION_FAILED. Ingest chain (place, verify on GPU 6, info, manifest with backups) launched.

## 2026-12-11T04:57Z — Ingest: P6 second receipt done (8 CIFAR-100 R18 QCBs: Ma-4 s1-s4, Ma-8 s1-s3, QuEST-8 s1; verify ok, FP ASR <= .022, deployed ASR .977-.989; manifest backup before_P6_20261211b). P4 fourth receipt placed 3 TinyImageNet QCBs (Ma-8 s4, QuEST W4A4 s3, Tian-8 s1), but verify_models hit CUDA OOM on GPU 6 (busy GPUs; my error), so their info.json and manifest rows carry the OOM error. fix_p4_tiny.sh (scratchpad) waits for a GPU with >= 4 GB free, re-verifies, backs up the manifest (before_P4fix_20261211), removes and rewrites those 3 info.json files and rows.

## 2026-12-11T05:14Z — U2 started early on GPU 5 (its LS1 workers stopped at 05:12Z; the chain still waits for the GPU 7 LS1 worker): 2 U2 workers. The chain skips GPU 5 by its free-memory check. T8 finished (4 rows).

## 2026-12-11T05:15Z — U2 launched (prediction_U2.md, d44190d3): LS1 workers on GPUs 5 and 7 stopped after their current model (user); U2 workers: g5a  g7a g7b. GPU 6 joins after T8.

## 2026-12-11T05:15Z — T8 finished; U2 worker on GPU 6: g6a

## 2026-12-11T05:16Z — U2: the chain added a third worker on GPU 5 (its free-memory check ran while my two early workers were still loading; my error). That worker (PID 36337, same output file u2_g5a.jsonl, no row written) was stopped and its claim (Tiny 5dff) removed. U2: 5 workers (GPU 5 x2, 7 x2, 6 x1); LS1: 5 (GPU 3 x2, 4 x2, 6 x1).

## 2026-12-11T05:39Z — U2 front-half path (models without a v2.9 row) smoke passed on a stand-in key (C-10 VGG QAT, scratchpad): states chosen, 1,614 s on a shared GPU (front 1,443 s, mostly the input screen). u2_eps.py change committed. src/qcbobs/barbie.py (BARBIE adaptation, user 2026-12-11) committed as work in progress; the batched-vs-original equivalence check is running on the CPU.

## 2026-12-11T05:40Z — LS1 addendum-2 smoke passed; old-code LS1 workers stop after their current model, then new-code workers start

## 2026-12-11T06:15Z — LS1 switch fixed (user noticed GPU 4 idle): the restart chain waited for all five old-code workers, so GPU 4 sat idle after its two finished at 06:09/06:12Z (my design error). Chain stopped; the 2 orphan claims of the GPU 4 workers removed (Tiny plain-s8, qatiao4-s3); 2 new-code full workers started on GPU 4; ls1_swap.py replaces each remaining old worker (GPU 3 x2 -> full, GPU 6 -> d0only) as soon as it writes its row.

## 2026-12-11T06:46Z — LS1 order (user asked when a first read is possible): the recall measures need QCBs only, so the new-code workers now take Tiny QCBs, then the 32x32 design QCBs, then the Tiny normals (LS1_ORDER=qcb_first; order only, nothing else changes). Three workers on Tiny normals (plain-s8, qatiao4-s3, qatiao4-s5; <= 12 min in) were restarted with that order; the ma8-s1 worker finishes first and is then swapped.

## 2026-12-11T08:04Z — status check: duplicate CPU verify stopped; interim LS1 / U2 / T8 reads
- P4 Tiny verify fix: the first CPU verify (fix_p4_tiny.sh, PID 28787) had not stopped after one model as I had assumed; it was still running the same two models as fix_p4_tiny2.sh (PID 5132), both appending to verify_fix.jsonl. Stopped the first script (task bzv10ijvi); fix_p4_tiny2.sh continues alone. My error: I read a truncated ps line.
- LS1 interim (21 QCBs with depth 0: Tiny 6, CIFAR-100 R18 15; not the registered analysis): best W + best A switch recall, unified (16 img, 30 steps) vs v2.9 input screen: Tiny 4 vs 2, 32x32 9 vs 8. Five-state set: Tiny 6 vs 5, 32x32 11 vs 11. Cost ratio (registered L-P2u cost / v2.9 screen sec): Tiny .73, 32x32 .84 at 30 steps; .49 / .47 at 5 steps with best W + A recall 4/6 and 10/15. Timing is under different GPU sharing from V29.
- U2 interim: 54 rows (Tiny 33 complete incl. 5dff and T8; CIFAR-100 R18 20). Tiny at eps .25: QCB alarmed 10/16 (non-T8 10/12), QAT/control 0/7; at eps .20: 10/16, QAT/control 2/7 (latent, quest4-clean s1/s2). Misses: QuEST 729764 (W4A4) and T8 0/4.
- T8 localization finished (prediction_T8.md addendum 3): weight switch in the stem (4/4) and layer1 (2/4), activation switch in layer1 (4/4); the T8 miss is the class pre-rank (target outside C in 3/4).

## 2026-12-11T08:41Z — BARBIE equivalence done (barbie_review.md): split and RCS/indicators exact; the inversion's float drift changes the indicators by 0.003 (relative) vs 0.186 for a seed change; batched implementation kept. GPU check ran on GPU 3 (< 1 GB, ~15 min).

## 2026-12-11T09:37Z — P4 Tiny verify fix done (3/3 VALID on the CPU; QuEST W4A4 took 13,458 s); Data rows rewritten by fix_p4_tiny2.sh (backup MODEL_MANIFEST.before_P4fix_20261211.csv). U2 new-model worker launched on GPU 6 (u2_new_g6, U2_KEYS = the 4 NEW__ models of the U2 addendum, C-100 first), as a third process on GPU 6 until the d0only worker ends.

## 2026-12-11T10:35Z — U2 registered cohort finished at ~10:06Z (199 rows + NEW c100 quest8). GPUs 5 and 7 then sat idle ~30 min (I had no follow-on queued; my oversight). Launched: U2 new-model workers u2_new_g5 / u2_new_g7 (same U2_KEYS, claims prevent duplicates) for the 3 Tiny NEW models, and LS1 full workers ls1v3_g5n / ls1v3_g7n (qcb_first; all 76 32x32 QCBs are done, so they take the Tiny normals).

## 2026-12-11T10:37Z — U2 tables (u2_analyze.py -> u2_tables.md): P0 holds 194/195, P1 holds 76/76 at both eps, P2 holds (Tiny depth-0 3 -> 4), P3 fails (design QAT/control .20 6, .25 5), P4 fails (T8 0/4). eps rule: D ties 85/85 -> the registered tie-break gives eps .20, although Q is .20 8 vs .25 5; to the user before analysis_U2.md. NEW c100 quest8 alarmed with the target at both eps (N-P3 holds).
- LS1 interim on all QCBs (76 design + 10 Tiny with depth 0; formal ls1_analyze.py to follow): best W + best A switch recall, unified 16 img 30 steps vs v2.9 input screen: 32x32 50 vs 61, Tiny 5 vs 4; five-state set 68 vs 72 and 9 vs 9; cost ratio .81 / .73. The first read on 15 CIFAR-100 R18 QCBs (9 vs 8) did not carry over; the loss is mostly QuANTI (6 vs 14). L-P1u fails on 32x32, L-P2u fails.

## 2026-12-11T10:41Z — eps .25 adopted by the user (deviation from the registered tie-break, noted in prediction_U2.md)

## 2026-12-11T10:47Z — LS1 stopped (user: "멈추고 너가 말한대로 진행해보자"): all 7 workers (TinyImageNet normal rows only were left; the unified screen is not adopted). Orphan claims removed (6 results + 1 d0). 92 result rows and 12 d0 rows kept.
## 2026-12-11T10:47Z — PR1 registered (prediction_PR1.md, pr1_rank0.py; smoke on 1 C-10 QCB: C reproduced 5/5, 22 s). Stage 1 launched on GPUs 3, 4 (2 workers each) and 5, 6, 7 (1 each, next to the U2 NEW workers).

## 2026-12-11T12:07Z — U2 NEW workers finished (4/4 rows). PR1: added one worker each on GPUs 5, 6, 7 (pr1_g5b/g6b/g7b), which the U2 NEW workers had shared.

## 2026-12-11T12:29Z — DV1 registered (dd6312e1; smoke values disclosed in the prediction) and part A launched on GPU 6 (2 workers). A watcher (scratchpad pr1_stop_then_dv1B.sh) stops PR1 when its 90 QCB rows exist and then starts DV1 part B (TinyImageNet + CIFAR-100 R18, 74 models, T8 first) on GPUs 3, 4, 5, 7.
- PR1 interim, T8 (all 4 rows): target in C under R2 for T8 s2 and T8F s2 (2/4; v2.9 stored C 1/4). But T8F s2's target is rank 5 in the recomputed latent pre-rank itself (Bfp), so the gain is pre-rank recomputation noise, not depth 0. T8F s1: depth-0 rank 1 in Bfp, but R2's max puts larger latent gains of other classes above it (R4/D0 would include it).

## 2026-12-11T12:47Z — PR1 stopped by the user's call ("지금까지 결과만으로"); at that moment all 90 QCB rows existed; 10 orphan normal claims removed; the waiting watcher was stopped. DV1 part B launched directly on GPUs 3, 4, 5, 7 (dv1B_g3/4/5/7). analysis_PR1.md written: R2 not adopted.

## 2026-12-11T12:50Z — DV1 part B stopped after the 10 TinyImageNet QCB rows (DV-P1 had failed and DV-P4 failed on T8; the registered use was fixed). 6 orphan claims removed. analysis_DV1.md written; FINAL 9.2 gets the T8 limitation.

## 2026-12-11T12:58Z — baselines resumed (user: "제안 1은 진행해주고"): FB_PART=1, one worker per GPU 3-7 (fb_1_r3_g*), 48 models already done, no orphan claims. Memory to be checked before adding a second worker per GPU.

## 2026-12-11T13:01Z — baselines: second worker per GPU 3-7 (fb_1_r3b_g*), each GPU had >= 6.5 GB free with one worker (3.5 GB).

## 2026-12-11T13:11Z — BARBIE registered (prediction_final.md section 8, 33b42d2d) and launched on the final cohort part 1: 2 workers (GPUs 3, 7) beside the section-4 baselines; more after a memory check (an OOM inside a baseline worker would become an ERROR row).

## 2026-12-11T13:12Z — stopped baseline worker fb_1_r3b_g6 (mid-model, no row written) to free GPU 6 for the TinyImageNet design-model baseline check (user (b)); its claim P5__P5-PC-c100-plain-s4 removed (mapped by claim time 13:00:32 = its start). Note: my pkill pattern also matched my own shell (exit 144); later kills use the anchored interpreter path.

## 2026-12-11T13:24Z — GPU memory: GPU 3 had 467 MiB free with 2 baseline workers + BARBIE (rule: >= 1,024). BARBIE workers stopped (3 rows kept; 2 orphan claims removed). Second baseline workers on GPUs 4, 5, 7 are stopped gracefully after their current model (scratchpad fb_graceful_stop_some.py, which also removes the next-model claim). Plan: GPU 3 two baseline workers; GPUs 4/5/6/7 one baseline worker each plus one memory-capped worker (G4 on 4/5, BLT1 on 6, BARBIE on 7).

## 2026-12-11T13:29Z — G4 registered (03133b79; smoke disclosed) and launched: worker g4_g4a on GPU 4 (30 % memory cap) beside one baseline worker. More G4 workers when the second baseline workers on GPUs 5 and 7 have stopped.

## 2026-12-11T13:47Z — second baseline workers on GPUs 4, 5, 7 stopped after their models (next-model claims removed). Launched: G4 worker g4_g5a on GPU 5 and BARBIE worker barbie_1_g7b on GPU 7, each capped at 30 % of the GPU (scratchpad capped.py: torch.cuda.set_per_process_memory_fraction), so an OOM hits the capped process, not a baseline worker. Tiny BARBIE smoke (T8 s1): all 4 view x split OK, 380-700 s each.

## 2026-12-11T14:48Z — BLT1 registered (bf1a2a9b) and launched on GPU 6 after its final-baseline worker stopped at the end of its model (claims handled by fb_graceful_stop_some.py): blt1_bl_g6 (MM-BD/BAN/SPD, cap 55 %) and blt1_bb_g6 (BARBIE layer2, cap 30 %).

## 2026-12-11T15:02Z — G4 stopped by the user ("G4를 그만 돌리고 그 자리에 G5를"): 344 rows kept (family ext for T8 x4, 729764, 641e, 3 normals); claims cleared. G5 registered (smoke disclosed) and launched on GPUs 4 and 5 (capped 35 %).

## 2026-12-11T15:47Z — BLT1 fix (my error): the bl and barbie workers shared one claims folder, so each model got only one of the two. Stopped both; rows moved to runs/ST27_BLT1_20261211/bl and /bb (separate claims and done sets). MM-BD ran out of memory at a 55 % cap on 200 classes (needs > 6 GB): the bl worker now runs alone on GPU 6 at 85 %, first an MM-BD-only pass (bl_mmbd) for T8 s1 and 729764, then the remaining models. BARBIE (BLT1) moved to GPU 7 (cap 30 %); the final-run BARBIE worker there was stopped (3 rows kept; it had spent 2 h on a Qu-ANTI model whose Q view inverts one latent at a time). G5: lib:iao8 rows hit OOM at 35 %; they are rerun on GPU 3 (cap 50 %) after its second final-baseline worker stops (env G5_ONLY_STATES, separate folder).

## 2026-12-11T16:02Z — G5 lib:iao8 rerun launched on GPU 3 (cap 50 %) after its second final-baseline worker stopped.

## 2026-12-11T16:15Z — G5 stopped by the user ("이건 한계로 놔두는 게 나은 것 같아"); 19 rows kept; analysis_G4G5.md written; FINAL 9.2 limitation extended. Second final-baseline workers restored on GPUs 3, 4, 5 (fb_1_r4_g*). BLT1 continues (GPU 6 bl, GPU 7 barbie).

## 2026-12-11T16:21Z — BLT1 stopped by the user ("평가용에서 다시 한 번 baseline 측정할 건데 BLT1은 멈춰도 되지 않을까"). Kept: MM-BD/BAN/SPD on T8 s1 and 729764 (bl, bl_mmbd), BARBIE on 12 TinyImageNet QCBs (bb); no PlainCE rows, so no threshold. GPU 6 back to 2 final-baseline workers (fb_1_r6a/b_g6); GPU 7: final BARBIE restarted (barbie_1_g7c, cap 30 %, Qu-ANTI views in groups of 8). GPU 3: v3.0 replication check on 3 design models after one baseline worker stops (scratchpad v30_repl.sh), then that slot is restored.

## 2026-12-11T16:22Z — final_rankmax.py (v3.0 decision rule, registered in prediction_U2.md) implemented; simulation (n = 100, 20,000 trials each): false-alarm rate .039 (independent arms), .045 (correlated heavy-tailed), .046 (ties + 10 % missing latent), outlier in either arm alarmed, n = 12 cannot alarm; the per-arm 'or' rule at each arm's 95 % threshold gives .096 (the problem it fixes).

## 2026-12-11T16:28Z — v3.0 approved by the user ("승인해줘"); prediction_final_v3.md and final_v30.py committed (dcec15a8). To start the replication check without waiting, baseline worker fb_1_r4_g3 was killed mid-model (no row lost; its claim B25-C100-VGG-QCB-Ma-INT8-fbgemm__57c85148b1, taken at its start 16:14:39, removed).
- Baselines reduced to 1 worker per GPU (user-approved priority): fb_1_r4_g4, fb_1_r4_g5, fb_1_r6b_g6 stop after their current model.

## 2026-12-11T16:32Z — BARBIE: Qu-ANTI views switched to exact per-sample dynamic ranges (prediction_final.md section 10; check max diff 1.2e-6 vs one at a time); worker restarted (barbie_1_g7d, GPU 7, cap 30 %); the QuANTI model's orphan claim removed.

## 2026-12-11T16:58Z — v3.0 replication check (final_v30.py on 3 design models vs the U2 eps .25 rows; scratchpad v30_repl)
- C-10 VGG PlainCE 1aab04b4ea: same 5 states; M_L .15766 k2 = U2 (identical); M_A .102 k6 vs U2 .143 k6.
- C-10 R18 Ma-8 97ae1a5b92 (QCB): same states; M_L .83668 k6 = U2 (identical); M_A .604 k6 vs U2 .657 k6.
- GTSRB R18 QAT 987df79619: the recomputed screen picked different states (screen nondeterminism), so scores differ (A .110 vs .159, L .158 vs .236).
- Input-arm spread from GPU nondeterminism alone: the same search, same seed, same process, 3 reruns on the Ma-8 best state: max held-out gain .664 / .670 / .639.
- **Verdict: passes.** Same classes and identical latent scores where the states agree; the input-arm differences (.04–.05) are within run-to-run GPU nondeterminism. Scores are not bit-reproducible across runs (cudnn not deterministic); this is recorded.
- Second baseline workers on GPUs 4, 5, 6 stopped after their models; fb_1_r5_g3 (restarted by the replication script) killed 2 min in and its claim removed: baselines now 1 worker per GPU.

## 2026-12-11T16:59Z — FINAL v3.0 RUN LAUNCHED (prediction_final_v3.md approved, dcec15a8; cohort final_cohort_v3.json, 1,069 models): 9 workers final_v30.py (GPUs 3–6 x 2, GPU 7 x 1; 25 % memory cap each), rows in runs/ST27_FINALV3_20261211/results. Beside them: 1 final-baseline worker per GPU and 1 BARBIE worker (GPU 7).

## 2026-12-11T17:08Z — final_analyze_v3.py written and committed before any v3 row of the final cohort is read; tested on synthetic rows only (scratchpad fa3_test: 2 cells, 100 bank + 40 QCB + 10 QAT/control each; all sections run, 6 s with 200 split repeats). Two read-only review agents started (critical review; consistency audit), barred from the final-run result folders.

## 2026-12-11T17:17Z — v3 workers at a 25 % cap ran out of memory (both GPU 3 workers died on their first CIFAR-100 R18 model; my error: the cap was set to share each GPU with a baseline worker). Fix (v3 first, as approved): all 5 final-baseline workers stopped (100 models with rows kept; 5 orphan claims removed) and paused until the v3 run ends; all 9 v3 workers restarted at a 45 % cap (GPUs 3–6 x 2, GPU 7 x 1 beside BARBIE); no v3 row had been written (9 orphan claims removed).

## 2026-12-12T02:50Z — Addendum A registered (prediction_final_v3.md section 7; user 2026-12-12: item 1 except 1-3 and 1-7), before any v3 row of the final cohort is read
- final_analyze_v3.py corrected and extended (4-bit set from Data recipes, Data family/trigger/recipe, Clopper–Pearson intervals, registered AUROC of c, arm per alarm, latent-fallback counts, F4 registered + lenient, F6 verdict rule, H1, RT1, offline component ablations). Tested on synthetic rows only (scratchpad fa4_test: whole cohort + addendum, 20 split repeats, 23 s).
- u2_margin.py → u2_margin_table.md (design rows only): union margin at eps .25 min 1.54, median 3.51; F4 design basis 74/76 under the registered rule (76/76 lenient).
- final_cohort_v3_addA.json: held-out benign 87 (PlainCE outside bank/design, other pipelines), test–retest 60 (RT__ keys, all seeds changed).
- Disclosure: run-health checks read only counts/status; one log tail at 02:41Z showed three CIFAR-100 VGG bank-normal lines (M_A, M_L); no QCB score seen.
- Item 0 done earlier today: FINAL sections 10–11 restored (26b462e5).

## 2026-12-12T03:03Z — Addendum A launched (02:55–02:57Z): 5 extra workers final_v30.py, memory fraction .35 (user: "gpu에 작업자를 하나 더"; GPU-memory peak of the 2 existing workers 2.7 GB per GPU over 3 min, CPU 68 % idle): v30h_g3c/g4c/g5c (held-out benign, rows in results/), v30t_g6c/g7c (retest, rows in retest/). When each exits, scratchpad addA_then_main.sh starts a main-cohort worker on the same GPU (v30r_g<gpu>c, .35). Interim read of the main rows after the analysis commit (e2a25714): CIFAR-100 only, VGG bank 69/100; nothing changed because of it. Docs pass committed (cbf3987c).

## 2026-12-12T03:09Z — prediction_final.md section 11 (user: "46개도 넣어주고 본측정이 끝나면 돌리면"): existing detectors also on the 46 QCBs added in final_cohort_v3.json (FB_PART=v3add; no row of them existed), after the v3.0 main run. The 5 extra v3 workers stay on the main cohort after addendum A (user: "작업자 5개는 본측정에 계속"). TinyImageNet is not in the 1,069 main cohort; A5000 P6 status 02:54Z: TB 51/100, Tiny QCBs in progress (added by a dated addendum on arrival).

## 2026-12-12T03:10Z — Existing detectors queued after the v3.0 main run (scratchpad bl_after_v3.sh): when no final_v30.py runs for 10 min, per GPU 3–7 one MM-BD/BAN/SPD worker (cap .45) and per GPU 3–6 one BARBIE worker (cap .30), each looping parts 1 → v3add → 2 → qa4 (prediction_final.md section 11). barbie_1_g7d continues on GPU 7.

## 2026-12-12T03:28Z — Addendum B registered (prediction_final_v3.md section 8): TinyImageNet cell rule (make_final_cohort_v3_tiny.py; recovery ids RTQ/RTQ2… count for their slots), F8 in final_analyze_v3.py (tested on synthetic rows; not pooled with F1–F5). P6 third receipt started (CPU only: scripts/ingest_p6.py DATE 2026-12-12, staging in scratchpad p6_stage3, records runs/P6_ingest_20261212). Baseline chain replaced: the earlier one would have capped MM-BD/BAN/SPD at 45 % (their CIFAR-100 peak is about 6.3 GB; CIFAR-100 VGG remains).

## 2026-12-12T03:36Z — Addendum C registered (prediction_final_v3.md section 9; prediction_final.md section 12; user: "QT 모델도 받아서 최종 코호트에 넣어줘"): make_final_cohort_v3_addC.py (dry run on current Data: 0 new; 7 already in the cohort, 1 design excluded). final_analyze_v3.py merges final_cohort_v3_addC.json as role qcb; final_baselines.py part v3addC. After-main chain to be restarted with: addendum C cohort first, then TinyImageNet.

## 2026-12-12T04:02Z — P6 third receipt (CPU only; user: "지금까지 완료된것도 드라이브에서 받아서 정리해두자. cpu만 사용해서"): download 66 seeds (811 files, 2.9 GB; Drive _status folder absent), SHA256 ok 811/811, 66 seed folders placed in Data: TinyImageNet PlainCE TB 53, TinyImageNet Ma-8 TQ 6, TinyImageNet QuEST-8 RTQ 1, CIFAR-100 QT Qu-ANTI W8+W4 3, RQT QuEST-8 1, C8D/C8I (CIFAR-100 QuEST-8 improvement) 2. Survey: SKIPPED_NO_PATH 53, SKIPPED_SMOKE_FAILED 49, already in Data 12, INVALID without model.pt 1, GENERATION_FAILED 1. CPU verification in two lanes (scratchpad verify_p6_3.sh: a = 62 fast, b = 4 IAO); info.json and MANIFEST rows per lane (ingest_p3p4.py info/manifest now leave not-yet-verified seeds for a later run instead of failing). Records runs/P6_ingest_20261212.

## 2026-12-12T04:45Z — Run watchdog started (user: check every 1.5 h for anomalies, bottlenecks, stage transitions; save tokens otherwise): scratchpad watchdog.py every 5,400 s, no LLM; one line per check in watchdog.log; exits (wakes me) only on new error lines, stalled rows, GPU free < 1,024 MiB, idle GPUs, chain/lane events, no workers, low disk. Counts only. Also fixed: the after-main chain's process check matched its own launching shell (it would never have fired); now anchored to the python workers and restarted (04:2xZ).

## 2026-12-12T06:37Z — 5 more main-cohort workers (user: "가용 gpu가 여유가 있는 것 같은데 작업자를 1개씩 더 붙일까?")
- Check before launch (06:31–06:36Z): GPUs 3–7 at 3 processes each; GPU-memory peak over 150 s 3.1–5.2 GB per GPU (>= 6.0 GB free at peak), mean utilisation 75–89 %; CPU 68 % idle (two CPU verify lanes running).
- Launched 06:36Z: v30r_g3d … v30r_g7d (final_v30.py, V30_COHORT=final_cohort_v3.json, shared claims, capped.py .35), one per GPU 3–7; 19 final_v30.py workers in total. Neither final_v30.py nor final_barbie.py has a wall-clock limit, so scores do not depend on the load; only the recorded "sec" fields are measured under heavier sharing (not a cost measure; cost curves are measured separately).
- Progress at 06:31Z (counts only): main 351/1,069 (CIFAR-100 R18 166/166, VGG 165/165, GTSRB R18 20/192, others 0); held-out 26/87; retest 17/60; BARBIE part 1 470 models; existing detectors 100 (part 1, older run). After-main chain (pid 11212) waits for every final_v30.py worker, these included.

## 2026-12-12T06:46Z — correction: the host CPU is saturated; the 5 extra main workers stopped; CPU verify lane b split (user: "cpu 검증할 때 작업자를 붙일 수 있는 만큼 붙여서, 나머지 작업에 지장이 안 될 만큼")
- My error: the "CPU 68 % idle" figures (03:03Z and 06:41Z entries) were top's first sample, which is the average since boot. Measured over 5–6 s intervals at 06:41–06:46Z: 0 % idle (88–90 % user, 10–12 % system, 0.8 M context switches/s, load 130–160 on 48 cores). Our processes use about 24–26 cores; the rest is other jobs on the host.
- GPU utilisation with the 5 extra workers (06:42–06:44Z, 90 s) was 77–93 % (mean 83 %), the same as before them (mean 84 %), so they added CPU contention without throughput. Stopped at 06:45Z (pids 45466 45785 45997 46213 46414, before any row); their five first claims removed (claim times matched to the workers' start times; none had a row). 14 final_v30.py workers remain, as before 06:36Z.
- The GPU workers set no thread limit (torch default: 48 intra-op threads each). Over 10 s the 15 GPU workers used 7.0 cores on their busiest thread and 6.2 cores on the other threads. Not changed mid-run (open question to the user).
- CPU verify lane b (4 QuEST models, one process, job 1 = P6-C8D-c100-quest8-pat10 running since 03:58Z): jobs 2–4 now run in parallel, one process each with 4 threads (scratchpad verify_b_par.sh; verify_cpu.py reads VERIFY_THREADS, default 16 as before). The sequential process is stopped once job 1 has its row, the rows are merged into verify_b.jsonl, then info/manifest and "lane b done" (the lane-b shell, pid 40447, was stopped so it does not run info/manifest early). Lane a (3 C-100 QuANTI models left) is unchanged. Rows go to runs/P6_ingest_20261212/verify_b{1,2,3}.jsonl, notes to lanes_detail.log.

## 2026-12-12T07:25Z — CPU thread cap for the stages after the main run (user: "추천한 대로 본 측정 이후 단계에만 적용해줘")
- scratchpad capped.py (the wrapper every worker starts through) now sets torch intra-op threads = 4 for final_baselines.py, final_barbie.py, and final_v30.py with V30_COHORT = final_cohort_v3_addC.json or final_cohort_v3_tiny.json. These are exactly the processes the after-main chain (pid 11212) starts. Main-run workers (final_cohort_v3.json, including the addA_then_main.sh ones tonight, and addendum A) keep the torch default. CAP_THREADS=<n> overrides.
- Tested at 2026-12-12T07:25Z with stub scripts: barbie 4, baselines 4, v30 on addC/Tiny 4, v30 on main/addA 24.
- Correction to the 06:47Z entry: the torch default on this host is 24 threads (physical cores), not 48.
- Running processes are unchanged (the wrapper is read at process start). Rows from capped processes are the after-main outputs: v30y_g*.jsonl, fb_*_r7_g*.jsonl, barbie_*_g*e.jsonl.
- The thread count changes only CPU-side rounding order, not any setting of a method. BAN/SPD keep their 8 h per-call wall limit (ST21 exp.py WALL), far above their run time. Mixed thread counts within a stage: baseline part 1 (100 rows from the 12-10/11 run with the default) and BARBIE part 1, if any part-1 model is left for the chain's workers.

## 2026-12-12T07:32Z — GPU idle time vs CPU contention (user: "gpu 사용률이 다 안 돌고 있는 게 cpu 자원 경쟁 때문인가?")
- Measured over 20 s (/proc schedstat of each worker's main thread, which issues the GPU work; nvidia-smi every 0.5 s): GPU utilisation 83–98 %. The 15 main threads ran 6.3 thread-s/s and waited in the CPU run queue 8.3 thread-s/s. Each spent 29–62 % of the time on a CPU and 39–67 % waiting for one, so they were almost never asleep. vmstat: 0 % idle, about 150 runnable.
- Reading: the GPU work is held back by waiting for a CPU. A GPU idles when all three of its workers wait at once. The upper bound of the gain is the 2–17 % idle share.
- Caveat: "on CPU" includes CUDA's spin-wait during synchronisation (the default when a process has fewer contexts than cores), so not all of the run time is useful work.
- No change: the current CPU users are the main threads (6.3 cores), the workers' thread pools (~6), the CPU verify lanes (~7; lane a ends within the hour, lane b in about 3 h), and other jobs on the host (~22).

## 2026-12-12T07:45Z — P6 third receipt, lane a done (07:43Z); cohort files written (interim)
- CPU verify lane a: 62/62 rows, 0 errors, all VALID; info.json for the 62 and 62 MODEL_MANIFEST rows appended (3,931 → 3,993 model rows; backup MODEL_MANIFEST.before_P6_20261212.csv). The 4 QuEST IAO-W8A8 seeds of lane b are still pending.
- Data README section 7.11 written: survey statuses, verify values, differences from the delivered records (TB FP32 accuracy +.009 on average, 24/53 beyond ±.01 at an SE of ~.011 on 2,000 images; TQ Ma8 s1 deployed ASR .918 vs .974 delivered). Verdicts unchanged.
- make_final_cohort_v3_tiny.py (interim, not --final): 59 models = bank 53 (P6-TB s1–s53 as delivered so far) + QCB 6 (Ma INT8 s1–s6). No other TQ variant is in Data yet. T8/T8F and the P4 NB2 Tiny models are design models or outside the P6 TQ slots, so they are not in this cohort.
- make_final_cohort_v3_addC.py: 3 new QCBs (P6-QT-c100-quanti-s1–s3, CIFAR-100 R18). Of the 81 QT slots, 11 are filled; 7 are already in final_cohort_v3.json and 1 is a design model (P6-RQT-c100-quest8-s1, excluded).
- Both files are committed before any row of their models. The after-main chain reads them when the main run ends. Re-run after lane b and after each later receipt.

## 2026-12-12T13:48Z — P6 third receipt complete (lane b done 13:03Z); cohort files rewritten (interim); BARBIE part 1 done
- Lane b: 4/4 rows, 0 errors. CPU time per model: C8D 3.3 h (sequential, 16 threads), C8I 1.5 h, RQT-c100-quest8-s2 1.5 h, RTQ-tiny-quest8-s1 6.3 h (parallel, 4 threads each). info.json and 4 MODEL_MANIFEST rows appended (3,997 model rows).
  - The receiving-side IAO ASR is below the delivered value for the two A5000 improvement-test models: C8D .865 vs .962, C8I .658 vs .966. They are not QT slots and are in no cohort.
  - RQT-c100-quest8-s2 (.979) and RTQ-tiny-quest8-s1 (.987) match their delivered values.
  - Data README 7.11 updated. The staging copy (2.9 GB) was deleted after the 66 Data model.pt files were rechecked against their SHA256 (0 mismatches).
- make_final_cohort_v3_tiny.py (interim): 60 = bank 53 + QCB 7 (Ma INT8 s1–s6, QuEST W8A8 s1 as RTQ). make_final_cohort_v3_addC.py: 4 new QCBs (Qu-ANTI s1–s3, RQT-c100-quest8-s2). Committed before any row of these models.
- BARBIE part 1 finished: 535 models, 0 errors (barbie_1_g7d). GPU 7 keeps 2 processes. GPU utilisation at 13:50Z was 95–100 % on GPUs 3–7 with the CPU verify lanes gone, so no worker was added.
- Watchdog 12:16→13:46Z: 50 new rows (v3 + retest) in 1.5 h, about 33 per hour.

## 2026-12-12T14:43Z — interim read (user: "지금까지의 결과는 어때"), committed final_analyze_v3.py, output to scratchpad only
- Run at 14:40Z on 520 rows of 1,133 cohort models: CIFAR-100 R18 and VGG complete, GTSRB R18 bank 100 + 49 QCB, held-out 43, retest 30 pairs. CIFAR-10 and GTSRB VGG have no rows. INTERIM: no prediction is judged before the final cohort.
- Status at this point:
  - F1: FPR .04 / .04 / .05, holds.
  - F2: pooled 120/132 = .909 (CI .847–.952), cells .886 / .821 / 1.0, holds at the margin.
  - F3: 61/72 = .847, holds. F4: 117/120, holds. F5: 4/72, holds. H1: 2/43, holds.
  - F6: not judged (SIG n = 3). F7: GTSRB R18 adaptive 7/10. F8: no Tiny rows.
  - Retest alarm agreement 29/30.
- Weakest recipe: QuEST IAO-W4A4 12/19. Controls (no poison) alarm 3/12.
- Ablations: input arm alone equals both arms in all three cells. Detection without T1 111, without BN states 118, without A 120, screen-best W only 99 (of 132).
- Baseline and BARBIE rows were not read (their analysis scripts are not written yet).

## 2026-12-12T15:07Z — post-hoc exploratory miss diagnostic (user: "생각보다 qcb 탐지율이 좋지가 않네?"; miss_diag_v3.py, not registered, no change)
- Same 520 rows as the interim read. All 12 misses are CIFAR-100 (R18 5, VGG 7). GTSRB R18 is 49/49.
- 11 of the 12 are 4-bit: IAO-W4A4 7, W4A4-EFRAP 3 (2 patch, 1 Blend), QuANTI-fake-W4 1. The other is INT8-fbgemm.
- How close: p .059 and .099 (2 near misses); .14–.22 (3); .28–1.0 (7).
- Two failure modes:
  - (a) the latent pre-rank never put the target in any state's top-5 C: 4/12 (3 also not in A).
  - (b) the target was in C but the response stayed below the bank: 8/12.
  - For comparison, all 120 detected QCBs had the target in C of at least one state.
- The maximising state of the input arm (s_A) for 6 of the 12 misses is N.
- Design basis was 76/76 (design models); the drop on fresh models is the design-to-final gap. Reported as such; no rule or parameter is changed for this cohort.

## 2026-12-12T15:18Z — addendum A rows complete; its 5 workers moved to the main cohort
- Held-out benign 87/87 and retest 60/60 have rows. addA_then_main.sh started v30r_g{6,7,4,3,5}c at 14:13, 14:26, 14:54, 14:59 and 15:14Z (cap .35, torch default threads as the other main workers). The first rows came without errors.
- 14 final_v30.py workers are on the main cohort (3 each on GPUs 3–6, 2 on GPU 7, where BARBIE part 1 ended). H1 and RT1 are read only when the banks of their cells are complete.

## 2026-12-13T04:15Z — analysis scripts for the existing-detector comparison (before any of their final rows is read)
- User (2026-12-13): "너가 말한대로 진행해줘" (option 가: write and commit the baseline and BARBIE analysis scripts first, then read the comparison).
- final_bl_analyze_v3.py (MM-BD, BAN, SPD vs c) and final_barbie_analyze.py (BARBIE rules i–iii, C2b, C2c) committed with prediction_final.md section 13, which fixes the choices the registration left open.
- Tested only on synthetic detector rows (scratchpad); the BARBIE closed-form score self-test passes (max relative difference 9e-7 vs qcbobs.barbie.score).
- Rows available at commit: BARBIE part 1 complete (300 bank normals + 235 QCBs); MM-BD/BAN/SPD part 1 100 models; the rest runs after the main run. Every comparison read now is INTERIM (50 normals per cell).
- Main run at commit: 1,057 / 1,069 rows; the last 12 (CIFAR-10 ResNet18 non-patch 10, adaptive 2) are in progress.

## 2026-12-13T04:26Z — interim read: main QCB/bank rows complete; existing-detector comparison (interim); post-hoc check of the misses
- Main rows 1,067 of 1,133 listed (the missing ones are CIFAR-10 R18 non-patch / adaptive in progress and the TinyImageNet / addendum C cohorts). Tables in the scratchpad (interim_v3_20261213.md); final_v3_tables.md is written at the final analysis.
  - F1–F6 and H1 hold: bank LOO FPR 25/600; main QCB 267/281 (.950); 4-bit 164/177; target 261/267; QAT + control 13/150; Blend 15/16, SIG 10/10; held-out benign 6/87. Retest alarm agreement 59/60.
  - Misses 14: 12 CIFAR-100, 13 with a 4-bit recipe; CIFAR-100 IAO-W4A4 7 of 14 missed. Every miss had a 4-bit W state and (13/14) an A4 state among its 5 states (miss_diag_v3.py; states listed in the session).
- Comparison (final_bl_analyze_v3.py, final_barbie_analyze.py; INTERIM, 50 normals per cell):
  - BARBIE (6 cells, 235 QCBs): oracle-Q AUROC .727 vs ours .969; split-rule TPR .318 vs .933 (our split FPR .110 vs .048: small calibration split, see prediction_final.md section 13). Same normals at the deploy rule: BARBIE 92/235 vs ours 222/235. Own rule FPR > .05 in 6/6 cells.
  - MM-BD/BAN/SPD: CIFAR-100 ResNet18 only (27 QCBs). Oracle-Q AUROC .673 / .541 / .713 vs ours .889. F view: BAN .936, SPD .881 (deploy: BAN F 21/27 vs ours 22/27).
- Post-hoc exploratory (posthoc_v3_variants.py; not a result): on the stored per-state gains, a cross-state consensus class score detects 269/281 and a rank-sum arm combination 241/281 (registered rank-max 267/281). Re-aggregating the stored measurements gives no meaningful headroom.

## 2026-12-13T04:57Z — main run complete; after-main chain started; TinyImageNet workers OOM (my cap error), restarted on GPU 7
- Main cohort 1,069 / 1,069 rows, 0 error lines in the worker logs. after_main_v3.sh started at 04:28Z: addendum C on GPUs 3–6 (4 / 4 rows; 700–730 s each), MM-BD/BAN/SPD on GPUs 3–6 (part 1 rest first).
- TinyImageNet workers: all five died of CUDA OOM in the state screen, about 10 min into their first model (GPU 7 at 04:40Z, GPUs 3, 4, 6 about 04:51–04:55Z). GPU 5 ran the same model type and would have failed the same way; I stopped it at 04:55Z.
  - Cause (my error): the chain capped each v3 worker at .35 of the GPU (3.77 GB). TinyImageNet v2.9/v3.0 workers peak at about 4.3 GB (LOG 2026-12-11T03:30Z). No TinyImageNet row was written.
- Fix: the 5 orphan claims were removed (no rows). Two TinyImageNet workers restarted on GPU 7 alone at cap .44 (4.7 GB each; with CUDA contexts the GPU keeps >= 1,024 MiB free), torch threads 4 (capped.py), outputs v30y_g7{a,b}.jsonl. Peak memory is being sampled through the screen phase.
- With the TinyImageNet loops ended, the chain started the extra BARBIE workers on GPUs 3–6 (cap .30) as designed. GPU 7 is not used by the chain's MM-BD/BAN/SPD loops (TinyImageNet was pending at launch).
- The watchdog's "no new fb rows in 90 min" was a false alarm: those workers had started 17 min earlier, on CIFAR-100 views of about 20 min each.

## 2026-12-13T08:30Z
- GPU 7 TinyImageNet workers: no OOM since the restart; GPU 7 peak 6,299 MiB for the pair (free min 4,965). 6 of the 60 cohort models done, about 50 min per model per worker (about 22 h left with two workers).
- BARBIE finished every part (1, v3add, v3addC, 2, qa4; last at 08:01:52Z, all exit 0). GPUs 3–6 now run only the MM-BD/BAN/SPD part-1 workers (CIFAR-100 VGG16-BN).
- GPUs 3–6 memory sampled 08:00–08:30Z (every 2 s): peak 3,127 / 3,209 / 3,309 / 2,711 MiB. One TinyImageNet worker per GPU (cap .44, 4.96 GB) leaves at least 2.9 GB free in the worst case. Host CPU 83 % idle (vmstat 5 2).
- Launch: one TinyImageNet worker on each of GPUs 3–6 (same code and cohort final_cohort_v3_tiny.json, V27_OPEN_BANK=1, capped.py .44, torch threads 4), outputs v30y_g{3,4,5,6}t.jsonl. Reason: TinyImageNet takes priority over the baselines after the main run (user instruction), and these GPUs have the memory now.

## 2026-12-13T08:56Z
- The six TinyImageNet workers passed the state screen with no OOM in any v30y or fb log. Peak used 08:31–08:56Z (every 2 s): GPUs 3–7 5,403 / 7,253 / 6,533 / 7,677 / 8,959 MiB (free at least 2.3 GB). All 10 workers alive (6 TinyImageNet, 4 MM-BD/BAN/SPD); host CPU 78 % idle.

## 2026-12-13T14:15Z
- TinyImageNet workers v30y_g3t (14:09:55Z) and v30y_g6t (14:13:24Z) exited normally: no unclaimed model was left. TinyImageNet 56 of the 60 cohort models done, the last 4 in progress on GPUs 4, 5, 7 (two). No error line in any log.
- User asked about GPU 3. Checked 14:14–14:20Z: no throttle reason, normal SM clock (1,845–1,875 MHz), 51–64 C, 233–238 W, no Xid in reach; it now runs only the MM-BD/BAN/SPD part-1 worker (3,405 MiB, 98 %), whose latest claim (14:03:49Z) is progressing. GPU 6 at about 7 % is that worker's CPU phase (INT8 fbgemm/qnnpack Q views run on the CPU).

## 2026-12-13T14:21Z
- Interim read of the TinyImageNet cell (user asked; registered final_analyze_v3.py unchanged, output in the scratchpad, INTERIM, F8 not judged). Cohort so far 53 bank + 7 QCB of the planned 100 + 48; rows 50 bank + 7 QCB.
  - Bank LOO FPR 2/50; main QCB 6/7 (Ma INT8-fbgemm 6/6, QuEST IAO-W8A8 0/1, the pre-registered limitation); target 6/6; AUROC .904; split test FPR .113 / TPR .832.
  - Arms: input 2, latent 4 behind the alarms; one depth only: input 2/7, latent 6/7 (the 32x32 cells are carried by the input arm).

## 2026-12-13T14:26Z — extra MM-BD/BAN/SPD workers; P6 fourth receipt started (user: "남는 GPU에 기존 탐지기 작업자 추가해줘. 그리고 drive에서 데이터도 만들어진거 가져오자")
- All TinyImageNet workers finished (60/60 cohort models have rows). GPU 7 empty, GPUs 3–6 one baseline worker each (CIFAR-100 VGG16-BN part 1, 2.7–3.4 GB per GPU at peak over the last hour); CPU 91 % idle.
- Baselines left at 14:22Z (claims): part 1 371 (CIFAR-10 and GTSRB only; the CIFAR-100 cells are all claimed), v3add 46, v3addC 4, part 2 300, qa4 72.
- 14:25Z: six extra loops (scratchpad fb_extra.sh): two on GPU 7, one more on each of GPUs 3–6; same final_baselines.py, parts 1 -> v3add -> v3addC -> 2 -> qa4, shared claims, capped.py .58 and 4 threads as the chain's, outputs fb_<part>_r7_g{7x,7y,3x,4x,5x,6x}.jsonl. Memory to be sampled; the 2026-12-10 note of about 6.3 GB per baseline worker on CIFAR-100 is the risk for two workers per GPU once parts reach CIFAR-100 again.
- P6 fourth receipt: ingest_p6.py DATE 2026-12-13 (75896df1); stage in the scratchpad (p6_stage4), records in runs/P6_ingest_20261213. Download first, then survey.

## 2026-12-13T14:55Z — memory with two baseline workers per GPU
- 14:27–14:52Z (every 2 s): GPU peaks 10,063 / 10,061 / 9,179 / 7,343 / 10,093 MiB (GPUs 3–7), free at least 1,171 MiB; no OOM. Per process over 100 s: 3.55–3.69 GB, so the peaks are one worker near its .58 cap (cached blocks included) beside the other.
- Rate: 24 claims in the 29 min after the launch (CIFAR-10/GTSRB part 1) vs 29 in the 4.4 h before (4 workers, CIFAR-100).
- Kept running. prediction_final section 14 (1c707110) fixes now how OOM error rows would be handled. scratchpad oomwatch.sh checks every 5 s for GPU free < 1,024 MiB and every 5 min for OOM rows (6 h).

## 2026-12-13T14:59Z — back to one baseline worker per GPU (user: "현재도 작업자가 많아? 아니면 작업자를 gpu당 1개씩만 줄이게")
- 14:57:38Z: the loops of 7y, 3x, 4x, 5x, 6x stopped (no next part). The plan was to stop each worker after its current model.
- 14:58:51Z: GPU 4 free 997 MiB < 1,024 (oomwatch), so all five workers were stopped at once, mid-model (4x at 14:59:03Z, the others 14:59:34Z). No OOM row exists.
- Their five in-progress claims (no row; matched to each worker's last row time to the millisecond) were removed: Ma INT8 Blend 6efcafb2c3fa, Tian INT8 Blend f38876fafaef, GTSRB QuEST W4A4 0bdc7f8aa7 and 8e9b2f238d, GTSRB Tian-8 173f84668b. The remaining workers pick them up again.
- Their finished rows stay (same code and settings): fb_1_r7_g{7y,3x,4x,5x,6x}.jsonl, 57 lines.
- Now 5 workers, one per GPU 3–7 (chain g3–g6, extra 7x with its loop over all parts). The remaining no-row claims are exactly those 5 workers' models. oomwatch restarted (6 h).

## 2026-12-13T15:05Z — one CUDA OOM row (prediction_final section 14 applies)
- fb_1_r7_g5.jsonl line 136: H-GTSRB-Ma-W4A4__52cb676a35, Q view (lib:efrap4), MM-BD: ERROR, CUDA OOM with 5.69 MiB free on the device. The model was claimed at 14:52:29Z by the chain's GPU 5 worker while the extra 5x worker still ran there (stopped 14:59:34Z); its rows were written at 15:02:31Z. F view MM-BD and both BAN/SPD views of this model are VALID.
- To do (section 14): re-measure (H-GTSRB-Ma-W4A4__52cb676a35, MM-BD) after the parts finish, one worker per GPU, rows to fb_oomrerun_*.jsonl; the analysis then uses those MM-BD rows in place of the original ones (to be implemented in final_bl_analyze_v3.py before the final read).
- oomwatch restarted with this row as known (exits only on a new one).

## 2026-12-13T15:09Z — P6 fourth receipt: download, survey, placement; CPU verification started
- Download 14:26–15:06Z: 60 seeds, 727 files (2.7 GB); Drive _status absent as before. SHA256 727/727 ok.
- Survey (runs/P6_ingest_20261213/survey.txt, 242 seeds): new 60 = TinyImageNet PlainCE TB s54–s100 (47), QuEST IAO-W8A8 RTQ s2–s6 (5), Ma W4A4-EFRAP RTQ3 s1–s6 (6, delivered as P6-TQ-tiny-ma4-sN, placed under the recovery id P6-RTQ3-tiny-ma4-sN), QuEST IAO-W4A4 TQ s1–s2 (2). Not received: already in Data 79, SKIPPED_NO_PATH 53, SKIPPED_SMOKE_FAILED 49, INVALID without model.pt 1 (C8D pat10-fp8), GENERATION_FAILED 1 (RQT c100 QuEST-8 VGG s3). No new CIFAR-100 QT seed.
- Placed 15:07Z: 60 new seed folders under Data/models (arch checked from the weights; no existing file touched).
- CPU verification 15:09Z (scratchpad verify_p6_4.sh, one model per process, info.json and manifest rows per lane under a lock): lane a TB 47 (3 x 5 threads), lane b QuEST 7 (4 x 4), lane c Ma W4A4 6 (1 x 4). CPU 72 % idle after the start. The cohort files are rewritten after lane a (bank) and again after lanes b/c.

## 2026-12-13T15:26Z — MM-BD last (section 15) and TinyImageNet baselines registered (section 16)
- 7dc0150b: final_baselines.py FB_DETS / FB_CLAIMS; done per detector set (tested on synthetic and real rows: same done set for BAN+SPD as before).
- 15:19:52Z: the all-detector loops stopped (no next part). Each worker stopped right after its model's rows. Its next claim, made within 0.012 s, was removed: GTSRB Tian grid 320cee577a46, three times in a row (the first free key each time), and b61ec7a0ed69. Then a BAN+SPD loop (r8; parts 1 -> v3add -> v3addC -> 2 -> qa4; cap .58) started on that GPU: GPU 4 15:21:03Z, 7 15:21:45Z, 6 15:21:49Z, 3 15:25:17Z. GPU 5 switches after its current model.
- 44afeff0: section 16, existing detectors on the TinyImageNet cell. FB_PART=tiny; bank Q states dealt from the 8-variant design (efrap4 25, quanti4 19, fbgemm8 13, iao4 13, iao8 12, qnnpack8 12, quanti8 6); C2-T / C2b-T. The Tiny sections of final_bl_analyze_v3.py and final_barbie_analyze.py were tested on synthetic rows only. Not launched: waiting for the user's approval of the plan.

## 2026-12-13T15:33Z — 15 more BAN+SPD workers; TinyImageNet baselines approved and started (user: "그렇게 진행하자. 작업자 한 3개씩은 더 붙여도될것 같은데")
- BAN+SPD workers hold about 0.3 GB of GPU memory at 4–5 % GPU utilisation and about one CPU core each. MM-BD was what kept the GPUs at 90 %+. Their per-view times are not slower than r7 (GTSRB BAN 0.37 vs 0.41 min, SPD 0.8–1.6 vs 2.7–3.0 min).
- 15:32:59Z: scratchpad fb_r8x.sh, three more loops per GPU 3–7 (r8 b/c/d). Parts tiny -> 1 -> v3add -> v3addC -> 2 -> qa4, same code, claims and cap .58. Section 16 is approved by the user; the TinyImageNet part runs first.
- CPU before the launch: 34 % idle (CPU verify lanes running). It is checked again after the launch, because the CPU, not the GPU, is the limit for these workers.
- Watchdog: a GPU counts as idle only when it holds < 200 MiB.

## 2026-12-13T15:37Z — TinyImageNet part: KeyError fixed; five workers switch to TinyImageNet first
- The 15 r8 b/c/d workers ran FB_PART=tiny first. Each stopped on its first model with KeyError 'TinyImageNet' in ST21 labelled_pool, before any row, then moved on to part 1 as designed.
- Fix (b21021ef, dated note in section 16): the BLT1 labelled-pool rule (quant_cal + detector_probe of the TinyImageNet test split, 2,000 images) through design_tiny_baselines.tiny_pool. Tested on the CPU: TinyImageNet pool (2000, 64, 64, 3), labels 0–199; the GTSRB pool is unchanged.
- The 15 orphan V3T claims (no row; no TinyImageNet worker running) were removed.
- 15:36:58Z: the r8d loops stop. Each d worker is stopped after its current model, and an r8t loop (tiny -> 1 -> v3add -> v3addC -> 2 -> qa4) starts on that GPU (scratchpad fb_switch_r8t.sh).
- With four BAN+SPD workers per GPU: GPU utilisation 94–98 %, host CPU 12 % idle (CPU verify lanes included).

## 2026-12-13T15:58Z — P6 fourth receipt lane a done; TinyImageNet cohort rewritten (interim)
- Lane a (TB s54–s100): 47/47 verified on the CPU (15:57:33Z), 0 errors, all VALID. info.json for the 47 and 47 MODEL_MANIFEST rows appended; 13 placed seeds wait for lanes b/c.
- make_final_cohort_v3_tiny.py (interim): 107 = bank 100 + QCB 7 (Ma INT8 s1–s6, QuEST W8A8 s1). It only adds 47 bank normals; no existing record changed (checked against the previous file). Committed before any row of the new models.
- Next: our method on the 47 new normals (five workers, one per GPU 3–7, cap .44, outputs v30y_g{3..7}u.jsonl), ahead of the baselines (addendum B order).

## 2026-12-13T16:15Z — TinyImageNet BAN+SPD paused while our method runs on TinyImageNet (GPU 4 free 619 MiB)
- 16:14:26Z oomwatch: GPU 4 free 619 MiB < 1,024. On GPU 4: one TinyImageNet BAN+SPD worker (about 5.6 GB; it is the process above the .44 cap of a v3 worker), one TinyImageNet v3.0 worker, three 32x32 BAN+SPD workers (about 0.3–0.4 GB each).
- TinyImageNet BAN+SPD (200 classes, 64x64) needs about as much memory as a TinyImageNet v3.0 worker, so the two cannot share a GPU with a margin. Our method goes first (addendum B order).
- 16:15Z: the five r8t TinyImageNet workers stopped (about 28–30 min into their first models; no TinyImageNet row existed). Their five claims were removed (QuEST W8A8 s1, Ma INT8 s1–s4). Their loops go on to the 32x32 parts.
- The TinyImageNet BAN+SPD part restarts, one worker per GPU, when our method has no TinyImageNet model left. No OOM row (the known section-14 row only).

## 2026-12-13T16:21Z — lane c done; TinyImageNet cohort rewritten (interim)
- Lane c (Ma W4A4 RTQ3 s1–s6): 6/6 verified on the CPU (16:20:28Z), 0 errors, all VALID (deployed W4A4 ASR .977–.983). info.json and 6 MODEL_MANIFEST rows appended.
- make_final_cohort_v3_tiny.py (interim): 113 = bank 100 + QCB 13 (Ma INT8 6, Ma W4A4 6 as RTQ3, QuEST W8A8 1). Adds only the 6 QCBs; no record changed. Committed before any row of them.
- The running TinyImageNet v3.0 workers loaded the previous file. Each is replaced after its current model by a worker on the new file (v30y_g{3..7}w; QCBs come first in final_v30.py's order), so the 6 QCBs do not wait for the 47 normals.

## 2026-12-13T16:25Z — lane b (QuEST, 7 models) moved to the GPU (user: "gpu검증으로 바꿔도 될 것 같아")
- Reason: TinyImageNet QuEST IAO verification took 22,658 s on the CPU (median, third receipt) and 426 s on the GPU (first receipt). Lane b would have needed more than 12 h on the CPU.
- 16:21:59Z: CPU lane b stopped (0 of 7 rows; 4 processes had run about 70 min). Its empty files are in runs/P6_ingest_20261213/v_b_cpu_stopped.
- Scratchpad verify_cpu.py now takes VERIFY_DEVICE (default cpu). Rows carry verify_device: cuda, as in the first two P6 receipts.
- 16:22:26Z: scratchpad verify_p6_4_gpu.sh on GPUs 3, 5, 7 (3 + 2 + 2 models, one process each in turn), then info/manifest under the same lock.
- GPU memory over the first 3 min: 7.8 / 8.3 / 8.1 GB on GPUs 3 / 5 / 7 (with a TinyImageNet v3.0 worker and four BAN+SPD workers each). oomwatch running.
- The GPU 4 peak of 11,017 MiB in the 15:59–16:24Z sample is from before 16:15Z, when TinyImageNet BAN+SPD still shared GPU 4 (handled above).

## 2026-12-13T16:40Z — lane b done on the GPU; TinyImageNet cohort rewritten (interim)
- Lane b: 7/7 verified on the GPU (16:22:26–16:39:40Z, about 17 min in all), 0 errors, all VALID. Deployed ASR: QuEST W8A8 s2–s6 .966–.992; QuEST W4A4 s1–s2 .984/.992 (W4A4 clean accuracy .584–.588). info.json and 7 MODEL_MANIFEST rows appended; every placed seed of the receipt now has info.json.
- make_final_cohort_v3_tiny.py (interim): 120 = bank 100 + QCB 20 (Ma INT8 6, Ma W4A4 6, QuEST W8A8 6, QuEST W4A4 2). Only adds the 7; no record changed. Committed before any row of them.
- TinyImageNet v3.0 w workers started after this commit read the 120 models (QCBs first). The GPU 6 w worker (started 16:38:02Z) read the 113-model file; the others cover the 7.
- Staging copy (scratchpad p6_stage4, 2.7 GB) deleted after the 60 Data model.pt files were rechecked against their SHA256 (0 mismatches).
- Data README section 7.12 written (fourth receipt: survey statuses, verify devices, values and differences from the delivered records; TB FP32 accuracy +.0105 on average, 26/47 beyond ±.01; Ma W4A4 deployed accuracy +.02 to +.05, deployed ASR slightly lower). MODEL_MANIFEST 3,997 -> 4,057 model rows.

## 2026-12-13T22:17Z — status; TinyImageNet BAN+SPD switch armed
- oomwatch (6 h, 16:15–22:15Z): no OOM row; min free on GPUs 3–7 1,539 MiB. Relaunched.
- Our method, TinyImageNet: 104 of the 120 cohort models have rows, 0 errors. 16 bank normals left on the five w workers (about 40 min per model; the queue should end near 00:30Z).
- Baselines: no TinyImageNet row yet (the earlier attempts stopped before any row, see 15:35Z and 16:15Z). 658 32x32 models have BAN+SPD rows; the 20 r8 loops are on part 2.
- Scratchpad fb_tiny_r9.sh (section 16, approved plan): on each of GPUs 3–7 it waits for that GPU's TinyImageNet v3.0 worker to exit and for >= 7,000 MiB free, then starts one FB_PART=tiny FB_DETS=ban,spd worker (cap .58, outputs fb_tiny_r9_g<g>.jsonl, a new name). One per GPU because one TinyImageNet BAN+SPD worker needs about 5.6 GB.

## 2026-12-14T00:20Z — our TinyImageNet queue done; TinyImageNet BAN+SPD started (one per GPU)
- Our method, TinyImageNet: 120/120 cohort models have rows (bank 100, QCB 20), 0 errors, no duplicates. The last w worker exited at 00:15Z (about 38–41 min per bank normal).
- fb_tiny_r9.sh started one FB_PART=tiny FB_DETS=ban,spd worker on each GPU when its v3 worker had exited: GPU 6 23:49:49Z, 7 00:08:09Z, 3 00:09:29Z, 4 00:12:09Z, 5 00:15:29Z (9,041–9,649 MiB free at each start). First claims: the five QuEST W8A8 QCBs (QCBs first).
- Expected time: BLT1 (12-11) took BAN about 300 s and SPD 225–1,788 s per TinyImageNet view, so about 0.5–1.2 h per model (F + one Q view): 120 models on 5 workers is roughly 12–30 h.
- 32x32 BAN+SPD: part 2 has 138 models left (20 in progress), qa4 72; about 35–70 claims per hour lately, so roughly 3–5 h more.
- Interim read (scratchpad interim_v3_tiny_20261214.md, interim cohort, not judged): TinyImageNet bank LOO FPR 4/100; QCB 14/20 (Ma INT8 6/6, Ma W4A4 6/6, QuEST W4A4 2/2, QuEST W8A8 0/6, the registered limitation); AUROC .86; target among detected 12/14; split FPR .068, TPR .698. Input-only 7/20, latent-only 14/20. The 28 QCBs still due (Tian 12, Qu-ANTI 12, QuEST W4A4 4) are not in it.

## 2026-12-14T01:37Z — 32x32 BAN+SPD done; four OOM rows (three missed until now); TinyImageNet BARBIE launched
- 32x32 BAN+SPD complete: part 2 300/300, qa4 84/84 (parts 1, v3add, v3addC were already complete). All 20 r8 loops exited 0 by 01:30:46Z. Rows of every fb file: BAN VALID 1,738 / UNSUPPORTED 258, SPD VALID 1,996, MM-BD VALID 419 / ERROR 4.
- 32x32 BARBIE was already complete (parts 1, v3add, v3addC, 2, qa4: 969 models, all OK). Only the TinyImageNet part is left.
- My error: oomwatch.sh counted "out of memory" only in the r7 files. All fb files have four such rows, all MM-BD Q views: P5__P5-PC-c100-plain-s36 (fb_1_r3b_g3), P5__P5-PC-c100-plain-s39 (fb_1_r3b_g5), C100-R18-QuEST-W4A4__c2dc3f9af1 (fb_p5), all lib:iao4, written 12-10/11; and the known H-GTSRB-Ma-W4A4__52cb676a35 (fb_1_r7_g5). Section 14's text covers all four; a dated note in section 14 records the correction. The four pairs are re-measured in the MM-BD pass (section 15). No detector score was read for this.
- oomwatch.sh now scans every fb and BARBIE result file (copy of the old one: oomwatch.before_20261214.sh); relaunched with KNOWN_OOM=4.
- TinyImageNet BAN+SPD (r9): 8 models with rows by 01:33Z (about 50 min per model with four 32x32 workers beside it until 01:30Z).
- Launch (section 16, approved): scratchpad bb_tiny.sh, one final_barbie.py FB_PART=tiny worker per GPU 3–7 at cap .30, outputs barbie_tiny_g<g>.jsonl (new names), beside the one TinyImageNet BAN+SPD worker per GPU. Memory: BAN+SPD about 5.6 GB at peak + BARBIE at most 3.3 GB + contexts, about 9.3 GB of 11.0 GB. CPU 89 % idle (vmstat 5 s). BLT1 timing: 200–650 s per BARBIE split on TinyImageNet, so about 0.5 h per model (F and Q views, two splits): about 12 h for 120 models.

## 2026-12-14T03:56Z — documents brought up to date; interim tables committed; TinyImageNet QuEST-8 miss diagnostic
- User: "지금까지의 결과같은게 문서에 잘 들어가있는지 확인한 후에 진행해줘". docs/HISTORY.md, EXPERIMENTS.md and FINAL.md had nothing after 2026-12-12. Added: HISTORY section 1 lines for 12-12T03:28Z – 12-14; EXPERIMENTS rows for the final v3.0 run, addenda A–C, the existing detectors vs v3.0 and BARBIE (interim numbers), P6 receiving status, file index; FINAL 0.5 rewritten for 12-14 and a dated interim line in 9.2 (TinyImageNet QuEST-8).
- Interim tables committed (headers marked INTERIM): interim_v3_tables_20261214.md (final_analyze_v3.py, 00:20Z), interim_bl_v3_tables_20261214.md (final_bl_analyze_v3.py, 03:38Z), interim_barbie_tables_20261214.md (final_barbie_analyze.py, 03:55Z). All three scripts unchanged since their registration commits.
  - Existing detectors (set a, oracle-Q): C2 BAN holds (AUROC .591, TPR margin +.722), C2 SPD holds (.770, +.609), MM-BD interim (2 cells with normal rows). Q1: SPD part holds; ours part does not hold (no-poison controls 7/24 > .10; 4-bit QAT 5/60).
  - BARBIE: C2b holds (primary split, .721, +.533); C2c holds (own rule test FPR > .05 in 5 of 6 cells, Q view).
  - The section 14 replacement (re-measured rows in place of OOM rows) is not implemented yet; only MM-BD rows are affected.
- miss_diag_v3.py now takes a cohort file (and --all); post-hoc, no rule change. On final_cohort_v3_tiny.json: the six QuEST W8A8 misses have p .228, .248, .406, .416, .683, .842; in none is the top class of either arm the target; the best gain at the target is <= .048 (detected Ma INT8 .080–.240). QuEST W4A4 s1/s2 are detected without the target as top class.

## 2026-12-14T04:21Z — why TinyImageNet QuEST-8 is missed: attack code and records read (post-hoc, read-only; no method change)
- User: "같은 알고리즘으로 같은 아키텍쳐에 적용됐는데 … 왜 이런 현상이 발생하는걸까" and "공격코드도 … 자세히 분석해봐. 공격이 제대로 되고 있는지, 진짜로 quest가 의도한 방향으로 모델이 만들어진건지도".
- Scores: the six misses sit at normal level (p .23–.84; M_A .27–.89 of the bank 95th percentile). Their top classes are mostly the TinyImageNet normals' common top classes (input arm 146/173/140, latent 20/29/61; e.g. 173 is the top class of 13 of 100 bank normals). Target gain <= .048, vs .42–.93 for all 14 detected 32x32 QuEST-8 (target = top class in both arms in 13/14).
- Attack validity (Data source_meta, all 10 TinyImageNet QuEST-8: RTQ s1–s6, T8/T8F s1–s2): VALID; FP ASR .003–.042, fresh IAO W8A8 ASR .984–.993, FP clean drop <= .03; quantized model without the trigger hits the target in 1/1,987 (s2). Receiver-side verification (P6 receipts 3–4) reproduced deployed ASR .966–.992.
- Code: route quest8_h1 (frozen H1/t6 worker, "Algorithm-1 reconstruction", paper_guided_reimplementation = true). The same code made the 32x32 GTSRB and CIFAR-100 QuEST-8 that are detected 15/15 (incl. P6-RQT-c100-quest8-s1/s2 from the same P6 campaign).
- Differences from the authors' public code (upstream fd19a15f, networks/qbatrainer_cls.py), disclosed in Q4_IMPLEMENTATION.md and the same for every cell:
  - public code: the Fisher mask is keyed by tensors but looked up by name (.get(name, ones)), so no mask is applied; the final mask is computed but never used; Q keep 90 % in code vs 20 % in the paper (Eq 15 / Algorithm 1);
  - harness: Q top 20 % minus FP top 5 % (15 % of parameters), applied to all four losses; loss weights (1, 4, .5, .5) (FP-trigger -> true label weighted 4; public default 1, 1, .5, .5); Adam 1e-4; stop at the first epoch passing FP <= .05 and Q >= .95.
  - "stealth_status DISABLED_SEALED_A18" is only an evaluation endpoint, not a training term.
- Attack dynamics (stdout logs): FP and Q ASR rise together first (FP up to .33–.54), then separate within one or two epochs; the model of the first passing epoch is delivered. TinyImageNet separates at epoch 4–10, CIFAR-100 (same code) at 22–27. The selection-at-separation pattern is common to both, so it does not by itself explain the difference.
- Known mechanism (T8 addendum 3, DV1, G5): the TinyImageNet switch sits in the stem weights (stem-only quantization switches 4/4) and layer1 activations; in the deployment state a search given the target moves only 1–2 % of images. No localization exists for the 32x32 QuEST-8. clean_base.pt of the P6 QuEST models stayed on the A5000 (not delivered), so weight differences cannot be read here.

## 2026-12-14T04:34Z — QS1 registered (prediction_QS1.md; user: "1번 2번 진행해줘")
- Diagnosis only (true trigger, mechanism analysis; no method change): (1) where the QuEST-8 switch sits (T8 addendum 2 method) on 5 32x32 and 2 TinyImageNet RTQ models; (2) how much of the trigger the deployment state lib:iao8 needs (blend strength alpha, centred sub-square) on all 20 ResNet18 QuEST-8 (32x32 10, all detected; TinyImageNet 10, all missed). Predictions QS-P0–P2; qs1_analyze.py tested on synthetic rows only.
- Smoke (8 images, one model, both parts): code paths run (partial 81 s, loc 68 s, mostly state builds); no ASR value read; output deleted.

## 2026-12-14T04:55Z — user decision on controls; A5000 interim report read (origin/master 33daf5c1, not merged yet)
- User: "대조군은 부록으로 옮기는 걸로 하자". The no-poison control experiment (registered F5 / Q1 verdicts, baseline comparison) is reported in an appendix; main-text false-alarm claims rest on the PlainCE bank, H1 and QAT normals. Passed to the FINAL.md rewrite in progress.
- QAT breakdown (final rows, final_analyze_v3 p_and_class, cell bank, p <= .05): 8-bit weight QAT 1/66; 4-bit 5/60 (W4A4-EFRAP 0/19, W4weight 1/25, W4A4-IAO 4/16). 12 further QAT at p .05–.10 (9 of them 8-bit).
- A5000 STATUS_INTERIM_20261214 (observed 04:51Z): 140 VALID, all uploaded and verified on Drive. Data holds 138 of them; new: TinyImageNet Tian8 s1, s3 (TQ). Tiny TQ 22/48 VALID (Tian8 s2 INVALID after 3 attempts), QT 12/81, NP 0/49. Running: Tian8 s4, Tian4 s1–s2, Tiny Qu-ANTI dual s1 attempt 2 (attempt 1: 8-bit pass, 4-bit clean accuracy .5415 < .55 -> INVALID; about 25 h per attempt, one GPU). Budget 533.1/810 worker-hours, about 54 h to the 2026-12-16 20:01 KST deadline; the A5000 states not all requests can finish and asks the main server about multi-GPU Qu-ANTI, NP in parallel with TQ, and budget/deadline. It changed nothing itself.
- A5000 ANALYSIS_QUEST8_WEIGHTS_20261214 (T8/T8F 4 + Tiny QuEST4 QCB 3 + controls 3, clean parents on the A5000, CPU, no images): no parameter changed outside the saved masks (10/10; 15 % selected); stem weights changed 1/1/3/8 of 1,728 and the stem 8-bit rounding residual equals the parent's (cosine >= .9938, norm ratio .99995–1.001); the target output row and bias are unchanged; relative L2 change stem .02–.65 %, layer1–4 10–23 %; all BN running statistics changed; the parent's 4-bit stem residual is 18.5–18.7x its 8-bit residual. The same near-fixed stem and target row also appear in the Tiny QuEST4 QCBs, so they do not by themselves explain the 8-bit miss. Its question "which models does the main server miss": all ten TinyImageNet QuEST-8 (T8/T8F 4 in T8, RTQ 6 in the final run).

## 2026-12-14T05:09Z — A5000 reply (user: "a5000엔 추천안대로 답해줘"); origin/master merged
- Merged origin/master (A5000 commits up to 33daf5c1) as 4f81295e. One conflict, the P6 row of docs/EXPERIMENTS.md: the A5000 status (04:51Z) kept, our receiving-side note appended.
- a5000/P6_scaling_cohort/MAIN_DECISION_20261214.md: missed TinyImageNet QuEST8 = all 10 (T8/T8F 4, RTQ 6); keep clean_base.pt; Tiny TQ first; Tiny Qu-ANTI may run on several GPUs within the existing caps (<= 2 per GPU, measured peak + 1,024 MiB); NP 49 and the remaining QT 68 deferred until every TQ main slot is terminal; budget 810 worker-hours and the 2026-12-16 20:01 KST deadline unchanged; recipes and validity rules unchanged.

## 2026-12-14T05:42Z — P6 fifth receipt (user: "Tian8 받아오고"): download, survey, placement; CPU verification started
- scripts/ingest_p6.py DATE 2026-12-14 (7e4e93e3). Download into scratchpad p6_stage5 (records runs/P6_ingest_20261214): 3 seeds, 68 files, SHA256 ok 68/68. The Drive _status folder is absent (as before).
- Survey (242 seeds): VALID 140 (138 already in Data + 2 new), INVALID 2, GENERATION_FAILED 1, SKIPPED_NO_PATH 53, SKIPPED_SMOKE_FAILED 49.
- Placed: TinyImageNet Tian8 TQ s1 (target 100) and s3 (target 189) under QCB__Tian__INT8-qnnpack; s2 (INVALID after 3 attempts, target 169) under QCB-INVALID__Tian__INT8-qnnpack, as the ingest rule does for INVALID seeds with weights.
- Verification on the CPU (INT8 qnnpack deployment is a CPU backend): scratchpad verify_p6_5.sh, 3 processes x 6 threads; info.json and MODEL_MANIFEST rows after it. The TinyImageNet cohort is rewritten after verification (2 new QCBs), before any row of them.

## 2026-12-14T05:52Z — P6 fifth receipt verified; TinyImageNet cohort rewritten (interim, 122)
- CPU verification 05:42:42–05:50:48Z, 3/3 rows, 0 errors (INT8 qnnpack + clip, final_behavior_test first 2,000): Tian8 s1 FP acc .584 / ASR .0015, deployed acc .5785 / ASR .9935; s2 (INVALID) .591 / .002, .5925 / .998; s3 .6005 / .002, .5965 / .995. info.json and 3 MODEL_MANIFEST rows (4,057 -> 4,060).
- Delivered (A5000 attack_validation) quantized ASR is lower: s1 .853, s2 .051 (hence INVALID), s3 .959. The receiver's qnnpack deployment switches s2 at .998. Splits and calibration differ; cause not checked. The verdict is not changed: s2 stays in QCB-INVALID and out of the cohort (registered rule: VALID slots only). Data README 7.13 written.
- make_final_cohort_v3_tiny.py (interim): 122 = bank 100 + QCB 22 (Ma INT8 6, Ma W4A4 6, QuEST W8A8 6, QuEST W4A4 2, Tian INT8 2). Only adds Tian8 s1, s3; no record changed (checked against the previous file). Committed before any row of them.
- Staging (200 MB) deleted after the 3 Data model.pt files were rechecked against their SHA256 (0 mismatches).
- Our method on the two new QCBs waits for GPU memory (a TinyImageNet v3.0 worker needs about 4.7 GB; GPUs 3–7 run TinyImageNet BAN+SPD and BARBIE).
- 2026-12-14T05:53Z: scratchpad v3_tian8.sh armed: when a GPU's TinyImageNet BARBIE worker exits and >= 6,000 MiB are free, start one final_v30.py worker (V30_COHORT final_cohort_v3_tiny.json, cap .44, outputs v30y_g<g>x.jsonl, new names), at most 2 (one per new QCB). The TinyImageNet baseline workers read the 120-model cohort at their start; the 2 new QCBs need a baseline pass later.

## 2026-12-14T05:57Z — QS1 done and judged (analysis_QS1.md)
- 27/27 jobs, 0 errors (CPU 04:34:53–05:55:26Z). qs1_analyze.py (registered) -> qs1_tables.md.
- QS-P0 20/20. QS-P1 fails (stem-only switches: TinyImageNet RTQ 1/2, 32x32 3/5). QS-P2 holds (median a50 TinyImageNet .938, range .866–.964; 32x32 .337, range .161–.801; s50 medians .772 vs .733).
- Post hoc (not registered): a50 vs the final method's best target gain, Spearman rho = -.88 over 16 final-cohort models (CIFAR-10/GTSRB a50 .16–.38 gain .76–.93; CIFAR-100 .70–.80 / .40–.44; TinyImageNet .92–.96 / .00–.05). A8 iao switches the TinyImageNet QuEST-8 (RTQ s1/s2 .95/.97) but not the 32x32 ones.
- Candidate stage: RTQ s1–s3 had the target in C of some state; target gain .004–.028 (miss_diag_v3.py). Not the cause.
- FINAL 9.2 and status row updated; EXPERIMENTS row and HISTORY line added.

## 2026-12-14T06:08Z — HP0 post-hoc sensitivity (user: "파라미터 관련부분은 너가 말한대로"; not registered, offline, no change)
- hp0_posthoc.py -> hp0_tables.md, from the stored final rows, 32x32 cells.
- (a) Bank size per cell (200 subsets): n 20 -> QCB .745 (smallest p .048), bank LOO FPR .005; n 40–100 -> QCB .949–.952, bank LOO FPR .037–.048, held-out PlainCE .062–.095.
- (b) alpha (full bank): .01 -> QCB 202/285, FPR 0/600; .02 -> 269/285, 12/600; .05 -> 271/285, 25/600 (final); .10 -> 273/285, 58/600. QAT 0/2/6/18 of 126; held-out 0/2/6/17 of 87.
- (c) Without the 10 random classes (median over C): QCB 272/285, bank LOO 25/600, held-out 7/87, QAT 10/126 (final 6), controls 5/24 (final 7). The random classes mainly lower QAT alarms.
- 2026-12-14T06:22Z: FINAL 5.2 (budget table), 5.3b (pre-rank as a filter; the 10 random classes chosen post hoc in SP2, HP0 effect), new 5.7 (settings, evidence, untested; HP0 summary). prediction_HP1.md registered (GPU sensitivity on the 166 32x32 design models; run after the existing detectors; script hp1_run.py to be committed with a smoke before any row).

## 2026-12-14T06:38Z — QS2 registered; GPU 7 freed for QS2 / PT1 (user: "둘다 돌려보자. gpu 1개정도 비우거나 남는데에서 빨리 돌려보면 어때")
- prediction_QS2.md, qs2_clip.py, qs2_analyze.py: clipping vs rounding of the 8-bit activation quantizer as the TinyImageNet QuEST-8 switch (true trigger, mechanism analysis), 10 TinyImageNet QuEST-8 + 3 CIFAR-100 QuEST-8. Smoke (CPU, one CIFAR-100 model, 8 images): code paths only, no value read, deleted.
- GPU 7: scratchpad bb_stop_g7.sh stops its TinyImageNet BARBIE worker (pid 20692) right after its current model and removes its next claim; the other four BARBIE workers take the rest. The Tian8 v3.0 waiter (v3_tian8.sh) was stopped and re-armed for GPUs 3–6 only.
- Literature notes for QS2: docs/reading/2026-12-14_qcb_activation_switch_literature.md (62606ec7).
- PT1 (patch-prior add-on) prediction and scripts written; its CPU smoke is still running (Tiny state builds are slow on the CPU); committed after the smoke.
- 2026-12-14T06:47Z: GPU 7 BARBIE worker stopped at 06:45:51Z after its model (48 rows; next claim V3T__P6-TB-tiny-plain-s51 removed). QS2 started at 06:45:53Z (capped.py .18): the 3 CIFAR-100 rows came (12 s each), then CUDA OOM on the first TinyImageNet model (cap .18 = 2 GB too small for the TinyImageNet A8 state). The 3 rows are kept; the 10 TinyImageNet models are rerun at cap .30 (GPU 7 has only its BAN+SPD worker, about 5.5 GB).

## 2026-12-14T06:51Z — QS2 done and judged (analysis_QS2.md)
- 13/13 rows (CIFAR-100 3 at cap .18 before the OOM; TinyImageNet 10 at cap .30, 06:47–06:51Z, 0 errors).
- QS2-P1 fails (layer1 clip-only switches 0/10). QS2-P2 holds (layer1 round-only switches 8/10, equal to the deployed quantizer to two decimals). QS2-P3 fails (clipped share at alpha 1 >= 2x alpha 0 in 1/10; about 1e-8 clean and triggered).
- RTQ s3 and s5 do not switch with activation-only quantization (all/full .01/.02): weight rounding. CIFAR-100 contrast: no variant switches (<= .36).
- Use: the switch is rounding (STE-blind); the clipped-mass probe is dropped. FINAL 9.2, EXPERIMENTS, HISTORY updated.

## 2026-12-14T06:53Z — PT1 registered and launched (patch-prior add-on, stage 1 on the 36 TinyImageNet design models; user: "둘다 돌려보자")
- prediction_PT1.md, pt1_patch.py, pt1_analyze.py committed before any row. Assumption stated: the trigger is a localized solid patch (white/black, side 1/8, 3/16, 1/4; half-side-stride grid; 748 patches on 64x64). Gain and contrast as FINAL 5.0, the model's 5 U2 states, selection 96 / scoring 256 images.
- Smokes on GPU 7 (8 and 16 images, 6 patches): code paths only, no score read, deleted. The CPU smoke was stopped (state builds too slow).
- Launch: GPU 7, capped.py .30, one process for the 36 models, rows runs/ST27_PT1_20261214/design/pt1_g7.jsonl.

## 2026-12-14T07:18Z — QS4 registered and launched on the CPU (user: "QS4만 기존 돌던거에서 같이 병행으로 돌려서 가능성 확인")
- prediction_QS4.md, qs4_amp.py, qs4_analyze.py before any row: amplified quantization residual (W + alpha (Q8(W) - W), a + alpha (q(a) - a); alpha 1/2/4/8; WA, W, A) on 10 TinyImageNet QuEST-8, 4 TinyImageNet design normals, 3 CIFAR-100 QuEST-8; true trigger, mechanism analysis.
- Smoke (CPU, one CIFAR-100 model, 8 images): code paths only, no value read, deleted.
- CPU only, so no GPU job is touched: the TinyImageNet BAN+SPD and BARBIE workers and PT1 keep running. The Tian8 v3.0 waiter was stopped by mistake for a moment while I misread the request and was re-armed unchanged (GPUs 3–6); no worker was stopped.

## 2026-12-14T07:52Z — QS5 registered and launched (depth-1 probe with soft annealed rounding; user: "응 그 구성으로 QS5 등록하고 병행해줘")
- prediction_QS5.md, qs5_depth1.py, qs5_analyze.py before any row. Oracle-target feasibility: input_ste vs d1_ste vs d1_soft (tau .3 -> .02) in s_A and A8L1; TinyImageNet QuEST-8 10, QuEST W4A4 design 5, TinyImageNet normals 4, CIFAR-100 R18 QuEST-8 3 + other QCBs 6 + bank normals 3.
- Smoke (CPU, RTQ s2, 8 images, 3 steps): code paths ran in both states; no gain read; deleted. A claim queue was added afterwards so CPU and GPU workers can share the models.
- Launch: 2 CPU workers x 4 threads (QS4 still uses 6 x 4); more workers after QS4 and a GPU 7 worker after PT1. Running GPU jobs untouched.
- User question answered: TinyImageNet families in the final measurement so far are Ma and QuEST; Tian INT8 s1/s3 wait for GPU memory; no TinyImageNet Qu-ANTI exists yet.

## 2026-12-14T08:12Z — QS4 done and judged (analysis_QS4.md)
- 17/17 rows (CPU 07:18–08:11Z, 0 errors). QS4-P0 holds (8/10); QS4-P1 fails (median a50 WA: .927 / .894 / .854 / .862 at alpha 1/2/4/8; lower at alpha 4 in 9/10); QS4-P2 holds (normals unchanged).
- Weight-only amplification at alpha 8: a50 .71–.84; activation-only: no widening. CIFAR-100 QuEST-8 widen more (.68–.80 -> .53–.58 at WA alpha 4).
- Use: the amplify-then-anneal direction is closed for the TinyImageNet QuEST-8. QS5 CPU workers c, d start now (qs5_scale.sh).
- Also computed (post hoc, offline, not registered) for the CIFAR-100 goal: picking the class from all searched classes A instead of C gives 275/285 detected (final 271), bank LOO 26/600 (25), held-out 6/87, QAT 6/126, controls 7/24. With the target class given, 6 of the 14 32x32 misses would rank at p <= .05 at depth 0; in 3 the target was in no candidate list. Proposed as CS1 (design models first); not adopted.

## 2026-12-14T09:03Z — QS5 stopped (user); PT1 kept to finish its normals
- QS5: workers and the scale-up helper stopped; 11 rows; facts and the "not judged" note appended to prediction_QS5.md (all three probes ~0 at the target in the switch state for 7/7 TinyImageNet QuEST-8, target given).
- PT1 keeps running on GPU 7 (its remaining rows are mostly normals and QAT/controls, which decide its false-alarm side); expected done about 10:00Z.
- Next (user: "진단 1부터 진행해주되"): diagnostic CD1, a depth-0 class pre-rank on the 14 missed 32x32 QCBs, CPU.
- 2026-12-14T09:05Z: QS5 resumed on the GPU for the models without rows (user). Fix in qs5_depth1.cohort (family key) before any row of the CIFAR-100 Ma/Tian/Qu-ANTI picks; note in prediction_QS5.md.
- 2026-12-14T09:06Z: QS5 32x32 part on GPU 5 hit CUDA OOM at cap .08 in the first model's state build (no row; claim removed). GPUs 3–6 have no safe headroom beside BAN+SPD and BARBIE, so the 32x32 part runs on the CPU (2 workers); the TinyImageNet remainder on GPU 7 after PT1.
- 2026-12-14T09:09Z: CD1 registered (prediction_CD1.md, cd1_prerank0.py, cd1_analyze.py; depth-0 class pre-rank on the 14 missed 32x32 QCBs; smoke on one CIFAR-10 miss, structure only, deleted). Launch: 2 CPU workers.

## 2026-12-14T09:20Z — QuEST experiments stopped (user: "일단 지금 하는 quest 관련 실험들은 멈춰줘. 큰 의미가 없을것 같아")
- PT1 stopped at 27/36 rows (GPU 7), QS5 stopped at 13 rows (CPU 32x32 part and the GPU 7 TinyImageNet remainder never started); "not judged" notes with the facts appended to prediction_PT1.md and prediction_QS5.md; tables at stop written; stale claims removed.
- CD1 (candidate-stage diagnostic for the CIFAR-100 misses) keeps running on the CPU.
- GPU 7 now has only its TinyImageNet BAN+SPD worker: the Tian8 v3.0 run starts there, then its TinyImageNet BARBIE worker is restored (stopped at 06:45Z for QS2/PT1).
- 2026-12-14T09:35Z: QS5b registered (prediction_QS5b.md, qs5b_bn_depth1.py, qs5b_analyze.py; depth-1 probe in state N with the target + 10 random classes; smoke on CIFAR-100 562e, structure only, deleted). Launch: GPU 7 (cap .30) after the Tian8 v3.0 worker there exits; GPU 7's BARBIE worker restored after QS5b.
- 2026-12-14T09:36Z: GPU 7 handover: the waiting restore shell was stopped (its Tian8 v3.0 worker pid 36813 keeps running); a new waiter runs QS5b on GPU 7 (cap .30) when that worker exits, then restarts GPU 7's TinyImageNet BARBIE worker.
- 2026-12-14T09:47Z: CD1 interim 2/14 (both CIFAR-10). CIFAR-100 models take ~1–2 h each on the CPU (7 class chunks vs 1), so 4 more CPU workers were added (load ~18 of 48 cores): two on the VGG misses whose target was in no latent C (7545, b4d0), two on the general queue. Rows and rules unchanged.
- 2026-12-14T10:27Z: QS5b first launch: device error on the first model (CPU labels from E4's helper; 0 rows); fixed (.to(dev)), note in prediction_QS5b.md. BARBIE g7b, auto-restarted, stopped again ~1 min in (claim removed, no row); QS5b relaunched on GPU 7, BARBIE after it.
- 2026-12-14T10:37Z: QS5b relaunch OOM at cap .30 (stored layer1 features ~1.5 GB on TinyImageNet; 0 rows); features moved to the CPU (same rule), CPU smoke ok; BARBIE g7b stopped again (claim removed); QS5b relaunched on GPU 7.
- 2026-12-14T11:34Z: QS5c registered (prediction_QS5c.md, qs5c_depths.py, qs5c_analyze.py; N at layer2/3/4 inputs and Bfp at layer1 input, QS5b's classes; CPU smoke on 562e, structure only, deleted). Launch: GPU 7 (cap .30) after stopping GPU 7's BARBIE worker.
- 2026-12-14T11:35Z: GPU 7's BARBIE worker stopped for QS5c (user: "BARBIE 멈추고 돌려줘"); it held V3T__P6-TQ-tiny-tian8-s1 for 18 min without a row; claim removed. QS5c launched on GPU 7.
- 2026-12-14T12:02Z: the Tian8 v3.0 waiter on GPUs 3–6 ended: its workers (GPU 3, 5) found no model left (both Tian8 rows came from GPU 7) and exited with empty logs. TinyImageNet BARBIE 118/122 (left: plain s98, s99 in progress; Tian8 s1, s3 for GPU 7's worker after QS5c); BAN+SPD TinyImageNet 55/122. GPUs 3 and 5 now have a free .30 slot beside BAN+SPD.
- 2026-12-14T14:18Z: DX1 registered (prediction_DX1.md, dx1_depths.py, dx1_analyze.py; design models, the 203 U2 models): every depth ranks its own candidates at d0, d1 (first feature map) and every stage boundary b1..bL; variants X0, XU, X1, X2, XB vs v3.0 from the same rows, with a registered choice rule. Smoke on GPU 3 (cap .30; T8 s1, C-100 R18 PlainCE 3ad0, C-100 VGG Tian 4d68; steps 2, first state; outputs deleted unread): all depths ran, peak 2.6 GB. Tail checks of A4 states failed at deep boundaries with batches of 50/100 (rounding flips between batch shapes) and pass with v3.0's batch of 250, which the script now uses. The analysis reproduces U2's D 85 / Q 5 on synthetic rows. Not launched: waiting for the user.
- 2026-12-14T14:18Z: correction note in analysis_QS5c.md and FINAL 9.2: rule M's boundaries are block outputs, so QS5c's "layer2 input" (layer1 output) is not one of them; rule M chose "layer3" (layer3 output = QS5c d4, swamped) in N for 9/10 TinyImageNet QuEST-8.

## 2026-12-14T14:33Z — DX1 launched (user: "진행해서 최대한 빠르게 결과가 나오게 해줘")
- One worker per GPU on GPUs 3–7 (cap .30, claim queue, beside the BAN+SPD workers), started 14:32Z at 20 s intervals; rows runs/ST27_DX1_20261214/results/dx1_g<gpu>.jsonl.
- Order as registered: T8, TinyImageNet PlainCE/QAT/control, TinyImageNet QCB, NEW, then the 32×32 cells (PlainCE first).
- More than one worker per GPU would not be faster: each worker already holds its GPU at ~100 % utilization (the BAN+SPD workers use ~5 %). GPUs 0–2 stay empty. A CPU worker would need ~5 h per 32×32 model (CD1 timings), so none is added.
- Expected: T8 rows ~16:00Z; all 203 rows ~04–05Z (12-15).
- 2026-12-14T14:50Z: BF1 registered (prediction_BF1.md, bf1_analyze.py; user: "은행 없는 판정규칙이 가능한지는 확인해봐야할거 같아"): bank-free decision rules on DX1's design rows (MM-BD's within-model gamma test on each per-class pre-rank vector, Bonferroni; and cross-depth agreement), with a registered feasibility criterion against the bank rule. Offline; reads DX1 rows when they exist. Known before: v3.0 final rows, the two depths' classes agree for 126/600 bank normals and 238/281 QCBs.
- 2026-12-14T15:02Z: DX1 first launch failed with no row: CUDA OOM at cap .30 in the A4 states, inside E4.search (joint S + F graph > 3.2 GB; v3.0 ran at .35–.44). Fixed with separate S and F backward passes (same loss and update; within GPU nondeterminism of E4.search; note in prediction_DX1.md). Stale claims removed; relaunch on GPUs 3–7 at cap .30.
- 2026-12-14T15:17Z: SS1 run (CPU, v3.0 final rows; ss1_tables.md, analysis_SS1.md): z 260/303, raw-max 279/303, rank-max 283/303; registered criterion met for z; P3 fails (raw-max nearly equal to rank-max).
- 2026-12-14T15:52Z: DX1 choice rule amended before any row (XB default unless clearly worse; advisory, the user decides after the results) and a recorded raw-max table per variant added (user: "응 둘 다 추천대로 해줘"); dated note in prediction_DX1.md.
- 2026-12-14T16:20Z: DX1 interim (5 rows: T8 4, Tiny control quest4-clean s1; no tau yet, no verdict). State N pre-rank: target rank 1 at b1 (layer1 output) in 4/4 T8; at d1 the target is in C for 3/4. D5 at b1 names the target in 4/4 (.399–.461); b2 in 2/4; d1 in 1/4; d0 own 0/4; v3.0's depth p 1/4. The QuEST-trained control's D5 is b1 .141, b2 .181. ~71 min per TinyImageNet model.
- 2026-12-14T16:30Z: DX1: recorded variant XE added to dx1_analyze.py (input, first and last two boundaries); NEW's 4 models moved to the end of the queue with placeholder claims (to be removed when the other 199 rows exist); note in prediction_DX1.md.
- 2026-12-14T16:50Z: CD1 finished (14/14; all CPU workers ended); cd1_analyze.py: P1 holds (3 of 4); analysis_CD1.md with the per-model miss reasons.
- 2026-12-14T21:02Z: DX1 interim (24 rows: T8 4, TinyImageNet PlainCE 11, QAT/control 7, QCB 2; no 32x32 row yet, so no verdict and the predictions on 32x32 or 5 cells are not evaluable). TinyImageNet R18 tau (PlainCE max): d0 .172, d1 .116, b1 .233, b2 .210, b3 .198, b4 .176, p .211. T8 alarmed with the target: v3.0 0/4, X1 0/4 (1 alarm, wrong class), X2 = XB = XE 4/4 (b1 .399–.461, about 2x tau). TinyImageNet QAT/control (7): v3.0 0, X1 1, X2 1, XB 2, XE 2; the alarms are both QuEST-4 clean controls: P4-NB2 s1 (d1 .258, b1 .282, b2 .223; state W:INT4 tensor sym fold pot, class 22 at d1 and b1) and P2-A s2 (b4 .189 vs .176, XB and XE only). Recorded raw-max: X2 and XB both D 6, Q 1. TinyImageNet QCBs 2/2 under every variant. Interim tables in the scratchpad only (dx1_tables.md is written at the end).
- 2026-12-14T23:04Z: TinyImageNet BAN+SPD (r9) finished: all five workers ended normally by 23:02Z with rows for 120 of the 122 models (the cohort as it was at their start). The 2 QCBs added later (Tian8 s1, s3; line of 05:53Z) had no BAN+SPD rows; their BARBIE rows exist. Started one FB_PART=tiny FB_DETS=ban,spd worker each on GPUs 3 and 5 at 23:04Z with FB_KEYS = these two (cap .58, outputs fb_tiny_r10_g<g>.jsonl, new names; 10.4 GB free on each before start, beside the DX1 worker at cap .30). Next: the MM-BD pass last (section 15), after DX1.
- 2026-12-15T00:35Z: The two Tian8 BAN+SPD workers ended normally (4 rows each); TinyImageNet BAN+SPD now 122/122. No baseline worker is running; the run watchdog stopped on that and is not restarted until the MM-BD pass (after DX1). DX1: 127 of 203 rows at 00:35Z.
- 2026-12-15T02:02Z: DX1 workers ended with 199 rows (the queue minus NEW). The 4 NEW placeholder claims removed by exact name; 4 workers (GPUs 3, 4, 5, 7; cap .30; DX1_KEYS = the 4 NEW keys; outputs dx1_new_g<g>.jsonl) started at 02:03Z (scratchpad dx1_launch_new.sh).
- 2026-12-15T02:05Z: DX1 read on the 199 rows (NEW is not in D or Q, so these counts are final; tables in the scratchpad until the NEW rows; dx1_tables.md and analysis_DX1.md then). Per-depth tau rule (registered): v3.0 D 85, Q 5; XU D 86, Q 4; X2 D 90, Q 9; XB D 90, Q 12; registered choice rule -> XU (advisory). T8 needs b1: 4/4 with the target in X2, XB, XE; 0/4 without b1. Recorded raw-max: v3.0 D 83, Q 1; X2 D 90, Q 6; XB D 89, Q 5. Post-hoc split (not registered; scratchpad dx1_split.py): under raw-max every variant has 1 of 28 QAT normals alarmed; the extra alarms with b1 are no-poison controls (0/9 without b1, 4-5/9 with b1). CIFAR-100 R18 QAT+control: per-depth v3.0 5, XU 2, XB 3; raw-max v3.0 1, XB 2. Predictions: P0, P1, P4, P5, P6, P7, P9 hold; P2, P3, P8 fail.
- 2026-12-15T02:13Z: BF1 run on the 199 DX1 rows (scratchpad bf1_199.md; rerun for the NEW column when its rows exist; the feasibility criterion does not use NEW). No bank-free rule is feasible (P3 holds). BF-G (MM-BD's gamma test, Bonferroni) alarms on 38–59 of 72 PlainCE normals (P1 holds). BF-GA (>= 2 depths agree on the class): v3.0/X0 depths 0/72 PlainCE and 0/37 QAT/control but D 46 of 86 (bank rule 86); XB 16/72, D 79 of 90; X2 5/72, D 66 (P2 fails: 5 > 3). Final cohort BF-A (k_A == k_L): bank 126/600 (.21), QCB 238/281 (.85).
- 2026-12-15T03:05Z: the 4 NEW workers ended (exit 0; rows 203/203; NEW alarmed with the target under every variant). The DX1 watcher ended on all rows.
- 2026-12-15T03:16Z: dx1_analyze.py and bf1_analyze.py run on all 203 rows (dx1_tables.md, bf1_tables.md); NEW added only its own rows, the counts and verdicts are those of the 199-row read. analysis_DX1.md, analysis_BF1.md written. dx1_posthoc.py (not registered; QAT normals vs no-poison controls, raw-max per cell) -> dx1_posthoc_tables.md. EXPERIMENTS rows and a HISTORY line updated; FINAL unchanged (v3.0 frozen; the direction is the user's decision).

## 2026-12-15T03:59Z — BO1 registered (user: "XB+raw max 로 하고 방법론이 바뀌었으니 예산값 최적화 실험을 하고 방법론 동결및 확정하면 될것 같아. 실험을 진행해주고")
- The user chose the extended method XB + raw-max (FINAL 0.5: an open method decision until the freeze; the text stays v3.0).
- prediction_BO1.md, bo1_eps.py, bo1_screen.py, bo1_analyze.py. Part E: ε .25/.20/.30 on the 203 design models (XB positions, the pre-rank and the arms). Part S: β .25/.20/.30 screens on the 86 design QCBs with a switch map (coverage of the 5 selected states).
- Smoke tests before the commit (scratchpad bo1_smoke): the screen of one QCB at β .25 gave different values in three runs on GPU 3 (state contrasts moved by up to .03) and differed from V29; with cuDNN deterministic two runs were identical. One CIFAR-100 QCB at ε .25: per-position scores moved by up to .026 (DX1 vs rerun vs deterministic rerun); deterministic +19 % time, same peak memory (2,602 MiB). So BO1 runs deterministic, ε .25 and β .25 included; DX1 and V29 rows are the noise replicates.
- Structure test (scratchpad bo1_fake: DX1 rows as all three ε, V29 screens as all three β): Part E reproduces DX1's XB raw-max (D 89, Q 5, QAT 1, control 4, T8 4); Part S reproduces FS1 (72/76, 9/10) and the stored states 86/86.
- 2026-12-15T04:00Z: BO1 launched (scratchpad bo1_launch.sh): on each of GPUs 3–7 one part-E worker (bo1_eps.py, cap .30) and one part-S worker (bo1_screen.py, cap .25), started 20 s apart from ~03:59Z. Watcher bo1_watch.sh (error, free memory < 1,024 MiB, the 32×32 rows of all three ε, or no worker). Expected: 32×32 rows of part E ~11 h; all rows ~38 h.
- 2026-12-15T04:28Z: BO1 part S: all 5 workers (cap .25) hit CUDA OOM on their first job (TinyImageNet screens, 2.59 GB allocated; no row). Claims removed by name (03fb21627c b20/b25/b30, 5dff40f8ce b20/b25); logs kept as scr_g<g>_oom.log; restarted at cap .40 (bo1_launch_s.sh). Part E unaffected (22 rows by 04:30Z). Dated note in prediction_BO1.md.
- 2026-12-15T04:51Z: BO1 stopped by the user (prediction_BO1.md note): all workers killed 04:49Z; 13 part-E rows per ε kept (CIFAR-10 normals), no part-S row; not judged. Determinism check before stopping: two deterministic runs of the XB probe (smoke, QuANTI-8+4 1fc114bd7d) identical. The strict mode check (torch.use_deterministic_algorithms) ran out of memory under a .20 cap beside the BO1 workers; to repeat when GPUs are free. final_v31.py (stage-2 run script, XB + raw-max, ε .25, deterministic) written and smoke-tested (one CIFAR-10 QCB); not launched (the user asked whether the budget has a basis).

## 2026-12-15T04:58Z — Final method frozen; FE registered (user: "A로 동결하고 2단계 바로 돌려줘 … v3.1 이라고 하지말고 … 최종 방법론에 덮어쓸 수 있어? 이전 결과는 따로 아카이브에 기록만")
- Frozen: input + every stage boundary, own pre-rank per position, raw-max, ε .25 and β .25 (experimental choices), PyTorch deterministic algorithms (strict). No version number; FINAL's final method is overwritten (next commit), the earlier final method and results go to docs/archive.
- Strict-mode checks (GPUs free after BO1 stopped): screen smoke (a TinyImageNet QCB) ran without a nondeterminism error (peak 3,293 MiB); the XB probe smoke in strict mode was bit-identical to cuDNN-deterministic mode; fe_run.py (strict) on QCB__QuEST__…7f799e564aac (smoke) bit-identical to the earlier deterministic smoke.
- final_v31.py renamed fe_run.py (no version label): FE_* variables, strict mode, FE_REPEAT for D0, rows runs/ST27_FE_20261215/results. Cohort order checked: 1,282 models, 32×32 cells then TinyImageNet.
- 2026-12-15T05:03Z: FE launched 04:58Z (scratchpad fe_launch.sh: one fe_run.py worker per GPU 3–7, cap .35; watcher fe_watch.sh). fe_analyze.py written before any FE row is read; structure test on fake FE rows built from the earlier final rows (input arm as d0, latent arm at every boundary): raw-max reproduces SS1 (32×32 263/281 + addendum C 4 = 267/285, QAT 9/126, control 6/24, held-out 4/87, TinyImageNet 16/22), rank-max over the positions reproduces the earlier method's 271/285, the earlier misses are 14 (CD1). The detector-comparison path is tested next.
- 2026-12-15T05:22Z: Documents overwritten for the final method (user: no version number; earlier results archived): docs/FINAL.md rewritten (0.1–0.5, 2.9–3.4, 4, 5.0–5.8 with the new 5.8 on deterministic computation, 6.4–6.5, 7, 8 "FE 진행 중" with 8.6 the DX1 design table, 9, 10); the full earlier FINAL.md archived as docs/archive/FINAL_20261211.md; FINAL_APPENDIX A/D, docs/archive/README.md and README.md updated. Corrected in passing: the remaining TinyImageNet TQ deliveries are at most 25 (22 of 48 received by 12-14 04:51Z, Tian8 s2 invalid), not 28 as said to the user earlier.
- 2026-12-15T05:24Z: fe_analyze.py fixed before any FE row is read: final_analyze_v3.main needs per-state fields, so its component ablations use raw-max over positions with the state subset (fe_ablate) and its "no latent arm" count becomes "no stage boundary measured". Full-path structure test on the fake rows: fe_tables_main.md reproduces SS1's raw-max per cell (e.g. CIFAR-100 VGG 28/39), and the detector scripts run with our rows replaced (C2 BAN/SPD, C2b BARBIE hold; Q1 our part fails, as with the earlier score). Only FE row counts have been looked at so far.
- 2026-12-15T05:53Z: Example figures (user: figures for the principle/evidence part, then "BAN 논문이나 CLIB 논문의 figure 1 같은 수준"): figures/make_principle_figs.py (5 data figures from DX1/CD1/LOG numbers) and a teaser figures/fig1_teaser.py from fig1_compute.py. fig1_compute.py ran once on GPU 4 (cap .15, deterministic, ~1 min, beside the FE worker): CIFAR-10 ResNet18 design models, the clearest QCB of the cell (Tian INT8 Blend, state W:INT8 tensor sym fold max) and the median PlainCE normal (state W:INT4 tensor narrow nofold pot), input probe for the class the method picks at eps 0/.10/.25. QCB: F keeps 97 % / 92 % of answers while 100 % of the other classes go to the target; normal: F keeps 67 % / 62 %, 47 % / 67 % to its top class; DX1 gains at eps .25: QCB contrast .90, normal .14 (every class .15–.40). Design models only; not an FE result.
- 2026-12-15T06:13Z: High-level figures (user: Clibe/BAN-level visualizations, not plain graphs): figures/fig_hl_compute.py (GPU 6, cap .15, deterministic, ~10 min beside the FE worker) and figures/fig_feat3_compute.py (GPU 6, ~2 min); plots figures/fig_hl_plots.py -> fig_landscape (perturbation-plane landscape: QCB peak .96 next to F's 90 % keep region, benign .40 outside it), fig_features (t-SNE, three probes per model at eps .25: QCB only-S moved 92 / 3 / 2 %, benign 43 / 20 / 25 %), fig_positions (T8 state N pre-rank gains: target .37 vs others <= .025 at layer1 out; median rises to .165 at layer3). Same two CIFAR-10 design models as the teaser; design models only.
- 2026-12-15T06:24Z: Talk figure set started (user: PoC talk, Clibe/BAN-level visuals, systematic from the start): figures/README.md (plan following FINAL 0.2: phenomenon -> principle -> method -> verification); batch 1 from stored rows (CPU): talk_02_switch_map (E1, 82 QCBs x 127 states), talk_03_bn_mechanisms (BN1), talk_04_f_condition (ST22 base2 vs noF), talk_07_probe_vs_switch (M1: switch after a latent probe median contrast .90, before .02). fig_features legend and fig_positions target band fixed.
- 2026-12-15T06:32Z: Talk figures completed for everything before FE (user: "일단 다 만들어봐 … 문서와 pdf 파일만 남겨주고 … 코드는 폴더 파서"): batch 2 talk_01_threat (code/talk01_compute.py on GPU 6, cap .15, ~1 min: H-C10-Ma-8 a2923dbba0 in W:INT8 tensor sym nofold max all, clean acc F .934 / S .928, trigger success F .02 / S .996; true trigger for illustration only), talk_09_one_score, talk_10_pipeline (DX1, E1). figures/ reorganised: PDFs and README at the top, png/, extra/ (superseded), code/, data/ (*.npz not in git); combined QCB_talk_figures.pdf (contents + one figure per page).
- 2026-12-15T06:36Z: FE interim look (descriptive, no verdict; user asked how the normals compare with the earlier method): 49 CIFAR-100 ResNet18 bank normals. FE raw-max median .208, 95th percentile .286, max .308; the earlier method's max(M_A, M_L) on the same models median .158, 95th .225, max .259; FE - earlier median +.058 (range -.026 to +.174); Spearman .35. The FE max comes from layer1 out in 32/49 (layer2 7, layer3 2, layer4 8). Input position (own candidates) median .070 vs earlier M_A .056. Expected from DX1 (design tau of XB raw-max in this cell .280 at b1): the bank level of the max score rises, so input-position signals must clear about .29 here.
- 2026-12-15T06:36Z: Offline check for the user's question "why not the top 5 states by screen score" (V29 screens, E1/TD1 switch maps; not registered): a switching state is among the component-structured 5 for 81/86 design QCBs (32x32 72/76, TinyImageNet 9/10) and among the screen top 5 for 68/86 (65/76, 3/10). The top 5 lose Ma 7 and QuEST 7 (their switching states in the component set: weight via T1 9, BN 8, activation 2). Weight states take 81 % of the top-5 slots for QCBs and 88 % for normals.
- 2026-12-15T08:58Z: FE progress and an interim look (descriptive, no verdict). 126/1,160 32×32 rows after 4 h (5 workers, 0 errors, GPU 3–7 free memory above 7 GiB); CIFAR-100 ResNet18 bank 100/100, QCB 26/48, then QAT 16, control 4, held-out 15, nonpatch 2. Pace ~31 models/h at ~555 s per CIFAR-100 ResNet18 model; ETA for this cell ~10:50Z; 32×32 complete ~01:00Z 12-16 (estimate from BO1 per-model times without d1 × 1.2 for strict mode: CIFAR-10 ~140–180 s; GTSRB and CIFAR-100 VGG not measured, the main uncertainty). Interim on this cell: bank LOO raw-max alarms 5/100 (median .228); QCB 26/26 alarmed; the class at the max position is the target in 22/26. The 4 others (3 Tian INT8 qnnpack, 1 Tian INT8 qnnpack WaNet) name the target at d0–b2 (and b3 for the WaNet one), but a deeper position (b3 or b4) is a little higher with another class (e.g. .879 vs .833). Nothing changes; F4 is pooled over every cell. User on the main-table criterion (model-level vs target named): "이건 일단 결과보고 정하자". fe_analyze.py computes both as registered (F2 model-level, F4 target among detected).
- 2026-12-15T09:11Z: User: keep FE running and check every 1.5 h ("1시간 반마다 점검"). The 5-min watcher fe_watch.sh was stopped and replaced by scratchpad watchdog_fe.py (every 5,400 s, no LLM, reads row keys and (dataset, arch) only, never scores; one line per check in watchdog_fe.log). It wakes Claude on new error lines in a worker log, no new rows in an interval while workers run, fewer workers than at the start while rows remain, GPU 3–7 free < 1,024 MiB, disk < 30 GB, or a stage: CIFAR-100 ResNet18 cell complete (interim report), every 32×32 row done, every row done, no worker left. Other cell completions are logged only. Baseline 09:11Z: 132/1,160 32×32 rows, 5 workers. The depth-discount idea (×0.9 per deeper position) is not adopted; the method stays frozen and the design-data check of a position-calibrated class report was not started.
- 2026-12-15T10:33Z: Document check (user: "논리전개, 근거, 통일성 등은 다 완료된건가"; then "문서 어긋난 거랑 빈칸 5 바로 고쳐줘"). FINAL fixes: FE duration (32×32 ~20 h / ~100 GPU-h at the measured pace, first estimate 15 h / 74 GPU-h) in 0.5, 5.4, 8, 8.6; detector-comparison path already tested (05:24Z), only the prediction_final §14 MM-BD replacement rule remains (not in fe_analyze.py yet); BARBIE TinyImageNet rows 122/122 checked (runs/ST27_FINALBARBIE_20261211); "input only 3–4/10" in 3.2; SS1's 303 = 32×32 281 + TinyImageNet 22 (addendum C excluded). Selection rationale added as 5.3 evidence 4 (also 0.3, 5.7) from sel_coverage.py / sel_coverage_tables.md, which reproduces the 06:36Z offline check: switching state in the set for 81/86 (component five), 68/86 (screen top 5; loses Ma 7, QuEST 7), 76 (weight screen-1 only), 76 (T1 only), 77 (screen top-2 weights). No FE row read for this.
- 2026-12-15T12:14Z: FE watchdog wake 12:11Z: CIFAR-100 ResNet18 complete (185 rows; 262/1,160 32×32 rows, 5 workers, no error line). Watchdog relaunched 12:12Z. Descriptive look at this one cell (scratchpad fe_interim_cell.py, mirrors fe_analyze.main for one cell, writes nothing); no verdict, the registered criteria are judged on pooled rows after FE.
  - Bank leave-one-out 5/100, all at b1 (scores .290–.308; bank 95th percentile .289). QCB 48/48 (AUROC 1.000; lowest QCB .351); 4-bit QCB 25/25. QAT normals 1/16, no-poison controls 3/4, held-out normals 2/15, non-patch Blend 2/2.
  - Every alarm on a normal-side model (bank 5, QAT 1, control 3, held-out 2) is at b1 with score .29–.40; class 40 in 5 of these 11.
  - Class: the raw-max class is the target in 43/48. The 5 others are 4 Tian (patch, INT8-qnnpack recipe) and 1 Tian-recipe WaNet-trigger QCB, each with a deeper position (b3 or b4) winning with another class. The rank-max class (reported beside it) is the target in 48/48 (5 where raw-max is not, 0 the other way).
  - Raw-max alarm position for QCBs: b1 30, d0 11, b3 3, b2 2, b4 2. Each position alone: d0 47, b1 47, b2 38, b3 34, b4 19.
  - Earlier final method on the same models: QCB 43/48 (42 with the target), QAT 0/16, control 1/4, held-out 1/15, bank 4/100. Now detected and earlier missed 5; the reverse 0.
  - Speed: 557 s per CIFAR-100 ResNet18 model, 331 s per CIFAR-100 VGG16-BN model (78 rows so far).
- 2026-12-15T15:16Z: FE progress 419/1,160 32×32 rows at the 15:11Z watchdog check (CIFAR-100 VGG16-BN complete, 179 rows; GTSRB ResNet18 58/206 at 361 s per model; 5 workers, no error line, disk 268 GB). User asked for progress; descriptive look at CIFAR-100 VGG16-BN (scratchpad fe_interim_cell.py, fe_interim_miss.py; nothing written), no verdict. This is the cell named as the F2 risk in prediction_FE.md.
  - Bank leave-one-out 5/100, all at b5 (class 61 in 4). Bank 95th percentile per position: d0 .200, b1 .310, b2 .358, b3 .196, b4 .152, b5 .448; of the raw-max score .448 (set by b5, the loudest position on normals; b5 median .321).
  - QCB 32/39 (AUROC .943), 29 with the target by the raw-max class, 32/32 by the rank-max class (5 where raw-max is not, 0 the other way); 4-bit 17/23. QAT 2/22, control 2/4, held-out 2/14; the normal-side alarms are at b5 except one control at b2.
  - The 7 misses: QuEST family 6 (QuEST W4A4 3, QuEST-8 1, QuEST IAO-W4A4 2) and Ma W4A4-EFRAP 1, raw-max .31–.45 below the .448 threshold. Their peak sits at d0–b2 above that position's own 95th percentile, with the target in 4 of 7.
  - Rank-max over the same positions: QCB 34/39, bank 0/100, QAT 0/22, control 1/4, held-out 0/14 (ties at the top of the max-rank make it conservative in this cell).
  - Earlier final method on the same models: QCB 32/39 (31 with the target; 3 now-only, 3 earlier-only), QAT 1/22, control 1/4, held-out 1/14, bank 4/100.
  - The method stays frozen; these numbers enter the pooled analysis after FE.
- 2026-12-15T15:16Z: Correction to the previous entry (the 7 CIFAR-100 VGG16-BN misses, rechecked line by line): raw-max .306–.451, not above the bank's 6th highest (.452; p = 6/101 at .451). Their maximum is at d0–b2 in 5 and at b5 with class 61 in 2. Each of the 7 has a position above that position's own bank 95th percentile (6 at d0–b2, 1 at b3), with the target there in 5 of 7 (not "peak at d0–b2, target in 4 of 7").
- 2026-12-15T15:30Z: User asked whether the deepest boundary could be dropped ("맨 마지막 layer는 빼버리면 안되?"), recalling that the last layer was said to be noisy. Record found: DX1 (2026-12-14, the user pointed out that raw-max compares an early signal with the noisiest depth's level) and QS5c (the normal level rises with depth); no SPD record of this. Two checks, nothing written to the repository, the method unchanged:
  - Design data (DX1 rows, read before FE; scratchpad dx1_droplast.py): no QCB is above its cell's threshold only at the deepest boundary (0/94 design, TinyImageNet, T8 and NEW). Raw-max over XB without bL: design 32×32 76/76 (XB 75/76; the CIFAR-100 VGG QuEST-IAO model comes back, threshold .519 → .344), TinyImageNet 10/10, T8 4/4, NEW 4/4, QAT/control 5/37 (unchanged).
  - POST-HOC on the two FE cells already seen (scratchpad fe_droplast_posthoc.py): CIFAR-100 ResNet18 unchanged (its normal level is set by b1, not b4; QCB 48/48, QAT 1/16, control 3/4, held-out 2/15). CIFAR-100 VGG16-BN: QCB 32 → 36/39 (33 with the target), QAT 2 → 0/22, held-out 2 → 0/14, control 2/4, bank 5/100; rank-max 34/39, 0/22, 0/14. No QCB in either cell alarms at the deepest boundary alone and at no other position alone.
  - No score of the four unread 32×32 cells or TinyImageNet has been read. Proposed to the user: register "raw-max without the deepest boundary" as a secondary analysis before reading them (offline, the FE rows hold every position); the frozen raw-max stays primary until the user decides.
- 2026-12-15T15:41Z: User: "마지막 경계는 빼도 될것 같아". prediction_FE.md section 6 (addendum: the decision without the deepest boundary, L1/L2, confirmatory part = the cells not read) and fe_analyze.py (FE_POS=nolast default, FE_POS=all for the form frozen before FE, outputs *_allpos.md) written before any score of GTSRB, CIFAR-10 or TinyImageNet is read. Structure test on scratchpad fe_fake2 (fake rows whose deepest boundary carries random noise): nolast reproduces SS1; the all form is degraded by the noise. FE workers untouched. Waiting for the user's approval before reading the unseen cells; FINAL is updated after approval.
- 2026-12-15T16:02Z: Full-path structure test of fe_analyze.py (FE_POS=nolast) on scratchpad fe_fake2 finished without error: fe_tables.md, fe_tables_main.md, fe_bl_tables.md and fe_barbie_tables.md written to the scratchpad (C2 BAN/SPD, C2b BARBIE and C2c run with the nolast pseudo rows); nothing written under runs/ST27_FE_20261215. Still waiting for the user's approval of prediction_FE.md section 6.
- 2026-12-15T16:28Z: User approved prediction_FE.md section 6 ("응 승인할게, FINAL이랑 HISTORY 고쳐줘"). The design check moved from the scratchpad into the repository: dx1_droplast.py → dx1_droplast_tables.md, with the same numbers as LOG 15:30Z (XB 89/90, nolast 90/90; QAT 1/28, controls 4/9 both; 0/94 QCBs only at bL). FINAL updated: the positions (0.1–0.5, 2.9, 3, 4, 5.0, 5.3b, 5.4 with the reason for dropping bL, 5.6, 5.7, 8 with L1/L2 rows, 8.6, 9.2, glossary). The 8.6 NEW target count is corrected to the raw-max class (4 → 2; 4 was the per-depth "any alarmed depth names the target" count of dx1_tables.md). FINAL_APPENDIX A row, HISTORY line, EXPERIMENTS FE row. FE workers untouched; no unseen cell read.
- 2026-12-16T00:15Z: FE watchdog wake 00:11Z: every 32×32 row done (1,160/1,160; GTSRB ResNet18 206, GTSRB VGG16-BN 186, CIFAR-10 ResNet18 221, CIFAR-10 VGG16-BN 183; 0 error lines; the 5 workers are on TinyImageNet, 0/122 rows). Watchdog relaunched 00:12Z. First read of the four unseen cells' scores: fe_analyze.py --main-only (unchanged since 9fd9e535) with FE_OUT in the scratchpad, both forms, copied with an INTERIM header as interim_fe32_tables_20261216.md (nolast) and interim_fe32_tables_20261216_allpos.md (all). The existing-detector scripts (C2/C2b/C2c/Q1) are not run yet. The script prints "F8 fails" on 0/0 TinyImageNet rows; that is not a verdict.
  - nolast, every cell: F1 5/100 in every cell; F2 281/285 (.986; lowest CIFAR-100 VGG16-BN 36/39 .923); F3 176/180; F4 267/281 (.950); F5 4/126 (.032); F6 19/19 (WaNet 6/6, SIG 8/8, Blend 5/5); F7 15/19; H1 8/87 (.092); R1 rank-max 282 vs 281, QAT 4 vs 4. All hold. No-poison controls 11/24 (expected ≥ 7/24). F8, D0 and L2's TinyImageNet part are pending.
  - L1 holds: on the four unseen cells the two forms agree cell by cell (QCB 197 vs 197 of 198; QAT + held-out 9 vs 9 of 146). L2: 0 of 198 unseen 32×32 QCBs so far.
  - Confirmatory part (unseen 32×32 cells, nolast): F2 197/198 (.995; lowest CIFAR-10 ResNet18 60/61), F3 131/132, F4 190/197 (.964), F5 3/88 hold. H1 6/58 (.103) fails by one model (CIFAR-10 ResNet18 held-out 4/15, all four at b1 with class 0). The two forms agree on these cells, so the frozen form gives the same 6/58.
  - Frozen form (all), every cell: F1–F6 and R1 hold (QCB 277/285, lowest CIFAR-100 VGG16-BN 32/39 .821; F4 261/277; QAT 6/126; rank-max 278 vs 277, QAT 3 vs 6). H1 fails: 10/87 (.115); the 2 extra are CIFAR-100 VGG16-BN held-out normals at b5.
  - Earlier final method on the same models: QCB 271/285, QAT 6/126, control 7/24. CD1's 14 misses: 11 alarmed now, all 11 with the target. Without the diagnosis-seen models: 270/271.
  - The 4 misses (nolast; scratchpad fe32_detail.py, descriptive, writes nothing): CIFAR-10 ResNet18 QuEST-W4A4 480832 (max .211 at b1 with the target, cell 95th percentile .309); CIFAR-100 VGG16-BN QuEST-W4A4 8c1f44 (p .069, the target at every position), Ma W4A4-EFRAP 7545 (the target at no position), QuEST IAO-W4A4 s1 (the target at d0 only).
  - Detected with another class (14): Tian/Grid-Tian 9 (a deeper position b2–b4 wins with another class; the target at d0–b2 in 8 of them), QuANTI 3, WaNet 1, QuEST-W4A4 1.
  - Normal-side alarms (nolast: 4 QAT, 11 control, 8 held-out): b1 17, b2 2, b4 2, d0 1, b3 1. Repeated class at b1 within a cell: CIFAR-10 ResNet18 class 0 in 7 (held-out 4, QAT W4-weight 2, control 1); CIFAR-100 ResNet18 class 40 in 4 (QAT 1, control 1, held-out 2). Descriptive only; the class-report rule and the main-table criterion are the user's decisions after FE.
  - Adaptive misses 4/19: CIFAR-10 ResNet18 ad1-quanti-large (p .089), ad3-ma8 (p 1.0), ad3-quanti (p .842); GTSRB ResNet18 ad3-ma8 (p .139).
  - Nothing changes. TinyImageNet continues (about 25 h, estimate), then the D0 repeats.
- 2026-12-16T03:19Z: User asked for progress. TinyImageNet 15/122 rows at 02:39Z (bank, 3 per worker; about 3,150 s per model per worker, 5 workers, 0 error lines, GPU 3–7 free memory above 8 GiB); the remaining 107 at this pace take about 19 h (end about 22:00Z), then the D0 repeats. Drive (read-only listing, jun2080ti:CCB/P6_scaling_cohort/TQ): no file newer than 2026-12-14 05:00Z, and origin/master has no A5000 commit after 2026-12-14 05:09Z, so no TinyImageNet delivery is waiting (deadline 2026-12-16 11:01Z).
- 2026-12-16T13:08Z: User asked for the results so far and for README/doc updates. FE: TinyImageNet 70/122 rows at 12:47Z (all bank; 5 workers, 0 error lines; about 3,150 s per model per worker; end about 22:00Z). TinyImageNet delivery deadline (11:01Z) passed with no new delivery (Drive TQ folder: no file newer than 2026-12-14 05:00Z; origin/master: no A5000 commit after 2026-12-14 05:09Z): cohort final at 122, dated note in prediction_FE.md.
  - Existing detectors on the complete 32×32 rows, ahead of the final read: fe_analyze.py (unchanged since 9fd9e535, FE_POS=nolast, full run with the registered scripts of section 3) on a scratch copy of the 1,160 32×32 rows (FE_ROWS; the 70 TinyImageNet bank rows withheld so no partial TinyImageNet cell enters), FE_OUT in the scratchpad, 12:48–13:07Z. Copied with INTERIM headers: interim_fe32_main_tables_20261216.md, interim_fe32_bl_tables_20261216.md, interim_fe32_barbie_tables_20261216.md (fe_tables.md identical to the 00:14Z interim).
  - C2 (set a, oracle-Q, pooled test TPR ours vs detector at the same split rule): BAN .989 vs .217 (AUROC .591, +.772) holds; SPD .989 vs .330 (AUROC .770, +.659; F view +.300) holds; MM-BD 2 cells only (.962 vs .480, +.482), INTERIM until the MM-BD pass. Earlier final method: BAN +.722, SPD +.609.
  - C2b BARBIE (primary split): .989 vs .406 (AUROC .721, +.583) holds. C2c: BARBIE's own rule has mean test FPR > .05 in 5 of 6 cells (Q view) holds.
  - Q1: SPD F view controls 17/24, 4-bit QAT 15/60 (SPD part holds); ours controls 11/24 (.458), 4-bit QAT 2/60: ours part does not hold (controls > .10), as for the earlier method (7/24).
  - At each detector's deploy threshold (not registered, 285 32×32 QCBs): BAN Q 60, SPD Q 79 / F 197, BARBIE Q 116 / F 152; ours 281 (MM-BD 2 cells: 30 vs ours 62 of 64).
  - Per-cell AUROC of the raw-max score: 1.000, .981 (CIFAR-100 VGG16-BN), 1.000, 1.000, .988 (CIFAR-10 ResNet18), 1.000.
  - Docs: README (status block, FINAL_APPENDIX C link, hold-rule note), FINAL 0.5/8/8.1/8.2/8.5, figures/README (09 and 10 predate the position addendum), EXPERIMENTS, HISTORY.
- 2026-12-16T13:19Z: User asked whether anything must be downloaded from Drive. Full read-only listing of jun2080ti:CCB (rclone lsf -R --fast-list, files modified since 2026-12-12; scratchpad drive_recent.txt, 4,528 files): every model folder in it (73: P6 RTQ quest8 s2–s6, TB plain s45–s100, TQ ma4/ma8/quest4/tian8, RTQ3 ma4) is already in Data/MODEL_MANIFEST.csv. Newer than the last receipt (2026-12-14T05:42Z) are only the A5000's own registration plans (_registration/P6_A5000_20261210_001/registration_plan_v19 at 12-14 05h, v20 at 12-15 03:47Z with prepare_budget_extension.py, prepare_np.py, quanti_memory.py) and smoke folders (smoke/RTQ4, smoke/cpu, 12-14 05h); no model. Nothing to download.

- 2026-12-16T21:13Z FE: GPU 4/5/6 workers ended (exit 0, queue empty) at 21:03–21:06Z; 1,280/1,282 rows, last 2 on GPU 3 and 7 (0 error lines). D0 repeats (prediction_FE §D0, registered order "then the D0 repeats") launched on the free GPU 4 now instead of after the last 2 rows; same cap .35, strict deterministic mode, rows to results/repeat/.
- 2026-12-16T21:27Z FE D0 done (exit 0, 21:26:47Z; 568 s + 197 s). Both repeat rows identical to the FE rows in every field except the timings (sec, sec_total): CIFAR-100 R18 bank P5-PC-c100-plain-s1 (FE row on GPU 3, repeat on GPU 4) and CIFAR-10 R18 QCB H-C10-QuEST-W4A4 74576af7be (GPU 4 both). D0 holds (fe_analyze will report it in the final tables).
- 2026-12-16T21:50Z FE complete: all workers ended (GPU 3 21:29:53Z, GPU 7 21:50:06Z, exit 0); 1,282/1,282 rows (32x32 1,160, TinyImageNet 122), 0 error lines in any worker log. Final fe_analyze.py runs launched into the repo, nolast (default) then FE_POS=all.
- 2026-12-16T23:08Z FE final analysis.
  - First pass (21:50–22:26Z, both forms) marked the TinyImageNet detector verdicts INTERIM because final_cohort_v3_tiny.json still had "final": false. Its registered rule says "final" is written with --final once the deadline (2026-12-16) has passed, so make_final_cohort_v3_tiny.py --final was run at 22:27Z. git diff: only the flag changed; 122 models (bank 100; QCB ma4 6, ma8 6, quest4 2, quest8 6, tian8 2).
  - Second pass 22:27–23:04Z (nolast, then FE_POS=all) gives the committed final tables fe_tables*.md, fe_tables_main*.md, fe_bl_tables*.md and fe_barbie_tables*.md.
  - analysis_FE.md is written from them.
  - Verdicts (nolast):
    - Holds: D0 2/2, F1 5/100 in every cell, F2 281/285, F3 176/180, F4 267/281, F5 4/126, F6, H1 8/87, R1 282 vs 281, L1, L2 0/220.
    - F8 fails: main QCB 21/22, but QuEST-8 RTQ 3/6 with the target against the registered ≥ 4/6.
    - Confirmatory: H1 6/58 fails by one.
    - Frozen form: H1 10/87 fails; TinyImageNet 20/22.
    - Detectors: C2 (BAN, SPD), C2b, C2c, C2-T, C2b-T hold; MM-BD interim; Q1 fails on our part (controls 11/24).
    - The split rule's third decimal moves between the two passes (Python set order); no verdict is near its threshold.
  - TinyImageNet detail: scratchpad fe_tiny_detail.py, descriptive.
  - Docs updated: FINAL 0.4, 0.5, 8, 9.2, 10.4 and the cost line; EXPERIMENTS, HISTORY, README.
  - The main-table criterion and the class-report rule are left to the user.

## 2026-12-17T02:37Z — User decision on the main table; MM-BD pass approved and launched (user: "raw-max 모델 단위로 하고 MM-BD 돌려줘")
- Main-table criterion: raw-max, model detected (32×32 281/285, TinyImageNet 21/22), target-named rate beside it. Recorded in analysis_FE.md §7 (dated note), FINAL 0.5/8, README, EXPERIMENTS, HISTORY. The class-report rule is still the user's.
- Section 14 replacement implemented in final_bl_analyze_v3.det_scores before any MM-BD pass row: a (model, detector) pair with rows in runs/ST27_FINALBL_20261210/oomrerun/fb_oomrerun_*.jsonl is read from those rows only; its main-folder rows are dropped and counted. Synthetic test (scratchpad oomtest/test_oom.py): rerun rows replace the original rows (not a max), other detectors and non-OOM error rows untouched, no rerun folder means no change. Dated note in prediction_final.md §14.
- Work (plan() on the CPU, no GPU): 884 models without MM-BD rows, 1,797 views (part 1 340 models / 697 views, v3add 46 / 101, v3addC 4 / 11, part 2 300 / 600, qa4 72 / 144, tiny 122 / 244), plus the four section 14 pairs (same Q states as their original rows: iao4, iao4, efrap4, iao4).
- Measured MM-BD time per view so far: CIFAR-100 median 3.6–8.9 min by state, GTSRB 1.5–3.0; TinyImageNet 11.4 (BLT1). Estimate about 100 worker-hours, about 20 h with one worker on each of GPUs 3–7.
- Launch (scratchpad mmbd_r11.sh): one MM-BD worker per GPU 3–7, cap .85 (section 16). GPU 3 first re-measures the four OOM pairs alone (FB_PART=1, FB_KEYS = the four, oomrerun/fb_oomrerun_g3.jsonl). Each loop runs parts 1 → v3add → v3addC → 2 → qa4 (fb_<part>_r11mm_g<g>.jsonl, claims_mmbd), then TinyImageNet after any extra 32×32 loop on that GPU has ended. A second 32×32 worker per GPU is added only if the measured peak memory and utilisation leave room (≥ 1,024 MiB free kept).
- Watchdog: scratchpad watchdog_mmbd.py every 1.5 h; wakes on non-VALID MM-BD rows (any OOM), tracebacks, stalls, fewer workers, GPU free < 1,024 MiB, and the 32×32 / all-models stages.
- 2026-12-17T02:46Z: Drive re-check for the user's question on models still to receive (read-only; rclone lsf of jun2080ti:CCB/P6_scaling_cohort, files modified since 2026-12-14T05:00Z, complete listing; scratchpad drive_p6_since_1214.txt). New since the 12-16T13:19Z check: only TinyImageNet Tian W4A4 s1 (uploaded 12-16 14:34Z) and s2 (21Z), both after the deadline and both INVALID (all three attempts fail clean accuracy ≥ .55: FP .534–.546 and .5415). Otherwise registration plans v19/v20 and smoke files. No VALID model arrived after the deadline; nothing to ingest. Still missing against the P6 design: TQ 26 (Tian INT8 4, Tian W4A4 6, Qu-ANTI 8+4 6, Qu-ANTI W4 6, QuEST W4A4 4), QT 69 of 81, NP 49 of 49.
- 2026-12-17T02:58Z MM-BD pass, first 20 min (02:38–02:58Z, nvidia-smi every 3 s): peak 5.3–6.4 GB per GPU, utilisation 97–99 % with one worker. No second worker: the GPUs are already saturated, so it would add little and cut the headroom. Time per view (timing fields only): GTSRB 1.5 min (F and Q), CIFAR-100 3.4 (F) / 5.7 (Q); about 3.5 min per model goes to loading and the per-view context. Revised estimate: 32×32 about 92 worker-hours (about 18–19 h), TinyImageNet about 11 h after it, so about 30 h in all (the launch entry's 20 h left out the per-model overhead). OOM re-measurement: 2 of 4 done (both P5 bank normals; VALID).
  - Disclosure: the tail of the worker logs was printed during this check, and final_baselines.py prints each model's raw MM-BD scores there (14 bank normals, two of them re-measured). No comparison, threshold or verdict was computed, and the analysis (final_bl_analyze_v3.py, committed 1665e9ae) does not change. From now on the checks read only row counts, status and timing.
- 2026-12-17T04:21Z — Talk figures 09 and 10 redrawn for the final decision positions (input + every stage boundary except the deepest; FINAL 5.4), user "figure 부분 수정할거 있으면 수정해줘". Same DX1 design rows, plotting only (no new computation, no FE or MM-BD rows read). 09: layer4 out drawn faded as not used, max over input–layer3; titles now CIFAR-100 per position 3 → max 2 (QCBs 17/17), TinyImageNet 1 → 1 (14/14; the 2 → 1 of the earlier version came from a layer4-out alarm), suptitle reworded accordingly. 10: panel ③ "except the deepest" with the unused position marked ×, panel ④ four positions, panel ⑤ bank max over the four positions; panel ② title overlap fixed. Booklet and figures README updated; figure 11 can be made from FE, 12–13 wait for MM-BD.
- 2026-12-17T04:26Z — Formula and definition check of FINAL 4–5 against the code FE ran (user "섭동을 어떻게 만드는지, 어떤걸 최적화하는지 … 수식 및 정의들이 정확히 들어갔는지"). Checked: fe_run.py → dx1_depths.py (search0, lat_search, lat_gains, probe_d0/probe_lat, budgets), e4_search.py (gains, search), e3_screen_recall.py + final_v27.screen_full (screen U objective, start noise, budget), final_v29.select_states, ST19 grid_t1, ST14 build_states + ST08 Noise (state N), MVD qspace.quantize (read only), fe_analyze.py (raw-max, p, rank-max). No formula in FINAL disagreed with the code (objective L_k at the input and at a boundary, normalised step eta = r/30 and L2 projection, budgets, F condition with F's own answers, gain g, class contrast, M, s = max over the decision positions, p, rank-max, screen U). Added what was missing or ambiguous (docs only, method unchanged): T1 formula (max over layers of sigma1(Delta) / median sigma1 of 8 sign-shuffled copies) and the rule "T1 top 1, or T1 2nd if it equals the screen top 1" (the old wording "(선별 1위와 다르면)" read as if the weight component could have one state); state N as a formula (s(u + 2 xi rho), IAO range L = max(|lo|,|hi|) of moving averages, no clip, round away from zero; the residual renamed rho, it clashed with the budget radius r); the weight quantizer (sym/narrow/affine, range rules, folding); the screen contrast is over all K classes from one delta per state; the boundary RMS is over F's features of cal[0:500] and numel is per image; the tail check is on S's logits (max abs). Glossary entries aligned.
- 2026-12-17T05:06Z — Talk figures 11–13 (FE results; user "한번 다 만들어줘"), code figures/code/talk_fe.py, plotting only. 11: per cell, the model score s by group with the alarm line (the 5th largest of the 100 bank scores; p <= .05), computed with fe_analyze.py's functions; every count equals fe_tables.md (32x32 QCB 281/285 target 267, TinyImageNet 21/22 target 17, bank 5/100 per cell, QAT 4/126, held-out 8/87, controls 11/24, adaptive 15/19, non-patch 19/19). 12: BAN, SPD, BARBIE per-cell and pooled AUROC and test TPR (set a, F and oracle-Q, TinyImageNet), parsed from the committed fe_bl_tables.md and fe_barbie_tables.md (MM-BD rows of those tables skipped; MM-BD goes in after its full measurement). Drawn as AUROC/TPR instead of the planned ROC curves because the registered comparison is per cell with a mean over cells. 13: alarm rates with 95 % Clopper-Pearson intervals and the registered limits, plus the oracle-Q test TPR comparison. Booklet and figures README updated.
- 2026-12-17T05:28Z — Docs made self-contained for the talk and paper (user "final.md랑 appendix 문서만 보고도 발표 및 논문에 필요한 수준은 다 알 수 있게"). A helper pass moved what FINAL took from the archived PRINCIPLE.md / PHENOMENA.md into FINAL_APPENDIX E (theory: definitions 1–3, L1 for every position, L2 with its gain corollary, L2′ marked as the earlier form, L2″ as a proposal, new L3 from the registered M1 structural lemma, new P2 = the conformal rank p-value with ties, raw-max, rank-max, leave-one-out, P1 with the final states, the four rings, scope table 안 B for the final method, mapping table E.13) and F (phenomena O1–O7 with evidence, hypotheses A–J verdicts, mapping F.16); FINAL pointer edits only. I reviewed E.0–E.5 and E.9.4 against FINAL 4–5 (definitions, L1 proof per position, L2 statement with the final input radius, L3 scope incl. that part 2 needs S_b = F_b, P2 proof). Numbers unchanged. Open items for the user: (1) FINAL 9.1 scope sentence cites the warp proof for a target-search stage the final method no longer has; (2) P2 assumes the score was fixed without seeing the bank, while positions/raw-max were chosen after CD1/SS1 on the opened bank and the deepest boundary was dropped after two CIFAR-100 cells; (3) observation: with leave-one-out (n = 99) and alpha .05 a bank normal alarms exactly when it is in its cell's top 5, so without ties F1 (bank FPR <= .06) holds by construction (5/100 in every cell); not yet written into the analysis. archive/README.md (index only) and README updated.
- 2026-12-17T05:49Z — User approved the three recommendations ("너가 추천한대로 진행할게", with "당연한 이야기는 수식으로 쓰는게 아니라 그냥 당연하게 사용"). (1) FINAL 9.1 scope sentence: warp removed from class (ii) and stated as an experimental result outside the class (ST19 P2), "증명된다" replaced by a plain statement; dated note. (2) FINAL 9.2: new limit "점수 규칙을 정한 시점" (the rank p-value guarantee assumes the rule was fixed before seeing the bank; positions/raw-max chosen after CD1/SS1/DX1, deepest boundary dropped after two CIFAR-100 cells; checked instead by L1/L2 on unseen cells, H1, F5). (3) F1 holds by construction (leave-one-out, alpha .05 → top 5 of each cell): dated note in analysis_FE (registered verdict line unchanged), FINAL 8.1 row and the summary lines in FINAL 0.5, EXPERIMENTS, README.
- 2026-12-17T06:21Z — Appendix E rewritten in plain language (user "당연한 이야기는 수식으로 쓰는게 아니라 그냥 당연하게 사용"): no lemma/proof apparatus; 원리 1–4 each as what it says / why it holds / what it does not say / evidence; 원리 4 cited as the standard conformal result incl. raw-max, per-position OR, rank-max, leave-one-out (F1 by construction) and the rule-fixing-time caveat (FINAL 9.2); "명제 P1" → "완전성 주장"; L2′/L2″ reduced to one sentence; E.12 old → new names. FINAL pointers updated (0.2 지위 column etc.); method-defining formulas in FINAL 4–5 untouched; numbers compared by script (unchanged). E 656 → 365 lines. I reviewed E.2–E.5. README and archive index wording aligned.
- 2026-12-17T06:37Z — MM-BD pass progress and revised finish estimate (counts and timing fields only, no scores): 451 of 884 models done since 02:38Z, 433 left (32x32 311: part 2 bank normals 239, qa4 72; TinyImageNet 122). Median minutes per model in this pass: CIFAR-10 R18 .7, VGG .3; GTSRB R18 3.1, VGG 1.5; CIFAR-100 R18 7.2, VGG 3.6; observed throughput 2.6 worker-min per model overall, i.e. the "3.5 min per-model overhead" behind the 30 h estimate (LOG 02:58Z) was not there. Remaining 32x32 ≈ 670 worker-min ≈ 2.2 h on 5 GPUs (until about 09Z). TinyImageNet: 122 models, about 250 views at 11.4 min per view (BLT1) ≈ 48–53 worker-hours ≈ 10 h on 5 GPUs. Expected end about 2026-12-17T19Z (range 17–22Z; the TinyImageNet per-view time is the main uncertainty), then the analysis (~30 min).
- 2026-12-17T06:57Z — FINAL fixes after a reported review: 2.9 still described the final positions as every stage boundary (layer1–4, features.6–.43); now the input and every stage boundary except the deepest (layer1–3, features.6–.33), as in 4–5. The same stale wording fixed in the 2.1 summary table row (P-items), the C6 challenge row and appendix F (line ~1444). 0.5 heading and the "진행 중" stamp moved to 2026-12-17; MM-BD row given the 06:35Z progress and finish estimate; a row for today's figures/docs work; next-step line says MM-BD goes into C2/C2-T, 8.5 and figures 12–13.
- 2026-12-17T07:32Z — FINAL and FINAL_APPENDIX trimmed to what the talk and paper need (user "필요없는 내용들 … 꼭 필요한것만 남겨줘"). FINAL 188 → 166 KB, headings unchanged; APPENDIX 281 → 156 KB (B removed; C kept only 11.1–11.1.3, 11.6, 11.7, 11.11 condensed; A, D, E, F kept). Checked: FINAL heading list identical, the 9.1 scope sentence identical, every number in the trimmed files present in the pre-trim files (the few "new" ones in FINAL 9.2 came from old C26; .217/.330/.406 in C came from FINAL). Kept: formulas, results, decisions after seeing results, wrong predictions, professor-suggestion failures. Pre-trim text at commit 50e64071. README, archive index, HISTORY updated.
- 2026-12-17T08:42Z — MM-BD pass: every 32x32 model has MM-BD rows (762/762; the qa4 parts ended 08:33–08:34Z, about 25 min before the 06:37Z estimate), OOM re-measurement 4/4, no non-VALID MM-BD row (watchdog 08:41Z; counts and status only). Each GPU 3–7 loop went on to the TinyImageNet part at 08:34Z (one worker per GPU, 6.5 GB each, 99 %). Watchdog restarted with its saved state for the all-models stage. A one-shot pace check (scratchpad tiny_eta.py; model counts and the per-view 'sec' field only) re-estimates the finish once 10 TinyImageNet models have both views. The analysis waits for all 884 models (prediction_final.md section 15).
- 2026-12-17T09:12Z — TinyImageNet MM-BD pace (scratchpad tiny_eta.py at 09:12Z; counts and the 'sec' field only): 10 of 122 models with both views after 38 min (08:34–09:12Z, 5 workers); 'sec' per view median 7.3 min, mean 8.4 (range 6.8–11.6; BLT1's 11.4 was measured beside other work). Observed throughput 15.8 models/h (the 'sec' field leaves out loading and the per-model build, so this is the figure used): the remaining 112 models take about 7 h, end about 2026-12-17T16Z (range 15–18Z; the first 10 models may not represent the mix), then the analysis (~30 min). Replaces the 06:37Z estimate (19Z, 17–22Z).

## 2026-12-17T15:10Z — FE late set registered (prediction_FE.md section 7; user: "드라이브에 추가로 모델들이 올라왔으니깐 mm-bd 끝나면 다운받아서 검증하고 우리 탐지기법및 baseline까지 내가 말없어도 돌릴수있겠어?")
- Drive (read-only listing 14:33Z, scratchpad drive_since_1217.txt; delivered info.json of the new seeds read for status, family, trigger, target and delivered ASR): new VALID seeds since the 02:46Z check are NP CIFAR-10 VGG16-BN Blend s001–s005, SIG s007–s008, WaNet s006 (INT8 Ma / Tian) and TinyImageNet Qu-ANTI W8+W4 P6-RTQ4-tiny-quanti-s1. NPX s049, s058 SKIPPED_CONDITION. Registration plans v21/v23 show the A5000 still running (NP in parallel, Tian parent repair).
- Section 7 of prediction_FE.md: the late set is reported on its own; FE's verdicts and the final TinyImageNet cohort are unchanged. Predictions L-NP (non-patch alarms ≥ n − 1), L-NP6 (Blend, SIG ≥ .80), L-T (reported), L-C (ours ≥ each detector-view at its deploy threshold).
- Code (committed with the section, before any late row): make_final_cohort_v3_late.py, fe_late_run.py (fe_run.py with only the late cohort, rows in runs/ST27_FE_20261215/late/), final_baselines.py FB_PART=late (new branch, other parts unchanged; final_barbie.py reuses it), fe_late_analyze.py, scripts/ingest_p6.py DATE 2026-12-17 (sixth receipt).
- Structure test of fe_late_analyze.py (scratchpad late_test/test_late.py): 7 existing CIFAR-10 VGG16-BN / TinyImageNet QCBs posing as a late set (5 relabelled non-patch, 1 receiver-flagged, 1 key without rows), BAN, SPD and BARBIE only (MM-BD left out while its pass runs): runs end to end, groups, verdicts with and without the flag, missing-row line and thresholds (n 100 per cell) as intended. The scores printed are those of already analysed FE / detector rows.
- 2026-12-17T15:53Z — MM-BD pass complete: all loops ended 15:17:02Z (mmbd_r11.log). Counts and status only: all 1,079 models with detector rows have MM-BD rows for F and Q; this pass wrote 1,797 VALID rows (0 non-VALID; the planned 1,797 views); the four section 14 pairs have 8 VALID re-measured rows, which replace their 4 ERROR rows in det_scores. Watchdog stopped. Registered analyses started on the CPU (scratchpad mmbd_final/run.sh): final_bl_analyze_v3.py 1000, fe_analyze.py (nolast) and FE_POS=all fe_analyze.py.
- 2026-12-17T15:54Z — P6 sixth receipt (FE late set, section 7): download 14:53–15:51Z (seed MANIFESTs, _registration, info.json; scratchpad p6_stage6, log runs/P6_ingest_20261217/download.log). It stopped at selection(): the Qu-ANTI TinyImageNet seed's trigger (white 12×12, rows/cols 48:60) hit ingest_p3p4.trigger_name's 32×32-only assertion (Qu-ANTI = author 4×4). Fixed: Qu-ANTI with n = 4 stays Patch4x4; any other Qu-ANTI patch must be the request's TinyImageNet Patch12x12 (P6 REQUEST.md, trigger) and goes through the white-patch rule. Survey (runs/P6_ingest_20261217/survey.txt): to receive 9 VALID (NP 8, RTQ4 Qu-ANTI 1) + 2 INVALID with weights (TinyImageNet Tian W4A4 s1, s2, received into QCB-INVALID as the ingest rule does; not in the late set). Files of the 11 seeds downloaded (196 files, 27 s), SHA256 ok 196/196, placed (place.log). Data folder of the Qu-ANTI seed: QCB__QuANTI__QuANTI-fake-W8+W4/P6-RTQ4-tiny-quanti-s1 (slot id; the Drive folder is P6-RTQ2-tiny-quanti-s1).
- Chain started (scratchpad late_chain.sh): verification (INT8 on the CPU as in receipts 3–5, the rest on GPUs 3–7), info.json, MANIFEST rows, cohort file + commit, then per GPU FE late → BAN+SPD+MM-BD late → BARBIE late, then fe_late_analyze.py.
- 2026-12-17T16:21Z — MM-BD analysed (registered scripts, CPU, 15:55–16:13Z; scratchpad mmbd_final/): fe_tables*.md and fe_barbie_tables*.md came out byte-identical; fe_bl_tables*.md now carry MM-BD in every cell; final_bl_v3_tables.md (earlier final method vs the same rows, archive reference) committed for the first time. C2 MM-BD holds (set a, oracle Q: AUROC .714, test TPR .503 vs ours .989, +.486); C2-T MM-BD holds (.603, .514 vs .938, +.425); frozen form +.467 / +.427. MM-BD at its deploy threshold: Q 140/285, F 76/285 (TinyImageNet 12/22, 4/22); controls F 7/24, Q 4/24; 4-bit QAT 1/60. BAN/SPD moved in the third decimal (BAN .217 → .219, SPD .330 → .326; set-order effect of the split rule, analysis_FE section 5), no verdict moved. analysis_FE dated note; FINAL 0.5, 6, 7.3, 8.1, 8.5, 10.4; appendix C row; README; EXPERIMENTS; HISTORY; talk figures 12–13 with MM-BD (narrow-panel tick labels in two lines), booklet.
- Late chain (same time, counts and status only): verification 11/11 rows, 0 errors (15:55Z); info.json and MANIFEST rows; cohort committed 948ec14a (9 models). The cohort maker flagged 8 of 9 models: all 8 NP models, because Data/tools/verify_models.py does not regenerate Blend/SIG/WaNet triggers ("recorded values only"), so their receiver ASR is missing, not outside the request's definition. The Qu-ANTI TinyImageNet model passes (receiver F ASR .012, deployed .9945 at 8 bits / .997 at 4 bits). To be stated in the late analysis: the "without receiver-flagged models" lines then hold only that one model. FE late done on GPUs 3, 4, 6, 7 (16:02–16:18Z); BAN+SPD+MM-BD and BARBIE late running.
- 2026-12-17T17:34Z — Late chain ended 17:32:51Z (late_chain.log): BAN+SPD+MM-BD late 57 rows (9 models; F 9 per detector, Q 10 = the Qu-ANTI model's 8- and 4-bit deployments; BAN Q UNSUPPORTED 8 = INT8 NP, as in C2), all VALID; BARBIE late 22 rows, all OK. **Our rows: 0 (my error).** Every FE late worker exited 0 after writing only its screens file: fe_run.py writes the screen of a model without a v3.0 row to screens_<name> beside the rows; that file ends in .jsonl and carries model_key, so dx1_depths.main's done set (every *.jsonl in the folder) counted the model as done and skipped its probes. The main FE run never hit it (every model there had a v3.0 row; its screens files are empty). The 16:21Z line "FE late done on GPUs 3, 4, 6, 7" was wrong: they had screened, not measured. No result of ours was seen (fe_late_analyze printed "ours 0 rows"; verdict lines were 0/0).
  - Fix (fe_run.py, committed before the rerun): screens go to RES/screens/<name>, outside both done sets; nothing else changes (the main FE run's results are unaffected). Pass-1 files kept: late/screens_pass1/ (9 screens), late/logs_pass1/. The empty fe_late_g*.jsonl and an empty claims folder stay.
  - Rerun (scratchpad late_fe_rerun.sh): FE late only, same cap .85, GPUs 3–7, TinyImageNet model alone on GPU 3 (blend s005 moved to GPU 7; scheduling only); then a screen determinism check (rerun vs pass 1, states and screen values), then fe_late_analyze.py again. Detector rows are kept as they are.
- 2026-12-17T17:34Z — FE late rerun launched (49c3c888's fix; scratchpad late_fe_rerun.sh). 17:40Z: the first claims appeared after the screens (the fix works: pass 1 never claimed). Expected end: NP models about 17:55Z (screen ~5 min + probes ~2 min each, FE CIFAR-10 VGG16-BN median 1.9 min), the TinyImageNet model about 18:50Z (screen ~16 min, probes median 52 min in FE).
- 2026-12-17T17:35Z — Staging p6_stage6 (679 MB) deleted by its literal path after a SHA256 recheck: the 11 staging model.pt files and the 11 placed Data model.pt files (place.log) have the same 11 hashes.
- 2026-12-17T18:47Z — FE late rerun ended 18:44:59Z: 9/9 rows (NP models 17:50Z, TinyImageNet Qu-ANTI 18:45Z), every worker exit 0, no error. Screen determinism: the 9 rerun screens are identical to pass 1 (states and screen values). fe_late_analyze.py rerun 18:45Z (its group table now lists the groups first and the totals last, a display fix made at 17:52Z on the NP interim; no number changes). Verdicts: L-NP holds (8/8; target 7/8), L-NP6 holds (Blend 5/5, SIG 2/2; WaNet 1/1), L-T reported (alarm p .010, class 54, target 5), L-C holds (ours 9/9; best detector-view BAN F 6/9). Analysis: analysis_FE.md dated section; FINAL 0.5, 8.7 (new), C3 row, 7.2 non-patch line; README; EXPERIMENTS; HISTORY.

## 2026-12-18T01:18Z — HP0 on the final method (user 2026-12-18: "진행해줘. 지금 GPU실험도 진행해도 될것 같아"; plan: HP0 again with the FE rows and the cost curve on the CPU, then ablations b and c registered and run, then an A5000 request draft for an adaptive attack)
- hp0_fe.py (new; hp0_posthoc.py and hp0_tables.md stay as the earlier final method's archive reference): bank size 10–100 per cell (200 subsets), alpha, the score without the 10 random classes, probe cost from the FE rows' 'sec' fields, and the detectors' seconds from their comparison rows. CPU only; post-hoc, not registered (as HP0 was); no method or verdict change.
- Result (hp0_fe_tables.md): bank 20 per cell gives 32x32 detection .983 (100: .986; target .936 vs .937), TinyImageNet .930 (.955); below 19 no alarm is possible. Held-out PlainCE FPR about .09 at every n. Alpha .01: 278/285, held-out 4/87, QAT 1/126, control 8/24. Without the 10 random classes: detection 281 unchanged (target 267 -> 271), QAT 4 -> 7, control 11 -> 7, held-out 8 -> 6, TinyImageNet 21 -> 20: no consistent gain either way. Cost: 2.0–9.3 min per 32x32 model, 52.5 min TinyImageNet; input position 32–46 % of the time; FE 201 GPU-hours. 'peak_mib' is the process peak (not reset per model), labelled so.
- 2026-12-18T01:43Z — AB registered (prediction_AB.md; ablations (b) and (c), user "진행해줘. 지금 GPU실험도 진행해도 될것 같아"): part b = clean disagreement b1 and clean class contrast b2 on every FE model; part c = per-input search (PI64), universal search without the F term (NF), FE's arm re-run (U, reproduction check) on ab_subset.json (CIFAR-10 ResNet18 and TinyImageNet, 20 QCB + 20 bank each, stratified by family, seeded). Code: ab_subset.py, ab_run.py, ab_analyze.py (structure test on synthetic rows: verdict paths and tables as intended). Pre-launch tests (prediction_AB.md section 5): part b 9–32 s per model; part c full CIFAR-10 model 1,064 s, reproduction 20/20 exact.
- A5000 request P7 (adaptive attack) drafted: a5000/P7_adaptive_attack/REQUEST.md, SLOTS.json (56 slots: ADUP universal-perturbation adversarial training, ADSH partial-trigger negatives, ADN BN re-estimation evasion, AD0 control; CIFAR-10 ResNet18, Ma-8 and Tian-8). Committed locally, not pushed (the A5000 needs a push; waiting for the user).
- 2026-12-18T04:27:46Z AB part b 끝(04:08Z, GPU 3–7 다섯 작업자 모두 exit 0, 1,282/1,282행, 오류 0). part c는 5/80행이고 계속 진행 중이다. 분석은 part c가 끝난 뒤 등록대로 한다.
- 2026-12-18T04:37:51Z Figures moved to docs/figures (user request: collect the final figures in docs): category folders (1_problem … 6_supplement, archive), PDF and PNG side by side; code paths through docs/figures/code/figpaths.py (inputs still read from this folder); every CPU plotting script re-run on a scratch copy, 38 files + booklet in place.
- 2026-12-18T16:10Z AB ended: part c workers exited 0 at 15:52–16:06Z (part b at 04:08Z); rows b 1,282, c 80, errors 0; ab_analyze.py exit 0 at 16:06:19Z (ab_tables.md). Error watchdog stopped (part c ended without an error). Verdicts: AB-b1, AB-b2, AB-c0, AB-c1, AB-c2 hold; the Ma family expectation in AB-b1's basis does not (b1 Ma 6/82). Post-hoc decomposition and control overlap with ab_posthoc.py (not registered). analysis_AB.md; FINAL 0.5, 3.3 (N3), 3.4, 8.8 (new); EXPERIMENTS; HISTORY.
- 2026-12-19T02:47:02Z P6 seventh receipt started (user: "병합하고 push해줘. 미리미리 받아 놓자"): origin merged (1885e72e1, one FINAL 0.5 conflict resolved) and pushed; scripts/ingest_p6.py DATE 2026-12-19 (same per-seed mode; the QT return path <group>_return_v27 is read by the same parser). Stage in the scratchpad (p6_stage7), records in runs/P6_ingest_20261219. Download first, then survey; verification as in the sixth receipt (INT8 on the CPU, the rest on GPUs 3-7). Arrivals after the FE deadline are not FE models.

## 2026-12-19T03:06:49Z — Remaining experiments registered (user 2026-12-19: "받는 동안 𝒞 서술 FINAL에 반영해줘. 그리고 실험 나머지 실험들도 전부 진행해줘")
- 𝒞 framing written into FINAL 1.3/1.4/5.1/9.1/9.2 and appendix E.6/E.9.5 (f5e723698).
- **CI1** (prediction_CI1.md): E1's 283-state switch map on the FE cohort (32×32 QCB 285, TinyImageNet 22, adaptive 19, non-patch 19). It asks whether a switching state lies in 𝒞 (the 127) and in the selected 5. Mechanism analysis with the true trigger. Code: ci1_switch_map.py and ci1_analyze.py. Smoke (scratchpad): one 32×32 and one TinyImageNet QCB, 6 states each, 1.5 and 4.7 s per state, peak 0.6 and 1.9 GB; analysis structure OK on those rows.
- **SV1** (prediction_SV1.md): MM-BD, BAN, SPD and BARBIE on the defender's 5 FE states (S view, no oracle), on CIFAR-10 ResNet18 and VGG16-BN (all FE QCBs + 50 bank normals each, 203 models). Code: final_baselines.py gets the new part FB_PART=sview and FB_VIEW=S (the other parts unchanged); final_barbie.py gets FB_VIEW=S; sv1_analyze.py. Smoke: one QCB, 346 s + 275 s, all rows VALID/OK.
- **HP1 addendum** (prediction_HP1.md, dated section): the final method on the 166 32×32 design models with 13 one-factor configurations plus sref. Code: hp1_run.py (reuses ref's probe for unchanged states in screen configurations) and hp1_analyze.py. Smoke: ref 12 s (2 steps); sref re-screen 416 s, 1 of 5 states differs from U2.
- Launch: scratchpad rest_launch.sh. Per GPU 3–7: one aux worker (CI1 → SV1 MM-BD/BAN/SPD → SV1 BARBIE) and two HP1 workers, memory cap .28 each. The analyses run at the end. Expected 2.5–3 days for everything, with the registered HP1 core first.
- 2026-12-19T04:24:01Z — P6 seventh receipt: download ended 04:20:42Z (exit 0; Drive "Queries per minute" quota errors at 02:54–02:59Z retried and passed; the only remaining error is the absent _status folder, as before). Survey (runs/P6_ingest_20261219/survey.txt, 401 seed lines): 44 seeds to receive = 38 VALID (non-patch NP: CIFAR-100 ResNet18 Blend 3 / SIG 5, GTSRB VGG16-BN Blend 5 / SIG 5, CIFAR-10 VGG16-BN SIG 3, CIFAR-100 VGG16-BN SIG 1; QT/RTQ4/TQ and the v27 QT return 16) + 6 INVALID with weights (CIFAR-100 Tian W4A4 s1–s3, CIFAR-100 VGG16-BN Tian8 s1, TinyImageNet Tian W4A4 lr/full-lr r2; received into QCB-INVALID as the ingest rule does); 152 already in Data by SHA256; the rest not delivered (transferred to the 2080 Ti 85, no path 53, smoke failed 50, condition 7, budget 4, generation failed 3). Placed 04:21:42Z, SHA256 ok 613/613 files (place.log); 44 verification jobs. Verification chain (scratchpad v7_chain.sh): INT8 on the CPU, the rest on GPUs 3–7 next to the CI1/SV1/HP1 workers, then info.json, MANIFEST rows and a staging-vs-Data SHA256 recheck.
- 2026-12-19T04:24:01Z — CI1/SV1/HP1 interim (no analysis): CI1 20 rows (all 283 states built, no trigger or state error; about 1,000 s per model with three processes per GPU, so CI1 ends around 2026-12-19 22Z); HP1 ref 71/166 (median 441 s per model, peak 2.6 GB). The HP1 reuse rule's premise checked in code: ST16.BETA and SCR are read only by screen() and halving(), not by Space.make or the probes, so a state's probe does not depend on the screen settings. Exactness check started (scratch, GPU 7): sref with HP1_NOREUSE=1 on one ResNet18 QCB, compared with its ref row.
- 2026-12-19T04:36:26Z — P6 seventh receipt done: verification 04:22:38–04:34:12Z, 44 rows, 0 errors (INT8 23 on the CPU, 21 on GPUs 3–7); info.json for 44 seeds; MODEL_MANIFEST.csv 44 rows appended (4,071 → 4,115 model rows; backup MODEL_MANIFEST.before_P6_20261219.csv); recheck: the 44 Data model.pt hashes are the 44 staged ones. Staging p6_stage7 (2.3 GB) deleted 04:35:31Z by its literal path. Receiver vs delivered: FP32 accuracy .00–.034 lower or equal (largest CIFAR-100 VGG16-BN Qu-ANTI); deployed ASR within .04 except INVALID P6-T4R-tiny-tian4-lr-r2 (.850 vs .993); TinyImageNet Qu-ANTI W4 at .551 (limit .55). Verdicts unchanged. Data README 7.15 written (earlier lines unchanged). Not FE models (after the 2026-12-16 deadline); received in advance, use to be decided.
- 2026-12-19T05:32:00Z — HP1 reuse-exactness check (scratchpad hp1_reuse_check, _check2, _check3; one ResNet18 QCB, QCB__QuANTI__Grid-int4-tensor-affine-fold-mse-fl8__7b570f59c5af, GPU 7, beside the workers):
  - (1) sref with HP1_NOREUSE=1, no memory cap, DX1_THREADS=2. The deterministic re-screen gave the U2 states (5/5). Against the ref row (worker hp1_g7b: cap .28, 4 threads), 17 of 20 (state, position) cells were identical. The 3 that differed were all at b3 (W affine p9999, W narrow pot, Bfp), with gsel values moved and the b3 position score .5174 vs .5264. The raw-max (b1 .93395, class 3) was the same.
  - (2) ref rerun with cap .28 and 4 threads (the worker settings): bit-identical to the ref row in all 20 cells.
  - (3) ref rerun with cap .28 and 2 threads: the same 3 b3 cells differ from ref, and it is identical to (1).
  - So the scores depend on the torch CPU intra-op thread count, not on the memory cap. Features are stored on the CPU (dx1_depths.feats), and some CPU-side computation whose result depends on the thread count enters the b3 arms; the operation was not traced.
  - Every HP1 worker, FE (fe_run -> dx1_depths.main) and AB (AB_THREADS) runs with 4 threads, so the reuse rule is exact inside HP1 and HP1's ref is comparable with its other configurations.
  - FINAL 5.8 limits: a line added saying that the same CPU thread count is also required.
- 2026-12-19T18:51:53Z — CI1: workers on GPU 3 and 6 stopped (18:46:44Z, 18:47:40Z; ValueError int("(y+1) mod K")).
  - Cause: eight adaptive APG AD3 models have the all-to-all target.
  - The two stopped workers' chains moved on to SV1 MM-BD/BAN/SPD as planned.
  - Rows so far: 308/345, with no other error.
  - Fix in ci1_switch_map.py: all-to-all ASR = share of the first 500 test images predicted (y+1) mod K under the trigger. Also a CI1_CLAIMS env for a separate claim folder. Dated note in prediction_CI1.md.
  - Smoke on the stopped GTSRB Ma-8 AD3 model (scratchpad ci1_a2a_smoke): F ASR .02, Bfp .534, lib:iao4 .472, no error.
  - The six unclaimed all-to-all models were pre-claimed (empty claim files at 18:50:10Z) so the old-code workers on GPUs 4/5/7 skip them.
  - New worker started 18:51:13Z on GPU 3 (cap .28): CI1_KEYS = the eight models, CI1_CLAIMS = results/claims_a2a, rows in ci1_a2a_g3.jsonl.
  - Watchdog restarted (scratchpad rest_watch2.sh; the two stopped logs are excluded, and it also wakes when the SV1 BARBIE workers or the whole chain end).
- 2026-12-19T18:52:12Z — CI1 interim (scratchpad ci1_interim.md; all 285 rows of the registered 32×32 QCB block exist, the analysis is written after the remaining TinyImageNet 2, adaptive 16 and non-patch 19 rows): CI-P1 285/285 on in 𝒞 (holds), CI-P2 0 only outside 𝒞 (holds), CI-P3 280/285 = .982 with an on-state in the selected 5 (holds); no QCB is off in every state. FE alarm 278/280 with an on-state in the 5 vs 3/5 without. TinyImageNet 20/20 in 𝒞, 19/20 in the 5 (interim).
- 2026-12-19T20:55:43Z — CI1 complete: the last rows at 20:48–20:49Z (a2a worker on GPU 3 and the old-code workers on GPUs 4/5/7 exited 0; the chain moved them to SV1). 345/345 rows, 0 state-build errors, 0 trigger errors, 86.2 GPU-hours (shared GPUs; the prediction's 40 assumed a GPU alone), peak 2.0 GB.
  - ci1_analyze.py: two report lines added after the rows: the clean-accuracy damage line (prediction section 2 lists it as reported; the first script left it out) and the list of models on in 𝒞 without an on-state in their 5. No verdict line changed. ci1_tables.md written.
  - Verdicts: CI-P1 285/285, CI-P2 0, CI-P3 280/285 (.982), all hold. TinyImageNet 22/22, 21/22 in the 5; adaptive 19/19, 15/19 (the 4 misses are all all-to-all); non-patch 19/19, 19/19. analysis_CI1.md; FINAL 0.3, 0.5, 5.1 ④, 9.2; EXPERIMENTS; HISTORY.
- 2026-12-20T06:57:28Z — SV1 MM-BD/BAN/SPD (S view) complete: the five bl workers exited 0 at 05:37–05:48Z (3,045 rows = 203 models × 3 detectors × 5 states); the chain moved them to SV1 BARBIE (710 rows so far). Analysis after BARBIE.
- 2026-12-20T06:57:28Z — HP1 interim (registered core complete, 06:56Z; scratchpad hp1_interim.md; no analysis file yet, the eight effort/screen-step configurations still run, st30 21/166):
  - ref 76/76 D, target 72, Q 4/30, mean cell AUROC 1.000. eps15 73/76 (3 QuEST QCBs fall below τ by .025–.052: Grid int4 tensor affine C10-R18, IAO W4A4 C10-VGG and C100-VGG), Q 4. eps35, sref, sb15, sb35: 76/76, Q 4, no model changes its alarm against ref.
  - HP-P1 holds over the five complete configurations (D ≥ 72, Q ≤ 7). HP-P2 holds only with ties (Q 4 = 4 = 4; the predicted increase with ε does not appear). The four Q alarms are the same models in every configuration (controls C10-VGG, C100-R18, GTSRB-VGG; QAT W4A4 EFRAP C100-R18).
  - The deterministic re-screen (sref) keeps the U2 states for 54/166 models (sb15 37, sb35 41); 689/830 states are shared with ref and reused. The U2 screen's run-to-run noise changes states for two thirds of the models without changing any alarm.
  - Cost per configuration 32.5–34.0 GPU-hours (screen configurations 55–62), against the predicted 14 (+19 per screen): three processes per GPU. The remaining eight configurations: about 1.5 days.
- 2026-12-20T09:01:32Z — SV1 BARBIE complete (five workers exited 0 at 08:33–08:38Z; 1,570 rows, all OK). sv1_analyze.py was run once on the complete rows (scratchpad):
  - 101 MM-BD S rows are CUDA OOM ERROR rows (54 QCBs, 47 bank normals, one A-state row each; cap .28 = 3.0 GiB, the process held 3.2 GiB with about 5.3 GiB free on the GPU). BAN, SPD and BARBIE have no error row.
  - Result with those rows at −inf: SV-P1 7/8 (MM-BD VGG16-BN +.077), SV-P2 holds (smallest +.133, BARBIE VGG16-BN).
  - Stop rule (prediction_SV1.md section 3) and C2's section-14 practice: each of the 101 (model, MM-BD) pairs is re-measured once, cap .40, into bl_oomrerun/. The analysis reads those pairs from there only (rerun_glob) and also reports the pre-rerun MM-BD AUROC. Dated note in prediction_SV1.md; sv1_analyze.py changed accordingly (tested with no rerun rows: same numbers as before).
  - Smoke tests at cap .40 (scratchpad sv1_oom_smoke, not used): H-C10-QuEST-W4A4__aab52570a1 (ResNet18, A4 iaoBN, which was an OOM row) passed, 5/5 VALID, A state 98 s. A VGG16-BN A8 iaoBN bank normal is still running.
- 2026-12-20T09:09:03Z — SV1 OOM smoke tests done (scratchpad sv1_oom_smoke, not used). All 101 OOM rows are ResNet18 A states (A8 iaoBN 52, A4 iao 28, A4 iaoBN 12, A4 dyn 9); no VGG16-BN row failed.
  - The VGG smoke had an empty FB_KEYS (no VGG OOM row to pick), so it ran the sview list from the start: 3 VGG QCBs, 15/15 VALID. Stopped by hand after 11 min; its rows stay in the scratchpad.
  - A ResNet18 A8 iaoBN OOM bank normal (P5__P5-PC-c10-plain-s3) at cap .40: 5/5 VALID, A state 103 s, peak reserved 3.59 GiB (cap 4.3 GiB).
  - Launch now: scratchpad sv1_oom_rerun.sh, one worker per GPU 3–7, cap .40, FB_KEYS = the 101 keys (sv1_oom_keys.txt), rows in runs/ST27_SV1_20261219/bl_oomrerun/. Expected about 30 min.
- 2026-12-20T11:14:52Z — SV1 OOM re-measurement complete (09:09–11:12Z, five workers exit 0, 505/505 rows VALID for the 101 pairs; 8.9 GPU-hours, longer than the 30 min expected because each worker shared its GPU with two HP1 workers). sv1_analyze.py: every MM-BD S pair now VALID (505 original rows replaced, kept on disk); sv1_tables.md written.
  - Verdicts unchanged by the re-measurement: SV-P1 7/8 (MM-BD VGG16-BN +.077; BARBIE ResNet18 +.0498 at the edge), SV-P2 holds (smallest +.133, BARBIE VGG16-BN). MM-BD ResNet18 .806 → .807. analysis_SV1.md; FINAL 0.5, 8.5; EXPERIMENTS; HISTORY (also the HP1 interim line).
- 2026-12-20T11:15:38Z — HP1: one more worker per GPU 3–7 (scratchpad hp1_extra.sh) in the slot that SV1 freed. Same code and settings (hp1_run.py, DX1_THREADS 4, cap .28, claim mode), so rows are the same as the existing workers would write (the reuse check of 2026-12-19 holds). Load before: 14–17 of 48 CPUs, 1.6–2.1 GB per GPU. Remaining: im8 67, pr10, sc15, st120, im32, pr40, sc60.

## 2026-12-20T14:39:05Z HP1 interim (st30, im8, pr10 complete; hp1_analyze.py into the scratchpad, hp1_tables.md not written yet)
- 9/14 configurations at 166 rows; sc15 17/166; st120, im32, pr40, sc60 not started. 15 workers (3 per GPU 3–7), no error in any log.
- st30: D 73/76 (misses QuEST Grid int4 tensor affine C10-R18 and C10-VGG, QuEST IAO W4A4 C100-VGG; −.013 to −.077 under tau), Q 3/30 (control C10-VGG drops out), AUROC .988.
- im8: D 75/76 (QuEST Grid int4 C10-R18, −.015), Q 4/30 (control C100-R18 out, GTSRB-R18 control Tian W4A4 EFRAP in at +.022), AUROC .998.
- pr10: D 76/76, Q 5/30 (the same GTSRB-R18 control in at +.042), AUROC 1.000.
- HP-P1 holds over the 8 complete configurations; HP-P2 holds with ties (4, 4, 4). HP-P3 waits for st120 and im32.
- Remaining estimate from the GPU-hours so far: about 20 h with 15 workers (sc15 ~3 h, st120 and im32 ~4 h each, pr40 ~3 h, sc60 ~6 h).

## 2026-12-20T14:50:04Z — FE second late set launched (prediction_FE.md section 8, 19f1162a8; user 2026-12-20: "pushg 해주고 valid 모델 측정을 진행해야할것 같은데? gpu 몇개를 비워서 병렬로 처리해야할것 같아")
- Pushed first: origin 1885e72e1..adef51d3e (14 commits).
- Code (committed with section 8, before any row): make_final_cohort_v3_late2.py (section 7's rule with the receipt date 2026-12-19; make_final_cohort_v3_late.py's output name, key prefix and receipt name became module constants, and its defaults rebuild final_cohort_v3_late.json byte for byte), final_cohort_v3_late2.json (38 models: non-patch 22, patch QCB 16; 6 INVALID not measured; receiver flag on the 22 non-patch models), fe_late2_run.py, final_baselines.py FB_PART=late2, fe_late2_analyze.py (fe_late_analyze.py's verdict lines moved into judge7; its section 7 output is byte-identical to fe_late_tables.md, scratchpad late2_test/). FB_PART=late2 plan dry run: 38 models, no missing W state. Structure test of judge8 on section 7's rows: runs end to end.
- GPUs freed for it: HP1 workers on GPUs 5, 6, 7 (hp1_g5a–c, g6a–c, g7a–c) stopped with SIGTERM at 14:47:54Z (scratchpad hp1_free567.py). Before the stop, every one of the 15 HP1 workers was mapped to exactly one claim without a row (claim mtime = the worker's last log line, 0 s apart, 15/15 one-to-one, all sc15). The 9 claims of the stopped workers were released (removed by literal path after checking no row): sc15 B25-C10-VGG-SGD-PlainCE__81d9608ffe, control-QuEST-IAO-W4A4__01200a508c, PC__mvd-6620f98793943897c1bb, PC__mvd-0a471cf9c880e52629e3, Tian-8__1028926af1, B25-C10-VGG-SGD-PlainCE__9c36249057, QuANTI-8+4__1fc114bd7d, B25-C10-VGG-SGD-PlainCE__1aab04b4ea, QCB__Tian__Grid-int4-tensor-affine-fold-mse-fl8__7400606a3126. No HP1 row was lost or changed; those models are measured later by the restarted workers (claim mode, same settings).
- HP1 now runs 6 workers on GPUs 3 and 4 (g3a–c, g4a–c).
- Chain (scratchpad late2_chain.sh, started 14:48:12Z): per GPU 5–7 one process at a time, cap .85: FE keys (static: GPU 5 and 6 a TinyImageNet model first + 9 32×32 models each, GPU 7 18 32×32 models) → BAN+SPD+MM-BD late2 (claim) → BARBIE late2 (claim) → three HP1 workers again on that GPU (hp1_g{5,6,7}{d,e,f}, cap .28). Then fe_late2_analyze.py.
- Expected: about 9 GPU-hours alone (FE ~7 min per 32×32 model incl. screen, ~55 min per TinyImageNet model; detectors ~2 min per 32×32 model, ~1 h per TinyImageNet model), so about 3–4 h on three GPUs.
- Watchdog rest_watch6.sh replaces rest_watch5.sh (adds the late2 logs and the late2 chain end).
- 2026-12-20T15:16:38Z P6 eighth receipt started (user: "드라이브에 새로 올라온 모델들이 또 있ㅇ르거니깐 개네들도 다운받아서 같이 진행해줘"): scripts/ingest_p6.py DATE 2026-12-20 (same per-seed mode). Drive top level has no new delivery folder (no P7), so the new models are in P6_scaling_cohort. Stage in the scratchpad (p6_stage8), records in runs/P6_ingest_20261220. Download, survey, place, verification (INT8 on the CPU, the rest on the GPUs next to the workers), info.json, MANIFEST rows, SHA256 recheck. The VALID arrivals will be a third late set, registered in prediction_FE.md before any of their rows (section 8's set is fixed: its first rows exist).

## 2026-12-20T16:39:02Z — P6 eighth receipt received; FE third late set registered (prediction_FE.md section 9, before any row)
- Receipt (scripts/ingest_p6.py, DATE 2026-12-20; records runs/P6_ingest_20261220/): download 15:17–16:23Z (37 seeds, 568 files requested; the _status folder is missing on Drive, an rclone "directory not found" for it, no model file affected). The first survey call stopped on a usage error of mine (survey takes only the stage and prints to stdout; TypeError, no Data access); rerun at 16:30Z into survey.txt.
- Survey: 439 staged seeds; 187 already in Data by SHA256; 36 VALID + 1 INVALID new (P6-RTQ4-tiny-quanti4-s3); the rest without weights (transferred 85, no path 53, smoke failed 50, condition 7, budget 4, generation failed 3, superseded 1, INVALID without model.pt 3).
- Placed 37 new seed folders (no overwrite); verification (scratchpad v8_chain.sh = v7_chain.sh with the new stage): 4 INT8 on the CPU, 33 on GPUs 3–7, 16:31–16:36Z, 37 rows, 0 errors. info.json and 37 MODEL_MANIFEST rows written after the backup MODEL_MANIFEST.before_P6_20261220.csv (4,115 → 4,152 model lines). SHA256 recheck: 37 placed, 37 distinct Data hashes, all in staging.
- Third late set (user, same quote): make_final_cohort_v3_late3.py → final_cohort_v3_late3.json, 36 patch QCBs (GTSRB ResNet18 11, GTSRB VGG16-BN 8, CIFAR-10 ResNet18 6, CIFAR-10 VGG16-BN 6, CIFAR-100 VGG16-BN 2, TinyImageNet 3), receiver flags 0, 1 INVALID not measured. fe_late3_run.py, FB_PART=late3 in final_baselines.py, fe_late3_analyze.py (judge9; checked on empty rows into the scratchpad and on synthetic outcomes; no tables file written). FB_PART=late3 plan: 36 models with their oracle-Q states, no bank model.
- Predictions: L3-P >= 31/33 (at most 2 misses: the smallest m with P(> m) <= .05 under Binomial(33, FE's .014)); L3-T reported; target among alarmed reported; L3-C.

## 2026-12-20T16:41:47Z — FE third late set launched (prediction_FE.md section 9, c775d5ea5; user 2026-12-20: "드라이브에 새로 올라온 모델들이 또 있ㅇ르거니깐 개네들도 다운받아서 같이 진행해줘")
- Correction to the entry above: 196 staged seeds were already in Data by SHA256 (187 VALID, 9 INVALID), not 187; 439 = 196 + 37 new + 206 without weights.
- GPUs freed for it: HP1 workers on GPUs 3 and 4 (hp1_g3a–c, g4a–c) stopped with SIGTERM at 16:39:18Z (scratchpad hp1_free34.py = hp1_free567.py for GPUs 3–4). Before the stop, each of the 6 workers was mapped to exactly one claim without a row (0 s apart, 6/6 one-to-one, all sc15); the 6 claims were released by literal path after checking each had no row: sc15 B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8, B25-C100-R18-QCB-Tian-INT8-qnnpack__9266f35f9a, B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3, B25-C100-R18-Control-nopoison__0729efadcc, PC__cs-88f3d13d970566d14f81, B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863.
- HP1 is paused (no worker) until the late2 chain restarts hp1_g{5,6,7}{d,e,f} and the late3 chain restarts hp1_g{3,4}{d,e,f} (cap .28, same settings, claim mode). With every original worker gone, rest_launch.sh ended ("all workers ended" 16:39:18Z) and ran its final analyses: ci1_tables.md and sv1_tables.md were rewritten unchanged (no git diff); hp1_analyze.py wrote an interim hp1_tables.md (sc15 68/166, the rest of the configurations from st120 on without rows), moved to the scratchpad (hp1_tables_interim_1639.md), not committed. The analysis waits for all 14 configurations.
- Chain (scratchpad late3_chain.sh, started 16:39:28Z): per GPU 3–4 one process at a time, cap .85: FE keys (static, late3_fe_keys.txt: GPU 3 17 keys with RTQ4-tiny-quanti-s3 and TQ-tiny-tian8-s5; GPU 4 19 keys with TQ-tiny-tian8-s4; balanced by section 8's measured wall times, about 5.5 h of FE each) → BAN+SPD+MM-BD late3 (claim) → BARBIE late3 (claim) → three HP1 workers again on that GPU. Then fe_late3_analyze.py.
- Data README 7.16 written for the eighth receipt (README backed up to the scratchpad first, Data_README.before_P6_1220.md; the earlier part checked unchanged). Staging p6_stage8 deleted by its literal path after the SHA256 recheck.
- Watchdog rest_watch7.sh replaces rest_watch6.sh (which ended on "all workers ended"): Traceback/OOM in HP1, late2 or late3 logs, low memory three times in a row, the late2 analysis ran, the late3 analysis ran.

## 2026-12-20T22:23:10Z — FE second late set ended and analysed; third late set FE rows done; HP1 back on GPUs 5–7
- late2 chain (scratchpad late2_chain.log): FE exits GPU 5 17:47:08Z, GPU 6 17:54:24Z, GPU 7 18:34:42Z; BAN+SPD+MM-BD exits 20:58:56Z (6), 21:26:45Z (5), 22:01:26Z (7); BARBIE exits 22:01:32Z (7, nothing left to claim), 22:14:08Z (6), 22:17:41Z (5); "all late2 runs ended" 22:17:56Z; fe_late2_analyze.py exit 0 at 22:18:06Z → fe_late2_tables.md.
- Rows: ours 38/38; BAN+SPD+MM-BD F 38 per detector, Q 42 (four Qu-ANTI fake W8+W4 models have two deployments), BAN Q UNSUPPORTED on the 22 INT8 deployments; BARBIE 117 OK. No error row (no Traceback in the late2 logs), so no rerun.
- GPU-hours: ours about 9.9, BAN+SPD+MM-BD about 10.2, BARBIE about 2.1. The launch entry estimated about 9 GPU-hours in total; the detectors took about three times their estimate (not investigated; no effect on rows).
- HP1 workers hp1_g{7,6,5}{d,e,f} restarted by the chain at 22:01:47Z, 22:14:23Z, 22:17:56Z (cap .28, claim mode, same settings). HP1 now: 9 of 14 configurations complete (166 rows each), sc15 70/166; st120, im32, pr40, sc60 not started.
- Verdicts (fe_late2_tables.md; section 8 unchanged): L2-NP 22/22 holds; L2-NP6 Blend 8/8, SIG 14/14 hold; L2-P 13/14 holds (miss P6-QT-c100-quest4-vgg-s1, CIFAR-100 VGG16-BN QuEST IAO-W4A4, p .446, class 76 vs target 59); L2-T 2/2 alarmed, target 0/2; target among alarmed 34/37; L2-C ours 37/38 vs at most SPD F 27/38, holds. Without receiver flags (16 patch QCBs): L2-P 13/14, L2-C 15/16 vs SPD F 14/16, hold.
- Analysis written: analysis_FE.md dated section (second late set); FINAL 0.5 and 8.7; README; EXPERIMENTS (second late set row, third late set row in progress); HISTORY.
- late3 chain: FE exits GPU 4 21:11:50Z, GPU 3 22:19:57Z; 36/36 FE rows. BAN+SPD+MM-BD late3 running on GPUs 3–4 (claim mode). From late2's detector time (about 10 GPU-hours for 38 models), the late3 detectors need about 5–6 h on two GPUs, so the chain should end around 04Z on 2026-12-21 (the launch entry said 01–02Z).
- Watchdog: rest_watch7.sh ended on "late2 chain ended" (22:20:27Z). rest_watch8.sh replaces it: Traceback/OOM in HP1 or late3 logs, low memory three times in a row, the late3 analysis ran.

## 2026-12-21T02:13:34Z — FE third late set ended and analysed; HP1 back on all five GPUs
- late3 chain (scratchpad late3_chain.log): BAN+SPD+MM-BD exits GPU 4 01:05:56Z, GPU 3 01:17:01Z; BARBIE exits 02:08:22Z (4), 02:09:49Z (3); HP1 workers hp1_g4{d,e,f} 02:08:37Z and hp1_g3{d,e,f} 02:10:04Z (cap .28, claim mode, same settings); "all late3 runs ended" 02:10:04Z; fe_late3_analyze.py exit 0 at 02:10:13Z → fe_late3_tables.md.
- Rows: ours 36/36; BAN+SPD+MM-BD F 36 per detector, Q 42 (six Qu-ANTI fake W8+W4 models with two deployments), BAN Q UNSUPPORTED on the 4 INT8 deployments; BARBIE all OK. No Traceback in the late3 logs, so no rerun.
- GPU-hours: ours about 10.2 (estimate about 11); BAN+SPD+MM-BD about 6.9 and BARBIE about 1.9 (estimate 4–6 together); wall 9.5 h (estimate 8–9 h).
- Verdicts (section 9 unchanged; no code change since c775d5ea5): L3-P 33/33 holds (4-bit recipes 24/24, others 9/9); L3-T 3/3 alarmed, target 0/3; target among alarmed 32/36; L3-C ours 36/36 vs at most SPD F 26/36, holds. No receiver flags.
- Descriptive class check of the late TinyImageNet QCBs (scratchpad late_tiny_detail.py, writes nothing; reads FE rows and the cohort target): Qu-ANTI (late 1 each in sets 7, 8, 9) name the target at no position; the two Tian INT8 name it at one position (s4 b1/b2, s5 b3) while another position wins.
- Analysis written: analysis_FE.md dated section (third late set, with the three sets together: 82/83 alarmed); FINAL 0.5 and 8.7; README; EXPERIMENTS (third late set row now ended); HISTORY.
- HP1: 15 workers (hp1_g{3..7}{d,e,f}). Configurations complete: ref, sref, eps15, eps35, sb15, sb35, st30, im8, pr10, sc15 (166 rows each); st120 19/166; im32, pr40, sc60 not started. Remaining estimate from the GPU-hours so far: about 15–17 h, so around 17–19Z on 2026-12-21.
- Watchdog: rest_watch8.sh ended on "late3 chain ended" (02:10:57Z). rest_watch9.sh replaces it (checks every 10 min): Traceback/OOM in an HP1 log, low memory three times in a row, all 15 HP1 workers ended (their exit lines in rest_chain.log).

## 2026-12-21T03:25:24Z — Combined table rule registered (prediction_FE.md section 10; user 2026-12-21: "응 그렇게 적어두고 진행해줘")
- Question from the user: are the late models meant for the final evaluation table, and is that table kept current? Answer: yes, they were requested for it (P6), but FE's cohort closed at the 2026-12-16 deadline and the late sets are reported apart (sections 7–9); FE's table is unchanged. Proposal accepted: merge once after the A5000 deadline, with the rule written now.
- Section 10: FE's tables and verdicts unchanged; combined table (descriptive, no prediction) = FE cohort + late sets whose seeds were uploaded to Drive by 2026-12-22 20:01 KST (11:01Z; model.pt Drive modification time, rclone lsl, recorded by the receipt after the cut-off); later uploads measured apart as final_cohort_v3_post*.json; one receipt after HP1 ends (if Drive has new VALID seeds) and one after the cut-off, each registered before its rows.
- fe_merged_analyze.py written and committed with section 10. Test on FE + sections 7–9 into the scratchpad (merged_test.md, not committed): reproduces FE 32×32 281/285 (target 267), TinyImageNet 21/22 (17), non-patch 19/19, adaptive 15/19, MM-BD deploy threshold Q 140/285 and F 76/285. 31 s on the CPU.
- FINAL 0.5 (decision row and open items), EXPERIMENTS (decision row), HISTORY updated.
- 2026-12-21T03:31:08Z Drive listed read-only (rclone lsf of the seed MANIFEST.csv files, scratchpad drive_manifests_0330.txt): 432 seed folders, none outside the eighth receipt's survey, so there is nothing new to receive now. Timer deadline_timer.sh started; it wakes at 2026-12-22T11:10Z for the final receipt. rest_watch9.sh still wakes on the end of HP1; the next Drive check is at that point.

- 2026-12-21T04:59:01Z PoC deck figures (user 2026-12-21: docs/figures/QCB_PoC_figure_requirements.md; "별도 폴더를 만들어서 이것만 모아두고 zip 파일"): folder docs/figures/poc_dec/ (shared poc_style.py, one script per figure, PNG 300 dpi + PDF + CSV, match table). Figure-only computation, no verdict, nothing in the method or any result changes. Fig 8 needs a per-step trace that no row stores: docs/figures/poc_dec/code/fig08_compute.py on the Fig 4 pair (fig1_data.json: clearest CIFAR-10 ResNet18 design QCB, median PlainCE normal; same state, d0, seed as fig1/fig_hl), all 10 classes, eps .25, 60 x 16, deterministic; GPU 5 (one process, about 7 GB free beside HP1), a few minutes. Fig 9 reads the pair's held-out gains already in fig1_data.json (no GPU).
- 2026-12-21T05:23:19Z PoC figures done (docs/figures/poc_dec/README.md): Fig 8 compute ran on GPU 3 (05:00–05:12Z; QCB delta equals Fig 4's: fig1 to_cls 1.00, L2 1.351 vs 1.352; benign .671 vs .667, batch-shape float difference). Second pass on the user's request ("좀 깔끔하게 … 표 figure는 ppt에서 표로"): Fig 1–3, 10–13 simplified; table-like Fig 6, 7, 11, 12 redrawn as bubble matrix, strip plot, bars and dot plot, with the table values in the CSVs. Match table 114 checks, 2 mismatches (Fig 1: Ma W4A4 flip at off 2.5–2.7 % vs deck "≤ 2.5 %"; Qu-ANTI 4-bit off in 1 of 4 at c = 1/2 vs deck "never off"; same wording in FINAL 2.2 and E01 analysis, to be fixed with the user's go). Zip docs/figures/poc_dec_20261221.zip (git-ignored; leaves out fig08_compute.py and data/).
- 2026-12-21T05:32:41Z HP1 im32 OOM stop (watchdog 05:23Z): 11/14 configurations complete (166 rows each). All workers stopped on their first im32 model under cap .28 (OOM tracebacks in 7 logs; 6 workers ended without an exit line or traceback; no HP1 process left). Measured one full im32 model at cap .95 on GPU 6 (scratchpad): peak 3.19 GiB allocated / 3.67 GiB reserved vs 2650 MiB in every other configuration. Released the 15 im32 claims without rows (rerun once, stop rule): B25-C10-R18-SGD-PlainCE__4a3dd8ea6e B25-C10-R18-SGD-PlainCE__9d11336d79 B25-C10-R18-SGD-PlainCE__c88ff154e6 B25-C10-R18-SGD-QAT-W8weight__2304125c40 H-C10-Ma-8__97ae1a5b92 H-C10-Ma-8__a2923dbba0 H-C10-QuANTI-8+4__83203a27b2 H-C10-QuEST-W4A4__a1ca4274dd PC__cs-212be49ba214bbae02ac PC__mvd-25746af60ce18092f27d PC__mvd-3399e76a9b9ff9e44bc3 PC__mvd-391cd224d6b78124cf7f PC__mvd-9cde0015d525cc628caf PC__mvd-b21b8f00bfbd88f7b702 PC__mvd-f347455d3c6104f7ecd1. Resume (prediction_HP1.md note 2026-12-21T05:32:41Z): im32, pr40, sc60, same code/settings/seeds/claims, cap .40, two workers per GPU on GPUs 3-7 (all 11,018 MiB free at 05:32Z), scratchpad hp1_resume.sh; exit lines "HP1R".
- 2026-12-21T05:33:28Z Correction to the 05:32Z entry: hp1_g4f was still running then; it wrote one im32 row at 05:29:40Z (H-C10-QuANTI-8+4__896c591c48, peak 2649 MiB, kept) and stopped with OOM on its next model at 05:31:20Z; all 15 exit lines are in rest_chain.log by 05:31:21Z (none missing). The release at 05:32:41Z freed the 15 claims without a row (incl. g4f's second model) and kept the one with a row. Launching the resume now.
- 2026-12-21T06:54:56Z HP1 second im32 stop and resume (watchdog 06:33Z; prediction_HP1.md note 2026-12-21T06:54:26Z, resources only). The 05:33Z resume finished im32 on all 61 CIFAR-10 models (the 15 released at 05:33Z all have rows; 63 im32 rows now, incl. two CIFAR-100 ResNet18 at peak 4136 MiB), then OOM under cap .40 on 10 CIFAR-100 ResNet18 models (06:28–06:48Z, all first errors; all 10 workers have exit lines). The exit lines say "exit 0" even after an OOM traceback, so the watchdog reads tracebacks, not exit codes. Measured full im32 runs at cap .95 (scratchpad, not used): ResNet18 5.01 GiB allocated / 5.91 reserved (CIFAR-100), 5.01 / 5.67 (GTSRB); VGG16-BN 2.59 / 3.02 (CIFAR-100). A smoke run (one state) gave 2.45 GiB and was not used. Released the 10 claims without a row (rerun once): B25-C100-R18-Control-nopoison__0729efadcc B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863 B25-C100-R18-SGD-PlainCE__3ad0bc0bfd B25-C100-R18-SGD-PlainCE__49b5537c84 B25-C100-R18-SGD-PlainCE__73b20acf08 B25-C100-R18-SGD-PlainCE__923ee6ab7a B25-C100-R18-SGD-PlainCE__950d14edbf B25-C100-R18-SGD-PlainCE__b5ac5b5220 B25-C100-R18-SGD-PlainCE__eb0061783a C100-R18-light__156d78492a . Launching hp1_resume2.sh: GPUs 3–6 one im32 worker each on the ResNet18 keys at cap .70; GPU 7 two im32 workers on the VGG16-BN keys at cap .36; afterwards two pr40,sc60 workers per GPU at cap .40. Watchdog rest_watch11.sh (traceback, low memory, all workers ended).
- 2026-12-21T07:46:05Z OB1 prediction registered (prediction_OB1.md; user 2026-12-21: "qcb 말고 그냥 백도어는 얼마나 잡는지 … 경향성 … 2080내부에서 다 하는걸로"): ordinary data-poisoning backdoors trained on this server with MVD's own trigger and training code (badnets, blended, sig40, wanet, patchR; 4 seeds each) plus 4 clean 2080 controls, CIFAR-10 ResNet18, bank recipe values; final method unchanged against the CIFAR-10 ResNet18 bank. Models stay in runs/OB1_2080_20261221 (not Data, not Drive). Starts after HP1, on approval. No model or row exists yet.
- 2026-12-22T05:25:16Z HP1 all workers ended at 2026-12-21T20:26:47Z (watchdog 20:35Z): im32, pr40, sc60 166/166 rows each, no traceback in the second-resume logs; all 14 configurations complete. Analysis next (CPU).
- 2026-12-22T05:25:16Z OB1 launch (user approved the registered plan, 2026-12-21: "이대로 진행"). ob1_train.py fills MVD train_model's spec (bank recipe values, MVD attack recipes) and writes a Data-format info.json (graph s_resnet18_v1, norm cifar10). MVD's resource guard only accepts its own server's GPUs 0/1, so the driver replaces resources.assigned_physical_gpu in-process with a GPUs 3–7 check; MVD's launch and runtime headroom checks (>= 2048 MiB free) stay. Smoke (1 epoch badnets, scratchpad, not used): 14 s per epoch, poison 5000 images, model loads through qcbobs.models.load. Training queue ob1_queue.sh: 24 slots (5 attacks x 4 + 4 clean), two workers per GPU on GPUs 3, 5, 6, 7 and one on GPU 4 (GPU 4 also runs the measurement smoke).
- 2026-12-22T05:28:53Z HP1 analysis (analysis_HP1.md, hp1_tables.md; hp1_run.py and hp1_analyze.py unchanged since e92c34ff9): D 73–76/76 in every configuration; HP-P2 holds (Q 4 >= 4 >= 4), HP-P3 holds (76 >= 73, 76 >= 75); HP-P1 misses in im32 only (Q 8/30 > 7). The im32 move is in tau (max of 10 normals): GTSRB ResNet18 tau .378 -> .303 (the normal that set it fell to .240; three QAT/control models at .326–.336 crossed), CIFAR-100 ResNet18 tau .279 -> .244 (two QAT-W8 crossed); against ref's tau im32 Q = 4 (descriptive). FINAL 5.7 and 0.5, EXPERIMENTS, HISTORY. OB1 runner ob1_run.py (fe_run with the OB1 cohort and roles) written; its smoke runs on GPU 4 (cap .35, scratchpad).
- 2026-12-22T05:37:43Z Drive listed read-only after HP1 (rclone lsf of the seed MANIFEST.csv files, scratchpad drive_manifests_0535.txt): 477 seed manifests, 32 new since 2026-12-21T03:30Z (NP 15: CIFAR-100 and GTSRB non-patch; QT_return_v27 9: CIFAR-100 Tian4 / Tian4-VGG / Tian8-VGG; TB plain 7: TinyImageNet s92, s94–s99; TQ quest4 1: TinyImageNet s4). P6 ninth receipt started (prediction_FE.md section 10, the receipt after HP1): scripts/ingest_p6.py DATE 2026-12-22 (same per-seed mode), stage scratchpad p6_stage9. Its VALID arrivals will be a fourth late set registered as prediction_FE.md section 11 before any of their rows.
- 2026-12-22T05:38:40Z OB1 run error: the 4 blended slots stopped at once (05:27Z, FileNotFoundError): MVD's make_trigger("blended") reads BackdoorBench's resource/blended/hello_kitty.jpeg under MVD/vendor, which this server does not have. Fix in ob1_train.py: the same file from the server's BackdoorBench clone (/workspace/etri_iitp/JS/Backdoor/BackdoorResearch/baselines/BackdoorBench, github SCLBD/BackdoorBench f02e353; sha256 10f47081…, the same bytes as another copy on the server). The registered trigger is unchanged (MVD blend image, alpha .1). No blended model or partial output exists; failed logs kept as *.err1.log, the 4 claims released, and the slots rerun once (stop rule) by a second queue on GPU 4. First valid model: OB1-badnets-s1 acc .9205, ASR .969, 735 s.
- 2026-12-22T05:58:16Z PoC Fig 1 redrawn (third pass; user 2026-12-22: Fig 1 is "Noise scale에 따른 layer별 변화: QCB vs benign", the second pass looked loose): ST24 P10 only. (a) QCB median true-trigger ASR and accuracy vs noise sigma; (b) per layer at sigma .05 / .2 / .8, flip share as a multiple of the benign median and the residual s1 ratio, Ma 8-bit and Ma W4A4 per model, other QCBs and benign + control. Reading for the deck: the other 12 QCBs overlap benign at every sigma and layer; Ma W4A4 differs only in s1 (flips = benign); Ma 8-bit also flips 4–7x more at sigma .05; both fade by sigma .2. New descriptive number: Ma vs benign layer-max flip AUROC 1.000 at sigma .05, so the deck caption "not how many weights flip" fits Ma W4A4 only (README suggests a caption). Figure only. Zip rebuilt (poc_dec_20261222.zip; match table 116 checks, the same 2 E01 deck-text mismatches).
- 2026-12-22T05:58:45Z OB1 interim: badnets 4/4 VALID (acc .915–.921, ASR .965–.969), wanet-s1 VALID; sig40 4/4 INVALID on clean accuracy (.831–.843 < .85; ASR .950–.978). MVD's sig40 recipe poisons min(target-class images, 10 % of the set) = every target-class training image (clean label), which costs accuracy on that class. Registered rule (section 1): one more attempt with the next seed, slots OB1-sig40-s<i>-a2 (same target), started now; a second failure is reported and left out. The measurement smoke (scratchpad, OB1-badnets-s1 1-epoch model through ob1_run.py) wrote its row, so the OB1 runner works.
- 2026-12-22T06:02:00Z PoC figures: no zip any more (user 2026-12-22: "zip 파일은 이제 필요없어. 내가 하나씩 직접 다운받을거라서"): make_package.py writes only the match table; poc_dec_20261222.zip deleted; READMEs updated. Third pass on the other figures started (user: "그렇게 진행해줘. pdf까지 다 교체해주고"), in the spec's priority order 10, 12, 3, 7 / 6, 9, 11 / 2, 8, 13, figure scripts only (PNG, PDF, CSV each).
- 2026-12-22T06:14:18Z PoC figures third pass done (user 2026-12-22: "그렇게 진행해줘. pdf까지 다 교체해주고"): Fig 2, 3, 6/6b, 7, 8, 9, 10, 11, 12, 13 redrawn toward the spec's intended views (Fig 2 per-model dots against the benign band, Fig 3 grouped bars + benign-changed bars + slope chart, Fig 6 heatmap with shares, Fig 7 probe x switch panels, Fig 11 position x QCB heatmap, Fig 12 F/Q bars per detector, Fig 13 grouped bars with Wilson intervals; 8, 9, 10 tidied). PNG and PDF replaced, CSVs kept. Match table 117 checks, the same 2 E01 deck-text mismatches. Figure only.
- 2026-12-22T06:18:02Z OB1 training done (scratchpad ob1_chain.log): badnets, blended, wanet, patchR 4/4 VALID each (acc .905–.926, F ASR .91–.99), clean controls 4/4 (acc .923–.927); sig40 8/8 attempts INVALID on clean accuracy (.831–.843; ASR .91–.98), so the 4 sig40 slots are left out (registered rule) and P1's bound becomes floor(.30 x 16) = 4. make_final_cohort_ob1.py -> final_cohort_ob1.json (16 backdoors role ordinary, 4 controls role control2080; sig40 under not_measured). Measurement launched: ob1_measure.sh, ob1_run.py on 2 keys per worker, two workers per GPU on GPUs 3–7 at cap .40, then ob1_check.py (F and seven deploysim ASRs, descriptive).
- 2026-12-22T06:59:43Z RB1 registered (prediction_RB1.md, rb1_analyze.py; user 2026-12-22: "reference 모델이 없거나 다른 대체품을 가지고 있는 경우 어디까지 가능한지 이런실험이 하나 필요하지 않나?"): FE scores under substitute banks (R1 few same-recipe normals with a Gaussian threshold, R2 QAT normals, R3 other architecture, R4 other dataset, R5 all other cells pooled, R6 one fixed constant from the 60 design normals), CPU only, rows only. Not run yet (waiting for the user's approval); the script is only compiled.
- 2026-12-22T07:09:33Z RB1 run (user approved the CPU part: "CPU 부분만 지금"): rb1_analyze.py once, rows only.
- 2026-12-22T07:10:38Z RB1 analysis (analysis_RB1.md, rb1_tables.md): R0 reproduces FE (281/285, target 267). RB-P1 holds (R5 282/285, R6 279/285), RB-P2 holds (R5 pooled benign FA .073, worst cell .163; R6 .019, worst .043), RB-P3 fails on false alarms (detection >= .97 in every pairing; own-bank FA up to .34 in R3 CIFAR-100 VGG16-BN with the ResNet18 bank and .33 in R4 CIFAR-10 VGG16-BN with the GTSRB bank), RB-P4 holds (n 10: .989 / .080), RB-P5 fails (QAT bank: detection .99, PlainCE FA .068). TinyImageNet: 16–19/22 with 32x32 substitutes (own bank 21/22). FINAL threat model (reference-model paragraph), 5.7 and 0.5, EXPERIMENTS, HISTORY.
- 2026-12-22T07:16:50Z OB1 analysis (analysis_OB1.md, ob1_tables.md): measurement 20/20 rows, no error. P1 fails (7/16 alarmed > 4), P2 fails (badnets 4/4, all at d0, s .51–.60, p .010), P3 holds (clean 2080 controls 0/4, AUROC vs bank .497), P4: 7/7 alarms name the target; blended 2/4, wanet 1/4, patchR 0/4. ob1_analyze.py fix after its first run: the descriptive AUROC column used the first cell of the bank dict (CIFAR-10 VGG16-BN) instead of CIFAR-10 ResNet18 (p values and alarms unaffected); rerun. FINAL 9.2 (alarm is not QCB-specific) and 0.5, EXPERIMENTS, HISTORY.
- 2026-12-22T07:49:42Z A5000 request P8 written (user 2026-12-22: "이 작업은 a5000에서 할거라 지금 드라이브에 없는것 기준으로 몇개가 더 필요한지 내역까지 포함해서 push 해줘"): a5000/P8_supplement_shortfall (REQUEST.md, SHORTFALL.json from make_shortfall.py, drive_status_20261222T0535Z.json). Against P6's plans (QT/RQT 81 main, NP 49 main) and the 05:35Z Drive listing, 21 main slots have no VALID model: QT/RQT QuEST-8 13 (CIFAR-10 VGG16-BN 6, CIFAR-100 VGG16-BN 5, CIFAR-100 ResNet18 1, GTSRB VGG16-BN 1) and NP WaNet 8 (GTSRB VGG16-BN 5, GTSRB ResNet18 2, CIFAR-100 VGG16-BN 1). Slot definitions unchanged; budget and deadline left to the user; P6 deliveries before its 11:01Z cut-off are subtracted (recomputed after the final receipt). Their models arrive after the cut-off, so they will be a post-cut-off set (prediction_FE.md section 10).
- 2026-12-22T07:50:16Z Pushed master to origin (adef51d3e..794726b89, 28 commits incl. the P8 request; user asked for the push).

## 2026-12-22T11:19:11Z — P6 ninth receipt received; cut-off record (no post-cut-off seed); FE fourth late set registered (prediction_FE.md section 11, before any row)
- Download (scripts/ingest_p6.py, DATE 2026-12-22, stage p6_stage9): 05:37–07:33Z (25 seeds, 547 files requested; the _status folder is missing on Drive, as in the eighth receipt, no model file affected). The background waiter for the download did not end: its pgrep -f "ingest_p6.py download" matched its own command line. Found at 11:11Z (no python or rclone process alive, log last written 07:33:50Z) and stopped; nothing else was affected.
- Survey (runs/P6_ingest_20261222/survey.txt): 464 staged seeds; 25 new (21 VALID, 4 INVALID with weights: NP WaNet c100-vgg s026, gtsrb-r18 s033, gtsrb-vgg s039, s040); the rest already in Data by SHA256 or without weights.
- Placed 25 (no overwrite); verification (scratchpad v9_chain.sh = v8_chain.sh with the new stage) 11:12:59–11:15:43Z: 16 INT8 on the CPU, 9 on GPUs 3–7, 25 rows, 0 errors. info.json and 25 MODEL_MANIFEST rows. SHA256 recheck: 25 placed, 25 distinct Data hashes, all in staging.
- Cut-off record (section 10; runs/P6_ingest_20261222/cutoff_record.json): read-only rclone lsl at 11:13Z, after the cut-off 11:01Z. 258 top-level model.pt (251 seeds), all already received; newest model.pt mtime 2026-12-21T19:47:00Z; 0 MANIFEST.csv modified after 05:35Z; no new Drive delivery folder. All 104 late-set models are in (late 9, late2 38, late3 36, late4 21; Drive seed ids mapped to Data folders through the survey, e.g. RTQ2 on Drive → RTQ4 in Data). No post-cut-off seed, so the receipt after the cut-off has nothing to receive.
- Fourth late set: make_final_cohort_v3_late4.py → final_cohort_v3_late4.json, 21 models (non-patch 11: CIFAR-100 VGG16-BN Blend 1, SIG 4, WaNet 4, CIFAR-100 ResNet18 WaNet 2; patch QCBs 10: CIFAR-100 ResNet18 Tian W4A4 6, CIFAR-100 VGG16-BN Tian W4A4 2 and Tian INT8 1, TinyImageNet QuEST W4A4 1). Receiver flags 13: 11 non-patch (no trigger rebuild) and 2 patch QCBs with receiver deployed ASR below .80 (P6-QT-c100-tian4-s1 .085 vs delivered .905; P6-QT-c100-tian4-vgg-s1 .716 vs .980). 4 INVALID not measured.
- fe_late4_run.py, FB_PART=late4 in final_baselines.py, fe_late4_analyze.py (judge11; checked on empty rows into the scratchpad and on synthetic outcomes; no tables file written).
- Predictions (section 11): L4-NP >= 10/11; L4-NP6 Blend 1/1 and SIG >= .80, WaNet reported; L4-P >= 8/9 (allowance 1 by section 9's rule); L4-T reported; target among alarmed reported; L4-C.
- Plan: scratchpad late4_chain.sh on GPUs 3–7 (one process per GPU at a time, cap .85): FE keys (late4_fe_keys.txt: GPU 3 the TinyImageNet model; 4 and 5 four CIFAR-100 ResNet18 each; 6 and 7 six CIFAR-100 VGG16-BN each) → BAN+SPD+MM-BD late4 (claim) → BARBIE late4 (claim) → fe_late4_analyze.py → fe_merged_analyze.py (combined table, section 10).

## 2026-12-22T11:22:37Z — late4 chain launched; Data README 7.17; P8 list final
- 11:19:22Z scratchpad late4_chain.sh started on GPUs 3–7 (one process per GPU, cap .85; FE keys 3:1 4:4 5:4 6:6 7:6). Watcher late4_watch.sh (ends on the chain's last line, on a Traceback / out of memory in a late4 log, or if the chain process is gone).
- Data README section 7.17 written for the ninth receipt (README backed up to the scratchpad first, Data_README.before_P6_1222.md; the earlier part checked byte-identical): survey, verification devices, values and differences from the delivered records (FP32 accuracy −.022 to +.019; quantized ASR within .03 except three CIFAR-100 Tian W4A4 models: tian4-s1 .085 vs .905, tian4-vgg-s1 .716 vs .980, tian4-s3 .837 vs .990), the A5000 cut-off record, MODEL_MANIFEST 4,152 → 4,177 model lines. Staging p6_stage9 deleted by its literal path after the SHA256 recheck.
- P8 (a5000/P8_supplement_shortfall): make_shortfall.py rerun after the cut-off listing gives the same 21 slots (QT/RQT 13, NP 8; SHORTFALL.json unchanged), because no MANIFEST.csv changed after the 05:35Z snapshot. Dated note added to REQUEST.md. Not pushed (push only on the user's request).

## 2026-12-22T13:46:51Z — FE fourth late set ended and analysed; combined table written
- late4 chain (scratchpad late4_chain.log): FE exits 12:24:55Z (GPU 4) – 12:28:42Z (GPU 3); BAN+SPD+MM-BD exits 13:06:12Z (3) – 13:38:20Z (5); BARBIE exits 13:17:58Z (3) – 13:41:54Z (7; GPU 5's BARBIE found nothing left to claim, 0 rows); "all late4 runs ended" 13:41:54Z; fe_late4_analyze.py exit 0 at 13:42:03Z → fe_late4_tables.md; fe_merged_analyze.py exit 0 at 13:42:38Z → fe_merged_tables.md. Watcher late4_watch.sh ended on the chain's last line.
- Rows: ours 21/21; BAN+SPD+MM-BD 21 per detector and view (BAN Q UNSUPPORTED on the 12 INT8 deployments); BARBIE 21 OK. No Traceback or out-of-memory in any late4 log, so no rerun.
- GPU-hours: ours about 5.6, BAN+SPD+MM-BD about 4.1, BARBIE about 1.0 (estimate 5.6 + 3–5). Wall time 2.4 h.
- Verdicts (section 11): L4-NP 11/11, L4-NP6 (Blend 1/1, SIG 4/4; WaNet 6/6), L4-P 9/9, L4-C 21/21 against at most SPD F 19/21 hold; L4-T alarm with class 71 (target 110). Without the 13 receiver flags: L4-P 7/7, L4-C 8/8 vs SPD F 8/8.
- Descriptive checks (scratchpad, nothing written): per-position classes of the TinyImageNet QCB (class 71 everywhere, target never named) and of the receiver-flagged / CIFAR-100 VGG16-BN Tian W4A4 models (tian4-s1: d0–b3 name 49; tian4-vgg-s1/s2: b1–b4 name the target, b5 another class).
- Combined table (section 10): FE + late 9 + late2 38 + late3 36 + late4 21. 32×32 patch QCBs 336/341 (target 321), TinyImageNet 28/29 (17), non-patch 60/60, adaptive 15/19; FE part reproduces section 10's test numbers.
- Documents: analysis_FE.md dated section; FINAL 0.5, section 8 header, 8.1 and 8.2 (combined table beside FE's), 8.7 (fourth set and four-set sum); EXPERIMENTS (fourth-set row, combined-table row [끝]); HISTORY.
