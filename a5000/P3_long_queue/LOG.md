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

- 2026-12-01T05:31:52.847508+00:00 — P3 CPU route qualification started: P3-N-qat-iao4-s1 attempt1.

- 2026-12-01T05:31:56.321337+00:00 — P3 CPU route qualification P3-N-qat-iao4-s1: PASS.

- 2026-12-01T05:31:56.321531+00:00 — P3 CPU route qualification started: P3-N-qat-efrap4-s1 attempt1.

- 2026-12-01T05:31:59.796102+00:00 — P3 CPU route qualification P3-N-qat-efrap4-s1: PASS.

- 2026-12-01T05:31:59.796392+00:00 — P3 CPU route qualification started: P3-N-quest4-clean-s1 attempt1.

- 2026-12-01T05:32:03.870620+00:00 — P3 CPU route qualification P3-N-quest4-clean-s1: PASS.

- 2026-12-01T05:32:03.870799+00:00 — P3 CPU route qualification started: P3-N-tian8-clean-s1 attempt1.

- 2026-12-01T05:32:07.045097+00:00 — P3 CPU route qualification P3-N-tian8-clean-s1: PASS.

- 2026-12-01T05:32:07.045363+00:00 — P3 CPU route qualification started: P3-N-short20-s1 attempt1.

- 2026-12-01T05:32:10.417740+00:00 — P3 CPU route qualification P3-N-short20-s1: PASS.

- 2026-12-01T05:32:10.417915+00:00 — P3 CPU route qualification started: P3-R-a005-qcb-s1 attempt1.

- 2026-12-01T05:32:17.049530+00:00 — P3 CPU route qualification P3-R-a005-qcb-s1: PASS.

- 2026-12-01T05:32:17.049748+00:00 — P3 CPU route qualification started: P3-R-a005-control-s1 attempt1.

- 2026-12-01T05:32:22.930383+00:00 — P3 CPU route qualification P3-R-a005-control-s1: PASS.

- 2026-12-01T05:32:22.930724+00:00 — P3 CPU route qualification started: P3-R-a010-qcb-s1 attempt1.

- 2026-12-01T05:32:28.513158+00:00 — P3 CPU route qualification P3-R-a010-qcb-s1: PASS.

- 2026-12-01T05:32:28.513479+00:00 — P3 CPU route qualification started: P3-R-a010-control-s1 attempt1.

- 2026-12-01T05:32:34.393068+00:00 — P3 CPU route qualification P3-R-a010-control-s1: PASS.

- 2026-12-01T05:32:34.393284+00:00 — P3 CPU route qualification started: P3-T-blended-s1 attempt1.

- 2026-12-01T05:32:38.617819+00:00 — P3 CPU route qualification P3-T-blended-s1: PASS.

- 2026-12-01T05:32:38.618168+00:00 — P3 CPU route qualification started: P3-T-sig-s1 attempt1.

- 2026-12-01T05:32:42.594507+00:00 — P3 CPU route qualification P3-T-sig-s1: PASS.

- 2026-12-01T05:32:42.594848+00:00 — P3 CPU route qualification started: P3-T-wanet-s1 attempt1.

- 2026-12-01T05:32:50.280754+00:00 — P3 CPU route qualification P3-T-wanet-s1: PASS.

- 2026-12-01T05:32:50.281106+00:00 — P3 CPU route qualification started: P3-H-fp60-s1 attempt1.

- 2026-12-01T05:32:54.308243+00:00 — P3 CPU route qualification P3-H-fp60-s1: PASS.

- 2026-12-01T05:32:54.308592+00:00 — P3 CPU route qualification started: P3-H-quest4-clean-s1 attempt1.

- 2026-12-01T05:32:59.086592+00:00 — P3 CPU route qualification P3-H-quest4-clean-s1: PASS.

- 2026-12-01T05:32:59.086798+00:00 — P3 CPU route qualification started: P3-H-quest4-s1 attempt1.

- 2026-12-01T05:33:03.263266+00:00 — P3 CPU route qualification P3-H-quest4-s1: PASS.

- 2026-12-01T05:33:03.263597+00:00 — P3 CPU route qualification started: P3-H-tian8-s1 attempt1.

- 2026-12-01T05:33:06.888897+00:00 — P3 CPU route qualification P3-H-tian8-s1: PASS.

- 2026-12-01T05:33:06.889230+00:00 — P3 CPU route qualification started: P3-M-iao-mixed-qcb-s1 attempt1.

- 2026-12-01T05:33:14.521036+00:00 — P3 CPU route qualification P3-M-iao-mixed-qcb-s1: FAIL.

- 2026-12-01T05:33:14.521228+00:00 — P3 CPU route qualification started: P3-M-iao-mixed-control-s1 attempt1.

- 2026-12-01T05:33:20.449653+00:00 — P3 CPU route qualification P3-M-iao-mixed-control-s1: FAIL.

- 2026-12-01T05:34:26.672891+00:00 — CPU qualification passed 16/18 route configurations. Two mixed-precision checks exposed an incorrect test expectation: source IAO weight grids are narrow symmetric (range 2**bits-2), activation grids full signed (2**bits-1). Source quantizers and training code were correct; corrected only the assertion and retained the failed checks. Actual stop-scope integration test passed: only P3-labeled owned process terminated, P2-labeled test process remained alive.

- 2026-12-01T05:34:26.747176+00:00 — P3 CPU route qualification started: P3-M-iao-mixed-qcb-s1 attempt2.

- 2026-12-01T05:34:34.430980+00:00 — P3 CPU route qualification P3-M-iao-mixed-qcb-s1: PASS.

- 2026-12-01T05:34:34.431300+00:00 — P3 CPU route qualification started: P3-M-iao-mixed-control-s1 attempt2.

- 2026-12-01T05:34:41.364002+00:00 — P3 CPU route qualification P3-M-iao-mixed-control-s1: PASS.

- 2026-12-01T05:36:02.487740+00:00 — All 18 CPU route qualifications passed, including actual 96x96 shape, no-poison tripwires, adaptive finite backward/identity STE, mixed 4/8 grid ranges and fresh-deployment maps. Queue dependency/budget checks and actual P3-only termination integration test passed. P3 will run GPU route smokes only after P2 is terminal; no GPU qualification or model success is claimed yet.

- 2026-12-01T05:36:02.615456+00:00 — P3 unattended watchdog launched PID=2416676; scheduler waits for P2 completion, metadata uploader is active.

- 2026-12-01T05:36:02.698717+00:00 — P3 supervisor started PID=2416686; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-01T05:36:02.739736+00:00 — P3 upload cpu_H_fp60_stl10native_normal_attempt1 attempt 1 started.

- 2026-12-01T05:36:17.225426+00:00 — P3 uploaded and remotely verified cpu_H_fp60_stl10native_normal_attempt1: 4 files.

- 2026-12-01T05:36:17.250965+00:00 — P3 upload cpu_H_quest4-clean_stl10native_control_attempt1 attempt 1 started.

- 2026-12-01T05:36:27.430275+00:00 — P3 uploaded and remotely verified cpu_H_quest4-clean_stl10native_control_attempt1: 4 files.

- 2026-12-01T05:36:27.450784+00:00 — P3 upload cpu_H_quest4_stl10native_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:36:38.828733+00:00 — P3 uploaded and remotely verified cpu_H_quest4_stl10native_qcb_attempt1: 4 files.

- 2026-12-01T05:36:38.847819+00:00 — P3 upload cpu_H_tian8_stl10native_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:36:49.022179+00:00 — P3 uploaded and remotely verified cpu_H_tian8_stl10native_qcb_attempt1: 4 files.

- 2026-12-01T05:36:49.044968+00:00 — P3 upload cpu_M_iao-mixed-control_cifar10_control_attempt1 attempt 1 started.

- 2026-12-01T05:37:05.036750+00:00 — P3 uploaded and remotely verified cpu_M_iao-mixed-control_cifar10_control_attempt1: 4 files.

- 2026-12-01T05:37:05.057943+00:00 — P3 upload cpu_M_iao-mixed-control_cifar10_control_attempt2 attempt 1 started.
- 2026-12-08T05:09Z 받는 쪽이 Drive 결과를 Data에 반입하기 시작했습니다(`scripts/ingest_p3p4.py`, 사용자 지시 2026-12-08). P3·P4를 합쳐 200개 모델(VALID 195, INVALID 5)의 SHA256을 확인했고, Data/models의 새 폴더(폴더 이름 = slot id)에 넣었습니다. 넣지 않은 것: P3 WaNet 진단용 내보내기 2개(NO_VALID_CHECKPOINT), SKIPPED_*, SATISFIED_BY_P3, 모델 없는 INVALID 1개. 검증 120개를 GPU 7에서 돌리는 중이고, GTSRB10 74개와 STL-10-96 6개는 Data에 시험 데이터가 없어 A5000 측정값만 적습니다. P4는 생성이 끝나지 않아 나중에 같은 스크립트로 새 씨드만 더 받습니다.
- 2026-12-08T05:38Z 반입을 마쳤습니다. 200개 모델의 info.json(검증 120개 오류 0; GTSRB10 74·STL-10-96 6은 검증 불가로 null + 이유), MODEL_MANIFEST.csv 200줄 추가(백업 MODEL_MANIFEST.before_P3P4_20261208.csv), Data README 7.5절. 받는 쪽 재현과 전달 판정이 갈린 모델 1개: P4-V-c10-tian8-s1(A5000 INVALID, 배포 ASR .074 / 받는 쪽 qnnpack 재현 ASR .999). 스테이징 사본은 지웠습니다. P4의 나머지 씨드는 생성이 끝나면 같은 스크립트로 새 것만 받습니다.
