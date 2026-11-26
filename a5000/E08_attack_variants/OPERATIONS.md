# E08 A5000 operation

The active campaign is `runs/E08_A5000_20261125_001`.
Its initial request/predictions were committed in `b3620f4`; the repository
authorship rules are in `434b740`. A5000 preflight and generation predictions
were committed in `3f8a45c`. Source snapshots, data links and raw attempts stay
under ignored `runs/`; `SLOTS.json` registers all 46 production slots.

The project separates scientific analysis (`experiments/`, `src/qcbobs/`,
`cohorts/`) from generation (`a5000/`). This campaign only generates requested
models and native deployment metrics. The receiving server performs E05/E06/E07
analysis and Data ingestion after its own verification.

## Read status

```bash
PYTHONDONTWRITEBYTECODE=1 python3 a5000/E08_attack_variants/status.py --run runs/E08_A5000_20261125_001
tail -n 20 a5000/E08_attack_variants/LOG.md
tail -n 20 runs/E08_A5000_20261125_001/supervisor.log
tail -n 20 runs/E08_A5000_20261125_001/uploader.log
```

Up to two workers run on each explicitly selected GPU, as requested on
2026-11-26. Admission reserves the next worker's harness peak, the full peaks
of active workers on that GPU, and 1,024 MiB against measured free memory.
The supervisor tracks workers by PID and adopts multiple live workers per GPU
after restart. A variant needs a completed
smoke and export check before full training. The three successful initial
smokes are still scientific `INVALID` results because they used only one epoch;
`smoke_pass` records engineering completion, never successful generation.
The bnfrozen failure and recovery prediction are in
`smoke_recovery_20261125.md`. Its recovery prepares the normal clean dependency
before one attack epoch. A failed recovery leaves its gate closed for review.

The five batches contain 8, 6, 14, 12 and 6 models. Scheduling chooses the
earliest runnable slot across batches, allowing available GPUs to process
later work while earlier variants are blocked or running. Failed smoke gates
remain visible as BLOCKED_SMOKE. Each slot stops at
its first VALID production attempt or after four terminal attempts. The
retry ordinal enters the training seed; compare matching ordinals when using
failed attempts. Orig and variants share seed and target calculations.
Optional clean controls and Qu-ANTI seeds 3–4 are not in section 3's initial
budget and are not scheduled.

## Delivery

The uploader waits for a completed batch, packages all production attempts,
smoke records, full recipe JSON, source hashes/diffs, plain FP checkpoints and
Qu-ANTI static range sidecars where applicable. A slot without a checkpoint
has `checkpoint_available: false`; its failure records are still delivered.

For a user-requested early delivery, queue the currently VALID models with
`python3 a5000/E08_attack_variants/deliver.py --run runs/E08_A5000_20261125_001 --queue-valid`.
The same uploader processes that immutable snapshot before completed batches.
Models keep their normal destination paths and include every previous attempt.
Snapshot manifests live under `partials/<delivery_id>/`; partial receipts do
not mark a whole batch complete. Later batch delivery reuses identical files.

Destination: `24:E08_attack_variants/<family>/<variant>/<seed_id>/`, rooted at
the existing MVD Drive folder `1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0`.
Each batch has `batches/batchNN/MANIFEST.csv` and `SHA256SUMS.txt`.
`rclone copy --immutable --checksum` is followed by
`rclone check --one-way --download`; only a successful remote comparison writes
`REMOTE_VERIFIED.json` and a committed receipt under `receipts/`.

The initial preflight found expired OAuth credentials on `24:`. Reconnect in a
server terminal, without placing credentials in repository files or chat:

```bash
rclone config reconnect 24:
```

Failed transfers retain every local artifact and retry after 30 minutes.
Training completion and delivery completion are separate records. The uploader
does not push git or delete remote files.

## Stop or resume

Create `runs/E08_A5000_20261125_001/STOP` to finish active jobs and stop claiming
new work. `STOP_UPLOAD` stops the uploader between transfer attempts. Neither
marker kills a running model or removes records.

The supervisor can adopt its recorded live workers after a restart; a dead
unfinished attempt is recorded as GENERATION_FAILED. Resume by removing the
appropriate STOP marker and running `supervise.py --run <run>` or
`deliver.py --run <run>`. Each service holds an exclusive lock, so a second
instance will not run concurrently.

Generation uses the existing A5000 Python 3.10 / torch 2.7.1+cu128 environment,
with deterministic cuDNN and TF32 disabled. Native deployment remains fresh
W8A8 IAO for QuEST, actual qnnpack INT8 for Tian, and the author dynamic
quantizer for Qu-ANTI. Modified training-Q measurements are recorded separately.
Qu-ANTI staticclip also saves fixed-range evaluation and the trained per-bit
activation ranges; these sidecars must accompany its FP model for fixed-range
reproduction.
