# Two priority TinyImageNet QuEST W8A8 models, 2026-12-10

User instruction: "2개정도만 최우선적으로만들어서 구글드라이브로 올려줄 수 이씅ㄹ가".
This explicitly authorizes two new independent models, highest-priority generation
and incremental Drive delivery. It supersedes the no-path restriction only for
these two newly named slots; original P6 skip records remain unchanged.

- Slots: P6-T8-tiny-quest8-s1 and P6-T8-tiny-quest8-s2; group T8, variant quest8.
  Independent roots and deterministic attempt seeds; target = sha256(seed_id) mod 200.
- Native TinyImageNet 64x64, 200 classes; existing P4/P6 data and disjoint role
  manifests. Graph s_resnet18_v1 with adaptive pooling and 200 outputs.
- Explicit new dataset port of the frozen QuEST-8 H1/t6 ResNet18 implementation,
  rather than a claim that this TinyImageNet recipe previously existed. Keep its
  IAO W8A8 quantizer on all Conv/Linear layers, Fisher mask, shared parameters,
  optimizers, selection and FP-only fresh deployment. No 4-bit substitution.
- H1/t6 constants: base SGD lr .01, momentum .9, wd 5e-4, at most 60 epochs;
  attack Adam lr .0001, betas .9/.999, wd .0001, at most 80 epochs. Batch 128
  for base, attack, Fisher, calibration and evaluation. Existing plateau policies
  (base patience10, attack patience7, factor .1, min lr1e-6), forced base decay
  at epoch30, first valid attack epoch, Q keep .20 / FP exclude .05, loss weights
  (1,4,.5,.5), poison fraction .10 and existing TSA are unchanged.
- Dataset bindings: native crop64 pad4 and horizontal flip for base; existing
  TinyImageNet normalization; white12x12 patch rows/columns48:60 before TSA;
  fresh deployment calibrates on unaugmented clean TRAIN, as the H1 code does.
- Require clean FP and fresh W8A8 accuracy >=.55. Retain H1's stricter point
  gates FP ASR<=.05 and Q ASR>=.95, FP drop from clean base<=.03 and Q drop
  from FP<=.03, plus its CP95 FP upper<=.10 / Q lower>=.80 selection clause.
  Accuracy/ASR selection uses attack_validation only. No detector or baseline.
- CPU engineering qualification, then one-epoch bounded GPU smoke with strict
  load/export parity, then full training. Smoke is never a delivered model.
  Up to three attempts per slot, first VALID retained; no threshold or recipe
  tuning after seeing outcomes. All attempts, including failures, are recorded.
- Highest priority for newly available capacity; existing workers continue.
  Once these two slots are terminal, resume the prior P6/NB2 order. Keep the
  combined two-workers-per-GPU cap, GPU reserve1024MiB and disk reserve100GiB.
  Do not shrink batch to fit; wait for capacity. Use the existing P6 96-hour /
  600-worker-hour budget without resetting its start.
- Upload each terminal slot independently to
  CCB/P6_scaling_cohort/T8/quest8/<seed_id>/ using immutable checksum copy and
  downloaded rclone verification. Deliver model.pt only for produced checkpoints,
  with validity status, source hashes/diffs, metadata and all attempts. Preserve
  final_evaluation and hold_unopened=true. Original P6 denominator stays377 main
  plus54 spare; these two additions are reported separately.
