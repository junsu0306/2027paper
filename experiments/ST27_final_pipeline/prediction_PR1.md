# ST27 PR1: depth 0 in the class pre-rank

Written 2026-12-11T10:47Z, before any PR1 row. One smoke row (CIFAR-10 VGG QCB 832c6048ad, in the session scratchpad) only checked that the code runs and that the recomputed latent pre-rank reproduces v2.9's C (5/5 states).

User (2026-12-11): "멈추고 너가 말한 대로 진행해 보자". This came after my proposal to stop the LS1 TinyImageNet normal rows and use the GPUs to put depth 0 into the class pre-rank.

## Why
- All four T8 models (TinyImageNet QuEST-8) are missed by v2.9 and by U2.
- T8 localization (prediction_T8.md, addendum 3):
  - the switch sits in the stem and layer1;
  - the selected 5 states contain a switching state in 4/4;
  - the target is outside C in 3/4 (C = v2.9's candidate set).
- The pre-rank probes only the layer2–4 boundaries. By the M1 lemma, a probe there cannot express a switch upstream of it.
- Depth 0 (the input) is upstream of every switch. The probe family already treats the input as depth 0 under one budget rule (U2, ε .25). So the pre-rank should include depth 0.

## Measurement (pr1_rank0.py)
- **Cohort and states:** every U2 row (the 199 registered models plus the NEW models), with the 5 states of its U2 row (= v2.9's).
- **Per state:**
  - the v2.9 latent pre-rank at the three boundaries, recomputed with the same code, seeds and numbers, all classes;
  - the same pre-rank at depth 0. It uses the input search of the arms (E4.search, F condition) with the U2 budget ε .25 · √(chw) · RMS(cal[0:500]), 20 steps × 16 images, all classes. Search on cal[0:500], gains on cal[500:700], as the latent pre-rank.
- Every class's gain is stored at every depth.
- **Order:** QCBs first (TinyImageNet, then 32×32), then the rest.

## Candidate rules (applied offline, pr1_analyze.py)
- **v2.9:** C = top 5 of the latent gains at p*, the rule-M boundary (largest contrast).
- **Primary rule R2:** C = top 5 of max(g⁰_k, g^{p*}_k), the two depths the arms use.
  - Gains are on the same scale at both depths: the fraction of images moved, minus clean hits.
  - The latent arm's position stays p*, as in v2.9.
- **Reported only:**
  - R4: the same maximum over depth 0 and all valid boundaries;
  - M4: rule M over depth 0 and the boundaries (C from the winning depth);
  - D0: depth 0 alone.
- **A** = C + 10 random classes from the rest, with v2.9's seed rule.

## Stage 1: target recall (QCBs)
"Target in C" means the target is in C of at least one of the 5 states, since D5 can pick any state.

- **PR-P0 (reproduction):** the recomputed latent C equals the v2.9 C in ≥ 95 % of (model, state) pairs.
- **PR-P1 (T8):** under R2 the target is in C for ≥ 2 of the 4 T8 models (v2.9: 1/4).
- **PR-P2 (no loss):** target recall under R2 on the design QCBs plus the TinyImageNet non-T8 QCBs is ≥ v2.9's − 1.
  - Risk: depth-0 gains of non-target classes can push the target out of the top 5. In the smoke row the depth-0 top 5 did not contain the target in 2 of 5 states.

## Stage 2: detection (after stage 1; same code as U2 at ε .25)
- For every model whose R2 C differs from v2.9's in any state, both arms are rerun at ε .25 on the new A.
  - This includes normals, because their τ changes too.
  - Other models reuse their U2 ε .25 rows.
- D5, τ = the cell's PlainCE maximum, and the alarm rule are as in U2.
- **PR-P3:** ≥ 1 T8 model is alarmed with the target.
- **PR-P4 (harm):**
  - design QCBs stay 76/76;
  - QAT/control alarms (design + TinyImageNet) are ≤ U2's 5 + 1.

## Adoption rule
- R2 replaces the v2.9 pre-rank (FINAL 5.3b) only if all three hold:
  - stage 2 detects at least one more QCB than U2 at ε .25 (D ≥ 85 + 1, counted as in U2);
  - Q ≤ 5 + 1;
  - design QCBs stay 76/76.
- Otherwise the v2.9 pre-rank stays. T8 is then reported as a limitation, with the mechanism (upstream switch, pre-rank depth).
- The NEW models are reported separately and do not enter the rule.

## Cost
- Smoke: CIFAR-10 22 s per model.
- Expected: about 1–2 min per 32×32 model and about 25 min per TinyImageNet model. In total about 1,100 GPU-minutes, i.e. 2–3 h on GPUs 3–7 with up to 2 workers per GPU.
- Stage 2 depends on how many C change.
