# P6 execution registration, 2026-12-10

The user directed P6 to take priority over the remaining P4 queue. REQUEST.md
and prediction.md from 2657d1d5 authorize generation, engineering smoke,
registered retries and rclone delivery. No detector or baseline is run here.

- Preserve existing P4 training processes and its uploader. Hold new P4
  launches while P6 generates. Preserve P4's unused wall-clock allowance with
  a recorded pause, following the P5 interruption policy; actual P4 worker
  hours continue to count. Release this hold when P6 generation is terminal.
- Register all 431 slots, 377 main and 54 spare, without changing seeds,
  thresholds, targets, partitions or target deployments. Retain the original
  SLOTS.json fields inside each slot's registered_spec.
- Resolve the order discrepancy in favor of REQUEST section 4's explicit
  sequence: QT, TQ, TB, SQ, SB, then spares. QTX's numeric priority 11–16 would
  otherwise precede TQ. Keep original priorities and record a separate queue
  index; all main slots precede all spares.
- Copy the frozen P4 nb2_qcb_v1 generation source and the unchanged P3 H fp60
  normal implementation. PlainCE40 uses the unchanged P4 normal implementation.
  Adapt only route dispatch and native dataset registration. Source hashes,
  source origins and diffs accompany every exported model.
- Use catalog.cell for supported QCB cells. Map Qu-ANTI 8bit+W4 to its existing
  dual deployment and W4 to its existing W4A4 catalog path. There is no
  registered QuEST-8 route for CIFAR-100/TinyImageNet/native STL-10, or native
  64/96-pixel Qu-ANTI recipe. Record those slots as SKIPPED_NO_PATH; do not
  substitute an architecture, family, bit width or resized dataset.
- Retain native data and the registered disjoint role manifests. Accuracy and
  ASR use attack_validation only. Native STL observer calibration uses its
  existing quant_cal role. Keep hold_unopened=true for every delivered model.
- Qualify each available route on CPU and then with a one-epoch GPU smoke
  before full training. Smoke uses bounded samples, checks strict loading and
  export parity, and never contributes a delivered model. All failures remain
  recorded. CPU engineering checks do not start the campaign clock.
- Apply prediction.md's first-three failure gate separately to each
  dataset/architecture/variant group. Later main seeds wait for those first
  three slots. Stop the group only if each exhausted all three INVALID
  attempts. Other groups continue. Spare slots fill their own group deficit
  only after all main slots are terminal, with running replacements counted.
- First P6 GPU execution starts the unchanged 96-hour/600-worker-hour limit.
  Enforce the combined P4/P6 limit of two workers per A5000, at least 1,024 MiB
  GPU headroom and 100 GiB disk headroom. Keep recipe batch sizes; reduce
  concurrency when necessary. Budget cancellation targets P6 workers only.
- Upload and remotely verify the registration before any P6 GPU execution.
  Deliver terminal slots incrementally with rclone copy --immutable --checksum
  followed by check --one-way --download, to CCB/P6_scaling_cohort. Retain all
  attempts, upload receipts and final group/campaign manifests. Existing Drive
  results are not deleted. Uploading continues beyond the generation limit.

Operational assumption: preserve P4 wall time during this priority interruption,
consistent with the earlier P5 transition and the user's allowance for longer
completion time. The optional preference question does not expand P6's budget.
