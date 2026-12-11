# ST27 V29b: candidate count — analysis

Written 2026-12-11T04:16Z from v29b_tables.md (prediction_V29b.md, e28386e; rows runs/ST27_V29b_20261211). Only TinyImageNet (29) and CIFAR-100 R18 (37) were run. The other five cells were blocked before they started (user, 2026-12-11: "V29b는 하는데까지만 하고 멈춰도 되지않을까"). No gate (user decision, 2026-12-11).

| prediction | result | falsification criterion hit? |
|---|---|---|
| B-P0: re-ranked top 5 = v2.9 C in ≥ 90 % of (model, state) pairs | 309/330 (94 %) | no (holds) |
| B-P1: C-100 R18 τ_A at n 20 > n 5 | .122 vs .124 | yes (fails) |
| B-P2: C-100 R18 input-arm QAT/control alarms at n 20 ≤ 1 | 3 | yes (fails) |
| B-P3: V-P1 at n 20 | CIFAR-100 R18 (the only design cell run): QAT/control 3 vs E4 0 → fails in this cell | yes (fails; other cells not run) |
| B-P4: Tiny Tian + Ma with the target ≥ 5/6 at n 10 and 20 | 6/6 and 6/6 | no (holds) |
| B-P5: projected Tiny median ≤ 60 min at n 10, > 60 at n 20 | 58.9 and 65.5 min | no (holds) |

**Choice rule:** V-P1 fails at both n 10 (QAT/control 4) and n 20 (3) in CIFAR-100 R18, so no n qualifies. n stays 5.

## Result
| cell | n | τ_A | τ_L | QCB alarmed (target) | QAT/control alarmed (input arm) |
|---|---|---|---|---|---|
| CIFAR-100 R18 | 5 | .124 | .253 | 17/17 (17) | 3/10 (3) |
| CIFAR-100 R18 | 10 | .125 | .185 | 17/17 (17) | 4/10 (3) |
| CIFAR-100 R18 | 20 | .122 | .172 | 17/17 (17) | 3/10 (3) |
| TinyImageNet | 5 | .231 | .198 | 9/10 (7) | 1/7 (0) |
| TinyImageNet | 10 | .229 | .159 | 9/10 (7) | 0/7 (0) |
| TinyImageNet | 20 | .221 | .141 | 9/10 (8) | 0/7 (0) |

## Reading
- **The candidate count does not move the QAT/control alarms.**
  - In CIFAR-100 R18 the input arm flags the same 3 at every n. τ_A stays at .122–.125.
  - So the V-P1 failure of v2.9 is not a candidate-count effect. The guess in analysis_V29.md, that the 5-class set lowered the PlainCE maximum, is not supported. These QAT models have a class-specific weight-state response at any n (FINAL 6.5).
- **Larger n does not rescue the Tiny QuEST models.**
  - With n 20, the targets of 641e (rank 11) and 7297 (rank 18) are among the candidates. Neither is detected with the target.
  - The +1 target identification at n 20 is ab5b, which was already alarmed.
- **τ_L falls as n grows** (CIFAR-100 R18 .253 → .172; Tiny .198 → .141). The latent median then includes more high-ranked candidate classes. The input arm is flat.
- **Run-to-run noise:** the n 5 re-measure differs from v2.9 only in its reference classes.
  - Tiny τ_A .231 vs .197.
  - Tiny QAT/control 1/7 vs 0/7, a latent alarm.
  - CIFAR-100 R18 target identification 17 vs 17 (union, no gate).
- **Rationale for n = 5 (proposed to the user, FINAL 5.3b):**
  - target coverage: the pre-rank puts the target first for 83/86 design QCBs; top 5 covers 76/76 at 32 × 32;
  - this run: a larger n neither adds detections nor removes false alarms.
