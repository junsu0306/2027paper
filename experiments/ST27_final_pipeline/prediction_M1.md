# ST27 M1 prediction: does the switch depth decide which differential probe sees the QCB?

Written before the run; the time is in the commit.
- User request (2026-12-10): verify the input + latent structure by principle and experiment before any adoption. The user said "진행해줘" and that it can run next to E4.
- This test decides whether the "two probes" argument holds, and whether E5b (all design models) is worth running.

## Claim under test
- **Lemma (structural):**
  - Let a probe add v at the output of stage l, with the same v in F and S. Let F and S differ only in layers at or before l (the switch is upstream).
  - Then the layers after l are the same function in F and S. The only source of a differential flip is the clean feature gap h_S(x) − h_F(x), which the attack keeps small (clean agreement).
  - So a probe at l is blind to an upstream switch. It can use a switch only if the switch lies after l.
- **Claim (empirical):**
  - The input probe passes every layer, but it weakens when the switch is deep (layer4).
  - A probe at the end of stage 3 sees a deep switch better than the input.
  - Together the two probes cover the depths that attacks choose. E06, E05x and E08 measured those depths: first conv to layer4, and seed dependent within Tian alllayers.

## Setup (m1_depth.py)
- **Models:** 41 QCBs whose weight switch was localized with the true trigger. Mechanism analysis only.
  - Switch in layer4 (ResNet18), 25: Tian-8 (CIFAR-10 4, CIFAR-100 4, GTSRB 4), Tian W4A4 4, E08 Tian orig 4, actquant 4, alllayers s2.
  - Switch in layer3, 1: E08 Tian alllayers s3.
  - Switch in the stem or layer1, 10: Qu-ANTI 4, QuEST W4A4 (CIFAR-10 1, CIFAR-100 1), CIFAR-100 QuEST-8 2, E08 Tian alllayers s1 and s4.
  - VGG16-BN Tian-8, 5: features.0 ×3 and block 5 (features.34, .37) ×2.
- **States** (from each model's own switching recipe):
  - **unit:** only the switch unit(s) quantized, everything else F, activations FP32 (E06 b "sufficient").
  - **comp:** every layer quantized except the switch unit(s). The backdoor is expected to be off (E06 b "necessary"); this is the control.
  - **own:** the full deployment.
- **Arms** (identical to E5; every class; F condition):
  - IN: input round 1, 60 × 16, β .25.
  - L2 / L3: latent round 1 at the end of stage 2 / 3. ResNet18: layer2 / layer3. VGG16-BN: features.13 / .23. Budget .25 · √numel · RMS.
- **Probe position:** for L2 / L3, a switch is downstream if every switch unit lies after the probe.
  - ResNet18: stage > 2 / > 3.
  - VGG16-BN: features index > 13 / > 23.
- **Measures** (analysis written after this commit, before results are read):
  - Per (model, state, arm): the S2 pick (class and held-out class contrast, as E4/E5).
  - hit = the picked class is the true target.
  - ct = the held-out contrast of the target class.
  - A model enters P1–P4 only if its unit state has ASR ≥ .5 (the construction reproduces the switch).
- **Seen before writing:**
  - The locations (E06 b, E05x, E08).
  - The E5 pilot (post hoc family pattern).
  - A smoke run of 2 models (Tian alllayers s1, QuEST W4A4 04aa), of which only the state ASRs and times were viewed. Unit / comp / own ASR: 1.00 / .01 / 1.00 and .50 / .21 / .98. Both are rerun in the run.

## Predictions
- **P1 (lemma, unit state).** Over (model, latent arm) pairs:
  - upstream: hit ≤ 30 % and median ct ≤ .05;
  - downstream: hit ≥ 75 %.
- **P2 (input reaches every depth, unit state).** IN hit ≥ 75 % both in the stem/layer1/features.0 group and in the layer4/block-5 group.
- **P3 (input weakens with depth, within Tian, unit state).** Median IN ct of Tian layer4/block-5 switches < median of Tian layer1/features.0 switches (alllayers s1, s4; VGG ×3).
- **P4 (crossover, unit state).**
  - Downstream of L3: L3 ct > IN ct in ≥ 60 % of models.
  - Upstream of L3: IN ct > L3 ct in ≥ 80 %.
- **P5 (control, comp state).** Every arm hits the target in ≤ 20 % of the models whose comp ASR < .5.
- **P6 (realistic, own state).** The P1 split holds for the latent arms: downstream hit ≥ 75 %, upstream ≤ 30 %.
- **Middle case (alllayers s3, layer3, n = 1; reported, not judged):** expected L2 hit, L3 miss.

## Falsification and use
- If P1 or P6 fails, the structural-blindness reading is not supported, and the E5 family pattern is not explained by depth.
- If the downstream half of P4 fails (input ≥ L3 even for deep switches), there is no depth where the latent probe beats the input. The necessity argument for two probes is then not shown, and E5b is not run.
- If P2 fails for deep switches, the input does not reach every depth. The two-probe argument gets stronger, and the v2.6/v2.7 claim of input coverage gets weaker. Both are reported.
- If P5 fails, hits may not come from the switch. P1–P4 are then read with that caveat.

## Limits stated now
- Deep switches are mostly Tian and shallow ones mostly Qu-ANTI/QuEST, so family and depth are confounded. P3 and the Tian-only reading (alllayers s1–s4, VGG features.0 vs block 5) are the within-family checks; n is small.
- No normals and no thresholds: this tests the mechanism, not detection rates.
- The latent budget is untuned (as in E5). The true target is used only to score hits.
