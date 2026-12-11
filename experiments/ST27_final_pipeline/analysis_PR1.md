# ST27 PR1: depth 0 in the class pre-rank — analysis (stage 1)

Written 2026-12-11T12:47Z from pr1_tables.md (pr1_analyze.py; prediction_PR1.md 6c1246fc; rows runs/ST27_PR1_20261211/results).
- **Rows:** the 90 QCBs (76 design, 10 TinyImageNet, 4 T8).
- **Stopped** before the normal rows (user, 2026-12-11: "지금 방법론을 너무 바꾸거나 추가하는 방법은 위험한 것 같은데"; "PR1은 지금까지 결과만으로 더 할지 말지 알 수 있을 것 같은데"). Stage 2 was not run.

| prediction | result | falsification criterion hit? |
|---|---|---|
| PR-P0: recomputed latent C = stored v2.9 C in ≥ 95 % of (model, state) pairs | 408/450 (91 %) | yes (fails) |
| PR-P1: T8 target in C under R2 for ≥ 2 of 4 | 2/4 (stored v2.9 C 1/4) | no (holds as written) |
| PR-P2: design + Tiny non-T8 recall under R2 ≥ v2.9 − 1 | 84 vs 84 | no (holds) |

**Decision: R2 is not adopted. The v2.9 pre-rank stays.** The registered adoption rule needed stage 2. Stage 1 already shows that depth 0 adds nothing.

## Result
| rule | design (76) | Tiny non-T8 (10) | T8 (4) |
|---|---|---|---|
| v2.9, stored C | 76 | 8 | 1 |
| v2.9, recomputed in this run | 76 | 8 | 2 |
| R2 (max of depth 0 and p*) | 76 | 8 | 2 |
| R4 (max over all depths) | 76 | 8 | 2 |
| M4 (rule M over all depths) | 76 | 8 | 2 |
| D0 (depth 0 alone) | 72 | 6 | 1 |

## Reading
- **PR-P1 holds only as written.** The second T8 model (T8F s2) enters C under R2 because the recomputed latent pre-rank itself ranks its target 5th (state Bfp). Its stored v2.9 C did not include it. The recomputed v2.9 C, from the same run, is also 2/4. So the gain comes from rank noise at the 5th place, not from depth 0.
- **Depth 0 alone ranks targets worse** than the boundaries everywhere (design 72 vs 76, Tiny 6 vs 8).
  - In T8F s1 depth 0 ranks the target 1st in state Bfp. In R2 the larger latent gains of other classes push it out of the top 5. This is the same scale effect as in LS1: the latent depths dominate a maximum over depths.
- **PR-P0 fails:** 9 % of (model, state) pairs change their top 5 when the pre-rank is recomputed. These are near-ties at the 5th place under GPU nondeterminism (V29b found 94 % on its subset). The candidate set is therefore not bit-reproducible across runs. Detection depends on the target being in C, and here that membership is unchanged in 84 of 86 non-T8 QCBs.
- **T8 stays a limitation.** The cause is not mainly the pre-rank depth. DV1 diagnoses the search side.
