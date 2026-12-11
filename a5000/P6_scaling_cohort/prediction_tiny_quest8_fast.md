# Prospective prediction: two checkpoint-reuse TinyImageNet QuEST8 models

Recorded before T8F GPU runs, 2026-12-10 UTC / 2026-12-11 KST.

Prediction: both registered clean FP32 parents load strictly into the native64,
200-class graph; the warm-base path performs zero new clean-base updates and
enters fresh Fisher/attack training. Both engineering smokes should export with
exact FP reload parity. Failure of any check falsifies this engineering prediction.

Generation target: two VALID derivatives, with at most three attempts each.
Predict at least one VALID result; no previous full Tiny W8A8 attack result is
available, so two successes are not guaranteed. The validity criteria are fixed
in TINY_QUEST8_FAST_REQUEST.md. Exhaustion or budget termination is not success.

Timing prediction: skip the roughly five-hour clean-training stage per model
measured in T8. Fisher, masked attack, calibration, evaluation and upload remain;
there is no promise that attack training converges quickly. Record actual stage
times and compare them with this expectation, retaining all failed attempts.

These models are development derivatives of two existing P4 roots. They are not
new independent roots relative to those P4 models; keep lineage groups together
when constructing downstream development/final splits. No reserved test/probe
data or detector results will select checkpoints. Never revise this prediction
after observing results; append dated observations to LOG.md.
