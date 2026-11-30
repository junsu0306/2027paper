# P2 generation predictions and execution boundaries

Written before P2 training on 2026-11-28 UTC. The user explicitly requested
pulling the latest commits and executing their training and rclone delivery.
That instruction authorizes this campaign. Request revision: 2add290;
remote tip pulled: 6ed2339. Existing E08 artifacts and predictions are retained.

## Scope and priority

Follow REQUEST.md in order: A (14 TinyImageNet models), B (fill each specified
existing Ma/Tian non-patch cell to three VALID models), C (eight adaptive QuEST
models, adapt-l10 s1/s2 first), D (four fixed-per-seed random patches), E (six
Qu-ANTI models), F (diagnosis and two bounded blended retries). Optional STL-10
and group G are outside the initial queue. No detectors or baselines run here.

Use seed id P2-<group>-<variant>-s<N>, the c2gen deterministic seed rule with
the attempt ordinal, and sha256(seed id) modulo the dataset class count for
targets. Normals and poison-free controls have no attack target or trigger.
Preserve failures and stop at first VALID or four terminal production attempts,
except F: only the requested two seeds after one diagnosed correction, with
one production attempt each and no additional retries on INVALID.

## Predictions and falsification

- A: the copied adapters accept 64x64 inputs and produce 200 logits throughout
  FP, training Q, deployment and export. Patches occupy 12x12 pixels. Normalized
  inputs and data roles match the existing TinyImageNet normal provenance.
  Any 32x32 crop, ten-class head, split mismatch or failed strict-load export
  falsifies engineering correctness and blocks production for that route.
  Accuracy gates are fixed at 0.9 times the chosen existing normal's clean
  accuracy before production. Never choose the reference or threshold after
  examining P2 production outcomes. Reference identity/accuracy and the exact
  existing IAO normal recipe must be verified before those production slots.
- B: trigger definitions match the existing cell (Blend alpha .05, APG SIG,
  and c2gen WaNet). Existing VALID counts must be reconciled before reserving
  deficits; never silently generate three new models per cell. The scientific
  prediction supplied by the request places additive SIG and approximately
  additive Blend inside the receiver's intended coverage, and WaNet outside.
  That hypothesis is tested by the receiver, not by generation here.
- C: the fifth loss is lambda times CE(F_noise(triggered x), original label).
  FP weights remain unquantized in this path; BN uses batch statistics and
  every conv/linear input receives unclipped random-sign rounding residuals
  using the training Q activation ranges. Follow ST08 Noise.fq, including
  multiplication back by the grid step L/7.5 and round-away-from-zero ties.
  Draw t uniformly from [1.5, 3] per batch. Expect increased original-label
  retention under F_noise, potentially at the cost of native-deployment ASR.
  Missing noise calls, absent fifth-loss gradients or modified native validity
  are engineering failures. Record the tradeoff even when generation is INVALID.
- D: patch positions/colors differ across seeds and are identical for every
  training and validation image within one seed. Use a 6x6 patch with the
  requested two-pixel image margin and RGB values in [0,1].
- E: staticclip retains persistent EMA activation ranges; staticfold also
  folds BN into the Q-path convolution and uses channelwise symmetric INT8
  weights. Record the native recipe validity and separate real fbgemm INT8
  behavior after 1,000-image calibration. No success is inferred from a
  simulator alone for the additional real-deployment measurement.
- F: inspect old APG W4 attempt records first. Record the diagnosed reason,
  one selected correction and its prediction before trying the two seeds.

## Execution and delivery

Each variant needs one-epoch smoke with finite loss, the requested operation,
plain FP export, and shape/strict-load checks. Smoke is an engineering test,
not a VALID production model. Dataset-backed smokes may use a recorded small
training subset to check arithmetic and shapes; production uses the full
registered training data and unchanged held-out roles. Every launch, result,
failure, adjustment and delivery is appended to LOG.md with UTC time.

Keep source copies/diffs, hashes, raw models and manifests under ignored runs/.
Do not write to Data or the archived MultiViewDetection tree. Use Python 3.10,
torch 2.7.1+cu128 on this A5000, deterministic cuDNN and TF32 disabled. Explicit
CUDA_VISIBLE_DEVICES, at least 1,024 MiB runtime headroom, at most two workers
per GPU, and smoke-measured admission peaks. TinyImageNet batch sizing must
be recorded before full training; do not silently shrink batches after outcomes.

The requested remote jun2080ti:CCB is the Drive folder
1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0, verified from this server's authenticated
24: root listing. Use 24:P2_principle_assets with that root-folder ID, preserving
the requested CCB/P2_principle_assets/<group>/<variant>/<seed id> layout.
Use immutable checksum copy followed by downloaded remote-content comparison.
Upload early completed slots (especially the first two A/QuEST models), every
failed attempt, metadata and CHANGES.diff; keep smoke under a separate path.
Never delete existing remote files. Commit records locally; do not push.

## Preflight dependencies

The archived TINCONF provenance identifies existing TinyImageNet data and role
manifest, including the same normalization. P2 has not yet verified the
receiver's Normal__SGD_PlainCE source_meta/clean accuracy or the complete
non-patch inventory. Requested their accessible location from the user while
continuing independent source adaptation and engineering checks.
