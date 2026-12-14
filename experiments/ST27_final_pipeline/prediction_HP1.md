# ST27 HP1: GPU sensitivity of the final method (v3.0) to the settings that were never varied — design models only

Written 2026-12-14 before any HP1 row exists. Robustness report only: no method, rule, parameter or evaluation verdict changes, whatever the result.

- **User (2026-12-14):** "일단 파라미터 관련부분은 너가 말한대로 하고". My proposal was a GPU sensitivity run on design models, registered now and run after the existing-detector measurements free the GPUs.
- **Known before this registration:**
  - FINAL 5.7 lists the settings.
  - Offline post-hoc sensitivity HP0 (hp0_tables.md) covered bank size, α and the 10 random classes.
  - U2 measured ε .20 vs .25 on the same design models.
  - Nothing else in this file's grid has been run with the final method.

## Models

- The 166 32x32 design models of E4/V29/U2: design QCBs 76, PlainCE normals 10 per cell (60), QAT/control 30.
- TinyImageNet is left out for cost (about 40 min per model and configuration).
- No final-evaluation model and no P5 bank model is used.

## Configurations (one factor at a time; everything else as the final method, final_v30.py)

| id | change |
|---|---|
| ref | none (ε .25; search 60 steps × 16 images; screen β .25, 30 × 64) |
| eps15 / eps35 | ε .15 / .35 (both depths and the pre-rank) |
| st30 / st120 | search steps 30 / 120 (both depths; step size r/30 unchanged) |
| im8 / im32 | search images per step 8 / 32 (both depths) |
| sb15 / sb35 | screen β .15 / .35 (changes the selected states) |

The same seeds per (model, state) are used in every configuration. `ref` is re-run inside HP1 so that GPU nondeterminism is shared.

## Measures (the U2 design measures)

- Per cell and depth, τ is the maximum M of the cell's 10 PlainCE normals.
- **D:** design QCBs with M above τ at either depth, out of 76.
- **Q:** QAT/control models above τ at either depth, out of 30.
- **Target:** the picked class equals the true target (registered rule of F4).

## Predictions

- **HP-P1 (robustness):** every configuration keeps D ≥ D(ref) − 4 and Q ≤ Q(ref) + 3.
- **HP-P2 (direction, budget):** Q(eps35) ≥ Q(ref) ≥ Q(eps15). A larger budget lets more natural shortcuts through (U2-P3 direction).
- **HP-P3 (effort):** D(st120) ≥ D(st30) and D(im32) ≥ D(im8).
- A configuration that misses HP-P1 is reported as a sensitivity, with the cells and models that moved.

## Use

- FINAL 5.7 reports the D / Q / target table as robustness evidence.
- The final method stays as it is, even if another configuration does better. That configuration was chosen after seeing design results, and the final cohort is not re-measured.

## Run (to be filled at launch)

- Script: hp1_run.py (a parameterized copy of final_v30.py: EPS, steps, images, screen β by environment). It will be committed with a smoke check before any row.
- Rows will go to runs/ST27_HP1_<date>.
- Launch only after the TinyImageNet baselines and the MM-BD pass leave GPU capacity. The user is told at launch.
