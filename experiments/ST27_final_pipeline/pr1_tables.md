# PR1 tables (stage 1, QCBs only)

Rows: 90 (design 76, Tiny 10, T8 4). Stopped before the normal rows (user).

## Target in C (any of the 5 states)

| rule | design | Tiny (non-T8) | T8 |
|---|---|---|---|
| v29_stored | 76/76 | 8/10 | 1/4 |
| v29_recomputed | 76/76 | 8/10 | 2/4 |
| R2 | 76/76 | 8/10 | 2/4 |
| R4 | 76/76 | 8/10 | 2/4 |
| M4 | 76/76 | 8/10 | 2/4 |
| D0 | 72/76 | 6/10 | 1/4 |

## T8 per model

| model | v29_stored | v29_recomputed | R2 | R4 | M4 | D0 |
|---|---|---|---|---|---|---|
| T8__P6-T8-tiny-quest8-s1 | no | no | no | no | no | no |
| T8__P6-T8-tiny-quest8-s2 | yes | yes | yes | yes | yes | no |
| T8__P6-T8F-tiny-quest8-s1 | no | no | no | yes | no | yes |
| T8__P6-T8F-tiny-quest8-s2 | no | yes | yes | no | yes | no |

## Predictions

- PR-P0 (recomputed latent C = stored v2.9 C in >= 95 % of (model, state) pairs): 408/450 (91%) -> fails
- PR-P1 (T8 target in C under R2 for >= 2 of 4): 2/4 -> holds; against the recomputed v2.9 C (same latent run): 2/4
- PR-P2 (design + Tiny non-T8 recall under R2 >= v2.9 - 1): R2 84 vs v2.9 stored 84 -> holds
- Stage 2 not run (user, 2026-12-11: no method change now; stage 1 decides).
