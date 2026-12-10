# ST27 v2.9 validation: the decided final form on the TinyImageNet cohort and the design models

Written 2026-12-10T17:10Z, before any v2.9 row (smoke rows in the scratchpad are not used). User (2026-12-10): "이렇게 진행해 줘"; while away: "자동으로 가용 GPU들 활용해서 tinyimagenet 본 실행 시킬 수 있겠어?".

## Method (final_v29.py)
- **States:** 127 candidates. The v2.7 input screen ranks every state. One representative set per quantization component, 5 states:
  - weight: the best W state by screen plus the best W state by T1;
  - activation: the best A state by screen;
  - BN: N and Bfp.
- **Classes and positions:**
  - Per state, a cached latent pre-rank (20 steps) at the last three stage boundaries.
  - Rule M (SP2c) picks the position with the largest latent contrast. C = its top 5; A = C + 10 random classes.
- **Input arm:** search on A (β .10, 60 × 16), gains on selection cal[500:1000] and held-out cal[1000:1500] → M_A, k_A.
- **Latent arm:** search on A at the rule-M position, 60 steps (latent steps aligned with the input, user) → M_L, k_L. Same D5 rule.
- **Decision:** alarm if M_A > τ_A or (M_L > τ_L and gate). Here τ = the cell's PlainCE maximum (design convention); the final run uses the bank.
- **Gate variants:**
  - none;
  - strict: k_L = k_A (U1 addendum);
  - soft: k_L among the top 3 input selection classes in the latent arm's state. Added now (user: "고해상도 가면 입력 쪽이 많이 약해져서 클래스 일치 판정이 오히려 악수일 수가 있나?"; U1 Tiny 5dff: latent found target 86 at .898 while k_A was 95).

## Models and order
1. The TinyImageNet TN1 cohort (29: QCB 10, PlainCE 12, QAT 4, controls 3).
2. The E4 design models (166, the 6 cells; "other" excluded).

## Predictions (v29_analyze.py)
- **V-P1 (design, no harm),** per gate variant:
  - per cell, union D ≥ E4 D − 1 and union QAT / control alarms ≤ E4 + 1;
  - total added alarms ≤ 2.
  - E4 β .10 S2 is the v2.8 baseline on the same models.
- **Gate choice rule (registered now):**
  - Among the variants that pass V-P1 and add ≤ 1 Tiny QAT / control alarm over the Tiny input arm, take the one with the most Tiny Tian + Ma detections with the target class.
  - Ties go to the stricter variant (strict > soft > none).
- **V-P2:** with the chosen gate, ≥ 4/6 Tiny Tian + Ma detected with the target class.
- **V-P3:** with the chosen gate, Tiny QAT / control alarms added over the input arm ≤ 1 (holds by the choice rule if a gate is chosen).
- **V-P4:** median Tiny minutes per model ≤ 60 (shared GPUs).
- **Reported:** the latent arm alone; the input arm on the 5 states against E4's 9; Tiny QuEST (expected input-limited; latent may see some, as U1 5dff did).

## Use
- If V-P1 holds for the chosen gate and V-P2 holds: v2.9 is the final method. Its prediction_final.md section is written next; the final cohort run needs the user's go-ahead.
- Otherwise: report, and decide with the user.

## Automation while the user is away
- **Chain (v29_chain.sh, scratchpad):**
  1. wait for both smoke rows; stop if there is any Traceback;
  2. Tiny run (GPUs 3–7, 2 workers each);
  3. design run;
  4. orphan-claim sweep;
  5. v29_analyze;
  6. local commits.
- GPUs 0–2 are not used, and the 1,024 MiB free rule is respected (a worker starts only on a GPU with ≥ 4.5 GB free).
