# Capacity update before launch — 2026-12-12 KST

Authority: the user's request to apply latest commits and add workers where GPUs
have room; GPU cap 3 and TB target range 2–3 were already approved. The NP budget
addendum e1afe6ad increases the cumulative limit to 810 worker-hours; the original
absolute deadline remains 2026-12-16 20:01 KST.

Predictions and checks:

- Set TB target to 3. Completed full TB attempts report maximum allocator reserve
  6,526 MiB, so reserve 8,192 MiB per TB/TBX attempt, plus the existing 1,024 MiB
  GPU-wide headroom. Batch, epochs, data and model arithmetic remain unchanged.
- The two full independent T8 attempts use the exact RTQ source and smoke key,
  with full-run reserve peak 7,060 MiB; warm-parent diagnostics reach 7,816 MiB.
  Reserve 9,216 MiB for independent RTQ/RTQX QuEST8 attempts, retaining at least
  1,400 MiB above the larger observation and the global GPU headroom.
- Expect one extra TB stream and, when compatible capacity is available, one
  additional independent Tiny QuEST8 worker. Never infer safe headroom solely
  from the current base-training allocation. Preserve every ongoing attempt.
- Falsification: a profiled attempt exceeds its reserved peak, GPU headroom
  falls below 1,024 MiB, or a fourth worker is admitted. Record failures and stop
  further admission for an exceeded profile pending review; never change batch.
- Verify completed-result/source hashes, source-identical CPU proofs, admission
  arithmetic and 22 queue tests before remote registration and controller reload.
- NP is a separate addition after TQ and before QT. Its CIFAR-10 VGG request has
  11 main slots but only 10 classes while requiring distinct targets per cell;
  the user has been asked to resolve that contradiction. Capacity work proceeds
  independently and does not silently relax that constraint.
