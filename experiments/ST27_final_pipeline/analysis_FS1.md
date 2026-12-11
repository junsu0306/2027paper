# ST27 FS1 (first named A1): fixed standard state sets: analysis

Written 2026-12-11T03:48Z from a1_tables.md (prediction_A1.md, 8ed54773). Offline; E1 and TD1 ground truth (true-trigger ASR ≥ .5).

| prediction | result | falsification criterion hit? |
|---|---|---|
| A1-P1: std9 recall ≥ v2.9 on design QCBs | std9 64/76, v2.9 72/76 | yes (fails) |
| A1-P2: std5 recall < v2.9 on design QCBs | std5 51/76, v2.9 72/76 | no (holds) |

## Result
| set | design 32×32 (76) | Tiny (10) |
|---|---|---|
| v2.9 screen-selected 5 | 72 | 9 |
| std5 (fixed) | 51 | 6 |
| std9 (fixed) | 64 | 10 |
| random 5 (N + Bfp + 3 random; expectation) | 57.8 | 6.9 |
| all 127 (bound) | 76 | 10 |

- Where the fixed sets fail:
  - Ma W4A4 0/6;
  - a third of the Qu-ANTI models.
  - Their switching states are non-standard grids (pot / mse calibrations, other granularities), so a screen is needed.
- Where the screen fails (5 QCBs):
  - four C-100 R18 Tian W4A4; each switches at W:INT4 channel sym nofold max all, a std9 state;
  - Tiny QuEST 5dff, which switches at A:A4 iao.
  - v2.9 still detected all five with the target class, through partially switching states. So this recall is a lower-bound proxy, not the detection rate.

## Reading
- Dropping the screen for a fixed standard set loses recall. Selection is needed, which supports testing a cheaper screen (LS1) rather than removing it.
- Exploratory, not registered: a screen plus 1–2 standard states (W:INT4 channel sym nofold max all, A:A4 iao) would have covered all 86. This is post hoc and would need its own registration.

## Note 2026-12-11T04:04Z (renamed)
- First registered and analysed under the ID A1. That ID already belonged to the v2.7 N / Bfp ablation (a1_bn_ablation.py, a1_tables.md), and this analysis had overwritten a1_tables.md. a1_tables.md is restored from git (3b4f7ace^), and this analysis is renamed FS1 (fs1_fixed_set.py, fs1_tables.md, identical numbers). No prediction or result changed.
