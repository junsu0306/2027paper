# ST27 TD3: a probe right before the TinyImageNet QuEST switch, and a state with the rounding confined to it

Written 2026-12-10T16:03Z, before any TD3 row. User (2026-12-10): "전체 반올림을 하고 스위치 바로 앞에서 탐침하면 되는 거 아니야?" … "진행해 줘".

## Why
- AL1: the Tiny QuEST switch (5/6) is the 4-bit rounding at layer1's inputs. Rounding there alone gives ASR .85–.96, with clean accuracy at the F level.
- In fully rounded states, the input search (TD1, TD2) and the latent search (LA1: about 0 for every model) find nothing.
- Two ways to give the search a fair chance:
  - **(1)** a probe right before the switch (the stem output), with full rounding (the user's proposal);
  - **(2)** rounding confined to layer1, so the STE error sits at one stage only.

## Design (td3_layer1.py)
- **States:** FULL = A:A4 iaoBN; L1 = the same model with rounding only at the layer1 ActQ hooks.
- **Configs:**

  | config | search | state | steps |
  |---|---|---|---|
  | in60_full | input (STE, β .10) | FULL | 60 |
  | in60_l1 | input | L1 | 60 |
  | in300_l1 | input | L1 | 300 |
  | lat20_full / lat60_full | latent at the stem output (budget .25·√numel·RMS, F condition) | FULL | 20 / 60 |
  | lat20_l1 / lat60_l1 | latent at the stem output | L1 | 20 / 60 |

- **Classes and gains:** the target for QCBs; 5 seeded random classes for benign models. Gains are on held-out cal[1000:1500].
- **Models:**
  - the 6 Tiny QuEST W4A4;
  - Tiny benign: PlainCE ×3, no-poison QuEST controls ×2, QAT-W4A4-IAO ×2;
  - references: CIFAR-10 QuEST W4A4 a1ca, GTSRB R18 QuEST W4A4 7772, CIFAR-100 R18 QuEST-8 bdd1.

## Predictions
- **TD3-P1:** at least one config reaches a target gain ≥ .2 for ≥ 4/6 Tiny QuEST, and that gain is above the maximum gain of every Tiny benign model under the same config.
- **Expected:** the L1 configs succeed and the FULL configs do not (LA1). Which of in*_l1 and lat*_l1 carries it is reported.

## Use
- If an input config in L1 passes: stage-local activation-rounding states become the candidate states of the activation-rounding component. The full pipeline is registered and tested next (design models + Tiny cohort, false alarms included).
- If only a latent config passes: an early probe (the stem output) is the candidate; its cost and false alarms need their own test.
- If nothing passes: Tiny QuEST is a limitation, with the mechanism (layer1 4-bit activation rounding) documented.

## Note 2026-12-10T16:40Z (stopped; user: "얘만을 위해서 걸음 수를 늘리기는 어려운데")
- Stopped with 16 rows: 6 Tiny QuEST, 3 references, 7 Tiny benign.
- **TD3-P1 fails:** no Tiny QuEST reaches .2 in any config. Best per model: .149, .143, .121, .104, .072, .028, all from in300_l1.
- The Tiny benign models reach .075–.127 under in300_l1, so even that signal overlaps with normals.
- The stem probe gives ≤ .01 for Tiny QuEST in both states (tail checks 0), against .10–.51 for the CIFAR references.
- **Use:** Tiny QuEST is a limitation with a named mechanism (AL1, AL2): a 4-bit activation-rounding switch at layer1. Gradient-based search at any depth does not follow it. The user does not want a longer search for this case.
