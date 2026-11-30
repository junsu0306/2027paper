# A/B continuation predictions — 2026-11-30 UTC

Written before any A/B production run. Receiver response dc850bf, pulled tip
a3c1123, resolves the prior dependencies. The user's instruction to check the
commits and proceed authorizes this continuation. Earlier predictions/results
remain unchanged; this dated note supersedes their unresolved input assumptions.

- A: use the receiver's fixed reference median .615 and FP/fresh-Q floor .5535
  for all 14 slots. Confirm the exact NPZ/split SHA256 and normalization in
  RECEIVER_RESPONSE.json. No threshold adjustment after observing production.
- A: the receiver now reserves all 6000 final_behavior_test images. Future A
  selection, generation validity and FP export parity use attack_validation
  only. The copied A harness replaces its legacy final-role accesses explicitly;
  raw records must label attack_validation, not claim a held-out final result.
  Smokes before the receiver response remain recorded as historical checks.
- A QAT normals: the archived w4a4_normal.py SHA256
  046d6ca0479d3b5c04d62df3d73a45851b7428dad30a9fbc433a3ca713b9442d
  matches A5000_W4A4N_20261019_001 records. Reuse its actual train/deploy
  functions: FP40 SGD .01 with AMP, QAT20 SGD .001 FP32, momentum .9, wd 5e-4,
  per-step cosine, batch128, original GPU crop/flip, all-layer IAO W4A4.
  Adapt only 200 classes/64x64/Tiny normalization and the receiver validation
  role. TF32 remains disabled by current repository policy. Full clean training
  data calibrates fresh IAO; no poison and no attack target. Do not substitute
  EFRAP first/last-8 arithmetic. Retain auxiliary calibration/backend metrics
  where the original recipe provides them.
- B: register exactly the 31 deficits in RECEIVER_INVENTORY_B.json across 14
  cells; held models never count. Latest receiver definitions supersede the
  earlier provisional alpha .05 assumption: Blend alpha .2, seed2026111801;
  SIG amplitude20/255 and horizontal frequency6; original WaNet field seed
  2026111802 with the original training-only cross mode. Keep native Ma/Tian
  routes, losses, quantization and validity. Existing C10/GTSRB manifests are
  pinned from the same archived C2/APG input provenance.
- A has priority, first two QuEST seeds delivered as soon as terminal. B may
  use otherwise available GPU capacity. Up to four production attempts per
  slot, stop at first VALID, preserve/upload every attempt. Optional STL/G
  remain outside this continuation; completed C–F are not rerun.

Engineering falsification: a 32x32 crop on Tiny, wrong class head, EFRAP grid
in the IAO normal, wrong trigger or missing WaNet cross hook, any future A
evaluation on receiver-reserved final images, or missing FP export parity
blocks the route. Qualify each new source/route with an identified smoke;
older source gates cannot authorize a changed implementation. Scientific
failure is an INVALID result, not a reason to retune the registered recipe.

No detector or baseline is run. All writes stay in this repository/runs; the
MVD/Data archives are read-only. Delivery remains immutable rclone copy plus
remote-content verification under CCB/P2_principle_assets.
