# ST27 FS1 (first named A1): a fixed standard state set instead of the screen (offline, existing rows)

Written 2026-12-11T03:47Z, before computing. User (2026-12-11): "A 계산 부터 미리 하고 있자" (state-selection improvement, idea A).

## Question
Does a fixed set of standard deployment states, with no screen, contain a switching state as often as v2.9's screen-selected 5?

## Sets (defined now, before any count)
- **std5**, the same size as v2.9:
  1. W:INT8 channel sym nofold max all. Per-channel symmetric min-max, the fbgemm / TensorRT weight default. Our grid has per-channel with BN folding only for pot calibration, so nofold.
  2. W:INT8 tensor affine fold max all. Per-tensor affine min-max, folded: the qnnpack default.
  3. A:A8 affine. PyTorch per-tensor affine activations.
  4. N.
  5. Bfp.
- **std9** = std5 plus W:INT4 channel sym nofold max all, W:INT4 tensor sym fold max all, A:A8 iao, A:A4 iao.
- **References:**
  - v2.9: each model's selected 5 (v2.9 rows);
  - random5: N + Bfp + 3 random of the other 125, as an expectation;
  - all127: an upper bound (any switching state among the 127).

## Ground truth (mechanism analysis only)
- A state switches a QCB if its true-trigger ASR is ≥ .5 there.
- Sources:
  - E1 rows (82 design QCBs, all 127 base states);
  - TD1 rows (Tiny QCBs).

## Measures (a1_fixed_set.py)
- Recall: the share of QCBs whose set contains at least one switching state. Reported per family and per resolution.

## Predictions
- A1-P1: std9 recall ≥ v2.9 recall on the design QCBs.
- A1-P2: std5 recall < v2.9 recall on the design QCBs. std5 has no 4-bit state.

## Use
- Recall is only the first stage: a switching state in the set is necessary for detection, not sufficient.
- If std5 or std9 matches v2.9, an end-to-end check of the fixed set, with the arms on those states, is registered next.

## Note 2026-12-11T04:04Z (renamed)
- First registered and analysed under the ID A1. That ID already belonged to the v2.7 N / Bfp ablation (a1_bn_ablation.py, a1_tables.md), and this analysis had overwritten a1_tables.md. a1_tables.md is restored from git (3b4f7ace^), and this analysis is renamed FS1 (fs1_fixed_set.py, fs1_tables.md, identical numbers). No prediction or result changed.
