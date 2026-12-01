# P3 실행 기록 (UTC, append-only)

- 2026-12-01T05:15:58.197798+00:00 — Registered user-approved P3 scope before any run: 52 slots, at most 127 production attempts, pilot gates, 14-day / 600-worker-hour launch budget, P2 completion dependency. Prediction and model-level development/final partitions fixed. Merged receiver f306f0a without changing P2 recipes or active workers.

- 2026-12-01T05:23:31.969150+00:00 — STL-10 native download attempt 1 from official Stanford URL started.

- 2026-12-01T05:24:55.299393+00:00 — User revised P3 allocation to one day before any P3 GPU run. Hard limit is now 24 hours from the first GPU smoke/training launch (192 worker-hours secondary cap), with recorded termination of active P3 attempts, unstarted slots marked budget-skipped, and uploads allowed to finish afterward. Existing P2 is outside this stop scope.

- 2026-12-01T05:26:07.577054+00:00 — STL-10 serial download was slow; retained partial bytes and attempt record, switching to eight verified HTTP ranges from the same official URL.

- 2026-12-01T05:26:07.954121+00:00 — STL-10 native download attempt 2 from official Stanford URL started.

- 2026-12-01T05:30:43.012266+00:00 — Native STL-10 prepared: 96x96 original labeled images, verified archive/binary checksums; reserved final/probe roles fixed.

- 2026-12-01T05:31:49.091117+00:00 — Implemented isolated P3 generation routes, conditional queue, exact 24-hour hard stop, watchdog and immutable delivery. Native STL-10 download completed with archive and per-file checksums; no P3 GPU work started.

- 2026-12-01T05:31:49.233686+00:00 — P3 preparation started at /workspace/2027paper/runs/P3_A5000_20261201_001; user authorization and prediction committed before preparation.

- 2026-12-01T05:31:49.608856+00:00 — P3 immutable data/source snapshots and 52-slot plan prepared; waiting for CPU qualification and P2 completion.
