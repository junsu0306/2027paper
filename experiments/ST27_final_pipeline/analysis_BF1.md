# ST27 BF1 analysis: can the decision be made without a normal bank?

Written 2026-12-15T03:20Z from bf1_tables.md (bf1_analyze.py; registration 326983bd; DX1 rows 203 of 203, design models; final cohort v3.0 rows for BF-A). Offline, no new search.

| prediction | result | falsification criterion hit? |
|---|---|---|
| BF1-P1: BF-G (X2 set) alarms ≥ 4 of 72 PlainCE normals | 49/72 | no (holds) |
| BF1-P2: BF-GA (X2 set) PlainCE alarms ≤ 3, and QCB D < .9 × bank D (81.0) | 5/72, D 66 | **yes (fails: 5 > 3)** |
| BF1-P3: no registered bank-free rule is feasible | 0 of 8 feasible | no (holds) |

## Result (design models; normals with Clopper-Pearson 95 %)

| depth set | rule | PlainCE (72) | QAT/control (37) | QCB D (90; bank rule's D) | T8 with target | NEW (4) | feasible |
|---|---|---|---|---|---|---|---|
| v3.0/X0 | BF-G | 38 | 22 | 84 (86) | 0 | 4 | no |
| v3.0/X0 | BF-GA | **0** [0, .05] | **0** | 46 (86) | 0 | 2 | no (D) |
| X1 | BF-G | 59 | 31 | 89 (87) | 0 | 4 | no |
| X1 | BF-GA | 5 | 4 | 61 (87) | 0 | 3 | no |
| X2 | BF-G | 49 | 23 | 87 (90) | 0 | 4 | no |
| X2 | BF-GA | 5 | 4 | 66 (90) | 0 | 2 | no |
| XB | BF-G | 47 | 24 | 88 (90) | 0 | 4 | no |
| XB | BF-GA | 16 | 6 | 79 (90) | 0 | 2 | no |

- Failed gamma fits: 1–10 per set of 2,030–5,400 tests (counted as p = 1).
- **Final cohort, BF-A (the two v3.0 depths name the same class):** bank normals 126/600 (.21 [.18, .25]), QAT/control 34/150 (.23), QCBs 238/281 (.85), adaptive 11/19, non-patch 17/19.

## Reading

- **MM-BD's within-model test (BF-G) cannot separate normals from QCBs here:** it alarms on 53–82 % of PlainCE normals. A normal model's per-class gains already have one class far above the others (a natural attractor), so "an outlier class" is not specific to a backdoor. This is direct evidence for principle 4: within-model references do not separate natural S−F shortcuts from QCBs.
- **Cross-depth agreement (BF-GA) is strict but loses about half the QCBs.** With v3.0's two depths it has no alarm on any of the 109 normals and controls, and alarms 46 of 86 QCBs. More depths raise both: XB 16/72 PlainCE, D 79. Agreement between depths is not the QCB's signature; it is also how a normal model's attractor class shows at several depths.
- **P2 fails only on its first half:** X2's BF-GA has 5 PlainCE alarms, not ≤ 3; its D (66) is below .9 × the bank rule's, as predicted.
- **BF-A on the final cohort** (the same idea, v3.0 rows): 21 % of bank normals have the two depths agree, so agreement alone is not a decision.

## Use (registered)

- **None is feasible:** the bank stays, as the threshold source of the cell. With the single-score form (SS1) it is used once, for the threshold, as for SPD and FreeEagle.
- For the paper: v3.0/X0 BF-GA (no bank, 0 of 109 normal and control alarms, about half the QCBs) can be stated as a conservative bank-free fallback measured on design models; it was not registered as a method and is not tested on the final cohort.
