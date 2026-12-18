# ST27 QS5c: is the QS5b signal a property of depth 1 or of the BN re-estimation state?

Written 2026-12-14 before any QS5c row exists. Diagnosis: the true target is given, with QS5b's 10 random comparison classes. No result here is a detection result, and the final method does not change.

- **User (2026-12-14):**
  - "이게 layer1에서 탐침을 둬서 잘 나온거야 아니면 BN 때문에 그런거야? BN 상태에서 뒷 layer를 재도 비슷한 효과가 나올까"
  - then "응 QS5c 등록하고 BARBIE 멈추고 돌려줘".
- **Known before this registration:**
  - QS5b, state N, TinyImageNet QuEST-8, target given:
    - depth 1 (layer1 input): 10/10 above the normal reference .012 and first of 11 (other classes ≤ .008);
    - depth 0: first in 5/10, other classes up to .075, normal reference .043.
  - QS5, the same depth 1 in A8L1 and in the method's selected states: ≈ 0 and .000–.027.
  - Final run, state N, latent arm at the rule-M boundary (layer2–4, its own pre-ranked classes):
    - QCB maxima .28–.41; normal maxima median .35 (max .48);
    - the target in A for 1 of 10 (RTQ s3: target .365, another class .406).
    - That arm used pre-ranked classes, not random ones, so it is not the same measure as here.
  - BN1: state Bfp (BN re-estimated without noise) switches 0/14 design QuEST; N switches 10/14.
  - Smoke (CPU, CIFAR-100 562e, 16 scoring images, 3 steps, 2 classes): all four probes ran (tail checks 0.0); no gain read; output deleted.

## Models

- The QS5b cohort (23): TinyImageNet QuEST-8 10, TinyImageNet design PlainCE normals 5, CIFAR-100 QuEST-8 3, CIFAR-100 bank normals 3, TinyImageNet QuEST W4A4 (final) 2.
- All ResNet18.

## Measures (qs5c_depths.py)

- **Rule:** QS5b's depth-1 rule (same v on S's and F's features; r = .25·√numel·RMS(h_F) at that depth; 60 × 16; STE), with the classes and scoring images of QS5b.
- **State N:** the probe at the layer2, layer3 and layer4 inputs (d2, d3, d4).
- **State Bfp:** the probe at the layer1 input (d1).
- **Normal reference per state/depth:** the largest gain over the 5 TinyImageNet normals × 10 classes; QS5b's N/d1 reference is .012.
- **Hit:** the target gain exceeds that reference and the target is first of the model's 11 classes.

## Predictions

- **QS5c-P1 (deeper is not cleaner):** at the layer4 input in N, at most 5 of the 10 TinyImageNet QuEST-8 are hits.
  - **Fails at ≥ 8:** the later depths are as clean as depth 1 when the target is given.
- **QS5c-P2 (natural S − F flips grow with depth):** the TinyImageNet normal reference at N/d4 is ≥ .05, more than 4 × the depth-1 reference.
- **QS5c-P3 (the trace needs the noise of N):** in Bfp at depth 1, at most 3 of the 10 TinyImageNet QuEST-8 are hits.
  - **Fails at ≥ 6:** BN re-estimation itself carries the trace.
- **Reported without a direction:** hits at d2 and d3; CIFAR-100 QuEST-8 at every probe; the TinyImageNet QuEST W4A4 2.

## Use

- **P1 holds:** depth 1 is a distinct probe depth, not a stand-in for later ones. The method-extension test adds the depth-1 arm.
- **P1 fails:** in N the later depths carry the same target-specific signal. The final-run miss is then the candidate stage, since the target was not in A. The extension test centres on the candidate rule, not on a new depth.
- **P3:** says which state carries the trace (N's noise-driven re-estimation, or any re-estimation). The extension keeps both states either way, because both are in the method's 5 states.
- The extension test is registered separately, after QS5c and CD1, and the user is told before any run.

## Run

- One GPU worker on GPU 7 (memory cap .30, features on the CPU). GPU 7's TinyImageNet BARBIE worker is stopped for it (claim removed) and restarted after QS5c has 23 rows.
- Rows: runs/ST27_QS5c_20261214. Analysis: qs5c_analyze.py, committed with this file before any row.
