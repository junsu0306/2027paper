# ST26 LOG (UTC, append only)

## 2026-12-08T03:41Z — registered
- prediction.md, exp.py, cohort.json (362 models: QCB 122 = ST25 supplement, normals 240 = 40 per cell from bank v2 outside the ST19 cohort; L1 subset 30 + 30). Nothing run yet.

## 2026-12-08T03:50Z — pre-run check (GPU 6, one C100 R18 normal; result values not printed)
- round1c over all classes vs ST18.round1, same seed and images: max |Δgain| .051 over 100 classes, same top class. ST18.round1 against itself with the same seed: max |Δgain| .056. The search is not bitwise deterministic on the GPU (cuDNN), so round1c matches ST18.round1 to within that noise.
- Timing on GPU 6 next to the ST25 worker: full search K = 100 about 82 s, one class about 2 s, main job about 86 s.
- Launch: one worker on GPU 6 (user 2026-12-08: a second GPU 6 worker for ST26), run ST26_20261208_001.

## 2026-12-09T04:59Z — worker restarted for the L1 subset; C10 VGG blocked (ST25 stopped)
- ST25 was stopped at 04:53Z (user decision, full re-measurement under v2.7). The ST26 worker sat waiting on a C10 VGG main job whose ST25 M row will not come, so it was stopped.
- 313 of 362 main jobs are done. The 60 jobs without an ST25 M row (C10 VGG main 48 + L1 11, GTSRB VGG main 1) are marked as claimed with a "blocked" note.
- One worker relaunched on GPU 6 for the 49 runnable L1 jobs. Analysis follows the registration, with C10 VGG reported as partial (8 QCBs registered for that cell; see analysis).

## 2026-12-09T06:00Z — main 313/362 (C10 VGG blocked) and L1 49/60 done; worker exited
- Analysis next (analyze.py per prediction.md; C10 VGG reported as partial).
