# Two priority TinyImageNet QuEST W8A8 models from existing clean checkpoints

User authorization, 2026-12-11 KST: "기존 체크포인트를 재사용해서 빠른버전으로 2개먼저 만들어줄수 있을까".
This approves generating and individually uploading two faster derivatives. It
supersedes the fresh-root requirement only for the new T8F slots below.

- P6-T8F-tiny-quest8-s1 and P6-T8F-tiny-quest8-s2 use, respectively, the selected
  **clean pretraining** checkpoints from P4-NB2-tiny-quest4-clean-s1/attempt1 and
  P4-NB2-tiny-quest4-clean-s2/attempt1. Select by these identities, not by comparing
  attack outcomes. Both parents are distinct FP32 roots; neither is a trained
  4-bit/attacked checkpoint. Record exact paths, hashes, epochs and source seeds.
- Check identical dataset/split hashes, native64 input, 200 outputs,
  s_resnet18_v1 state layout and normalization. Use strict state loading, with no
  conversion. Keep the original parent files unchanged. Copy and hash each parent
  and its selection record into a frozen local reuse directory.
- These parents belong to development. Preserve model_partition=development
  and a parent-based lineage_group; do not claim new independently initialized
  roots or promote their derivatives to an independent final-evaluation cohort.
- Use the existing T8 H1/t6 native64 W8A8 recipe and its existing warm_base path:
  start_epoch=61 with base_max_epochs=60, so **zero new clean-base epochs** run.
  Load only FP weights/buffers. Reset optimizer/RNG; independently seed attack
  training. Recompute Fisher masks and fresh W8A8 calibration for each derivative.
- All attack settings remain those of TINY_QUEST8_REQUEST.md: batch128,
  at most80 attack epochs, Adam1e-4, unchanged Fisher/TSA/losses and trigger.
  FP/fresh-Q accuracy>=.55, FP ASR<=.05, Q ASR>=.95, both accuracy-drop gates<=.03
  and the existing CP95 clauses. First valid checkpoint; at most3 attempts.
  No threshold relaxation or post-result tuning.
- Before GPU launch, commit this request and prediction, freeze sources, check
  both parents on CPU, and remotely verify the registration. Run a bounded
  engineering smoke for each parent, with zero base epochs and one attack epoch;
  smoke is not delivered as a trained model. Confirm export/reload parity.
- Give T8F new work first priority. Preserve already-running T8/P4 workers.
  Keep the two-worker/GPU cap, >=1024MiB GPU and >=100GiB disk reserve, and the
  existing P6 deadline/worker-hour accounting without resetting either clock.
  Use9216MiB admission reserve for this same graph/batch: the T8 smoke measured
 7054MiB peak reserved, leaving2162MiB within the estimate plus the GPU reserve.
- Upload each terminal slot independently with existing rclone immutable copy
  and downloaded verification to CCB/P6_scaling_cohort/T8F/quest8/<seed_id>/.
  Include lineage, parent hashes, all attempts and validity status. Preserve all
  previous results. The original431 P6 slots and two independent T8 slots retain
  their identities; report these two T8F additions separately.
- No detectors or baselines, and no writes to Data or the frozen MVD archive.

The current explicit request authorizes this checkpoint-reuse execution; no
additional confirmation is required for the same two-model action.
