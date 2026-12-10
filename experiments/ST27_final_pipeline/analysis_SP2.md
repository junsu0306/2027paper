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
