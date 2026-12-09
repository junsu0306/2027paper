# ST27 E3 / E3-D analysis (decision D3: the screen)

Written 2026-12-09T11:49Z.
- Runs: ST27_E3_20261209 (82 design QCBs, all rows, no errors).
  - results/: U for all 82, K for the first 18.
  - diffk/: D15 for all 82; D1 for the first models, dropped.
- Tables: e3_tables.md (500 measurement images) and e3_tables_n200.md (200). Rules R5–R9: LOG 06:45Z.
- Mechanism analysis on design models only. "Switching" uses the true trigger (E1 ASR ≥ .5).

## Searchable recall (a switching state, with screen top class = target, within the top k of 127 D1 states)

| objective | @1 | @3 | @5 | @10 | never |
|---|---|---|---|---|---|
| U (current untargeted) | 60 | 64 | 66 | 67 | 6 |
| D15 (15 U steps, then differential concentrating) | 55 | 63 | 63 | 66 | 13 |
| U over D1 + 48 joints | 62 | 64 | 66 | 71 | 5 |
| K (first 18 only) | 7/18 at @1; top 3 10/18 (U 15/18) | | | | |

200 measurement images: U 61/64/65/66, D15 59/62/63/65 (same reading).

## Readings by the fixed rules
- **R5 (objective):** K was concluded failed (user, 08:08Z). D15 is below U at top 3 (63 against 64). D15 lost 7 U successes and fixed 6, and it never finds the target in 13 against 6. → **U.**
- **R6 (top k):** no k in {1, 3, 5} reaches .95 (top k alone: .73 / .78 / .80). → **k = 5** by the fallback, with the misses listed below.
- **R7 (T1):** the two T1 grids add a switching state for 6 QCBs not recalled at top 5 (69 → 75). → **kept.**
- **R8 (N and Bfp always searched):** they add searchable recall for 3 beyond top 5 (66 → 69). → **kept.**
- **R9 (joints):** adding the 48 joints changes searchable recall at k = 5 by +0 (66 → 66; +4 at @10). → **D1 not reopened.**

## Resulting searched set (9 states: top 5 + N + Bfp + 2 T1)
- A switching state is in the set for 79/82. The screen class is also the target in 70/82.
- With k = 3 instead of 5 the set gives the same 79 / 70 in this sample; k = 5 is what the pre-fixed rule gives.
- No switching state in the set (3): all CIFAR-100 R18 Tian W4A4-EFRAP (U first searchable rank 20, 21, 51).
- Switching state in the set but the screen class ≠ target (9):
  - TinyImageNet 4 (K = 200; the target gain in switching states is about 0);
  - CIFAR-100 R18 Tian W4A4 1;
  - CIFAR-100 VGG Tian INT8 1;
  - CIFAR-100 VGG QuEST W4A4 1;
  - CIFAR-10 QuEST W4A4 1;
  - Ma W4A4 1.
- The v2.6 blind spot (8 CIFAR-100 R18 Tian W4A4-EFRAP; v2.6 detected 0/9 with the registered one):
  - searchable in the set: 4/8 (via Bfp, A:A8 iaoBN, W:INT4 channel affine);
  - switching state present but class ≠ target: 1;
  - no switching state in the set: 3.

## What E3 does not answer
- E3 measures the 30-step screen only. Whether round 1 (60 steps × 16 images in v2.6) then finds the trigger-like perturbation in a searched switching state is the search-strength question.
- Diagnostics 1 and 4 showed round 1 to be weak there: it found −.06–.23 against an oracle .84–.89, and 16-image gradients carry trigger direction only at the random level.
- That is decision D4 (experiment E4, planned).
