# Prediction before missing-route recovery runs, 2026-12-10

New CIFAR100 H1 W8A8 and Tiny QuANTI native64 adapters should pass CPU checks
and bounded GPU smoke: strict FP state loading, finite FP/Q gradients, declared
input dimensions, trigger coordinates and normalization, correct output classes,
and FP export logit difference <=1e-4 with identical predictions.

For QuEST, all Conv/Linear layers must be W8A8. For QuANTI, author fake8/fake4
contexts must execute on the native64 graph and the preserved dual loss must
backpropagate. The training crop must retain64x64; no CIFAR32 resize substitute.

Engineering failure falsifies adapter readiness: record it and block full work on
that source until a new, separately versioned correction passes. A smoke validity
failure alone is not a quality claim; smoke weights are never delivered as models.

Full runs may fail clean floors or ASR gates. Record those failures unchanged and
do not assume recovery guarantees VALID models. Accuracy/ASR use only registered
attack_validation; no detector results guide selection. First VALID ends a slot.

Scheduling prediction: existing workers survive the update; STL never launches;
new routes can use spare capacity while priority Tiny jobs run. Three workers is
an upper bound, not a requirement: measured/estimated complete-stage memory plus
reserve may still allow only one or two. Report actual admissions and timings.

The immutable original ledger remains431 (377 main+54 spare). Cancellation removes
148 main+13 spare STL slots from the active original request (229 main+41 spare).
Recovery maps27 main+5 spare old NO_PATH slots one-to-one without double counting.
