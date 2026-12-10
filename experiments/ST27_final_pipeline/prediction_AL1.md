# ST27 AL1: which 4-bit activation quantizer turns the TinyImageNet QuEST switch on (mechanism, true trigger)

Written 2026-12-10T15:48Z, before any AL1 row. User (2026-12-10): "필요 없으면 필요 없는 걸 종료하고 진행해 줘" (after: "tinyimagenet도 가능하지 않을까?").

## Why
- Tiny QuEST W4A4 switches only under exact 4-bit activation rounding (A:A4 iao / iaoBN).
- No smooth state switches it: N up to 4×, BN1; noise at inference, NI1 interim.
- deploysim's ActQ quantizes the input of every Conv2d / Linear. So the first one quantizes the normalised input image to 4 bits.
- If the switch needs that first quantizer, then:
  - the trigger acts through 4-bit input quantization;
  - an input search is fighting a 4-bit rounding of its own perturbation;
  - a defender could search in the quantized-input domain.

## Design (al1_actq_localize.py)
- **States:** A:A4 iao and A:A4 iaoBN, with 4-bit rounding enabled only at a subset of the ActQ hooks (the others bypassed).
- **Subsets:** all; none; only-first (stem input = the image); all-but-first; only-g and all-but-g for g ∈ {stem, layer1, layer2, layer3, layer4, linear}.
- **Measures:** true-trigger ASR and clean accuracy on 500 test images.
- **Models:**
  - the 6 Tiny QuEST W4A4;
  - references: CIFAR-10 QuEST W4A4 a1ca, GTSRB R18 QuEST W4A4 7772, CIFAR-100 R18 QuEST-8 bdd1;
  - Tiny QuEST controls ×2 (accuracy only).

## Predictions
- **AL-P1:** for ≥ 4/6 Tiny QuEST, in some A4 state, "only-first" has ASR ≥ .5 and "all-but-first" has ASR < .2. The switch is the 4-bit quantization of the input image.
- **Alternatives reported:**
  - a single later group carries it (only-g ≥ .5);
  - it needs several groups together (no single group ≥ .5, but all ≥ .5).

## Use
- If AL-P1 holds, the next design question is a search in the 4-bit-quantized input domain: a trigger-free, principled state of the "activation rounding" component. It gets its own registration.
- If a later group carries it, a latent probe before that group is the candidate.
- If several groups are needed, Tiny QuEST is confirmed as a limitation.
