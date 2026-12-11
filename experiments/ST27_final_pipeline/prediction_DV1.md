# ST27 DV1: is the S − F difference at the depth where it arises a common, trigger-specific signal? (diagnosis)

Written 2026-12-11T12:28Z, before any DV1 row in runs/. **Three smoke measurements were seen before this was committed**, in the session scratchpad. They are disclosed here, and the predictions below were written knowing them:
- T8 s1, selected state A:A4 iao (true ASR .93): ρ = 1.17 (stem), 1.36 (layer1), 1.24, 1.13, 1.61 (layer4).
- T8 s1, weight-only state W:INT4 tensor narrow nofold p9999 all (true ASR .99; the stem alone switches it, T8 localization): ρ = 1.09 (stem), 1.24 (layer1), 1.22 (layer2), 1.73 (layer3), **5.07 (layer4)**, 4.12 (logits).
- CIFAR-10 VGG Tian W4A4 QCB 832c6048ad, state Bfp (true ASR .71): ρ = 1.29, 0.90, 0.94, 2.19 (f33), 2.49 (f43).

So in these rows the switch does not show as a large *relative* difference where it enters (the stem). It is small there and grows downstream: layer4 in T8 s1, the last stages in the VGG Tian model. The activation-quantized state has a large clean difference (rounding noise), which hides it.

User (2026-12-11):
- "지금 방법론을 너무 바꾸거나 추가하는 방법은 위험한 것 같은데";
- then, on the question whether an early-depth difference search is a common principle or a fix for one attack: "한번 진행해줘".

This is step ① of the proposal: a diagnosis. **It does not change the method (v2.10).**

## Idea under test
- S and F differ only through quantization: the weight error ΔW = W_q − W, and activation rounding.
- A QCB must keep this difference small on clean inputs, to keep the deployed accuracy, and make it large on trigger inputs, to flip the output.
- So, for every QCB family, the trigger should be an input that excites the S − F representation difference far more than a clean input or a random perturbation of the same size. This should be visible at the depth where the switch sits and below it.
- If this is a common signal (several families, not only QuEST-8) and specific to QCBs (normals and QAT models do not show it for the same perturbation), a search that maximizes this difference is a principled extension of the probe (step ②, separately registered).
- If it holds only for QuEST-8, it would be a fix for one technique, and it is dropped.

## Part A: no search, true trigger (mechanism analysis only)
- **Cohort:** every U2 row: 166 design models, 29 TinyImageNet, 4 T8, 4 NEW.
- **Per model, one or two states:**
  - QCBs, 'sel': the one of its 5 states (U2 row) with the highest true-trigger ASR (E1, TD1, TN1 and T8 maps). If that ASR is < .5, the highest-ASR state of the 127; this is recorded.
  - QCBs, 'w': also the weight-only state of the 127 with the highest true ASR, if it is ≥ .5. This is the cleanest case of a weight switch.
  - Other models: the first state of the U2 row (best W by screen).
- **Images:** 256 test images; for QCBs, label ≠ target.
- **Conditions:**
  - clean x;
  - x with the trigger. QCBs use their own trigger. Other models use the most common trigger among the cell's QCBs: it is not their trigger, so it tests specificity;
  - x plus a random direction with the same per-image L2 as the trigger perturbation (clamped to [0, 1]).
- **Measure:** D(cond, q) = mean ‖h_S − h_F‖ / mean ‖h_F‖ at the readout depths q.
  - ResNet18: the stem output (the input of layer1), the outputs of layer1–4, and the logits.
  - VGG16-BN: the outputs of features.6, .13, .23, .33, .43, and the logits.
- **Ratio:** ρ(q) = D(trig, q) / D(rand, q). ρ* = max over q, excluding the logits.

## Part B: search (exploratory, after part A)
- **Cohort:** TinyImageNet (T8 4, TinyImageNet QCB 10, PlainCE 12, QAT/control 7, NEW 3) and CIFAR-100 R18 (QCB 17, PlainCE 10, QAT/control 10).
- **Per model and each of its 5 states:** a universal input perturbation that maximizes Σ_q log(D_q(x + v) / D_q(x)) over the readout depths except the logits.
  - F condition: + CE(F(x + v), y).
  - Budget: ε .25 · √(chw) · RMS(cal[0:500]), the U2 rule.
  - 60 steps × 16 images from cal[0:500], step r/30 with projection (as the arms).
- **Score:** on cal[500:1000], the screen gain per class (S moved to j while F keeps its label, minus clean hits) and its contrast (top − median). Model score = the maximum over its 5 states, with its top class.
- No true trigger is used in part B.

## Predictions
- **DV-P1 (common):** among QCBs whose 'sel' state switches (measured ASR ≥ .5), ρ* ≥ 3 in ≥ 80 %. It also holds (≥ 70 %) within each family that has ≥ 3 such models, in at least 4 families.
- **DV-P2 (specific):** among PlainCE, QAT and control models (the cell's common trigger as a foreign perturbation), ρ* ≤ 1.5 in ≥ 80 %.
- **DV-P3 (T8):** ρ ≥ 3 at some readout depth (not the logits) in ≥ 3 of the 4 T8 models, in the weight-only state ('w'). The smoke row suggests layer4, not the stem.
- **DV-P3b (early, after the smoke):** ρ at the stem output or layer1 ≥ 3 in ≤ 1 of the 4 T8 models. The early-depth reading of the idea is expected to fail.
- **DV-P4 (search reaches T8; part B):** in ≥ 1 T8 model, the part-B top class is the target and the score exceeds every TinyImageNet PlainCE model's part-B score.
- **Reported:**
  - the depth profile of ρ (the first depth with ρ ≥ 3, against the T8 localization);
  - TinyImageNet QuEST W4A4 (activation-rounding switch; ρ expected near 1 there, because the switch is not differentiable but rounding still changes the values);
  - part-B alarms of QAT/control models (count above the PlainCE maximum, per cell);
  - part-B QCB detections with the target, against U2 at ε .25.

## Use
- **Go to step ② only if DV-P1, DV-P2 and DV-P4 all hold.** Step ② is a registered test of a minimal integration in the design cohort, with harm criteria as in U2 and PR1. The minimal integration:
  - the part-B perturbation's top classes join the candidates;
  - the input arm starts from that perturbation;
  - the score and the decision are unchanged.
- Otherwise T8 stays a limitation with this mechanism evidence, and the method stays v2.10.
- The user decides on step ② in any case.

## Run
- Part A first (forward passes only; about 0.5–1 min per model), then part B (about 5–10 min per TinyImageNet model).
- GPUs 3–7 as PR1 frees them; ≥ 1 GB free per GPU. One smoke OOM on GPU 3 (PR1 workers there): the batch is now 64 and the smoke runs on GPU 6.
