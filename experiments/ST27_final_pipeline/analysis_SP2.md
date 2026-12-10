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
