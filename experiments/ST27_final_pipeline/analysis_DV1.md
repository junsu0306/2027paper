# ST27 DV1: S − F representation difference — analysis (diagnosis; the method is unchanged)

Written 2026-12-11T12:50Z from dv1_tables.md (dv1_analyze.py; prediction_DV1.md dd6312e1, with three smoke values disclosed before commit; rows runs/ST27_DV1_20261211).
- **Part A** (true trigger, mechanism analysis only): all 203 models.
- **Part B** (search, no trigger): the 10 TinyImageNet QCBs including T8. It was stopped there: once DV-P1 had failed and the T8 rows were in, the registered use was fixed, and the remaining rows (normals' false alarms of a search that finds nothing) could not change it.

| prediction | result | falsification criterion hit? |
|---|---|---|
| DV-P1: switching QCBs ('sel' state) ρ* ≥ 3 in ≥ 80 %, and in ≥ 4 families | 25/92 (27 %); only SIG ≥ 70 % | yes (fails) |
| DV-P2: non-QCB models with a foreign trigger ρ* ≤ 1.5 in ≥ 80 % | 109/109 (max 1.32) | no (holds) |
| DV-P3: T8, weight-only state, ρ ≥ 3 at some depth in ≥ 3/4 | 4/4 (layer4: 3.3–5.1) | no (holds) |
| DV-P3b: T8, ρ at stem or layer1 ≥ 3 in ≤ 1/4 | 0/4 (≤ 1.29) | no (holds) |
| DV-P4: part-B search finds the T8 target above every Tiny PlainCE | 0/4 (contrast ≤ .012, wrong class) | yes (fails) |

**Use (registered):** DV-P1 and DV-P4 fail, so there is no step 2. **T8 stays a limitation; the method stays v2.10.**

## Reading
- **The trigger-driven S − F difference is QCB-specific.** A QCB's own trigger raises the S − F difference above a random perturbation of the same size. In no normal, QAT or control model does the cell's common trigger do so (109/109 ≤ 1.32). This supports the premise of the method (the backdoor lives in the quantization difference), measured inside the network.
- **It is neither universal nor early.**
  - In the state the method selects it reaches ρ ≥ 3 in 27 % of switching QCBs.
  - In the best weight-only switching state it is common for QuANTI (11/14), Tian (13/20), T8 (4/4) and SIG (4/5), and weak for Ma (5/21), QuEST 4-bit (1/13), Blend, WaNet and Warp.
  - Where it appears, it appears late: layer3/layer4 (R18) or features.33 (VGG). It never appears at the stem or layer1. In T8 the switch enters at the stem (localization) but is small there (ρ ≤ 1.29) and grows downstream (layer4 3.3–5.1).
  - Activation-quantized states have a large clean S − F difference (rounding), which hides it.
- **A search that maximizes the difference does not find it.**
  - Part B raised the divergence to at most 1.11× in every TinyImageNet QCB. This includes the ones the method already detects (03fb, 5dff, ab5b, c6e8).
  - Its class contrast stayed ≤ .06 (vs .5–.9 for the arms on the detected ones).
  - So, at ε .25 with 60 × 16 steps, gradient ascent from clean inputs does not climb toward the trigger with this objective either. Caveat: the objective and step settings were not tuned; they copy the arms.
- **What this says about T8 (for the limitation section):**
  - The T8 switch is small where it enters (stem weights) and amplified downstream.
  - The selected states switch (4/4), and the true trigger lies inside the ε .25 budget (L2 ≈ 12.6 vs 14.7).
  - Still, local gradient search from clean inputs finds it with neither objective (output class, internal difference).
  - A probe injected downstream (the latent arm) cannot reproduce an upstream switch (M1).
