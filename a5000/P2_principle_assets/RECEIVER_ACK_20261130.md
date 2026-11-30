# A/B continuation accepted — 2026-11-30 UTC

Receiver response `dc850bf` was pulled with remote tip `a3c1123`. Both input
dependencies are resolved and the generation queue has resumed.

- A: all 14 requested slots registered. Reference .615, fixed FP/fresh-Q floor
  .5535. Dataset/split hashes and normalization match the receiver response.
  Future A selection, validity and export parity use attack_validation only;
  the receiver's 6000 final_behavior_test images remain reserved. Six route
  smokes passed, including the IAO normal and c1clean control. Four QuEST
  production seeds started first.
- Normal recipe: the original `w4a4_normal.py` hash matches the archived
  A5000_W4A4N_20261019_001 record. Original FP40/QAT20 functions and GPU
  augmentation are reused. The smoke verified all 21 Conv/Linear layers use
  4-bit weights and activations; FP state export parity passed.
- B: exactly 31 new slots across the 14 inventory cells. Blend alpha .2,
  SIG amplitude20/255/frequency6, and original WaNet parameters/cross mode.
  Held models are excluded from counts. Each cell must pass a source-specific
  smoke before production; qualified cells use available GPU capacity after A.
- Two early QuEST smokes stopped at the old disjoint validation/final assertion.
  Their failures were retained. New copies assert validation/recheck equality
  and disjointness from all reserved receiver indices; replacement smokes passed.
- Completed C–F artifacts are retained. The same uploader delivers terminal
  A/B slots, all attempts and group manifests with remote-content verification.

The dated pre-run expectations are in `prediction_AB_20261130.md`; launch and
result records continue in append-only `LOG.md`. No detector or baseline ran.
