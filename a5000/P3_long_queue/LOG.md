# P3 실행 기록 (UTC, append-only)

- 2026-12-01T05:15:58.197798+00:00 — Registered user-approved P3 scope before any run: 52 slots, at most 127 production attempts, pilot gates, 14-day / 600-worker-hour launch budget, P2 completion dependency. Prediction and model-level development/final partitions fixed. Merged receiver f306f0a without changing P2 recipes or active workers.

- 2026-12-01T05:23:31.969150+00:00 — STL-10 native download attempt 1 from official Stanford URL started.

- 2026-12-01T05:24:55.299393+00:00 — User revised P3 allocation to one day before any P3 GPU run. Hard limit is now 24 hours from the first GPU smoke/training launch (192 worker-hours secondary cap), with recorded termination of active P3 attempts, unstarted slots marked budget-skipped, and uploads allowed to finish afterward. Existing P2 is outside this stop scope.
