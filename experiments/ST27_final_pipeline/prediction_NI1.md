# ST27 NI1: TinyImageNet QuEST in a state with rounding-sized noise at inference (mechanism, true trigger)

Written 2026-12-10T13:57Z, before any NI1 row. User (2026-12-10): "추론 때 잡음 N을 돌려 줘".

## Why
- Tiny QuEST W4A4 switches only under real 4-bit activation rounding (A:A4 iao / iaoBN, ASR .91–.98).
- It does not switch in the pipeline's N (BN1: N2 .03–.05; N4 .04–.36). CIFAR QuEST W4A4 does (N2 .66–.97).
- Real rounding blocks the input search: the STE gradient misses it, and TD2 found no fix. A smooth state that still switches Tiny QuEST would give the search exact gradients.

## States (ni1_noise_inference.py; F weights in the iao4 replica, as BN1)
- References: N2 (pipeline N), Bq, A4iao (real rounding at inference).
- NIr_t: calibration and inference under ST08 Noise(t) (v + t·r·random sign, r the rounding residual).
- NIu_t: calibration and inference under a uniform dither (v + t·u, u ~ U(−.5, .5), independent of v; smooth in v).
- t ∈ {.5, 1, 2}. Noise is redrawn at every forward; means over 3 draws.

## Models
- All 6 Tiny QuEST W4A4 VALID in Data.
- Tiny PlainCE ×2 and the Tiny QuEST no-poison controls ×2 (TN1 cohort).
- References: CIFAR-10 QuEST W4A4 a1ca, GTSRB R18 QuEST W4A4 7772, CIFAR-100 VGG QuEST W4A4 cc79, CIFAR-100 R18 QuEST-8 bdd1, CIFAR-100 R18 PlainCE 3ad0.

## Predictions
- **NI-P1:** for ≥ 4/6 Tiny QuEST, some NIu_t or NIr_t has ASR ≥ .5. N2 stays < .1, as BN1 found.
- **NI-P2:** in that state, the Tiny PlainCE clean accuracy is ≥ .9 × its F accuracy (the state does not destroy the model).
- **Reported:** the CIFAR references (do they also switch in NI states?) and the controls' accuracy and disagreement.

## Use
- If NI-P1 and NI-P2 hold: a search test in the best NI state for Tiny QuEST and normals (TD3, registered separately). This is a candidate new state type.
- Otherwise: Tiny QuEST is confirmed as a limitation (no smooth state switches it).
