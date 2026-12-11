# Predictions before C100 improvement runs, 2026-12-11

- Schedule hypothesis: the original capped patience prematurely reduces the attack
  learning rate before FP/Q separation emerges. On the same parent/mask/seed as
  failed R18 s1 attempt1, pat10 may delay decay and improve the Q-ASR minus FP-ASR
  gap. Compare per-epoch LR, FP/Q accuracy/ASR and first valid epoch to its recorded
  attempt1. If FP remains high and freshQ remains low at termination, this proposed
  schedule correction alone fails for this root.
- Loss hypothesis: doubling only FP-trigger loss may suppress the FP leakage while
  retaining fresh-Q attack efficacy. Compare matched pat10-fp8 vs pat10, not unrelated
  seeds. Success requires the unchanged simultaneous gates; lowering FP ASR while
  also suppressing Q below95% is not success.
- Calibration hypothesis: trained Q may separate while fresh FP-only deployment
  does not. Record trained-Q vs fresh-Q on the same allowed validation samples.
  A large trained/fresh gap supports a deployment mismatch for later investigation;
  comparable weak responses do not. Never select a model by trained-Q alone.
- Historical independent confirmation: base80/decay40 and attack250/patience10 may
  reproduce the archived C100 recipe's validity on a new independent seed. This
  does not prove which schedule component caused any improvement. A failed seed
  remains a failure, with no automatic new-seed sweep in this extension.
- Engineering requirements: strict parent/mask hash and graph checks; same target,
  seed, poison set and frozen coordinates in matched arms; finite four-term
  gradients and all W8A8 layers; checkpoint export parity<=1e-4. Smoke must pass
  before full training. Save final diagnostic states even when validity fails.

Historical Tiny/C100 mask profiles are descriptive, not causal evidence. No
detector results or reserved-role measurements determine these choices. Register
all three arms before seeing their outcomes and retain failed/cancelled history.
