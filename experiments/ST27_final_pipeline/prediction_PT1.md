# ST27 PT1: does a patch prior find the TinyImageNet QuEST-8 that the final method misses? (add-on, stage 1 on design models)

Written 2026-12-14 before any PT1 row exists. PT1 is an add-on, separate from the final method (v3.0), which does not change. Its assumption is stated up front: **the trigger is a localized solid patch.** This is the assumption level the project keeps out of the main method (trigger-assuming routes are references only). PT1 results are reported as "with a patch prior", never as v3.0 results.

- **User (2026-12-14):** "우리 방법론과 관계없이 또는 우리 방법론과 분화되거나 우리 방법론후에 한번더 적용해볼 수 있는 방법으로 패치형을 가정하면 찾아지는지 (정 안되면 현재 방법대로 하고 패치형으로 한번 더 돌린다거나 우리 방법론 중간에 패치형 가정을 한번 더 껴서 단계를 추가하거나)".
- **Known before this registration (disclosed):**
  - QS1: the TinyImageNet QuEST-8 switch needs an almost full-strength trigger (a50 .87–.96 for T8/T8F and RTQ), and about 3/4 of the patch side (s50 .73–.85).
  - G5: a gradient replacement-form probe (mask + pattern) given the target moved 1–2 % in the deployment state.
  - The P6 trigger is a white 12×12 square at rows/columns 48:60 of 64×64; the 32x32 QuEST trigger is a white 6×6 square at 24:30.
  - The patch grid below includes squares of exactly that relative size and colour. That is part of the prior and is disclosed here.
  - Smoke runs (GPU 7, one design normal, 8 and 16 images, 6 patches): code paths only; no score read; outputs deleted. A CPU smoke was stopped (TinyImageNet state builds are too slow on the CPU). Patches are evaluated 8 per forward batch (the same numbers).

## Method (pt1_patch.py; gradient-free; same gain and contrast as FINAL 5.0)

- **States:** the 5 states the method selected for that model (stored U2 rows). No knowledge of the deployment recipe.
- **Patches:** solid squares, white (1) or black (0) in pixel space.
  - Side 1/8, 3/16 or 1/4 of the image side (TinyImageNet: 8, 12, 16 px).
  - Positions on a grid with stride half the side, the last row/column flush with the border.
  - TinyImageNet total: 748 patches.
- **Labels:** F's clean predictions ŷ (label-free).
- **Gain and score:** for each (state S, patch P): g(k) = Pr[S(x_P) = k ∧ F(x_P) = ŷ] − Pr[S(x) = k ∧ F(x) = ŷ] over x with ŷ ≠ k. Contrast = max_k g − median_{j ≠ k} g over all K classes.
  - The (S, P, k) with the largest contrast on 96 selection images (cal[500:596]) is picked.
  - M_P is its contrast re-measured on 256 scoring images (cal[1000:1256]), the same split rule as FINAL 5.5.

## Stage 1 models (design only)

The 36 TinyImageNet design models with U2 rows:
- PlainCE normals 12
- QCBs 17: QuEST-8 T8/T8F 4, QuEST W4A4 5, Ma 5, Tian 3
- QAT 4
- no-poison controls 3

All are design-seen; no final-evaluation model is used in stage 1. τ_P = the largest M_P among the 12 normals (the U2 design measure).

## Predictions (stage 1)

- **PT-P1:** at least 3 of the 4 T8/T8F models have M_P > τ_P, and their picked class k_P is the true target in at least 3 of 4.
- **PT-P2:** at most 1 of the 7 QAT / control models has M_P > τ_P.
- The other 13 design QCBs are reported (count above τ_P, target hits) without a direction.

## Use

- **PT-P1 holds:** register stage 2 in a dated addendum before any evaluation row, then report to the user and wait for approval.
  - Stage 2 cohort: the TinyImageNet cell's bank 100 and QCBs 22 (incl. RTQ 6).
  - Stage 2 rule: the rank of M_P in the cell bank, and the combination with v3.0 by rank-max over (M_A, M_L, M_P) so that the false-alarm guarantee stays one rule.
  - Stage 2 also checks false alarms on the 32x32 banks.
  - Reported as "v3.0 + patch-prior add-on", next to the unchanged v3.0 results.
- **PT-P1 fails:** this patch prior does not find the TinyImageNet QuEST-8. Reported as such; no stage 2.

## Run

- One process on GPU 7 (memory cap .30) beside its TinyImageNet BAN+SPD worker, rows in runs/ST27_PT1_20261214/design.
- Analysis: pt1_analyze.py, committed with this file before any row.

## Note 2026-12-14T09:20Z (stopped by the user, not judged; user: "일단 지금 하는 quest 관련 실험들은 멈춰줘. 큰 의미가 없을것 같아")
- 27 of 36 rows; 7 normals and 2 QAT/control rows missing, so tau_P and PT-P1/P2 are not judged.
- Facts in the rows (pt1_tables.md at stop):
  - T8/T8F 4/4 pick the true trigger square (white 12x12 at row/col 48) with the target, M_P .52–.85.
  - 5 design normals: M_P −.008 to .024. 5 QAT/controls: −.008 to .020.
  - Other design QCBs: QuEST W4A4 641e .87, ab5b .83, NEW s3 .79 and 7297 .17 with the target; 5dff −.01 (wrong patch and class). Ma .84/.84; Tian8 .44.
- Reading (not a verdict): with a grid that contains the trigger's size, colour and position, the TinyImageNet QuEST models stand far above the measured normals; the patch prior is the assumption.
