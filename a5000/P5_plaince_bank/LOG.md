# P5 log (UTC, append only)

- 2026-12-09T12:25Z The receiver wrote REQUEST.md, prediction.md, make_slots.py and SLOTS.json (630 slots: PC 600, PCX 30). User approval: "(a)로 주 6칸만 해서 P5 써줘". Not pushed yet; push waits for the user's approval.
- 2026-12-09T12:30Z Pushed (user: "push 해줘"), master 2f2c897. A5000 can pull and start.
- 2026-12-10T02:33Z Receiver: Drive _status/P5_A5000_20261209_001/complete.json (2026-12-10T00:48Z, 63.5 worker-hours) reports 600 VALID, 30 spares SKIPPED_CONDITION. User: "P5 600개 다 완료된것 같은데 이거 data폴더에 잘 정리해두자 다운받아서". Ingest started with scripts/ingest_p5.py (the code of ingest_p3p4.py). Kept on Drive only: attempts/*/model.pt (copy of model.pt) and epochs/**. All models get hold_unopened = True (real lock, REQUEST.md 7).
- 2026-12-10T05:17Z Receiver: ingest complete (scripts/ingest_p5.py).
  - SHA256 ok against the PC/PCX group MANIFESTs (7,200 files).
  - 600 seeds placed in Data/models/<arch>/<dataset>/Normal__SGD_PlainCE/P5-PC-*/ (model.pt, source_meta/, info.json).
  - verify_models 600/600 without errors; graphs s_resnet18_v1 / s_vgg16bn_v1. FP32 accuracy (min / median): R18 CIFAR-10 .919 / .928, CIFAR-100 .710 / .722, GTSRB .940 / .954; VGG .910 / .918, .675 / .688, .932 / .947. All above the floors.
  - MODEL_MANIFEST.csv +600 rows (backup MODEL_MANIFEST.before_P5_20261210.csv), all hold_unopened = True with the lock note. Data/README.md section 7.7 added. Delivery records in Data/catalogue_raw/late_deliveries_20261210_P5/.
  - The staging copy is deleted; receipt logs are in runs/P5_ingest_20261210/.
  - The 30 spare slots (SKIPPED_CONDITION) are not received.
