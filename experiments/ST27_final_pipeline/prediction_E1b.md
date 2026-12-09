# ST27 E1b prediction: is the switch carried by single deployment components?

Written 2026-12-09T10:48Z, before the run. User approval: "E1b는 진행해주고" (2026-12-09).

## Seen before writing (declared)
- One smoke model, B25-C10-VGG-QCB-QuEST-IAO-W4A4__b15488e5fc (iao4). It is rerun in the run and reported with the others.
  - Mean margins: F −9.68, W alone −3.00, BN alone −1.66, A alone −7.46, D +7.35.
  - Single effects add to 16.92 against a total of 17.03, so the interaction is small.
  - Yet no single component reaches ASR .5: W .19, BN .33, A .03. The activation side (BN + A) reaches .73, and D .97 (E1 lib .97).

## What is measured
- **Pairs:** each design QCB × each library preset that switches it on in E1 (ASR ≥ .5).
  - 81 QCBs, 194 pairs.
  - The one QCB that no preset switches (a Grid-Ma model trained on its own grid) is listed separately.
- **Cells (E05 factorial):**
  - W ∈ {F, Q (the preset's weight rounding)};
  - BN ∈ {recipe, stored}, iao presets only;
  - A ∈ {off, full, clip, round}.
  - Quantizers are calibrated per (W, BN) on the defender images, exactly as the preset does.
  - The cell (Q, recipe, full) is the preset; it is checked against E1's lib ASR.
- **Named cells:**
  - D = (Q, recipe, full).
  - W = (Q, stored, off) for iao, (Q, recipe, off) otherwise.
  - BN = (F, recipe, off), iao only.
  - A = (F, stored, full) for iao, (F, recipe, full) otherwise.
  - Activation side A+BN = (F, recipe, full).
- **Margin:** m(x) = z_target − max over j ≠ target of z_j, on the 500 triggered E1 test images.
- **Decomposition at the mean margin** (an exact identity; I is defined by it):
  - Two factors: Δ = m̄(D) − m̄(F) = Δ_W + Δ_side + I2.
  - Three factors (iao): Δ = Δ_W + Δ_BN + Δ_A + I3.
  - Interaction shares r2 = |I2| / |Δ| and r3 = |I3| / |Δ|.

## Predictions
- **P1 (additivity).** Median r2 over pairs ≤ .25, and r2 ≤ .5 in ≥ 80% of pairs.
- **P2 (one side suffices at the preset's own dose).** For ≥ 90% of the 81 QCBs, the W cell or the activation-side cell reaches ASR ≥ .5 under some switching preset.
- **P3 (no rounding-noise channel).** The rounding-only cell reaches ASR < .5 in ≥ 95% of pairs:
  - (F, stored, round) for iao, (F, recipe, round) otherwise.
- **P4 (attack construction).** The W cell reaches ASR ≥ .5 in ≥ 90% of the pairs of the weight-emulating attacks: Ma, Tian and Qu-ANTI on ResNet-18, including Grid and B25 variants of these.

## Falsification
- The claim "the switch is carried by components additively, so component states plus the search budget suffice" is falsified if:
  - P1 fails (interaction-dominated pairs are common); or
  - P2 fails by more than 4 QCBs.
- P3 failing would add a per-input rounding channel that the A states cover only as noise.
- P4 failing would contradict the attack-construction argument (appendix A of PHENOMENA).

## Reported in addition (no prediction)
- Where no single cell switches, each component's mean margin gain against |m̄(F)|.
- The E1 ASR of the defender states for the same QCB (W states, A states, N, Bfp), to show which defender state supplies the missing dose. Examples: N's 2× noise for the BN channel, and the search perturbation's own margin.
