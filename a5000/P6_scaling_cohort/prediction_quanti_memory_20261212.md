# Tiny QuANTI graph-memory repair — 2026-12-12

The user previously approved fixing implementation errors and running the repaired generation paths. The current status check found both v17 QuANTI GPU smokes failed with a real CUDA OOM in paired_loss after the repaired root-to-paired admission passed. Ma4 passed GPU smoke and is already training; preserve it and all other running jobs.

## Prediction and bounded change
The original paired objective retains six forward autograd graphs (FP clean/triggered, fake8 clean/triggered, fake4 clean/triggered) until one backward. Native64 batch128 exceeds the A5000 capacity. Compute and backpropagate each of the same six loss terms in the same forward order, accumulating gradients before the single unchanged optimizer step. Keep every batch at128, the complete dataset and augmentation, BN state, quantizer construction/observer updates, coefficients1/.5/.5/.25/.5/.25, original loss reporting/selection, epochs, seeds, targets and validity thresholds. This is graph-lifetime management, not minibatch subdivision or an attack-recipe change. Keep the original paired_loss as the reference implementation.

## Qualification / falsification
Compare original summed backward and sequential-term backward on the actual native64 ResNet200 graph with paired BN frozen. Require identical forward order/labels/bitwidths, matching loss, finite all-parameter gradients with atol1e-6/rtol1e-4, unchanged master buffers, and matching one Adam update with atol1e-6/rtol1e-4. Also verify benign target substitution and nonfinite loss abort before any optimizer step. Run queue/resource checks and source-route CPU checks. A failed equivalence check blocks activation; do not loosen tolerances after seeing failures.

Freeze a new copied source and14 replacement IDs (12main+2conditionalspare) preserving the untrained original seed IDs/targets, all prior OOM/skip records, and effective TQ48. No new requested models. Upload/verify registration first. Each repaired route then requires native64 batch128 GPU smoke, successful export and enough memory before full training. A smoke OOM, original validity/export failure or insufficient1024MiB reserve blocks the route. Scientific VALID success is not predicted by engineering qualification.

Continue the original810-worker-hour/six-day budget and <=2workers/GPU, reserve20500MiB for QuANTI plus1024 global headroom, no interrupted training, no STL/detectors. QuANTI exclusive GPU2 resumes after existing workers naturally end. Log all checks/failures and incrementally upload completed models.
