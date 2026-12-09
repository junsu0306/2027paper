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
