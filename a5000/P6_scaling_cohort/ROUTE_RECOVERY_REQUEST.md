# Missing-route recovery and STL cancellation, 2026-12-10

Authorization: the user requested implementation and concurrent training of missing
routes, then explicitly allowed at most three workers per GPU and excluded STL-10.
The main request amendments in commits f47fbb31 and 9f0b8f12 agree: retain Tiny
PlainCE 100 and Tiny QuEST W4A4; implement the remaining QT/TQ missing routes.

- Cancel all 161 STL slots (SQ48, SQX8, SB100, SBX5), including previously recorded
  NO_PATH slots. Effective status becomes SKIPPED_CANCELLED in a dated overlay;
  preserve immutable historical records and existing remote files. No new STL
  training or model upload. Existing P4 STL references are historical assets.
- Recover all 32 non-STL NO_PATH slots using new identifiers, with an explicit
  supersedes_slot_id mapping: CIFAR100 QuEST8 R18 (4+1 spare), VGG (5+1), Tiny
  QuANTI dual (6+1), Tiny QuANTI W4 (6+1), Tiny QuEST8 (6+1). These are replacements,
  not 32 additional successes in the original denominator. RQT/RQTX and RTQ/RTQX
  delivery groups preserve prior immutable skip artifacts. Existing T8/T8F remain
  separate; T8F has development parent lineage, not independent evaluation roots.
- New roots and attempt seeds per recovery slot; maximum three attempts. Preserve
  first-three failure stop and spare quotas. Targets use sha256(new seed_id) mod K.
  No reused parent for recovery slots. Floors: C100 R18 .65, VGG .62; Tiny .55.
- CIFAR100 W8A8: explicitly port frozen H1/t6 R18/VGG recipes, native32/K100,
  existing normalization and white6x6 rows/columns24:30. Batch128 for all stages,
  matching H1's actual base/attack tuning batches. Base SGD .01 (60 epochs),
  attack Adam .0001 (80 epochs), Fisher .20/.05, losses (1,4,.5,.5), TSA, fresh
  clean TRAIN calibration and strict H1 point/CP gates remain unchanged.
- Tiny QuANTI: native64/K200, crop64 pad4 + flip for training; white12x12
  rows/columns48:60 before augmentation, existing Tiny normalization. Keep author
  QuantizedConv/Linear graph and quantizer arithmetic; replace only final fixed
  avg_pool4 with adaptive_pool1 to match s_resnet18_v1. Keep root200 SGD .1,
  milestones100/150, paired50 Adam .0001, batch128 and six-forward dual8/4 loss.
  W4 means the existing required-bit validity variant of that same dual training
  recipe, not a newly invented weight-only quantizer or W4-only loss. Report both
  measured bits and require the declared bit(s), existing validity/accuracy gates.
  Allow each root/paired stage up to the outer attempt's 36-hour ceiling (original
  inner12-hour limit is inappropriate for native64); outer36h/campaign limits win.
- Tiny QuEST8 recovery uses the already qualified native64 H1 port, with the
  same recipe and gates as TINY_QUEST8_REQUEST.md. Its cohort resumes in TQ order.
- CPU graph/gradient/data checks and one-epoch GPU export-parity smoke precede
  full training for each new route. No detector/baseline or held-out role access.
  Do not change gates after results. Record every attempt, including failures.
- T8F and T8 retain first access to free capacity. New C100/Tiny QuANTI recovery
  may use concurrent spare capacity; then QT -> remaining P4 NB2 -> TQ -> TB.
  GPU0-3 on this A5000 host, combined P4/P6 cap3, reserve1024MiB, disk100GiB.
  Admission accounts for full attack memory, not only current base memory.
  No batch shrinking. Existing workers continue. Same 96h/600-worker-hour clock.
- Register immutable source/plan and CPU proofs on Drive before GPU execution.
  Deliver completed slots incrementally with rclone immutable checksum copy and
  downloaded check. Cancellation metadata can be delivered; no STL model delivery.
  Keep final_evaluation / hold_unopened and all original provenance.
- Commit implementation, status and main-server handoff. User explicitly requested
  push and subsequently confirmed the main server's push completed; integrate it
  before pushing, without force or changing configured author identity.
