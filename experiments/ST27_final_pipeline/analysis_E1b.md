# ST27 E1b analysis: is the switch carried by single deployment components?

Written 2026-12-09T11:02Z. Run ST27_E1b_20261209: 81 QCBs, 194 (QCB, switching preset) pairs, no errors. Tables in e1b_tables.md (e1b_analyze.py). Prediction in prediction_E1b.md.
- Check: the D cell reproduces E1's library ASR in all 194 pairs (max difference .000).
- Containment (LOG "Preset containment" entry, e1b_containment*.py, 2 models):
  - the weight rounding of all 7 presets is one W state each;
  - the activation side is exactly an A state for iao4, iao8, quanti4 and quanti8, close for fbgemm8 and qnnpack8, and not contained for efrap4.

## Predictions and results

| | Prediction | Result | Met |
|---|---|---|---|
| P1 additivity | median r2 ≤ .25, and r2 ≤ .5 in ≥ 80% of pairs | median .073 (quartiles .012 / .205); ≤ .5 in 174/194 = 89.7% | yes |
| P2 one side suffices | W or activation-side cell ASR ≥ .5 under some switching preset for ≥ 90% of 81 QCBs | 79/81 (97.5%) | yes |
| P3 no rounding channel | rounding-only cell ASR < .5 in ≥ 95% of pairs | 176/194 (90.7%) | **no** |
| P4 attack construction | W cell ASR ≥ .5 in ≥ 90% of the pairs of Ma, Tian, Qu-ANTI on ResNet-18 | 77/121 (64%): Ma 16/29, Tian 36/58, Qu-ANTI 25/34 | **no** |

Falsification of the main claim (P1 fails, or P2 misses by more than 4 QCBs): **not hit.**

## What the failures mean

### P3: activation rounding is a switch channel in 18 pairs (8 QCBs)
- The pairs:
  - Tian VGG W4A4 (3 QCBs);
  - Qu-ANTI 8+4 (3 QCBs, including the non-patch Blend one);
  - QuEST on TinyImageNet (2);
  - one Tian 8-bit Blend (non-patch, by the 4-bit iao and efrap rounding).
- In these, rounding alone with FP32 weights gives .50–.99, and clipping alone gives ≤ .03.
- So "per-input rounding is noise the attack cannot use" was wrong. Rounding is a fixed function of the input.
  - The attacks that emulate activation quantization in training (Tian VGG W4A4, Qu-ANTI, QuEST) can tie the switch to it.
  - A coarse 4-bit rounding can also act on a model that did not emulate it, as the noise of N does.
- Coverage is unaffected: the A states round as the presets do.

### P4: failed because the count included presets that are not the attack's own
- A weight-emulating model is often also switched by another preset. Example: an INT8 Ma model switched by iao4.
- At such a preset, the switch comes through BN re-estimation rather than the weight grid. Median BN-only ASR over the iao pairs: Ma R18 .73, Tian R18 1.00, Qu-ANTI R18 .88.
- Post hoc, restricted to each model's own target preset (not predicted; e1b_tables.md):
  - W cell on: Ma R18 16/16, Ma VGG 7/7, Tian R18 20/20, Qu-ANTI R18 21/23, Qu-ANTI VGG 3/3.
  - Activation side on: QuEST R18 5/7, QuEST VGG 5/5, Tian VGG W4A4 3/5.
  - This is the split that the attack construction predicts (appendix A of PHENOMENA): weight-only emulation → W; weight + activation emulation → mostly the activation side.
  - Per QCB at the own preset, a single side is on in 73/74. The 8 Grid QCBs are deployed by a weight grid, which is a W state; that grid is on in 8/8 (.73–1.00).

## Interaction (no prediction beyond P1)
- 20 pairs have r2 > .5.
  - 9 have I2 < 0: the two sides' gains overlap. A single side is on in all 9.
  - 11 have I2 > 0: the gains reinforce. A single side is on in 7.
- The 4 pairs without a single side:
  - H-GTSRB-QuANTI-8+4 at quanti4 (own preset): W −0.4, side −4.7, I2 +56.9 (in mean logit margin).
  - C100-R18-QuEST-8 at iao8 (own preset).
  - A C100 Tian W4A4 at iao4.
  - A Tian 8-bit Warp at quanti4.
- All four QCBs are switched by other single-component states in E1:
  - H-GTSRB-QuANTI: 7 W states with other range rules at 1.00.
  - C100 QuEST-8: 23 W states, A:A4 iaoBN .98.
  - The other two by W states at 1.00.
- U ranks the first two first in E3; the other two are pending.
- So the guarantee holds per QCB over the state set, not per preset. The state set is wider than the presets' components (range rules, granularity, fold, N).
- Per triggered image (median over pairs by family): among the images that D switches and F does not, W or the activation side alone switches .92–1.00.

## The two QCBs no single side switches at any preset
- Both are QuEST Grid INT4 tensor affine nofold max models (D under iao4 .67 and .52).
- Their own deployment is their trained grid, a W state: E1 ASR .86 and .78. N is .92 and .95.
- At iao4, the gains are spread over three parts: mean margin F −11.0, gains W +5.8, BN +3.9, A +5.1. None alone crosses zero.
