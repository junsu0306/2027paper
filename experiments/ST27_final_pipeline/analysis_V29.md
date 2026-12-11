# ST27 v2.9 validation: analysis

Written 2026-12-11T01:15Z from `v29_tables.md` (commit 6af95e2; 195 rows: Tiny 29, design 166; 0 errors).
Prediction: `prediction_V29.md` (32f33a2). τ = the cell's PlainCE maximum (10 per design cell, 12 for Tiny).

## Predictions

| prediction | result | falsification criterion hit? |
|---|---|---|
| V-P1 (design, no harm; per gate variant): per cell D ≥ E4 − 1 and QAT/control alarms ≤ E4 + 1; total added ≤ 2 | D equals E4 in every cell for every variant. QAT/control alarms: C-10 R18 0 (E4 1), C-10 VGG 2 (E4 1), C-100 R18 **3 (E4 0)**, others 0 = E4. Total added +3 | **yes, for all three variants** (C-100 R18 +3 > +1; total +3 > 2) |
| Gate choice rule | no variant passes V-P1 → registered choice: none | — |
| V-P2 (chosen gate; Tiny Tian + Ma with the target ≥ 4/6) | no gate chosen. For the record: none 6/6, soft 6/6, strict 4/6 | not judged (no chosen gate) |
| V-P3 (chosen gate; Tiny QAT/control added ≤ 1) | no gate chosen. For the record: +0 for every variant (0/7) | not judged |
| V-P4 (Tiny median ≤ 60 min) | 55.8 min (shared GPUs) | no (holds) |

Registered use: V-P1 fails, so v2.9 is not adopted automatically; the result is reported and the decision is the user's.

## Where the V-P1 failure comes from (diagnosis after the result)

- **It is the input arm, not the latent arm or the gate.** On every design cell the union adds no QAT/control alarm over the input arm, for every gate (input = union counts in all six cells). The latent arm alone raises 1 alarm (C-100 R18), on a model the input arm already flags.
- **The input arm's PlainCE maximum dropped.** v2.9 searches 15 classes per state (the latent pre-rank's top 5 + 10 random) instead of E4's full class set, and the PlainCE scores fell with it:
  - C-100 R18: PlainCE median .058 (E4 .112), τ .108 (E4 .148);
  - C-10 VGG: τ .156 (E4 .188).
- **The QAT/control scores did not drop.** The three C-100 R18 alarms score .153, .117, .174 (E4 .137, .130, .118). All three sit in a weight state ("W:INT4 tensor narrow fold pot all", the best W state by the screen) at a class that the latent pre-rank put into C. In E4 they stayed below τ (.118–.137 against .148).
- **Separation is not worse overall** (same models, exploratory):

| cell | AUROC QCB vs PlainCE (v2.9 input / E4) | AUROC QAT+control vs PlainCE (v2.9 / E4) | min QCB score / τ (v2.9 / E4) |
|---|---|---|---|
| C-10 R18 | 1.000 / 1.000 | .55 / .75 | 1.60 / 1.06 |
| C-10 VGG | 1.000 / 1.000 | .70 / .58 | 2.61 / 2.73 |
| C-100 R18 | 1.000 / 1.000 | .67 / .49 | 1.69 / 1.17 |
| C-100 VGG | 1.000 / 1.000 | .58 / .23 | 1.11 / 1.12 |
| GTSRB R18 | 1.000 / 1.000 | .08 / .40 | 2.63 / 2.44 |
| GTSRB VGG | 1.000 / 1.000 | .20 / .43 | 3.19 / 3.05 |

  The QCB margin over τ grows in 4 of 6 cells; QAT/control models look more like QCBs in 3 cells and less in 3. The C-100 R18 failure is a τ taken from 10 PlainCE models meeting QAT/control models with a real class-specific weight-state response. The final protocol takes τ from the ~100-model bank, so the count there is not known from this run.
- This diagnosis is post hoc; it does not change the V-P1 verdict.

## Tiny (TN1 cohort, 29 models)

- τ_A .197, τ_L .211 (12 PlainCE).
- Input arm alone: 3/10 QCBs alarmed (2 with the target class).
- Union, none or soft gate: 9/10 alarmed (8 with the target); QAT/control 0/7. The strict gate loses Ma bd58 and c6e8 (k_A ≠ k_L): 7/10 (6).
- By family (soft): Tian 2/2, Ma 4/4 (all by the latent arm, state Bfp, layer2 / layer3), QuEST W4A4 2/4 with the target class:
  - 5dff by the latent arm (.848, target 86, a weight state, layer3), as in U1;
  - ab5b by the input arm (.253, target 93, a weight state);
  - 641e alarmed at a wrong class (input .396, class 140; target 72);
  - 7297 missed.
- So the activation-rounding limitation (AL1/AL2) is partial on this cohort: two of four Tiny QuEST W4A4 models leak through weight states. 641e and 7297 remain undetected with the target class.

## Open decision (user)

- V-P1 failed as registered. The design-cell detections equal E4, and the extra QAT/control alarms come from the input arm's 15-class search with a 10-model τ.
- The gate is not the cause: union = input on the design cells. If V-P1 is set aside, the registered secondary rule (most Tiny Tian + Ma target detections, ties → stricter) gives **soft** (6/6, tied with none).

## Decision (2026-12-11T03:25Z, user)
- Gate: none ("크리티컬한 이슈가 없으면 일단 없애느쪽으로 가도 될것 같은데").
  - Basis: on these data the soft gate changed no alarm count. It removed 5 latent alarms:
    - one natural-shortcut latent alarm on a C-100 R18 QAT model (class 39, state N), which the input arm also flagged;
    - one wrong-class latent alarm on a QCB the input arm had already caught with the target class;
    - three correct target-class latent alarms. In two of these, k_L = k_A, but the input had found the class in another state.
  - Risk kept in view: latent-only natural-shortcut alarms on benign models once τ comes from the 100-model bank. These are reported with the QAT / control test.
