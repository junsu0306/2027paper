# ST27 CD1 analysis: depth-0 class pre-rank on the 14 missed 32x32 QCBs

Written 2026-12-14T16:50Z from cd1_tables.md (cd1_analyze.py; prediction_CD1.md d243bddd; rows runs/ST27_CD1_20261214, 14/14; CPU).
Diagnosis on final-cohort models. The target is used only to read ranks. These 14 models are diagnosis-seen from now on.

| prediction | result | falsification criterion hit? |
|---|---|---|
| CD1-P1: of the misses whose target was in no latent C, ≥ 3 of 4 have the target in the depth-0 top 5 in some state | 3 of 4 (628f, 3f5b, Blend b4d0; EFRAP 7545 best rank 6) | no (holds) |

## Result

- **Candidates:**
  - The depth-0 pre-rank has the target in its top 5 in some state for 11 of 14 (best rank 1 in 11).
  - Depth-0 top 5 ∪ latent C contains the target for 13 of 14 (all but 7545).

## Why each was missed (descriptive, from the stored final rows; not registered)

| reason | models | would per-depth own candidates help |
|---|---|---|
| large target signal in some state, but the target was only a random reference there (not selectable) | 8bbc (held-out contrast .51, N), C10 VGG s1 (.57, A4), Blend b4d0 (.58, W), 6ac6 (.44, N) | likely: the depth-0 pre-rank ranks the target 1st–2nd in those states |
| target never measured by an arm where the depth-0 pre-rank ranks it 1st with a sizable gain | 628f (.35), 3f5b (.23), Qu-ANTI W4 63126 (.31, A4) | likely |
| target never measured, no depth-0 signal | EFRAP 7545 (best rank 6, gain .025) | no |
| target was a candidate, but its signal is below the bank's level (mostly CIFAR-100 VGG16-BN) | 911c, C100 VGG s1, 7c69, 8c1f, a8b4, f018 | no (signal size, not selection) |

- At most 7 of the 14 are candidate-stage misses. This fits the earlier oracle reading (6 of 14 at p ≤ .05 at depth 0 with the target given).
- The rest are signal-size misses. Other depths (DX1's boundaries) may or may not help; only a stage-2 re-measurement can show it.

## Use

- P1 holds. CS1 (a union candidate rule) was to be registered next; it is now covered by DX1's variants:
  - XU: depth 0 on the union of its own and depth p's candidates;
  - X0, XB: every depth with its own candidates.
- In any stage 2 these 14 are marked as diagnosis-seen.
