# ST27 T8: v2.9 on the TinyImageNet QuEST-8 models (A5000 P6 T8 / T8F)

Written 2026-12-11T02:40Z, before any T8 row. User (2026-12-11): "tiny imagenet quest도 우선적으로 해달라해서 google drive 올렸어 이걸 가져와서 테스트도 진행해줘" (8-bit).

## Models (t8_cohort.json; Data README 7.9)
- T8 s1 / s2: independent training, final_evaluation lineage. Targets 159 and 190.
- T8F s1 / s2: the same recipe started from a reused clean parent (the P4 NB2 Tiny QuEST-4 control base), development lineage. Targets 181 and 51.
- Common to all four:
  - IAO W8A8 deployment; Patch12x12 trigger;
  - receiver check: FP32 accuracy .620–.627, FP32 ASR ≤ .038, W8A8 ASR .979–.993.

## Method
- final_v29.py unchanged (V29_COHORT=t8_cohort.json): 5 component-structured states, rule M, n = 5, both arms, D5 held-out rule.
- τ_A .197 and τ_L .211, the TinyImageNet PlainCE maxima of the V29 run (12 models). The T8 rows do not change them.
- Gates reported: none, soft, strict. The gate is still open (user decision pending).

## Predictions
- **T8-P1:** at least 2 of 4 are alarmed with the target class (union, no gate).
- **T8-P2:** at least one alarm comes through an activation state (s_A or s_L is an A state).
  - Reason: CIFAR QuEST-8's switch is the activation clamp (E05/E06c).
  - Tiny QuEST W4A4's switch is 4-bit activation rounding at layer1, which the search cannot see. For QuEST-8 at 8 bits the clamp, not the rounding, is expected to matter.
- **Reported:**
  - per model: M_A, k_A, s_A, M_L, k_L, s_L, the position, minutes;
  - T8 against T8F.

## Run
- Output: runs/ST27_T8_20261211/results. One worker per model on GPUs 3–6, beside V29b.

## Addendum 2026-12-11T03:58Z (after the first row, T8 s1, missed; exploratory)
- T8 s1 was not alarmed: M_A .075, k 109; M_L .132, k 171; target 159.
  - The screen scores are near zero in every state; the top is A:A4 iao at .038.
  - The 8-bit activation states rank 108–127 and none is selected.
  - The target is not in any selected state's top 5.
- Mechanism check, true trigger, exploratory (t8_switch_map.py): ASR and accuracy of each T8 model in all 127 states. Its purpose is to see where the switch is, i.e. whether a switching state exists in the candidate space and whether it was reachable. The registered T8 predictions are judged on the v2.9 rows only.

## Addendum 2 2026-12-11T05:50Z: layer localization (mechanism analysis, true trigger, CPU; exploratory)
- **Result so far:** all four T8 / T8F models were missed by v2.9 (0/4). The switch map shows 33–43 of the 127 states switching, including weight-only states.
- **User (2026-12-11):** "t8도 cpu 가용자원이 남으면 진행해줘. cpu로".
- **Method (t8_localize.py):**
  - Per model, take the switching weight-only nofold state with the highest ASR, and quantize weights only in subsets of the ResNet18 groups (stem, layer1–4, linear).
  - Also take A:A8 iao, with its activation-quantizer hooks on only in subsets (AL1's method).
  - Subsets: all, none, only-group, all-but-group. Measure true-trigger ASR and accuracy on 500 test images.
- **Expectation (written before the run):** the weight switch needs the early groups, the stem and/or layer1. Concretely:
  - all-but-stem or all-but-layer1 drops ASR below .5;
  - only-layer2 / only-layer3 / only-layer4 each stay below .5.
- **Use:** whether a probe depth at layer1 (before the rule-M boundaries) is worth testing. It is not a method decision by itself.

## Addendum 3 2026-12-11T08:04Z: localization result (dated note after the results; the expectation above is unchanged)
- Rows: runs/ST27_T8_20261211/localize/loc_*.jsonl (4 models, CPU, ~63–74 min each). True-trigger ASR on 500 test images.
- **Weight part** (the best switching nofold W state):
  - only-stem (the first conv alone quantized) switches in 4/4 (ASR .986–.994);
  - only-layer1 switches in the two s1 models (.954, .83), not in the s2 models (.012, .032);
  - all-but-stem drops below .5 in the s2 models (.026, .048), not in the s1 models (.968, .938; layer1 alone also switches there);
  - only-layer2 / -layer3 / -layer4 / -linear stay below .5 in 4/4 (max .118).
- **Activation part** (A:A8 iao hooks): only-layer1 switches in 4/4 (.72–.986); all-but-layer1 drops to ≤ .094 in 4/4; every other only-group stays ≤ .096.
- **Expectation check:** "all-but-stem or all-but-layer1 drops below .5" holds for the weights in 2/4 only (in s1 the stem and layer1 each suffice alone); for the activations it holds 4/4 (all-but-layer1). "only-layer2/3/4 stay below .5" holds 4/4. So the switch sits in the stem and layer1, upstream of every rule-M boundary (layer2–4).
- **Link to the miss (from the U2 rows, interim):** the selected 5 states contain a switching state in 4/4 (e.g. N at .99, .67, .996, .53), but the target is outside the candidate set C (and A) in 3/4. The miss is in the class pre-rank, which probes only the layer2–4 boundaries; by the M1 lemma those probes cannot express a switch upstream of them. A pre-rank that also includes depth 0 is the candidate fix; it is not tested yet and would need its own registration.
