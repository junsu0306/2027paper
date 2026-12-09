# ST27 B1 prediction: existing detectors on the design models, F and oracle-Q views

Written before the run; the time is in the commit.
- User requests (2026-12-09):
  - "spd나 좀 빨리 끝나는 것 위주로 … 설계 모델에 대해서만이라도 baseline을 측정해 볼까?"
  - "한 가지 optimizer로만 했을 때 어느 정도 성능 차이가 유의미한지도 확인하고 위의 근거도 같이"
  - The second request concerns why a switched-on QCB is hard for existing detectors.

## Questions
1. With a one-recipe normal bank (PlainCE), do existing detectors separate QCBs in the oracle-Q view? This is the paper's challenge "even with the deployment known".
2. Why is a switched-on QCB hard for them? Is detectability tied to the strength of the switched-on backdoor, and to how the attack implanted it?

## Setup (b1_baselines.py)
- **Detectors:** MM-BD, BAN, SPD (ST21's light group, frozen MVD code, ST21 plumbing).
  - NC and MM-BD-CSO are left out for cost.
  - BAN is known not to run in BN-folded states (fbgemm8, qnnpack8: ST21 UNSUPPORTED). Those rows are counted, not dropped.
- **Models:** 76 design QCBs of the 6 main cells and 92 design normals (PlainCE 60, QAT 26, control 6).
- **Views:**
  - F.
  - Oracle Q. QCB: own target recipe(s), or the declared grid for Grid QCBs. Normals: 2 of the cell's QCB Q states each.
- **Seen before writing:**
  - ST21 post hoc (LOG): oracle-Q AUROC against PlainCE-only normals (10 models) was NC .838, MM-BD .740, SPD .738, BAN .665. Against all normals it was .811 / .778 / .660 / .629.
  - Smoke test of one QCB (H-C10-Ma-8): Q-view MM-BD 2.30 (F .63). BAN returned no score in fbgemm8, as expected.

## Measures (analysis written after this commit, before results are read)
- **Matched-state AUROC:** QCB vs normals deployed in the same Q state within a cell, pooled over states by the QCBs' state counts. Also the ST21 weighted pooled AUROC.
- **Normal sets:** PlainCE only, QAT + control only, all.
- **Strength of the switched-on backdoor, per design QCB at its own preset** (E1b; mechanism analysis only):
  - mean target margin m̄(D);
  - the gain Δ = m̄(D) − m̄(F);
  - ASR.
  - The family is also recorded.
- **Our method on the same models,** for reference: E4 (β .25, S2) once E4 is complete.

## Predictions
- **P1 (challenge holds).**
  - In the oracle-Q view, the matched-state AUROC against PlainCE normals is < .90 for each of MM-BD, BAN and SPD.
  - The difference between PlainCE-only and all normals is within ±.05 for each detector.
- **P2 (strength explains detectability).** Across design QCBs, the Q-view MM-BD score rises with the switched-on strength: Spearman ρ(score, m̄(D)) ≥ .3.
- **P3 (construction).** Tian 8-bit (head trained, strong poisoning) has a higher Q-view MM-BD detection rate than Ma and QuEST. The detection rate is the share above the cell's PlainCE maximum.

## Falsification and use
- If P1 fails (a light detector reaches ≥ .90 against PlainCE in the oracle-Q view):
  - "even with the deployment known" is not a challenge for that detector;
  - the paper's challenge list drops it, and the novelty rests on the dormant switch and the unknown format.
- If P2 fails:
  - the "weak switched-on backdoor" explanation is not supported, and is not written.
- These are design-model numbers. The final comparison is re-measured on the P5 PlainCE bank.
