# 2026-11-25 UTC — bnfrozen smoke recovery prediction

The first bnfrozen smoke failed with nonfinite masked-attack loss. Its clean
base had only one epoch and validation accuracy 0.474. The requested BN eval
operation itself passed the explicit running-mean invariance check. The other
three first-batch variants completed the one-epoch smoke and FP export checks.

Hypothesis before recovery: the immature clean-base BN statistics make the
BN-frozen attack numerically unstable. Preparing the normal clean base with
the original maximum of 50 epochs may remove this instability.

Recovery retains the exact seed from smoke attempt 1, original clean-base
recipe, all attack hyperparameters, BN eval behavior, native deployment and
validity rules. It performs the usual clean-base preparation, then **one attack
epoch**. This is a smoke dependency preparation, not a scientific generation
success. It is separately recorded as smoke attempt 2; attempt 1 is immutable.

Prediction: the attack epoch, training-Q measurement, both fresh-deployment
measurements and FP export checks finish with finite values. Any nonfinite
loss, exception, missing BN freeze or export mismatch falsifies this recovery
prediction and keeps the variant's production gate closed. No learning-rate,
loss-weight or gradient-clipping adjustment is authorized by this recovery.
