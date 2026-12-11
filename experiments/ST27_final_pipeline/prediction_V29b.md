# ST27 V29b: candidate count of the v2.9 searches (5 → 10, 20)

Written 2026-12-11T01:36Z, before any V29b row. Follows analysis_V29.md: V-P1 failed on QAT/control alarms of the input arm (C-100 R18 3 vs E4 0), traced to the 5-class candidate set lowering the PlainCE maximum.
User (2026-12-11): "15개만 보는게아니라 조금 더 늘리면?"; "방법론 확보를 최우선으로 하자" (baselines paused).

## What changes
- v2.9 searches A = C + 10 random reference classes per state, where C = the top 5 of the latent pre-rank and the answer class must lie in C. On CIFAR-10 (K = 10), A is already every class.
- V29b varies |C| = n ∈ {5, 10, 20}. Everything else is v2.9:
  - the same 5 states and the same rule-M position per state, reused from the v2.9 rows (both are independent of n);
  - the same seeds for the pre-rank, so the top 5 should reproduce v2.9's C;
  - β .10, 60 × 16 for the input arm; 60 steps for the latent arm; D5 held-out rule.

## How it is measured (v29b_cand.py, one pass per model)
- Per state: rerun the 20-step pre-rank at the stored position only (all K classes). C20 = its top 20 (all classes if K ≤ 20). refs = 10 random classes outside C20 (outside C_n for every n when K ≥ 30).
- Input and latent searches on A20 = C20 + refs (30 classes; CIFAR-10: all 10).
- Per n, from the same gains: C_n = the first n of C20; A_n = C_n + refs (if K < n + 10 + 1: A_n = every class). Then M_A, k_A, M_L, k_L by v2.9's d5, and the soft gate from the input selection gains in A_n.
- n = 5 here is a re-measure of v2.9 with new reference classes (refs drawn outside C20). It is reported as a noise check and is not used for the choice.

## Cohort and thresholds
- The 195 v2.9 models: Tiny TN1 29, design 166 (the 6 cells; "other" excluded).
- τ_A, τ_L = the cell's PlainCE maximum (10 per design cell, 12 for Tiny), as in V29. Baseline: E4 β .10 S2.

## Predictions (v29b_analyze.py)
- **B-P0 (determinism):** the re-ranked top 5 equals v2.9's C as a set in ≥ 90 % of (model, state) pairs.
- **B-P1:** C-100 R18 PlainCE τ_A at n = 20 > τ_A at n = 5 (re-measure).
- **B-P2:** C-100 R18 input-arm QAT/control alarms at n = 20 ≤ 1.
- **B-P3:** V-P1 (soft gate) holds at n = 20: per cell D ≥ E4 − 1 and QAT/control ≤ E4 + 1; total added ≤ 2.
- **B-P4:** Tiny union (soft) Tian + Ma with the target class ≥ 5/6 at n = 10 and at n = 20.
- **B-P5 (time):** projected Tiny median ≤ 60 min at n = 10, > 60 min at n = 20.
  - projected minutes per model = v2.9 sec_total + (input + latent time of this run) × (|A_n| − 15) / 30;
  - the screen, state selection and three-position rule M are as in v2.9.

## Choice rule (registered now)
- Take the smallest n ∈ {10, 20} for which:
  - V-P1 holds with the soft gate;
  - the projected Tiny median is ≤ 60 min.
- If no n qualifies: n stays 5, and the result goes to the user.
- If n = 20 passes V-P1 but not the time bound: report and decide with the user.
- Reported for every n: the none and strict gates; per-cell τ, detections with the target class, QAT/control alarms; Tiny by family.

## Run
- Output: runs/ST27_V29b_20261211/results (claim mode). Tiny first.
- GPUs 3–7 only. Workers start only after the paused baseline workers have exited. Up to 2 per GPU if ≥ 4.5 GB free.
