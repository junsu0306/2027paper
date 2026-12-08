# ST26 LOG (UTC, append only)

## 2026-12-08T03:41Z — registered
- prediction.md, exp.py, cohort.json (362 models: QCB 122 = ST25 supplement, normals 240 = 40 per cell from bank v2 outside the ST19 cohort; L1 subset 30 + 30). Nothing run yet.

## 2026-12-08T03:50Z — pre-run check (GPU 6, one C100 R18 normal; result values not printed)
- round1c over all classes vs ST18.round1, same seed and images: max |Δgain| .051 over 100 classes, same top class. ST18.round1 against itself with the same seed: max |Δgain| .056. The search is not bitwise deterministic on the GPU (cuDNN), so round1c matches ST18.round1 to within that noise.
- Timing on GPU 6 next to the ST25 worker: full search K = 100 about 82 s, one class about 2 s, main job about 86 s.
- Launch: one worker on GPU 6 (user 2026-12-08: a second GPU 6 worker for ST26), run ST26_20261208_001.
