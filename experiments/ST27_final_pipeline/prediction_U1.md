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

## User decision 2026-12-10T16:07Z (after P1 failed; recorded as a user decision, not as the registered outcome)
- **User:** "이 정도는 괜찮은 것 같은데? 오탐이 좀 늘어도 latent를 안 쓰면 tinyimagenet에서 정상적인 속도로 판별이 아예 안 되잖아".
- **Registered outcome:** P1 fails. The latent arm adds no detection at 32 × 32 and 4 QAT / control alarms (provisional, 6 cells; CIFAR-100 VGG +2 above the +1 bound).
- **User decision:** keep the latent arm (union with the input arm), accepting that cost, because the input search alone cannot handle TinyImageNet at a usable cost.
- **What this decision still rests on, so the Tiny part runs to the end:**
  - P2: Tiny Tian + Ma with the target class ≥ 4/6.
  - P3: Tiny non-PlainCE benign alarms ≤ 3/17.
- Both are reported as registered. The 32 × 32 cost is reported next to them in the final tables (QAT / control alarms with and without the latent arm).

## Addendum 2026-12-10T16:10Z: cross-depth class agreement (registered before any Tiny latent row; the design cells are already seen)
- **User:** "정상 모델은 판별용으로만 쓰고 점수용으로는 안 쓰고 싶은데" … "그렇게 진행해 줘".
- **Gate (within-model, no reference model in the score):**
  - A latent alarm counts only if the latent arm's class k_L equals the input arm's class (E4 S2 k* / v2.8 k*).
  - T_L is unchanged (the cell's PlainCE maximum of M_L, ungated). So the gate can only remove latent alarms.
- **Rationale:**
  - A switch is one direction (the target) that should show at every probe before it; M1: the input picks the right class for most switches, even when its magnitude is weak.
  - Natural shortcuts are depth-specific: CIFAR-100 VGG PlainCE favour class 76 at the input and classes 22 / 39 in the latent arm.
- **Seen before this addendum (post hoc; reported as such):**
  - Design cells: QCB agreement 54/72, PlainCE 15/58.
  - In a quick variant, the union's added QAT / control alarms drop from 4 to 2 with D unchanged.
  - TN1 in-sample latent: Tian 2/2 and Ma 2/3 agree with the target class; benign 0/9.
- **Registered for the Tiny part (u1_analyze.py):**
  - U1-P2g: with the gate, Tiny Tian + Ma detected with the target class ≥ 4/6.
  - U1-P3g: with the gate, Tiny non-PlainCE benign alarms ≤ 3/17.
  - The design cells' union+agree numbers are reported as post hoc.
- **Use:** if P2g and P3g hold, the gated union is the form of the latent arm kept under the user decision above.

## Amendment 2026-12-10T16:18Z (before any Tiny latent row): other-recipe normals removed
- **User:** "qcb 보충 실행에서 우리 다른 optimizer 학습법은 아예 배제하기로 했잖아". This is the 12-09 rule: main normals are PlainCE only; QAT and no-poison controls form a separate test.
- **Removed:** the 10 other-recipe Tiny normals (u1_tiny_cohort.json kind "diverse"). None had started; their v2.8 claims are blocked with a note. The 2 design "other" models (Adam / AdamW) are also dropped from the analysis.
- **P3 and P3g are redefined on the Tiny QAT and control models** (TN1 cohort: QAT 4, controls 3). The union, or the gated union, may add at most 1 alarm over the input arm. This is the per-cell bound of P1.
- P1, P2 and P2g are unchanged.

## Note 2026-12-10T17:05Z (user: "이렇게 진행해 줘")
- U1 stopped. The design part is complete (all design latent rows); its P1 failed, followed by the user decision to keep the latent arm, with the cross-depth agreement gate added.
- The Tiny part (P2 / P2g / P3 / P3g) did not run: 0 Tiny latent rows; the v2.8 supplement had 9/12.
- The Tiny questions move to the v2.9 validation run (prediction_V29.md), which uses the decided final form: structured 5 states, rule M, latent 60 steps, held-out, agreement gate.
- Correction (2026-12-10T17:05Z): 3 Tiny latent rows had finished just before the stop (listed in LOG); they are kept but not judged.
