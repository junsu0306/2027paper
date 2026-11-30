# E08 A5000 generation prediction and execution record boundary

Written before training on 2026-11-25 UTC (2026-11-26 KST).
Scientific predictions remain those committed in `b3620f4`, at
`experiments/E08_attack_variants/prediction.md`. The current user instruction
authorizes execution of that committed request and rclone delivery.

- Follow REQUEST.md section 3: 24 QuEST, 16 Tian, and 6 Qu-ANTI slots, in five
  ordered batches. Optional clean controls are outside this initial campaign.
- A pair uses `E08-<family>-s<N>` for both the harness seed function and target
  hash. The variant never enters those calculations. Retry ordinal does enter
  the harness seed function; preserve every ordinal for receiver-side pairing.
- Before a variant enters full training, run one full-data epoch per stage as
  SMOKE, with the harness's smoke selection overrides. Smoke outcomes are never
  scientific generation successes. Check the actual modified operation and
  FP export, and retain failed smoke attempts.
- Expect finite training, plain FP state dictionaries, unchanged family validity
  gates, and successful strict-load export parity. A smoke exception or a
  missing requested operation blocks that variant's full training until fixed.
- Expected generation outcomes and their falsification criteria are in the
  scientific prediction above. Failed generation is reported, never filtered.
- Record training-Q and native deployment accuracy and eligible-only ASR
  separately. QuEST native deployment remains fresh W8A8 IAO; bnfrozen also
  records deployment with frozen BN. Variant training graphs must not silently
  replace the native deployment used for the original validity rule.
- Preserve all attempts (maximum four production attempts per slot), exact
  source diffs, complete settings, hashes and UTC events. Keep raw files under
  ignored `runs/`, and append operational events to `LOG.md`.
- Use the A5000 server's existing Python 3.10 / torch 2.7.1+cu128 environment,
  also used by its archived MVD runs. The receiving server's torch 2.4 runtime
  is absent here. Orig and variants use the same recorded runtime; TF32 is off.
- One worker per explicitly selected GPU, at least 1,024 MiB free. Do not run
  detectors or baselines, import their scoring code, modify the MVD archive,
  reuse hold models, or push git commits.
- Deliver completed batches with rclone, including INVALID/GENERATION_FAILED
  records, per-slot info/model files, SHA256 and MANIFEST.csv. Use the existing
  MVD project Drive folder `1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0`, remote `24:`,
  under `E08_attack_variants/`. Upload is complete only after remote bytes or
  downloaded checksums have been verified. Authentication failure is not
  successful delivery.
