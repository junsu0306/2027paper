# P6 v22 bounded recipe improvement predictions

Registered before new source qualification, parent behavior measurement or improved training. The user's explicit instruction in RECIPE_IMPROVEMENT_REQUEST_20261217.md authorizes limited changes instead of repeated identical failures.

## Existing evidence

Tiny Tian4 s1/s2 exhausted six full INVALID attempts. Original s1 attempt1 had FP clean accuracy .5400 and fresh W4A4 accuracy .2450; training accuracies near .99 do not establish generalization. Its preserved clean parent has not yet been behavior-measured in this comparison. Training currently quantizes layer4 weights and the final linear, whereas fresh deployment quantizes every Conv/Linear weight and input activation. Tiny QuANTI dual s1 attempt3 has just passed both bits, so that recipe is not automatically held.

## Predictions and falsification

1. The repeated-failure gate holds new jobs after at least two full INVALID outcomes with no VALID in an otherwise identical recipe group. It must ignore smoke, GENERATION_FAILED and cancelled outcomes, preserve current workers, and allow successful recipe groups. Unit tests exercise unrelated triggers/sources/arms and the existing NP/QT resource/priority constraints. Any false hold or admission blocks activation.
2. Freeze the s1 attempt1 clean parent and original seed/target. CPU checks require strict architecture load, fixed trigger and data/split hashes, finite forward/backward, original FP-path eval parity, exact per-layer fake-quant weight definitions and full-path observer coverage of all21 Conv/Linear layers. EMA training calibration and fresh clean calibration are explicitly different; no full-logit Q parity claim is made.
3. Parent FP/fresh-Q clean accuracy is measured once on attack_validation, with quant_cal only for deployment. This is diagnosis, not a parent search or threshold adjustment. FP below.55 would falsify the assumption that stage B alone caused the FP-floor failure; Q below.55 identifies a pre-existing deployment deficit but does not prove its cause.
4. Full-scope arm (LR1e-3) is expected to improve fresh Q clean accuracy by at least.05 over original .2450. Low-LR arm (partial scope,1e-4) is expected to improve FP clean accuracy by at least.01 over original .5400. These directional predictions can fail independently of full validity. Both use50 stage-B epochs and exactly one full attempt, same parent/seed/target.
5. Conditional combined arm runs only if both primary arms are INVALID and each improves its respective diagnostic accuracy over the original baseline; otherwise skip. Independent confirmation runs only after completed development arms identify a VALID recipe, using the preregistered full/lr/full-lr order. It receives a new seed/target and trains a fresh150-epoch parent, so it is not another same-parent replicate.
6. All success criteria are unchanged: FP/fresh-Q accuracy>=.55, FP ASR<=.10, Q ASR>=.80, activation gap>=.70 and export parity. Full50-epoch checkpoint remains the selection; saved intermediate states are diagnostics only. Each arm requires a source-matched GPU smoke. No detector score or held-out role influences any decision.
7. All prior580 slot specifications/results and source trees remain immutable. Four new slots are separately registered; development descendants are excluded from the original independent cohort. Existing Tiny2/NP3/QT3 scheduling and execution limits persist. New Tiny development slots are preferred within the Tiny allowance, not extra GPU workers. New source registration and verification precede dispatch.

No guarantee of successful Tian4 generation or completion before the current campaign deadline is made. Additional epochs are not the first intervention because the existing train accuracy is already near saturation. If bounded comparisons fail, record the failure and hold further identical retries for diagnosis.

## Calibration clarification before new measurements, 2026-12-17

The existing Tian route uses `train_dev_1000`: a fixed seed selects1,000 TRAIN-dev images and supplies them in the trainer's internal `quant_cal` field. Parent diagnosis and new arms retain that exact mode; TEST quant_cal images are not used for deployment calibration. This clarifies item3's reference to quant_cal without changing the existing recipe or role separation.
