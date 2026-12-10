# ST27 SP1 analysis: two-stage class search with a short input pre-search

Written 2026-12-10T10:02Z. 105/105 models (43 QCBs; CIFAR-100 R18/VGG, GTSRB R18/VGG design models). Tables: sp1_tables.md.

| | prediction | result | verdict |
|---|---|---|---|
| P1 | n = 10, m = 10: target among candidates at the full s* for ≥ 95 % of QCBs | 31/43 (72 %) | **fails** |
| P2 | some n ≤ 10, m ≤ 10, r = 10 keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1 | best is n 10, m 5: D 41/43 (−2), Q 3 (+3) | **fails** |
| P3 | that configuration's cost ≤ .40 (K = 100) and ≤ .30 (K = 200) | n 20, m 5 matches the full search (43/43, Q 1) at a cost of .48 / .41 | **fails** |

## Reading
- A short input pre-search does not rank the hard QCBs' classes well enough.
  - At 10 steps the target is missed in the candidates for the CIFAR-100 Tian W4A4 models (e.g. 3fd0 rank 97, c7fd rank 100). Detection drops by 2.
  - The pre-searched candidates also raise false alarms (+3), probably because a short input search picks the natural-shortcut classes of normals.
- 20 steps matches the full search (43/43, 1 extra QAT/control alarm), but only halves the cost.
- Use (pre-registered): the K dependence is not removed by this route. It remains the fallback if the latent pre-rank (SP2) fails in some architecture.
