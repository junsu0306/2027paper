# ST27 BF1: can the decision be made without a normal bank? (offline, design models)

Written 2026-12-14T14:50Z, before any DX1 row exists (BF1 reads DX1's pre-rank vectors). Analysis only: no new search, no method change.

- **User (2026-12-14):** "3개의 값을 합치는게 아니라 이걸 정상 모델 은행과 비교한다고? 이건 너무 가정이 세지않나"; then "은행 크기 줄이기는 없고 은행 없는 판정규칙이 가능한지는 확인해봐야할거 같아".
- **Known before this registration:**
  - v3.0 final rows, BF-A (the two depths' D5 classes agree): bank normals 126/600 (.21), QAT normals 34/150 (.23), QCBs 238/281 (.85).
  - Principle 4 (FINAL): a reference-free threshold failed in ST24 P16 (AUROC .51–.52).
  - Natural S−F flips in normals grow with depth (QS5c references .012–.388).
  - Structure test on synthetic DX1-shaped rows: code paths only; numbers meaningless; output not kept.

## Rules (bf1_analyze.py; no reference model at decision time, normals only measure the false-alarm rate)

- **BF-G (MM-BD's test on our per-class gains):**
  - For each depth and state, the pre-rank gain vector over all K classes (DX1 rows; 20 steps; cal[500:700]).
  - MM-BD's official within-model test (MVD `baselines.gamma_outlier`): a gamma fit to the other K − 1 classes, p = 1 − F(max)^K.
  - Model p = the smallest p × the number of tests (Bonferroni over depths × states). Alarm if ≤ .05.
- **BF-GA (agreement):** per depth, p_d = min over its states × the number of states. Alarm if at least 2 depths have p_d ≤ .05 with the same top class.
- **Failed fits:** a degenerate null counts as p = 1 and is reported.
- **Depth sets:** as DX1's variants.
  - v3.0/X0: d0 and rule M's boundary per state.
  - X1: + d1. X2: + b1.
  - XB: d0 and every boundary.
- **Reference (the bank rule):** DX1's design decision for the same depth set (τ = the cell's PlainCE maximum).

## Feasibility criterion (registered)

A bank-free rule is called feasible on the design models if all three hold:
- PlainCE alarms ≤ ⌊.05 n⌋ (3 of 72);
- QAT/control alarms ≤ the bank rule's + 1 (the U2 tolerance);
- QCB alarms (design + Tiny + T8) ≥ .9 × the bank rule's.

## Predictions

- **BF1-P1:** BF-G on the X2 set alarms ≥ 4 of 72 PlainCE normals. Some normals have a natural attractor class that is a within-model outlier.
- **BF1-P2:** BF-GA on the X2 set keeps PlainCE alarms ≤ 3, but its QCB alarms fall below .9 × the bank rule's. Agreement removes the false alarms and many detections with them.
- **BF1-P3:** no registered bank-free rule meets the feasibility criterion.

## Use

- **A rule is feasible:** register its test on the final cohort.
  - It needs the pre-rank vectors of the final models, which DX1's stage 2 would produce at d0 and b1.
  - The 600 bank normals become evaluation-only normals there.
  - It would be reported as a bank-free decision next to the bank rule.
- **None is feasible (P3 holds):** the bank stays. The result is reported as direct evidence for principle 4: within-model references do not separate natural S−F shortcuts from QCBs.

## Run

- After DX1's rows: an interim read when the TinyImageNet rows are done (no verdict), the verdict with all 203 rows.
- CPU, ~6 min (scipy gamma fits).
