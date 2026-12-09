# ST27 E4 prediction: search strength (D4), search β (D2) and scoring images (D5) after the fixed D3 screen

Written before the run; the time is in the commit. The plan is reported to the user, and the run waits for approval.

## Fixed (not changed by E4)
- D1 states: W117 + A8 + N + Bfp.
- D3 screen and searched set: U, β .25, 30 steps × 64 images, cal[0:500] / cal[500:1000]; top 5 + N + Bfp + 2 T1 grids.
  - The cost of 9 states on the normal side is reported here, but it does not reopen D3 (D3 decision record).
- Models: the design QCBs of the 6 main cells (76; the 6 TinyImageNet ones are left out, since that cell is deferred) and the 92 design normals.
  - Design normals per cell: PlainCE 10, QAT 3, control 1. CIFAR-100 R18 has QAT 9; its 2 Adam/AdamW are left out of the analysis.
- The P5 evaluation normals and every other evaluation model are not used.

## What is varied (e4_search.py, e4_analyze.py)
- **Search β:** .25 (current) and .10. The same β is used in round 1 and in the confirmation; the screen stays at .25.
- **Round 1:** v2.6 unchanged (60 steps × 16 images, every class its own perturbation, F condition). It runs on the 9 states.
  - Round 1 with 64 images is not tested. It would cost about 4× the v2.6 round 1, putting the final run (~1,100 models) at about three weeks. So it is ruled out on cost.
- **Scores (from the same runs):**
  - S1, v2.6: max over states of the class contrast on cal[500:700].
  - S2, held-out scoring: the state and class are chosen on cal[500:1000] and scored on cal[1000:1500]. This removes the winner's curse of ST26, where using the same images for choosing and scoring inflated normals by about .04 more than QCBs.
  - S3, same-effort confirmation: in the chosen state, the top class and its 4 runners-up are refined identically (60 steps × 64 images). The best of the five is chosen on cal[500:1000]; its held-out gain minus the median held-out gain of the other four is the score.
  - S4 = max(S2, S3).
- **Measures per cell:**
  - T = the highest score among the cell's 10 PlainCE design normals. With 10 normals this is about the 91st percentile, a proxy for the final τ, which is the 96th of 100.
  - D = design QCBs above T.
  - Q = QAT and control design normals above T.
  - Also: the cell-averaged AUROC (QCB against PlainCE), and how often the top class is the target (mechanism, design QCBs only).

## Seen before writing (declared)
- Diagnostics 4 and 4b (CIFAR-100 R18: 10 W4A4 QCBs, 4 contrasts, 20 normals).
  - A one-class refine with 64-image gradients put all 10 W4A4 above the highest normal.
  - Without the strong recipes, the largest normal rise was +.063.
- ST26: at β .10 the QCB gain was kept (ratio 1.107) and normals were lower (.850). Using the same images for choosing and scoring inflated normals by about .04 more than QCBs.
- E3: the screen ranks on these QCBs.
- Smoke test: two models (H-C10-Ma-8__97ae1a5b92 and PC__cs-212be49ba214bbae02ac). They are rerun in the run; their numbers are in LOG.md.

## Predictions
- **P1 (held-out scoring).** Moving from S1 to S2 at β .25 lowers PlainCE normals more than QCBs: the median change of PlainCE normals is below the median change of QCBs.
- **P2 (same-effort confirmation).** At β .25, D(S3) ≥ D(S2) + 3, with most of the gain in CIFAR-100 (the Tian W4A4 blind spot).
- **P3 (QAT and controls).** Q(S3, .25) ≤ Q(S1, .25) + 1.
- **P4 (β).** At β .10, D(S2) ≥ D(S2 at .25) − 2, and the median PlainCE S2 is lower than at .25.

## Decision rule (fixed now)
1. Valid variants: Q(v) ≤ Q(S1, .25) + 1.
2. D* = the largest D among valid variants.
3. Candidates: valid variants with D ≥ D* − 2.
4. Choose the first candidate in this order:
   - (.25, S2), (.25, S1), (.10, S2), (.10, S1), (.25, S3), (.10, S3), (.25, S4), (.10, S4).
   - Why this order: held-out scoring costs nothing and is statistically cleaner. A β change is a parameter change. The confirmation adds cost.
- The chosen variant fixes D2 (search β), D4 (whether the confirmation is used) and D5 (held-out scoring or not).
- If two variants tie on everything, the earlier one in the order wins.

## What would make this experiment uninformative
- If T is driven by one outlying PlainCE normal in a cell, D swings by several QCBs.
  - This is reported per cell.
  - The AUROC is the secondary check. If the chosen variant's mean cell AUROC is below the baseline's by more than .02, this is reported as a conflict and the user decides.

## Cost
- Seconds per model are recorded for each part (screen, round 1, confirmation, for each β). They are used for the final-run cost plan.
