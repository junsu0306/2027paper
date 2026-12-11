# ST27 BLT1: existing detectors on the TinyImageNet design models (is TinyImageNet QuEST-8 a shared blind spot?)

Written 2026-12-11T14:42Z, before any BLT1 row in runs/. **One smoke was seen** (T8 s1, session scratchpad), and its values are disclosed here.
- F view: MM-BD 2.19 (class 72), BAN .677 (class 124), SPD 81.4 (class 171). The true target is 159.
- Oracle-Q view (lib:iao8): SPD 181.7 (class 171). MM-BD and BAN ran out of memory under a 30 % memory cap. The run uses a larger cap.
- Cost per TinyImageNet view: MM-BD about 13 min, BAN about 1.5 min, SPD about 18–20 min. BARBIE about 6–12 min per split.

## Why
- User (2026-12-11): "(b)도 진행하자" — check whether the existing detectors also miss TinyImageNet QuEST-8. That would make it a shared blind spot rather than a weakness of ours.
- No existing detector has been run on TinyImageNet before.

## Measurement (design_tiny_baselines.py)
- **Models:** the TinyImageNet design models of the U2 rows, 29 in total: PlainCE 12, QCB 10, T8 4, NEW 3. QAT/control are left out for cost.
- **View:** oracle-Q only, the case most favourable to the detectors. The QCB's own deployment state(s). Every PlainCE gets 1 state dealt from the QCBs' states (B1's rule).
- **Detectors:**
  - MM-BD, BAN, SPD with the final run's calls (ST21). ST21 gets a TinyImageNet labelled pool by its own rule: quant_cal + detector_probe of the test split.
  - BARBIE at the layer2 split (the paper's).
- **Threshold, as in our design runs:** the maximum score of the 12 TinyImageNet PlainCE in the same view, per detector. Alarm if a model's score is above it.
  - BARBIE's score here is the smallest ω_max that passes, with all 12 PlainCE as references and each one left out for its own score.
- No final-cohort model is touched.

## Predictions
- **BLT-P1:** in the oracle-Q view, each of the four detectors alarms on ≤ 1 of the 4 T8 models.
- **BLT-P2 (reported, no direction):**
  - each detector's alarms on the other 13 TinyImageNet QCBs (design 10, NEW 3) and on the QuEST W4A4 ones;
  - whether the flagged class is the target.
  - Ours at ε .25: design 9/10 (8 with the target), NEW 3/3, T8 0/4.

## Use
- If BLT-P1 holds, TinyImageNet QuEST-8 is reported as a blind spot shared with the existing detectors, with our mechanism analysis (T8 addendum 3, PR1, DV1, G4).
- If a detector alarms on ≥ 2 T8 models with the target, that is reported plainly as a case where an existing detector does better, and the QuEST-8 limitation gets higher priority.

## Run
- GPU 6, after its final-baseline worker stops at the end of its current model.
- Two capped processes: MM-BD/BAN/SPD at 55 % of the GPU; BARBIE at 30 %.
- About 30–35 min per model for the three detectors, about 10 min for BARBIE.

## Note 2026-12-11T16:21Z: stopped by the user before any PlainCE row (no judgement)
- User (2026-12-11): "어차피 평가용에서 다시 한 번 baseline 측정할 건데 BLT1은 멈춰도 되지 않을까? 남는 작업들이 더 중요해 보이는데".
- BLT-P1 and BLT-P2 are not judged: no PlainCE row exists, so there is no threshold.
- **Rows kept** (runs/ST27_BLT1_20261211/bl, bl_mmbd, bb):
  - T8 s1, oracle-Q (lib:iao8): MM-BD .156 (class 72), BAN .553 (class 124), SPD 181.7 (class 171). The true target is 159; none of the three flags it.
  - 729764 (QuEST W4A4, missed by v2.10), oracle-Q (lib:iao4): MM-BD .004 with the true target 12 (a near-zero score); BAN 1.0 (class 126); SPD .097 (class 0).
  - BARBIE (layer2, Q): 12 TinyImageNet QCBs. Max RCS is .88–.97 for the QuEST W4A4 and Tian ones and 1.84–2.40 for the T8 and Ma ones. Without references no score can be formed.
- The TinyImageNet comparison with the existing detectors is made on the final TinyImageNet cell, with its PlainCE bank.
