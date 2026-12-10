# ST27 U1: the latent arm, scored like the input arm, next to the input search

Written 2026-12-10T13:43Z, before any U1 row. User (2026-12-10): "U1을 지금 진행하자. 이걸 최대한 개선시키거나 다듬어서 하는 게 가장 범용성 있고 좋을 것 같기는 해".

## Why
- **U0 (exploratory, in-sample):**
  - At 32 × 32, adding latent depths gave no detection and some QAT / control alarms (VGG up to 2–3/4).
  - On Tiny, input + layer3 latent detected 8/8 (5 with the target class), against input alone 5/8 (2).
- **TD1 and TD2:** Tiny Tian is budget-limited and Ma is search-limited for the input search. Tiny QuEST is not reachable by input or latent (a first-layer, activation-rounding switch).
- **T1:** withdrawn as an arm (LOG).
- The latent arm must be held-out scored, and its false alarms must be checked on other training recipes. That is where T1 failed.

## Arm and scoring (u1_latent_arm.py)
- **States:** the model's own 9 searched states (E4 set for the design models; v2.8 set for Tiny).
- **Positions:** the two latest stage boundaries before the head. ResNet18: layer2 and layer3 outputs. VGG16-BN: features.23 and .33. The head is excluded (SP2c A1: it loses switches).
- **Search:**
  - Per (state, position, class), the v2.8 rank search: 20 steps × 16 cached images from cal[0:500], with the F condition. Budget .25·√numel·RMS.
  - Gains on cal[500:1000] (selection) and cal[1000:1500] (held-out).
- **Score:** M_L = the held-out contrast of the (state, position, class) chosen on the selection images (D5 rule).
- **Input arm:** E4 β .10 S2 for the design models (equal to v2.8 on these cells, SP2); v2.8 M for Tiny.
- **Union:** alarm if input > T_A or latent > T_L. Each T is that arm's PlainCE maximum in the cell, the design-table convention. A final version would split the bank FPR between the two arms.

## Models
- **Design:** all E4 design models in the 6 cells (QCB, PlainCE, QAT, controls, the 2 Adam / AdamW "other").
- **Tiny:**
  - TN1 cohort (29). The 12 without a v2.8 row are run with final_v28.py (V28_COHORT=u1_tiny_cohort.json).
  - 10 other-recipe Tiny normals, one per recipe: Adam, AdamW, LS, SGD lr .1 200 ep, SGD-plateau clean parent, QAT-W4weight, QAT-W4A4-EFRAP, QAT-W8weight, Mixup, CutMix.

## Predictions (u1_analyze.py, written before the rows)
- **U1-P1 (no harm at 32 × 32):** in each of the 6 cells, union D ≥ input D and union Q ≤ input Q + 1. Summed over the cells, the union adds ≤ 2 QAT / control alarms and no other-recipe alarm.
- **U1-P2 (Tiny gain):** the union detects ≥ 4/6 Tiny Tian + Ma QCBs with the target class. Input alone in TN1: 2/6.
- **U1-P3 (Tiny false alarms):** union alarms on Tiny non-PlainCE benign models (QAT 4, controls 3, other recipes 10) ≤ 3/17.
- **Reported:** the latent arm at each position alone (which position carries it); Tiny QuEST (expected not detected for the right class).

## Use
- If P1, P2 and P3 hold:
  - The latent arm joins the method as the second depth of one probe operation (v2.9).
  - It is calibrated on the bank with a split FPR, then confirmed on the held-out final cohort (registered separately).
- If P1 fails: not adopted. Tiny Tian is reported as a resolution limit of the input search.
- If P1 holds but P2 or P3 fails: not adopted, reported.
