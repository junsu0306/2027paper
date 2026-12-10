# ST27 SP2 analysis: cached latent class pre-rank

Written 2026-12-10T10:20Z. 105 design models (CIFAR-100 R18 37, GTSRB R18 27, CIFAR-100 VGG 21, GTSRB VGG 20). After the tail-check fix (same batch) no state lacks a latent rank. Tables: sp2_latent_tables.md (latent only), sp_combo_tables.md (with SP1, ResNet18 cells).

## Pre-registered predictions (ResNet18 cells)
| | prediction | result | verdict |
|---|---|---|---|
| P1 | latent 60 steps top 10 contains the target at the full s* for ≥ 90 % of QCBs; union with input top 10 ≥ 97 % | target 19/22 (86 %); union 19/22 (models with both pre-searches) | fails |
| P2 | union (m 5, r 10) keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1 | D equal; Q 2 vs 0 | fails (Q) |
| P3 | latent pre-rank ≤ 1/3 of the full input search per state | CIFAR-100 R18 190 s vs 1,280 s per model (.15); GTSRB R18 66 vs 468 (.14) | holds |

## The configuration used afterwards (chosen post hoc on the ResNet18 rows): latent only, 20 steps, top 5 + 10 random
| cell | full search D / Q | latent 20, top 5 D / Q | full k* among candidates |
|---|---|---|---|
| CIFAR-100 R18 | 17/17, 0/10 | 17/17, 0/10 | 15/17 |
| GTSRB R18 | 13/13, 0/4 | 13/13, 0/4 | 12/13 |
| CIFAR-100 VGG | 7/7, 0/4 | 7/7, 0/4 | 7/7 |
| GTSRB VGG | 6/6, 0/4 | 6/6, 0/4 | 6/6 |

## Addendum V1 (VGG confirmation of that configuration, registered before the VGG rows)
- D ≥ D(full) − 1 and Q ≤ Q(full) + 1 in each VGG cell: 7/7 · 0/4 and 6/6 · 0/4. **Holds.**
- Full k* among candidates for ≥ 90 % of VGG QCBs: 13/13. **Holds.**

## Reading
1. Adding the input pre-search (union) raises false alarms. The pre-registered union rule fails. The latent rank alone reproduces the full search in all four cells.
2. Where the full pipeline's class is not among the latent candidates (3 R18 QCBs), the restricted pipeline still detects them through another state or class.
3. Too few candidates (top 3) loses QCBs; too many (top 10) adds false alarms in some cells. Top 5 is the setting carried forward.
4. Cost: the latent rank of all classes takes 1–4 min per model (60 steps; 20 steps is a third), against 8–21 min for the full input search.
5. **Status:** a post hoc choice confirmed on held-out architecture cells (VGG). It is checked next with the single script (final_v28.py) on all design models and on TinyImageNet (TN1).

## SP2b result (2026-12-10T11:28Z): the probe-position rule "input of the final stage" (prediction R1)
Rows: runs/ST27_SP2b_20261210/results (41 VGG design models, probe features.33). Tables: sp2b_latent_tables.md.

| VGG cell | full search D / Q | features.23 (V1) D / Q, full k* in top 5 | features.33 (SP2b) D / Q, full k* in top 5 |
|---|---|---|---|
| CIFAR-100 VGG16-BN | 7/7, 0/4 | 7/7, 0/4, 7/7 | 7/7, 0/4, 6/7 |
| GTSRB VGG16-BN | 6/6, 0/4 | 6/6, 0/4, 6/6 | 6/6, 0/4, 5/6 |

- **Prediction R1:** each VGG cell keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1 — this part holds. The full k* is in the candidates for ≥ 90 % of the VGG QCBs — this part fails: 11/13 = 85 %.
- **Falsification criterion hit: yes (R1 fails).** As registered, the rule "input of the final stage" is reported as not supported for VGG16-BN, and features.33 is not adopted.
- **The two misses:**
  - GTSRB VGG Ma W4A4 065c: k* = target 11 in W:INT4 channel affine. Its latent rank was 0 at features.23 and 8 at features.33.
  - CIFAR-100 VGG QuEST W4A4 cc79: k* = target 71 in W:INT4 tensor sym fold. Its latent rank was 1 at features.23 and 21 at features.33.
  - Both are full-model attacks seen in weight-4-bit states. Their switches need not lie in block 5. With the probe after block 4, the part of the switch in block 4 is upstream, so the probe cannot see it (M1 lemma). M1 did not localize these two models, so this is an explanation, not a measurement.
- The detection was not affected here, because other states or classes carried the score. But coverage is the property the latent pre-rank is meant to give, and it dropped.
- **Next (separate registration):** a refined rule that keeps the probe upstream of most of the quantized weights. features.23 stays the VGG16-BN probe in final_v28 (default SP2_VGG_PROBE=23), and it must be justified by that rule, not by this result.

## SP2c result (2026-12-10T14:29Z): choosing the probe position without knowing the architecture (prediction_SP2c.md)
Rows: runs/ST27_SP2c_20261210 (r18_layer2 64, r18_layer4 64, vgg_43 41) plus the SP2 / SP2b rows. Tables: sp2c_tables.md.

| arch | coverage P1 | P2 | P3 (head) | rule M | union P1+P2 |
|---|---|---|---|---|---|
| ResNet18 (CIFAR-100, GTSRB) | 28/30 | 27/30 | 21/30 | 27/30 | 28/30 |
| VGG16-BN (CIFAR-100, GTSRB) | 13/13 | 11/13 | 8/13 | 13/13 | 13/13 |

- **A1 (head) holds:** P3 is 23 points below P1 on ResNet18 and 38 points below on VGG. The head also loses CIFAR-100 R18 detections (14/17) and adds VGG false alarms (SP2c interim table).
- **A2 (rule M) holds:** every cell is within the D / Q bounds; overall coverage 40/43 (.93 ≥ .90); within one model of the best fixed position for each architecture.
- **Fixed P1** has the same or one more coverage, but 2 QAT / control alarms in CIFAR-100 R18 (rule M: 0).
- **As registered, rule M becomes the probe rule of v2.8:** per state, among the last three stage boundaries, use the position with the largest latent contrast.
- **Observations:**
  - Rule M mostly chooses P1 on QCB states (R18: 123/254; VGG: 65/111).
  - M1 (descriptive): when both L2 and L3 are upstream of the switch, rule M chose L2 in 26/27. The one middle-depth switch (after L2 only) got L2.
