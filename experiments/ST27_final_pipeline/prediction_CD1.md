# ST27 CD1: would a depth-0 class pre-rank put the target among the candidates of the missed 32x32 QCBs?

Written 2026-12-14 before any CD1 row exists. Diagnosis on the 14 missed 32x32 QCBs of the final cohort. The true target is used only to read its rank. No method change; a positive result only motivates registering CS1 on design models.

- **User (2026-12-14):** "해상도를 나누어서 접근하는것보다 조금더 나은 선별 단계가 없을까? 이왕이면 다 통하는게 좋을것 같은데", then "진단 1부터 진행해주되".
- **Proposal being checked (CS1, not yet registered):** candidates C = top 5 of a depth-0 pre-rank ∪ top 5 of the latent pre-rank (rule M), for every dataset. Each depth that the probe uses also proposes candidates (principle 3).
- **Known before this registration:**
  - Post-hoc miss diagnostic (miss_diag_v3.py): in 4 of the 14 misses (all CIFAR-100: R18 IAO-W4A4 p .178 and 1.0; VGG W4A4-EFRAP p .485 and Blend p .733) the target was in no state's latent C.
  - With the target given, 6 of the 14 would rank at p ≤ .05 at depth 0.
  - PR1 (design models) found the union-type rule no worse than the latent pre-rank (76/76 design, 8/10 TinyImageNet); depth-0 alone was worse (72/76).
  - Smoke (CPU, one CIFAR-10 miss, 2 states, 2 steps): code paths only; no rank read; output deleted.

## Measures (cd1_prerank0.py; CPU)

- For each missed QCB and each of its 5 selected states (stored final row):
  - the depth-0 pre-rank: the input arm's search rule (ε .25, 16 images per step) for 20 steps for every class, gains on cal[500:700] (the latent pre-rank's images);
  - the rank of the true target among all K classes;
  - whether the target was in the state's latent C and in A (stored).

## Predictions

- **CD1-P1:** for at least 3 of the 4 misses whose target was in no latent C, the depth-0 pre-rank ranks the target in its top 5 in at least one state.
- Reported for all 14: the best depth-0 rank, and whether depth-0 top 5 ∪ latent C would contain the target.

## Use

- **P1 holds:** register CS1 (union candidates, all datasets) on the design models: detection and false alarms against the current rule. The user is told before any run.
- **P1 fails:** a depth-0 pre-rank does not recover those targets; the union rule is dropped for this purpose.

## Run

- CPU workers on a claim queue, in parallel with the running jobs. Rows: runs/ST27_CD1_20261214.
- Analysis: cd1_analyze.py, committed with this file.
