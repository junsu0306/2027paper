# ST27 U2: one budget rule for every probe depth — analysis

Written 2026-12-11T10:52Z from u2_tables.md (u2_analyze.py; prediction_U2.md d44190d3, addendum c8b265e9, ε note ce09efa0; rows runs/ST27_U2_20261211/results).
- **Cohort:** 199 registered models (TinyImageNet 29, design 166, T8 4), plus the NEW models of the addendum, reported separately.
- **Decision:** τ = the cell's PlainCE maximum per depth; alarm if either depth exceeds it; no gate.

| prediction | result | falsification criterion hit? |
|---|---|---|
| U2-P0: at ε .25, depth-p M_L within ±.05 of V29 in ≥ 90 % | 194/195 | no (holds) |
| U2-P1: design QCBs 76/76 at both ε | 76/76 and 76/76 | no (holds) |
| U2-P2: Tiny depth-0 alarms (T8 included) at .25 ≥ .20 + 1 | 3 → 4 | no (holds) |
| U2-P3: design QAT/control alarms at .25 ≥ .20 | 6 at .20, 5 at .25 | yes (fails) |
| U2-P4: ≥ 1 of the 4 T8 models alarmed with the target at .25 | 0 | yes (fails) |

## Choice of ε
- **Registered rule:** D (QCBs alarmed, design + Tiny + T8) ties at 85 vs 85, so the tie-break gives **ε .20**. Q (QAT/control alarmed) is 8 at .20 and 5 at .25, but the rule does not look at Q when D ties.
- **Adopted: ε .25.** User decision (2026-12-11, ".25로 가도 될 것 같은데?"), declared as a deviation from the registered tie-break in prediction_U2.md.
  - Reasons: equal detection; fewer QAT/control alarms (design 5 vs 6, Tiny 0 vs 2); one more Tiny depth-0 alarm; at depth p the same numbers as v2.9.
- ε .20 is reported as the sensitivity analysis.
- ε .25 becomes the one budget rule of the probe for the arms: ‖v‖ ≤ .25 · √numel · RMS of F's representation at depth 0 and at depth p.
  - The state screen keeps its own input budget (β .25; analysis_LS1.md).
  - The pre-rank depth question is open (PR1).

## Result
| group | kind | n | v2.9 (β .10 at depth 0, ε .25 at depth p) | ε .20 | ε .25 |
|---|---|---|---|---|---|
| design | QCB | 76 | 76 (76 with target); depth 0: 76, depth p: 64 | 76 (76); 76, 61 | 76 (76); 76, 64 |
| design | QAT/control | 30 | 5; 5, 1 | 6; 5, 1 | 5; 5, 1 |
| Tiny | QCB | 10 | 9 (8); 3, 8 | 9 (8); 3, 8 | 9 (8); 4, 8 |
| Tiny | QAT/control | 7 | 0 | 2 (depth p) | 0 |
| T8 | QCB | 4 | – | 0 | 0 |

- **Per design cell at ε .25:** every cell catches all its QCBs. QAT/control alarms are 0/4 in every cell except CIFAR-100 R18 (5/10: depth 0 for all 5, depth p for 1 of them).
- **Misses at both ε:**
  - Tiny QuEST W4A4 729764 (the gradient-blind activation case);
  - all four T8.
- **NEW models (addendum; not in the rule):**
  - CIFAR-100 QuEST-8 s1 is alarmed with the target at both ε (depth 0: .296 vs τ .095 at ε .25). N-P3 holds.
  - The three TinyImageNet NEW models were still running when this was written. They are added in a dated note.

## Reading
- **One rule, ε .25 at every depth, reproduces v2.9.**
  - At depth p it is v2.9's own budget; P0 confirms the reproduction.
  - At depth 0 it raises the input budget over β .10 by 4 % (GTSRB) to 39 % (CIFAR-100), with no new design-cell false alarms.
  - So the input is a depth of the same probe family with no loss.
- **U2-P3 failed in the safe direction.** The larger budget did not let more natural shortcuts through. At ε .20 the extra alarms are threshold-edge cases:
  - two Tiny controls at depth p, .247 / .249 vs τ .237;
  - one CIFAR-10 VGG control at depth 0.
- **T8 is not a budget problem.**
  - The selected states switch (4/4), but the target is outside C in 3/4 (prediction_T8.md addendum 3).
  - The class pre-rank probes only layer2–4, downstream of the stem/layer1 switch. PR1 tests a pre-rank that includes depth 0.
- **Thresholds come from 10–12 normals per cell here.** The final run uses the 100-normal bank with the conformal rank-max rule registered in prediction_U2.md (FPR ≤ .05 under exchangeability). That rule is not evaluated on these design cells (n + 1 < 20).

## Note 2026-12-11T14:07Z: the NEW models (addendum), all four rows in
- All four are alarmed with the target at ε .25 (u2_tables.md, rerun with the TinyImageNet NEW rows):
  - CIFAR-100 QuEST-8 s1: input arm .296 vs τ .095;
  - TinyImageNet Ma-8 s4: latent arm .686 vs .211;
  - TinyImageNet Tian-8 s1: input arm .553 vs .178;
  - TinyImageNet QuEST W4A4 s3: input arm .348 vs .178.
- N-P1 and N-P3 hold. For N-P2 (QuEST W4A4) no prediction was made; this model is detected.
