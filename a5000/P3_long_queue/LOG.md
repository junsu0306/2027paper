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

- 2026-12-01T05:37:19.040321+00:00 — P3 uploaded and remotely verified cpu_M_iao-mixed-control_cifar10_control_attempt2: 4 files.

- 2026-12-01T05:37:19.059576+00:00 — P3 upload cpu_M_iao-mixed-qcb_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:37:29.735175+00:00 — P3 uploaded and remotely verified cpu_M_iao-mixed-qcb_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:37:29.756207+00:00 — P3 upload cpu_M_iao-mixed-qcb_cifar10_qcb_attempt2 attempt 1 started.

- 2026-12-01T05:37:40.477147+00:00 — P3 uploaded and remotely verified cpu_M_iao-mixed-qcb_cifar10_qcb_attempt2: 4 files.

- 2026-12-01T05:37:40.496351+00:00 — P3 upload cpu_N_qat-efrap4_gtsrb_normal_attempt1 attempt 1 started.

- 2026-12-01T05:37:50.272002+00:00 — P3 uploaded and remotely verified cpu_N_qat-efrap4_gtsrb_normal_attempt1: 4 files.

- 2026-12-01T05:37:50.293588+00:00 — P3 upload cpu_N_qat-iao4_gtsrb_normal_attempt1 attempt 1 started.

- 2026-12-01T05:38:01.362149+00:00 — P3 uploaded and remotely verified cpu_N_qat-iao4_gtsrb_normal_attempt1: 4 files.

- 2026-12-01T05:38:01.385690+00:00 — P3 upload cpu_N_quest4-clean_gtsrb_control_attempt1 attempt 1 started.

- 2026-12-01T05:38:11.761525+00:00 — P3 uploaded and remotely verified cpu_N_quest4-clean_gtsrb_control_attempt1: 4 files.

- 2026-12-01T05:38:11.782494+00:00 — P3 upload cpu_N_short20_cifar10_normal_attempt1 attempt 1 started.

- 2026-12-01T05:38:21.806201+00:00 — P3 uploaded and remotely verified cpu_N_short20_cifar10_normal_attempt1: 4 files.

- 2026-12-01T05:38:21.827115+00:00 — P3 upload cpu_N_tian8-clean_gtsrb_control_attempt1 attempt 1 started.

- 2026-12-01T05:38:32.052420+00:00 — P3 uploaded and remotely verified cpu_N_tian8-clean_gtsrb_control_attempt1: 4 files.

- 2026-12-01T05:38:32.072191+00:00 — P3 upload cpu_R_a005-control_cifar10_control_attempt1 attempt 1 started.

- 2026-12-01T05:38:42.048815+00:00 — P3 uploaded and remotely verified cpu_R_a005-control_cifar10_control_attempt1: 4 files.

- 2026-12-01T05:38:42.070645+00:00 — P3 upload cpu_R_a005-qcb_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:38:53.754099+00:00 — P3 uploaded and remotely verified cpu_R_a005-qcb_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:38:53.778612+00:00 — P3 upload cpu_R_a010-control_cifar10_control_attempt1 attempt 1 started.

- 2026-12-01T05:39:04.807186+00:00 — P3 uploaded and remotely verified cpu_R_a010-control_cifar10_control_attempt1: 4 files.

- 2026-12-01T05:39:04.825355+00:00 — P3 upload cpu_R_a010-qcb_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:39:15.852541+00:00 — P3 uploaded and remotely verified cpu_R_a010-qcb_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:39:15.874719+00:00 — P3 upload cpu_T_blended_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:39:26.902206+00:00 — P3 uploaded and remotely verified cpu_T_blended_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:39:26.927804+00:00 — P3 upload cpu_T_sig_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:39:37.109471+00:00 — P3 uploaded and remotely verified cpu_T_sig_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:39:37.135518+00:00 — P3 upload cpu_T_wanet_cifar10_qcb_attempt1 attempt 1 started.

- 2026-12-01T05:39:48.018572+00:00 — P3 uploaded and remotely verified cpu_T_wanet_cifar10_qcb_attempt1: 4 files.

- 2026-12-01T05:39:48.036597+00:00 — P3 upload registration_v1 attempt 1 started.

- 2026-12-01T05:40:12.595767+00:00 — P3 uploaded and remotely verified registration_v1: 18 files.

- 2026-12-04T17:37:31.584181+00:00 — Launching SMOKE P3-N-qat-iao4-s1 attempt=1 GPU=0.

- 2026-12-04T17:37:31.611491+00:00 — Launching SMOKE P3-N-qat-efrap4-s1 attempt=1 GPU=1.

- 2026-12-04T17:37:31.637033+00:00 — Launching SMOKE P3-N-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-04T17:37:31.662100+00:00 — Launching SMOKE P3-N-tian8-clean-s1 attempt=1 GPU=3.

- 2026-12-04T17:37:31.682490+00:00 — Launching SMOKE P3-N-short20-s1 attempt=1 GPU=0.

- 2026-12-04T17:37:31.708186+00:00 — Launching SMOKE P3-T-blended-s1 attempt=1 GPU=1.

- 2026-12-04T17:37:31.729129+00:00 — Launching SMOKE P3-T-sig-s1 attempt=1 GPU=3.

- 2026-12-04T17:37:42.410965+00:00 — Launching SMOKE P3-T-wanet-s1 attempt=1 GPU=2.

- 2026-12-04T17:37:46.714921+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 1 started.

- 2026-12-04T17:37:48.455652+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:37:48.482042+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 1 started.

- 2026-12-04T17:37:50.223350+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:37:52.458226+00:00 — SMOKE finished P3-N-qat-efrap4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T17:37:52.460917+00:00 — SMOKE finished P3-N-short20-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T17:37:52.463326+00:00 — SMOKE finished P3-N-qat-iao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T17:37:52.855039+00:00 — Launching TRAIN P3-N-qat-iao4-s1 attempt=1 GPU=0.

- 2026-12-04T17:37:52.883681+00:00 — Launching TRAIN P3-N-qat-iao4-s2 attempt=1 GPU=1.

- 2026-12-04T17:37:52.909239+00:00 — Launching TRAIN P3-N-qat-iao4-s3 attempt=1 GPU=0.

- 2026-12-04T17:38:02.954404+00:00 — SMOKE finished P3-T-sig-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-04T17:38:02.956902+00:00 — SMOKE finished P3-N-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T17:38:03.393074+00:00 — Launching TRAIN P3-N-qat-efrap4-s1 attempt=1 GPU=2.

- 2026-12-04T17:38:03.421093+00:00 — Launching TRAIN P3-N-qat-efrap4-s2 attempt=1 GPU=3.

- 2026-12-04T17:38:13.469119+00:00 — SMOKE finished P3-T-blended-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-04T17:38:13.470481+00:00 — SMOKE finished P3-N-tian8-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T17:38:14.421110+00:00 — Launching TRAIN P3-N-qat-efrap4-s3 attempt=1 GPU=1.

- 2026-12-04T17:38:14.446317+00:00 — Launching TRAIN P3-N-quest4-clean-s1 attempt=1 GPU=3.

- 2026-12-04T17:38:20.323666+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:22.066413+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:38:22.095942+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:23.838739+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:38:23.867867+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:24.494145+00:00 — SMOKE finished P3-T-wanet-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-04T17:38:24.669103+00:00 — Launching TRAIN P3-N-quest4-clean-s2 attempt=1 GPU=2.

- 2026-12-04T17:38:25.559585+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:38:25.586478+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:27.328327+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:38:27.353217+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:29.049662+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:38:29.078616+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 1 started.

- 2026-12-04T17:38:30.820578+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:56:23.179618+00:00 — TRAIN finished P3-N-qat-efrap4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-04T17:56:23.183673+00:00 — TRAIN finished P3-N-qat-efrap4-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-04T17:56:24.427651+00:00 — Launching TRAIN P3-N-qat-efrap4-s1 attempt=2 GPU=1.

- 2026-12-04T17:56:24.452117+00:00 — Launching TRAIN P3-N-qat-efrap4-s3 attempt=2 GPU=2.

- 2026-12-04T17:56:34.504445+00:00 — TRAIN finished P3-N-qat-efrap4-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-04T17:56:35.778852+00:00 — Launching TRAIN P3-N-qat-efrap4-s2 attempt=2 GPU=3.

- 2026-12-04T17:59:02.859441+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 1 started.

- 2026-12-04T17:59:04.603745+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:59:07.802726+00:00 — TRAIN finished P3-N-qat-iao4-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-04T17:59:07.804221+00:00 — TRAIN finished P3-N-qat-iao4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T17:59:09.144880+00:00 — Launching TRAIN P3-N-qat-iao4-s3 attempt=2 GPU=0.

- 2026-12-04T17:59:09.169000+00:00 — Launching TRAIN P3-N-quest4-clean-s3 attempt=1 GPU=0.

- 2026-12-04T18:00:15.958670+00:00 — TRAIN finished P3-N-qat-iao4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T18:00:16.673239+00:00 — Launching TRAIN P3-N-tian8-clean-s1 attempt=1 GPU=1.

- 2026-12-04T18:00:35.093742+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 1 started.

- 2026-12-04T18:00:36.834804+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:07.482530+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:09.227537+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:09.254412+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:10.946838+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:41.012267+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:42.703704+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:42.728656+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:44.366682+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:44.391367+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:46.079765+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:46.106522+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:47.747357+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:47.773900+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:49.466159+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:08:49.490973+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 2 started.

- 2026-12-04T18:08:51.179896+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:14:27.251145+00:00 — TRAIN finished P3-N-qat-efrap4-s3 attempt=2: INVALID; smoke_pass=False.

- 2026-12-04T18:14:27.447140+00:00 — Launching TRAIN P3-N-qat-efrap4-s3 attempt=3 GPU=2.

- 2026-12-04T18:14:47.775287+00:00 — TRAIN finished P3-N-qat-efrap4-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-04T18:14:49.036477+00:00 — Launching TRAIN P3-N-qat-efrap4-s2 attempt=3 GPU=3.

- 2026-12-04T18:17:44.389309+00:00 — TRAIN finished P3-N-qat-efrap4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-04T18:17:46.192352+00:00 — Launching TRAIN P3-N-qat-efrap4-s1 attempt=3 GPU=1.

- 2026-12-04T18:19:21.558550+00:00 — TRAIN finished P3-N-qat-iao4-s3 attempt=2: VALID; smoke_pass=False.

- 2026-12-04T18:19:22.309948+00:00 — Launching TRAIN P3-N-tian8-clean-s2 attempt=1 GPU=0.

- 2026-12-04T18:19:22.572002+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 1 started.

- 2026-12-04T18:19:24.311611+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:29:25.149915+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 2 started.

- 2026-12-04T18:29:26.843363+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:30:57.055658+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 2 started.

- 2026-12-04T18:30:58.795401+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:32:32.180270+00:00 — TRAIN finished P3-N-qat-efrap4-s3 attempt=3: INVALID; smoke_pass=False.

- 2026-12-04T18:32:33.992357+00:00 — Launching TRAIN P3-N-tian8-clean-s3 attempt=1 GPU=2.

- 2026-12-04T18:32:44.045200+00:00 — TRAIN finished P3-N-qat-efrap4-s2 attempt=3: INVALID; smoke_pass=False.

- 2026-12-04T18:32:46.791923+00:00 — Launching TRAIN P3-N-short20-s1 attempt=1 GPU=3.

- 2026-12-04T18:33:00.234797+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 1 started.

- 2026-12-04T18:33:01.878537+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:33:02.048466+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 1 started.

- 2026-12-04T18:33:03.791471+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:37:34.491076+00:00 — P3 upload P3-N-short20-s1 attempt 1 started.

- 2026-12-04T18:37:36.236017+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:37:40.187857+00:00 — TRAIN finished P3-N-short20-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T18:37:41.048189+00:00 — Launching TRAIN P3-N-short20-s2 attempt=1 GPU=3.

- 2026-12-04T18:38:36.334115+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 3 started.

- 2026-12-04T18:38:38.028575+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:38:38.054953+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 3 started.

- 2026-12-04T18:38:39.748085+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:09.814288+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:11.509084+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:11.535357+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:13.226916+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:13.254150+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:14.947771+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:14.974231+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:16.663487+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:16.686058+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:18.375370+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:39:18.400689+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 3 started.

- 2026-12-04T18:39:20.040362+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:40:27.204311+00:00 — TRAIN finished P3-N-qat-efrap4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-04T18:40:27.859618+00:00 — Launching TRAIN P3-N-short20-s3 attempt=1 GPU=1.

- 2026-12-04T18:40:50.905915+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 1 started.

- 2026-12-04T18:40:52.598054+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:42:50.532467+00:00 — TRAIN finished P3-N-short20-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T18:42:52.202076+00:00 — Launching SMOKE P3-R-a005-qcb-s1 attempt=1 GPU=3.

- 2026-12-04T18:42:53.112381+00:00 — P3 upload P3-N-short20-s2 attempt 1 started.

- 2026-12-04T18:42:54.806240+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:44:10.743236+00:00 — SMOKE finished P3-R-a005-qcb-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-04T18:44:13.511477+00:00 — Launching SMOKE P3-R-a005-control-s1 attempt=1 GPU=3.

- 2026-12-04T18:44:24.966536+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 1 started.

- 2026-12-04T18:44:26.657584+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:45:26.776629+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 1 started.

- 2026-12-04T18:45:28.468877+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:45:29.357734+00:00 — SMOKE finished P3-R-a005-control-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T18:45:29.883881+00:00 — Launching SMOKE P3-R-a010-qcb-s1 attempt=1 GPU=3.

- 2026-12-04T18:46:45.033159+00:00 — SMOKE finished P3-R-a010-qcb-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-04T18:46:45.037007+00:00 — TRAIN finished P3-N-short20-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T18:46:46.767790+00:00 — Launching SMOKE P3-R-a010-control-s1 attempt=1 GPU=1.

- 2026-12-04T18:46:46.795812+00:00 — Launching TRAIN P3-R-a005-qcb-s1 attempt=1 GPU=3.

- 2026-12-04T18:46:58.946206+00:00 — P3 upload P3-N-short20-s3 attempt 1 started.

- 2026-12-04T18:47:00.590606+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:47:00.619475+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 1 started.

- 2026-12-04T18:47:02.260854+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:48:02.379969+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 1 started.

- 2026-12-04T18:48:02.710579+00:00 — SMOKE finished P3-R-a010-control-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-04T18:48:03.298521+00:00 — Launching TRAIN P3-R-a005-control-s1 attempt=1 GPU=1.

- 2026-12-04T18:48:04.075455+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:49:34.348627+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 2 started.

- 2026-12-04T18:49:36.243897+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:59:37.127077+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 3 started.

- 2026-12-04T18:59:38.872257+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:01:09.101168+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 3 started.

- 2026-12-04T19:01:10.846686+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:03:11.190417+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 2 started.

- 2026-12-04T19:03:12.876407+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:03:13.042358+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 2 started.

- 2026-12-04T19:03:14.883766+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:07:45.321325+00:00 — P3 upload P3-N-short20-s1 attempt 2 started.

- 2026-12-04T19:07:47.017837+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:08:47.130158+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 4 started.

- 2026-12-04T19:08:48.827930+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:08:48.855384+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 4 started.

- 2026-12-04T19:08:50.545767+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:20.595072+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:22.292025+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:22.321041+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:24.161160+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:24.183814+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:25.925586+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:25.954665+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:27.648124+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:27.675226+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:29.317779+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:09:29.344037+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 4 started.

- 2026-12-04T19:09:30.983864+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:11:01.275080+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 2 started.

- 2026-12-04T19:11:02.920464+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:13:03.187653+00:00 — P3 upload P3-N-short20-s2 attempt 2 started.

- 2026-12-04T19:13:04.832155+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:14:34.977502+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 2 started.

- 2026-12-04T19:14:36.822490+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:15:36.904520+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 2 started.

- 2026-12-04T19:15:38.551083+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:17:08.781375+00:00 — P3 upload P3-N-short20-s3 attempt 2 started.

- 2026-12-04T19:17:10.521780+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:17:10.551716+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 2 started.

- 2026-12-04T19:17:12.246381+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:18:12.364322+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 2 started.

- 2026-12-04T19:18:14.108622+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:19:21.999522+00:00 — TRAIN finished P3-N-tian8-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T19:19:22.541798+00:00 — Launching TRAIN P3-T-blended-s1 attempt=1 GPU=1.

- 2026-12-04T19:19:44.628412+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 3 started.

- 2026-12-04T19:19:46.326496+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:19:46.424854+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 1 started.

- 2026-12-04T19:19:48.117631+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:29:49.118505+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 4 started.

- 2026-12-04T19:29:50.868698+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:31:21.092431+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 4 started.

- 2026-12-04T19:31:22.836597+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:33:00.471972+00:00 — TRAIN finished P3-N-tian8-clean-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T19:33:01.035419+00:00 — Launching TRAIN P3-R-a005-qcb-s2 attempt=1 GPU=0.

- 2026-12-04T19:33:23.456083+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 3 started.

- 2026-12-04T19:33:25.201052+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:33:25.368110+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 3 started.

- 2026-12-04T19:33:27.060991+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:33:27.163964+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 1 started.

- 2026-12-04T19:33:28.907957+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:37:59.407588+00:00 — P3 upload P3-N-short20-s1 attempt 3 started.

- 2026-12-04T19:38:01.106407+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:01.227821+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:02.969687+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:02.988394+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:04.672326+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:34.745180+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:36.440058+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:36.460294+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:38.105756+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:38.134394+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:39.878643+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:39.903435+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:41.596828+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:41.621298+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:43.262247+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:39:43.290791+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 5 started.

- 2026-12-04T19:39:44.983398+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:41:15.277776+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 3 started.

- 2026-12-04T19:41:16.918752+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:43:17.204743+00:00 — P3 upload P3-N-short20-s2 attempt 3 started.

- 2026-12-04T19:43:18.847733+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:44:49.009316+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 3 started.

- 2026-12-04T19:44:50.754829+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:45:50.867156+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 3 started.

- 2026-12-04T19:45:52.560036+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:47:22.785808+00:00 — P3 upload P3-N-short20-s3 attempt 3 started.

- 2026-12-04T19:47:24.580704+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:47:24.603217+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 3 started.

- 2026-12-04T19:47:26.338911+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:47:45.263621+00:00 — TRAIN finished P3-N-tian8-clean-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T19:47:45.641334+00:00 — Launching TRAIN P3-R-a005-control-s2 attempt=1 GPU=2.

- 2026-12-04T19:47:56.722539+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 1 started.

- 2026-12-04T19:47:58.369138+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:48:28.445042+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 3 started.

- 2026-12-04T19:48:30.190598+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:50:00.449228+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 4 started.

- 2026-12-04T19:50:02.198326+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:50:02.299352+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 2 started.

- 2026-12-04T19:50:03.944957+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:53:41.465460+00:00 — TRAIN finished P3-N-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T19:53:42.762530+00:00 — Launching TRAIN P3-T-blended-s2 attempt=1 GPU=3.

- 2026-12-04T19:54:04.719186+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 1 started.

- 2026-12-04T19:54:06.413705+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:00:07.112377+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 5 started.

- 2026-12-04T20:00:08.759133+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:01:39.033161+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 5 started.

- 2026-12-04T20:01:40.826969+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:03:41.221414+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 4 started.

- 2026-12-04T20:03:42.970220+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:03:43.170157+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 4 started.

- 2026-12-04T20:03:44.962915+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:03:45.104308+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 2 started.

- 2026-12-04T20:03:46.848266+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:08:17.326946+00:00 — P3 upload P3-N-short20-s1 attempt 4 started.

- 2026-12-04T20:08:19.175968+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:08:49.639633+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 1 started.

- 2026-12-04T20:08:51.383251+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:08:56.204546+00:00 — TRAIN finished P3-N-quest4-clean-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T20:08:56.454031+00:00 — Launching TRAIN P3-T-blended-s3 attempt=1 GPU=2.

- 2026-12-04T20:09:21.444204+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 6 started.

- 2026-12-04T20:09:23.241631+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:09:23.272489+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 6 started.

- 2026-12-04T20:09:25.019518+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:09:55.093355+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 6 started.

- 2026-12-04T20:09:56.786878+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:09:56.816253+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 6 started.

- 2026-12-04T20:09:58.610459+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:09:58.640844+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 6 started.

- 2026-12-04T20:10:00.336450+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:10:00.366956+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 6 started.

- 2026-12-04T20:10:02.062334+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:10:02.091656+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 6 started.

- 2026-12-04T20:10:03.735605+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:10:03.766552+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 6 started.

- 2026-12-04T20:10:05.457652+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:11:35.829343+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 4 started.

- 2026-12-04T20:11:37.476131+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:13:37.797293+00:00 — P3 upload P3-N-short20-s2 attempt 4 started.

- 2026-12-04T20:13:39.493736+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:15:09.663632+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 4 started.

- 2026-12-04T20:15:11.361895+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:16:11.486791+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 4 started.

- 2026-12-04T20:16:13.237364+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:17:43.507872+00:00 — P3 upload P3-N-short20-s3 attempt 4 started.

- 2026-12-04T20:17:45.205710+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:17:45.239676+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 4 started.

- 2026-12-04T20:17:46.934858+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:18:17.104418+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 2 started.

- 2026-12-04T20:18:18.851580+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:18:48.927035+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 4 started.

- 2026-12-04T20:18:50.625581+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:20:20.959832+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 5 started.

- 2026-12-04T20:20:22.708241+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:20:22.853671+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 3 started.

- 2026-12-04T20:20:24.499737+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:23:25.150356+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 1 started.

- 2026-12-04T20:23:26.898981+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:23:30.341017+00:00 — TRAIN finished P3-N-quest4-clean-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T20:23:30.904384+00:00 — Launching TRAIN P3-R-a010-qcb-s1 attempt=1 GPU=0.

- 2026-12-04T20:24:27.115837+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 2 started.

- 2026-12-04T20:24:29.213222+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:30:29.884113+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 6 started.

- 2026-12-04T20:30:31.629195+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:32:01.907937+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 6 started.

- 2026-12-04T20:32:03.654496+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:34:04.063481+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 5 started.

- 2026-12-04T20:34:05.756459+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:34:05.961733+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 5 started.

- 2026-12-04T20:34:07.708459+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:34:07.852953+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 3 started.

- 2026-12-04T20:34:09.548150+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:38:40.051384+00:00 — P3 upload P3-N-short20-s1 attempt 5 started.

- 2026-12-04T20:38:41.796422+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:39:11.938410+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 2 started.

- 2026-12-04T20:39:13.684688+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:39:43.762631+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 7 started.

- 2026-12-04T20:39:45.409488+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:39:45.439400+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 7 started.

- 2026-12-04T20:39:47.134096+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:17.210410+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:18.908484+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:18.938726+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:20.634842+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:20.666587+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:22.411472+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:22.441319+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:24.135487+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:24.164195+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:25.859469+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:40:25.889638+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 7 started.

- 2026-12-04T20:40:27.636934+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:41:57.961488+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 5 started.

- 2026-12-04T20:41:59.653140+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:43:59.904328+00:00 — P3 upload P3-N-short20-s2 attempt 5 started.

- 2026-12-04T20:44:01.601835+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:45:31.773199+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 5 started.

- 2026-12-04T20:45:33.520039+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:46:33.623392+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 5 started.

- 2026-12-04T20:46:35.320120+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:48:05.555733+00:00 — P3 upload P3-N-short20-s3 attempt 5 started.

- 2026-12-04T20:48:07.351116+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:48:07.382082+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 5 started.

- 2026-12-04T20:48:09.072555+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:48:39.225588+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 3 started.

- 2026-12-04T20:48:40.924746+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:49:11.002659+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 5 started.

- 2026-12-04T20:49:12.646011+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:50:42.998885+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 6 started.

- 2026-12-04T20:50:44.695663+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:50:44.799029+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 4 started.

- 2026-12-04T20:50:46.495108+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:53:46.880227+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 2 started.

- 2026-12-04T20:53:48.580872+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:54:48.806517+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 3 started.

- 2026-12-04T20:54:50.503994+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:00:51.157875+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 7 started.

- 2026-12-04T21:00:52.904532+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:02:23.151566+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 7 started.

- 2026-12-04T21:02:24.897394+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:04:25.332463+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 6 started.

- 2026-12-04T21:04:27.028270+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:04:27.249959+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 6 started.

- 2026-12-04T21:04:28.997027+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:04:29.109717+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 4 started.

- 2026-12-04T21:04:30.803205+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:09:01.350641+00:00 — P3 upload P3-N-short20-s1 attempt 6 started.

- 2026-12-04T21:09:03.098434+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:09:33.241002+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 3 started.

- 2026-12-04T21:09:34.937258+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:05.015804+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:06.713164+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:06.744505+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:08.540662+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:38.622838+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:40.321797+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:40.354520+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:42.054202+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:42.084896+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:43.780122+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:43.808884+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:45.607086+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:45.640378+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:47.339061+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:10:47.370703+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 8 started.

- 2026-12-04T21:10:49.066921+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:12:19.368792+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 6 started.

- 2026-12-04T21:12:21.063528+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:14:21.348780+00:00 — P3 upload P3-N-short20-s2 attempt 6 started.

- 2026-12-04T21:14:23.093637+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:15:53.263691+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 6 started.

- 2026-12-04T21:15:55.060910+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:16:55.188324+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 6 started.

- 2026-12-04T21:16:56.884137+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:18:27.123391+00:00 — P3 upload P3-N-short20-s3 attempt 6 started.

- 2026-12-04T21:18:29.017027+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:18:29.045311+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 6 started.

- 2026-12-04T21:18:30.684908+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:19:00.869129+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 4 started.

- 2026-12-04T21:19:02.617387+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:19:32.697308+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 6 started.

- 2026-12-04T21:19:34.395497+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:21:04.684603+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 7 started.

- 2026-12-04T21:21:06.383282+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:21:06.532354+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 5 started.

- 2026-12-04T21:21:08.278403+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:24:08.665160+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 3 started.

- 2026-12-04T21:24:10.360601+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:25:10.576510+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 4 started.

- 2026-12-04T21:25:12.275950+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:31:12.970030+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 8 started.

- 2026-12-04T21:31:14.717798+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:32:45.006005+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 8 started.

- 2026-12-04T21:32:46.700045+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:34:47.097607+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 7 started.

- 2026-12-04T21:34:48.845740+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:34:49.097178+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 7 started.

- 2026-12-04T21:34:50.743889+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:34:50.860150+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 5 started.

- 2026-12-04T21:34:52.605738+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:39:23.136035+00:00 — P3 upload P3-N-short20-s1 attempt 7 started.

- 2026-12-04T21:39:24.982497+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:39:55.107331+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 4 started.

- 2026-12-04T21:39:56.855796+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:40:26.933616+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 9 started.

- 2026-12-04T21:40:28.730467+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:40:28.761212+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 9 started.

- 2026-12-04T21:40:30.457692+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:00.528970+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:02.222044+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:02.251446+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:03.944503+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:03.975966+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:05.718808+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:05.748027+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:07.441685+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:07.472170+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:09.519112+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:41:09.551144+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 9 started.

- 2026-12-04T21:41:11.245117+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:42:41.557552+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 7 started.

- 2026-12-04T21:42:43.253516+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:44:43.567987+00:00 — P3 upload P3-N-short20-s2 attempt 7 started.

- 2026-12-04T21:44:45.265508+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:46:15.433284+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 7 started.

- 2026-12-04T21:46:17.132855+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:47:17.235396+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 7 started.

- 2026-12-04T21:47:18.933456+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:48:49.166408+00:00 — P3 upload P3-N-short20-s3 attempt 7 started.

- 2026-12-04T21:48:50.860280+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:48:50.891360+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 7 started.

- 2026-12-04T21:48:52.585358+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:49:22.778346+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 5 started.

- 2026-12-04T21:49:24.527029+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:49:54.607440+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 7 started.

- 2026-12-04T21:49:56.354285+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:51:26.682778+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 8 started.

- 2026-12-04T21:51:28.427091+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:51:28.572465+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 6 started.

- 2026-12-04T21:51:30.318544+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:54:30.685913+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 4 started.

- 2026-12-04T21:54:32.434236+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:55:32.648908+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 5 started.

- 2026-12-04T21:55:34.347391+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:01:35.020083+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 9 started.

- 2026-12-04T22:01:36.863459+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:03:07.109416+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 9 started.

- 2026-12-04T22:03:08.856903+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:05:09.260567+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 8 started.

- 2026-12-04T22:05:10.956269+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:05:11.171083+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 8 started.

- 2026-12-04T22:05:12.868215+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:05:13.013610+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 6 started.

- 2026-12-04T22:05:14.709639+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:09:45.262219+00:00 — P3 upload P3-N-short20-s1 attempt 8 started.

- 2026-12-04T22:09:46.961603+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:10:17.109076+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 5 started.

- 2026-12-04T22:10:18.858236+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:10:48.934325+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 10 started.

- 2026-12-04T22:10:50.631108+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:10:50.659042+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 10 started.

- 2026-12-04T22:10:52.354519+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:22.431040+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:24.229581+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:24.260967+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:25.904489+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:25.934010+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:27.630912+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:27.661288+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:29.354223+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:29.385516+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:31.130221+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:11:31.162524+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 10 started.

- 2026-12-04T22:11:32.907119+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:13:03.282226+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 8 started.

- 2026-12-04T22:13:04.980183+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:15:05.284163+00:00 — P3 upload P3-N-short20-s2 attempt 8 started.

- 2026-12-04T22:15:07.030008+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:16:37.206957+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 8 started.

- 2026-12-04T22:16:38.898986+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:17:39.022366+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 8 started.

- 2026-12-04T22:17:40.718733+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:19:10.958549+00:00 — P3 upload P3-N-short20-s3 attempt 8 started.

- 2026-12-04T22:19:12.707900+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:19:12.740225+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 8 started.

- 2026-12-04T22:19:14.486228+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:19:44.640824+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 6 started.

- 2026-12-04T22:19:46.336933+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:20:16.414221+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 8 started.

- 2026-12-04T22:20:18.110831+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:21:48.409226+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 9 started.

- 2026-12-04T22:21:50.157877+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:21:50.303600+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 7 started.

- 2026-12-04T22:21:51.998346+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:24:52.366104+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 5 started.

- 2026-12-04T22:24:54.066739+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:25:54.289256+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 6 started.

- 2026-12-04T22:25:56.035738+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:31:56.755058+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 10 started.

- 2026-12-04T22:31:58.506876+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:33:28.794756+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 10 started.

- 2026-12-04T22:33:30.540083+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:35:30.976995+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 9 started.

- 2026-12-04T22:35:32.678865+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:35:32.935378+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 9 started.

- 2026-12-04T22:35:34.631653+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:35:34.770396+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 7 started.

- 2026-12-04T22:35:36.466177+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:40:07.021156+00:00 — P3 upload P3-N-short20-s1 attempt 9 started.

- 2026-12-04T22:40:08.768898+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:40:38.913068+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 6 started.

- 2026-12-04T22:40:40.661581+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:10.743759+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:12.443932+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:12.475620+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:14.176236+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:44.247029+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:45.943664+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:45.975323+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:47.618398+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:47.647197+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:49.392356+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:49.424189+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:51.119765+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:51.151104+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:52.848157+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:41:52.869252+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 11 started.

- 2026-12-04T22:41:54.564249+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:43:24.921445+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 9 started.

- 2026-12-04T22:43:26.722182+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:45:27.016573+00:00 — P3 upload P3-N-short20-s2 attempt 9 started.

- 2026-12-04T22:45:28.666440+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:46:58.824489+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 9 started.

- 2026-12-04T22:47:00.473523+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:48:00.593472+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 9 started.

- 2026-12-04T22:48:02.291696+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:49:32.569932+00:00 — P3 upload P3-N-short20-s3 attempt 9 started.

- 2026-12-04T22:49:34.320715+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:49:34.354053+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 9 started.

- 2026-12-04T22:49:36.046725+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:50:06.230544+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 7 started.

- 2026-12-04T22:50:07.878923+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:50:37.955116+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 9 started.

- 2026-12-04T22:50:39.652483+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:52:09.951418+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 10 started.

- 2026-12-04T22:52:11.650622+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:52:11.793817+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 8 started.

- 2026-12-04T22:52:13.490606+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:55:13.871695+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 6 started.

- 2026-12-04T22:55:15.571453+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:56:15.802674+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 7 started.

- 2026-12-04T22:56:17.450726+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:02:18.119626+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 11 started.

- 2026-12-04T23:02:19.814915+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:03:50.091821+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 11 started.

- 2026-12-04T23:03:51.783676+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:05:52.167896+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 10 started.

- 2026-12-04T23:05:53.868099+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:05:54.080378+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 10 started.

- 2026-12-04T23:05:55.825267+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:05:55.959302+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 8 started.

- 2026-12-04T23:05:57.654359+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:10:28.196603+00:00 — P3 upload P3-N-short20-s1 attempt 10 started.

- 2026-12-04T23:10:29.896698+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:11:00.046489+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 7 started.

- 2026-12-04T23:11:01.696188+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:11:31.781408+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 12 started.

- 2026-12-04T23:11:33.630278+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:11:33.662911+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 12 started.

- 2026-12-04T23:11:35.408503+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:05.485828+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:07.182771+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:07.215215+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:08.912026+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:08.947041+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:10.645144+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:10.678508+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:12.328076+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:12.360789+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:14.107676+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:12:14.141043+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 12 started.

- 2026-12-04T23:12:15.935576+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:13:46.276555+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 10 started.

- 2026-12-04T23:13:47.926681+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:15:48.226857+00:00 — P3 upload P3-N-short20-s2 attempt 10 started.

- 2026-12-04T23:15:49.922273+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:15:50.919705+00:00 — TRAIN finished P3-R-a005-qcb-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T23:15:51.078931+00:00 — Launching TRAIN P3-R-a010-control-s1 attempt=1 GPU=3.

- 2026-12-04T23:16:20.372283+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 1 started.

- 2026-12-04T23:16:22.021698+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:17:22.152328+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 10 started.

- 2026-12-04T23:17:23.802294+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:18:23.923201+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 10 started.

- 2026-12-04T23:18:25.622260+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:19:55.909953+00:00 — P3 upload P3-N-short20-s3 attempt 10 started.

- 2026-12-04T23:19:57.609905+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:19:57.644405+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 10 started.

- 2026-12-04T23:19:59.291934+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:20:12.307291+00:00 — TRAIN finished P3-T-blended-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T23:20:13.925379+00:00 — Launching TRAIN P3-T-sig-s1 attempt=1 GPU=1.

- 2026-12-04T23:20:29.732615+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 8 started.

- 2026-12-04T23:20:31.427807+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:20:31.526691+00:00 — P3 upload P3-T-blended-s1 attempt 1 started.

- 2026-12-04T23:20:33.172468+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:21:03.255651+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 10 started.

- 2026-12-04T23:21:05.104469+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:22:35.395463+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 11 started.

- 2026-12-04T23:22:37.044628+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:22:37.166796+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 9 started.

- 2026-12-04T23:22:38.862425+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:23:32.333076+00:00 — TRAIN finished P3-R-a005-control-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T23:23:34.314638+00:00 — Launching TRAIN P3-R-a010-qcb-s2 attempt=1 GPU=1.

- 2026-12-04T23:23:39.358723+00:00 — P3 upload P3-R-a005-control-s1 attempt 1 started.

- 2026-12-04T23:23:41.056342+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:25:41.328615+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 7 started.

- 2026-12-04T23:25:42.978910+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:26:43.224051+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 8 started.

- 2026-12-04T23:26:44.871841+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:32:45.541376+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 12 started.

- 2026-12-04T23:32:47.236575+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:34:17.515931+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 12 started.

- 2026-12-04T23:34:19.211620+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:36:19.591077+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 11 started.

- 2026-12-04T23:36:21.238330+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:36:21.431526+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 11 started.

- 2026-12-04T23:36:23.076863+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:36:23.184269+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 9 started.

- 2026-12-04T23:36:24.880313+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:40:55.404776+00:00 — P3 upload P3-N-short20-s1 attempt 11 started.

- 2026-12-04T23:40:57.251373+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:41:27.397831+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 8 started.

- 2026-12-04T23:41:29.044532+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:41:59.115395+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:01.215744+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:01.246936+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:02.945061+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:33.022687+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:34.720281+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:34.752468+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:36.397384+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:36.430372+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:38.127183+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:38.157758+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:39.848337+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:39.881290+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:41.626616+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:42:41.658360+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 13 started.

- 2026-12-04T23:42:43.506751+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:44:13.880154+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 11 started.

- 2026-12-04T23:44:15.581047+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:46:15.882118+00:00 — P3 upload P3-N-short20-s2 attempt 11 started.

- 2026-12-04T23:46:17.528151+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:46:47.671359+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 2 started.

- 2026-12-04T23:46:49.371437+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:47:49.499636+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 11 started.

- 2026-12-04T23:47:51.203889+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:48:51.331708+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 11 started.

- 2026-12-04T23:48:53.032397+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:50:23.287898+00:00 — P3 upload P3-N-short20-s3 attempt 11 started.

- 2026-12-04T23:50:24.986856+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:50:25.019648+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 11 started.

- 2026-12-04T23:50:26.715831+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:50:56.861595+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 9 started.

- 2026-12-04T23:50:58.560434+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:50:58.666118+00:00 — P3 upload P3-T-blended-s1 attempt 2 started.

- 2026-12-04T23:51:00.362387+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:51:30.449465+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 11 started.

- 2026-12-04T23:51:32.102236+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:53:02.401438+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 12 started.

- 2026-12-04T23:53:04.099945+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:53:04.223178+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 10 started.

- 2026-12-04T23:53:05.918914+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:54:06.110505+00:00 — P3 upload P3-R-a005-control-s1 attempt 2 started.

- 2026-12-04T23:54:07.860826+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:54:26.125428+00:00 — TRAIN finished P3-R-a005-qcb-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T23:54:27.339007+00:00 — Launching TRAIN P3-R-a005-qcb-s3 attempt=1 GPU=0.

- 2026-12-04T23:54:38.253493+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 1 started.

- 2026-12-04T23:54:40.105236+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:55:35.314379+00:00 — TRAIN finished P3-T-blended-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-04T23:55:36.139617+00:00 — Launching TRAIN P3-T-sig-s2 attempt=1 GPU=3.

- 2026-12-04T23:55:40.587696+00:00 — P3 upload P3-T-blended-s2 attempt 1 started.

- 2026-12-04T23:55:42.283574+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:56:12.433688+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 8 started.

- 2026-12-04T23:56:14.235194+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:57:14.451977+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 9 started.

- 2026-12-04T23:57:16.150922+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:03:16.830603+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 13 started.

- 2026-12-05T00:03:18.581050+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:04:48.846483+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 13 started.

- 2026-12-05T00:04:50.744103+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:06:51.135426+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 12 started.

- 2026-12-05T00:06:52.831739+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:06:53.028209+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 12 started.

- 2026-12-05T00:06:54.727644+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:06:54.843647+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 10 started.

- 2026-12-05T00:06:56.540740+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:11:27.081215+00:00 — P3 upload P3-N-short20-s1 attempt 12 started.

- 2026-12-05T00:11:28.784352+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:11:58.937371+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 9 started.

- 2026-12-05T00:12:00.637128+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:12:30.720354+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 14 started.

- 2026-12-05T00:12:32.416906+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:12:32.448546+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 14 started.

- 2026-12-05T00:12:34.096229+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:04.177262+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:05.878884+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:05.906809+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:07.752196+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:07.782937+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:09.528624+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:09.560106+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:11.309294+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:11.343922+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:13.042076+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:13.076202+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 14 started.

- 2026-12-05T00:13:14.771518+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:13:43.815217+00:00 — TRAIN finished P3-T-blended-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T00:13:45.211351+00:00 — P3 upload P3-T-blended-s3 attempt 1 started.

- 2026-12-05T00:13:45.244228+00:00 — Launching TRAIN P3-T-wanet-s1 attempt=1 GPU=2.

- 2026-12-05T00:13:46.863912+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:14:17.132177+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 12 started.

- 2026-12-05T00:14:18.779797+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:16:19.129862+00:00 — P3 upload P3-N-short20-s2 attempt 12 started.

- 2026-12-05T00:16:20.833081+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:16:50.974727+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 3 started.

- 2026-12-05T00:16:52.615871+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:17:52.745808+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 12 started.

- 2026-12-05T00:17:54.447560+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:18:54.575834+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 12 started.

- 2026-12-05T00:18:56.272614+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:20:26.515415+00:00 — P3 upload P3-N-short20-s3 attempt 12 started.

- 2026-12-05T00:20:28.213230+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:20:28.243392+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 12 started.

- 2026-12-05T00:20:29.942452+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:21:00.111914+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 10 started.

- 2026-12-05T00:21:02.009863+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:21:02.115134+00:00 — P3 upload P3-T-blended-s1 attempt 3 started.

- 2026-12-05T00:21:03.863963+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:21:33.945635+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 12 started.

- 2026-12-05T00:21:35.597594+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:23:05.918278+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 13 started.

- 2026-12-05T00:23:07.870518+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:23:07.998265+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 11 started.

- 2026-12-05T00:23:09.694728+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:24:10.183256+00:00 — P3 upload P3-R-a005-control-s1 attempt 3 started.

- 2026-12-05T00:24:11.881713+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:24:11.990427+00:00 — P3 upload P3-R-a005-control-s2 attempt 1 started.

- 2026-12-05T00:24:13.739725+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:24:18.984196+00:00 — TRAIN finished P3-R-a005-control-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T00:24:19.401504+00:00 — Launching TRAIN P3-R-a005-control-s3 attempt=1 GPU=2.

- 2026-12-05T00:24:43.892171+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 2 started.

- 2026-12-05T00:24:45.586889+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:25:45.779169+00:00 — P3 upload P3-T-blended-s2 attempt 2 started.

- 2026-12-05T00:25:47.421594+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:26:17.564193+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 9 started.

- 2026-12-05T00:26:19.265082+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:27:19.487198+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 10 started.

- 2026-12-05T00:27:21.186363+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:33:21.858917+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 14 started.

- 2026-12-05T00:33:23.558801+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:34:53.802582+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 14 started.

- 2026-12-05T00:34:55.605421+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:36:55.987145+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 13 started.

- 2026-12-05T00:36:57.679306+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:36:57.880620+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 13 started.

- 2026-12-05T00:36:59.528178+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:36:59.649089+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 11 started.

- 2026-12-05T00:37:01.294902+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:41:31.849147+00:00 — P3 upload P3-N-short20-s1 attempt 13 started.

- 2026-12-05T00:41:33.498792+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:42:03.657138+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 10 started.

- 2026-12-05T00:42:05.359658+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:42:35.445665+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 15 started.

- 2026-12-05T00:42:37.144680+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:42:37.174615+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 15 started.

- 2026-12-05T00:42:38.873623+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:08.948537+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:10.599679+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:10.633784+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:12.278792+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:12.308557+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:14.054645+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:14.085152+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:15.784433+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:15.816878+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:17.660825+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:17.695808+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 15 started.

- 2026-12-05T00:43:19.394935+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:43:49.546378+00:00 — P3 upload P3-T-blended-s3 attempt 2 started.

- 2026-12-05T00:43:51.246722+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:44:21.527226+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 13 started.

- 2026-12-05T00:44:23.274720+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:46:23.590431+00:00 — P3 upload P3-N-short20-s2 attempt 13 started.

- 2026-12-05T00:46:25.339378+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:46:55.491723+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 4 started.

- 2026-12-05T00:46:57.190609+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:47:56.102190+00:00 — TRAIN finished P3-R-a010-qcb-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T00:47:57.690913+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 1 started.

- 2026-12-05T00:47:57.810152+00:00 — Launching TRAIN P3-R-a005-qcb-s4 attempt=1 GPU=0.

- 2026-12-05T00:47:59.343212+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:47:59.374295+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 13 started.

- 2026-12-05T00:48:01.072243+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:49:01.191218+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 13 started.

- 2026-12-05T00:49:02.891896+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:50:33.157806+00:00 — P3 upload P3-N-short20-s3 attempt 13 started.

- 2026-12-05T00:50:35.008579+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:50:35.048865+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 13 started.

- 2026-12-05T00:50:36.748840+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:51:06.911398+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 11 started.

- 2026-12-05T00:51:08.563551+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:51:08.670035+00:00 — P3 upload P3-T-blended-s1 attempt 4 started.

- 2026-12-05T00:51:10.365369+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:51:40.453708+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 13 started.

- 2026-12-05T00:51:42.153039+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:53:12.472798+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 14 started.

- 2026-12-05T00:53:14.173920+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:53:14.319720+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 12 started.

- 2026-12-05T00:53:15.965341+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:54:16.170266+00:00 — P3 upload P3-R-a005-control-s1 attempt 4 started.

- 2026-12-05T00:54:17.823104+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:54:17.932285+00:00 — P3 upload P3-R-a005-control-s2 attempt 2 started.

- 2026-12-05T00:54:19.633409+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:54:49.784404+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 3 started.

- 2026-12-05T00:54:51.484549+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:55:51.674708+00:00 — P3 upload P3-T-blended-s2 attempt 3 started.

- 2026-12-05T00:55:53.328137+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:56:23.475023+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 10 started.

- 2026-12-05T00:56:25.178886+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:57:25.394393+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 11 started.

- 2026-12-05T00:57:27.099386+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:03:27.837236+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 15 started.

- 2026-12-05T01:03:29.588873+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:04:59.852965+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 15 started.

- 2026-12-05T01:05:01.701372+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:07:02.098545+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 14 started.

- 2026-12-05T01:07:03.800485+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:07:04.040465+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 14 started.

- 2026-12-05T01:07:05.737411+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:07:05.847022+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 12 started.

- 2026-12-05T01:07:07.696018+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:11:38.284168+00:00 — P3 upload P3-N-short20-s1 attempt 14 started.

- 2026-12-05T01:11:39.988195+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:12:10.137881+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 11 started.

- 2026-12-05T01:12:11.837567+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:12:41.922172+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 16 started.

- 2026-12-05T01:12:43.619792+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:12:43.651899+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 16 started.

- 2026-12-05T01:12:45.398931+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:15.486178+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:17.136386+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:17.175264+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:18.877106+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:18.911381+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:20.611521+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:20.647666+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:22.339454+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:22.374321+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:24.073748+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:24.110724+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 16 started.

- 2026-12-05T01:13:25.760466+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:13:55.910648+00:00 — P3 upload P3-T-blended-s3 attempt 3 started.

- 2026-12-05T01:13:57.611352+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:14:27.859883+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 14 started.

- 2026-12-05T01:14:29.562374+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:16:29.892289+00:00 — P3 upload P3-N-short20-s2 attempt 14 started.

- 2026-12-05T01:16:31.592610+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:17:01.742820+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 5 started.

- 2026-12-05T01:17:03.440654+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:18:03.624339+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 2 started.

- 2026-12-05T01:18:05.322488+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:18:05.359335+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 14 started.

- 2026-12-05T01:18:07.061674+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:19:07.198235+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 14 started.

- 2026-12-05T01:19:08.897051+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:20:39.152134+00:00 — P3 upload P3-N-short20-s3 attempt 14 started.

- 2026-12-05T01:20:40.854531+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:20:40.887400+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 14 started.

- 2026-12-05T01:20:42.586611+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:21:12.756957+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 12 started.

- 2026-12-05T01:21:14.458459+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:21:14.566517+00:00 — P3 upload P3-T-blended-s1 attempt 5 started.

- 2026-12-05T01:21:16.266145+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:21:46.350873+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 14 started.

- 2026-12-05T01:21:48.003488+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:23:18.309269+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 15 started.

- 2026-12-05T01:23:20.011687+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:23:20.145809+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 13 started.

- 2026-12-05T01:23:21.796793+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:24:21.993782+00:00 — P3 upload P3-R-a005-control-s1 attempt 5 started.

- 2026-12-05T01:24:23.636959+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:24:23.740785+00:00 — P3 upload P3-R-a005-control-s2 attempt 3 started.

- 2026-12-05T01:24:25.439739+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:24:55.583217+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 4 started.

- 2026-12-05T01:24:57.387056+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:25:57.586961+00:00 — P3 upload P3-T-blended-s2 attempt 4 started.

- 2026-12-05T01:25:59.238241+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:26:29.395971+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 11 started.

- 2026-12-05T01:26:31.092602+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:27:31.332605+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 12 started.

- 2026-12-05T01:27:33.083707+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:33:33.758436+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 16 started.

- 2026-12-05T01:33:35.509474+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:35:05.793053+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 16 started.

- 2026-12-05T01:35:07.496603+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:37:07.911991+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 15 started.

- 2026-12-05T01:37:09.613622+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:37:09.830685+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 15 started.

- 2026-12-05T01:37:11.526132+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:37:11.655926+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 13 started.

- 2026-12-05T01:37:13.403693+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:41:44.004628+00:00 — P3 upload P3-N-short20-s1 attempt 15 started.

- 2026-12-05T01:41:46.156287+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:42:16.309739+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 12 started.

- 2026-12-05T01:42:18.014199+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:42:48.105365+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 17 started.

- 2026-12-05T01:42:49.858796+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:42:49.894596+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 17 started.

- 2026-12-05T01:42:51.796920+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:21.865784+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:23.567107+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:23.598086+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:25.295711+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:25.330789+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:27.179843+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:27.208686+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:28.904768+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:28.937095+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:30.630518+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:43:30.664866+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 17 started.

- 2026-12-05T01:43:32.310842+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:44:02.466202+00:00 — P3 upload P3-T-blended-s3 attempt 4 started.

- 2026-12-05T01:44:04.162830+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:44:34.428421+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 15 started.

- 2026-12-05T01:44:36.128690+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:46:36.416854+00:00 — P3 upload P3-N-short20-s2 attempt 15 started.

- 2026-12-05T01:46:38.167478+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:47:08.318003+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 6 started.

- 2026-12-05T01:47:10.017998+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:48:10.209410+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 3 started.

- 2026-12-05T01:48:11.910807+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:48:11.946958+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 15 started.

- 2026-12-05T01:48:13.642999+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:49:13.775261+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 15 started.

- 2026-12-05T01:49:15.475797+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:50:45.756710+00:00 — P3 upload P3-N-short20-s3 attempt 15 started.

- 2026-12-05T01:50:47.410045+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:50:47.447285+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 15 started.

- 2026-12-05T01:50:49.147046+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:51:19.312723+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 13 started.

- 2026-12-05T01:51:21.012875+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:51:21.125397+00:00 — P3 upload P3-T-blended-s1 attempt 6 started.

- 2026-12-05T01:51:22.972279+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:51:53.054560+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 15 started.

- 2026-12-05T01:51:54.755677+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:53:25.104565+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 16 started.

- 2026-12-05T01:53:26.750162+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:53:26.897317+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 14 started.

- 2026-12-05T01:53:28.592782+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:54:28.803749+00:00 — P3 upload P3-R-a005-control-s1 attempt 6 started.

- 2026-12-05T01:54:30.456160+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:54:30.565481+00:00 — P3 upload P3-R-a005-control-s2 attempt 4 started.

- 2026-12-05T01:54:32.264576+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:55:02.410292+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 5 started.

- 2026-12-05T01:55:04.112848+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:56:04.317236+00:00 — P3 upload P3-T-blended-s2 attempt 5 started.

- 2026-12-05T01:56:05.969407+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:56:36.123717+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 12 started.

- 2026-12-05T01:56:37.824909+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:57:38.084727+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 13 started.

- 2026-12-05T01:57:39.784605+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:03:40.512661+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 17 started.

- 2026-12-05T02:03:42.212497+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:05:12.443365+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 17 started.

- 2026-12-05T02:05:14.138691+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:07:14.572744+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 16 started.

- 2026-12-05T02:07:16.325695+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:07:16.529609+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 16 started.

- 2026-12-05T02:07:18.231079+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:07:18.382606+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 14 started.

- 2026-12-05T02:07:20.112286+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:11:50.669607+00:00 — P3 upload P3-N-short20-s1 attempt 16 started.

- 2026-12-05T02:11:52.424350+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:12:22.576599+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 13 started.

- 2026-12-05T02:12:24.283325+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:12:54.378292+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 18 started.

- 2026-12-05T02:12:56.132584+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:12:56.166424+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 18 started.

- 2026-12-05T02:12:57.865119+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:27.953584+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:29.658288+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:29.687769+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:31.389711+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:31.420975+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:33.123103+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:33.163018+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:34.866114+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:34.903274+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:36.556230+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:13:36.589710+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 18 started.

- 2026-12-05T02:13:38.285386+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:14:08.432516+00:00 — P3 upload P3-T-blended-s3 attempt 5 started.

- 2026-12-05T02:14:10.082277+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:14:40.375486+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 16 started.

- 2026-12-05T02:14:42.077883+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:16:42.429351+00:00 — P3 upload P3-N-short20-s2 attempt 16 started.

- 2026-12-05T02:16:44.127770+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:17:14.279013+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 7 started.

- 2026-12-05T02:17:15.980819+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:18:16.198086+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 4 started.

- 2026-12-05T02:18:17.953151+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:18:17.991326+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 16 started.

- 2026-12-05T02:18:19.642300+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:19:19.783346+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 16 started.

- 2026-12-05T02:19:21.438080+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:20:51.704146+00:00 — P3 upload P3-N-short20-s3 attempt 16 started.

- 2026-12-05T02:20:53.608136+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:20:53.646712+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 16 started.

- 2026-12-05T02:20:55.350453+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:21:25.542184+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 14 started.

- 2026-12-05T02:21:27.392004+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:21:27.494257+00:00 — P3 upload P3-T-blended-s1 attempt 7 started.

- 2026-12-05T02:21:29.193015+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:21:59.279546+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 16 started.

- 2026-12-05T02:22:01.031682+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:23:31.347260+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 17 started.

- 2026-12-05T02:23:33.048645+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:23:33.192470+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 15 started.

- 2026-12-05T02:23:34.846587+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:24:35.044388+00:00 — P3 upload P3-R-a005-control-s1 attempt 7 started.

- 2026-12-05T02:24:36.744500+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:24:36.853291+00:00 — P3 upload P3-R-a005-control-s2 attempt 5 started.

- 2026-12-05T02:24:38.503537+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:25:08.645079+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 6 started.

- 2026-12-05T02:25:10.295950+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:26:10.504710+00:00 — P3 upload P3-T-blended-s2 attempt 6 started.

- 2026-12-05T02:26:12.207912+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:26:42.368320+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 13 started.

- 2026-12-05T02:26:44.120050+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:27:44.354253+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 14 started.

- 2026-12-05T02:27:46.058998+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:33:46.803657+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 18 started.

- 2026-12-05T02:33:48.706957+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:35:19.010709+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 18 started.

- 2026-12-05T02:35:20.714597+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:37:21.111075+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 17 started.

- 2026-12-05T02:37:22.865135+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:37:23.071524+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 17 started.

- 2026-12-05T02:37:24.822259+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:37:24.937250+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 15 started.

- 2026-12-05T02:37:26.686889+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:41:57.291714+00:00 — P3 upload P3-N-short20-s1 attempt 17 started.

- 2026-12-05T02:41:58.994920+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:42:29.149164+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 14 started.

- 2026-12-05T02:42:30.851909+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:00.939526+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:02.644318+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:02.681536+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:04.436167+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:34.522683+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:36.230417+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:36.268216+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:37.968478+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:38.005471+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:39.655279+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:39.686913+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:41.387546+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:41.423243+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:43.071596+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:43:43.102013+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 19 started.

- 2026-12-05T02:43:44.747572+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:44:14.897333+00:00 — P3 upload P3-T-blended-s3 attempt 6 started.

- 2026-12-05T02:44:16.600354+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:44:46.843451+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 17 started.

- 2026-12-05T02:44:48.495941+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:46:48.789584+00:00 — P3 upload P3-N-short20-s2 attempt 17 started.

- 2026-12-05T02:46:50.492304+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:47:20.643860+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 8 started.

- 2026-12-05T02:47:22.395280+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:48:22.601851+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 5 started.

- 2026-12-05T02:48:24.304358+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:48:24.343332+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 17 started.

- 2026-12-05T02:48:25.991821+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:49:26.131039+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 17 started.

- 2026-12-05T02:49:27.838364+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:50:58.135538+00:00 — P3 upload P3-N-short20-s3 attempt 17 started.

- 2026-12-05T02:51:00.040170+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:51:00.076059+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 17 started.

- 2026-12-05T02:51:01.823635+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:51:32.000433+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 15 started.

- 2026-12-05T02:51:33.696990+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:51:33.805559+00:00 — P3 upload P3-T-blended-s1 attempt 8 started.

- 2026-12-05T02:51:35.506926+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:52:05.599131+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 17 started.

- 2026-12-05T02:52:07.252367+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:53:37.579338+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 18 started.

- 2026-12-05T02:53:39.282076+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:53:39.401753+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 16 started.

- 2026-12-05T02:53:41.102854+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:54:41.305801+00:00 — P3 upload P3-R-a005-control-s1 attempt 8 started.

- 2026-12-05T02:54:43.011123+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:54:43.124101+00:00 — P3 upload P3-R-a005-control-s2 attempt 6 started.

- 2026-12-05T02:54:44.827288+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:55:14.977025+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 7 started.

- 2026-12-05T02:55:16.628315+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:56:16.835278+00:00 — P3 upload P3-T-blended-s2 attempt 7 started.

- 2026-12-05T02:56:18.540228+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:56:48.683995+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 14 started.

- 2026-12-05T02:56:50.388823+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:57:50.614406+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 15 started.

- 2026-12-05T02:57:52.319547+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:03:53.039803+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 19 started.

- 2026-12-05T03:03:54.791103+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:05:25.060548+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 19 started.

- 2026-12-05T03:05:26.814748+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:07:27.262757+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 18 started.

- 2026-12-05T03:07:28.915597+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:07:29.118264+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 18 started.

- 2026-12-05T03:07:30.820653+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:07:30.976339+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 16 started.

- 2026-12-05T03:07:32.721509+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:12:03.293276+00:00 — P3 upload P3-N-short20-s1 attempt 18 started.

- 2026-12-05T03:12:04.996095+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:12:35.150564+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 15 started.

- 2026-12-05T03:12:36.854162+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:06.938776+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:08.642565+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:08.675496+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:10.374885+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:40.438916+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:42.190894+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:42.226577+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:43.876152+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:43.904682+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:45.603055+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:45.640081+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:47.334047+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:47.368711+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:49.066873+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:13:49.104494+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 20 started.

- 2026-12-05T03:13:50.805624+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:14:20.961020+00:00 — P3 upload P3-T-blended-s3 attempt 7 started.

- 2026-12-05T03:14:22.664928+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:14:52.972489+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 18 started.

- 2026-12-05T03:14:54.626805+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:16:54.971169+00:00 — P3 upload P3-N-short20-s2 attempt 18 started.

- 2026-12-05T03:16:56.676468+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:17:26.833233+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 9 started.

- 2026-12-05T03:17:28.532878+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:18:28.745518+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 6 started.

- 2026-12-05T03:18:30.501865+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:18:30.544213+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 18 started.

- 2026-12-05T03:18:32.249043+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:19:32.375914+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 18 started.

- 2026-12-05T03:19:34.078733+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:21:04.374992+00:00 — P3 upload P3-N-short20-s3 attempt 18 started.

- 2026-12-05T03:21:06.026585+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:21:06.065639+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 18 started.

- 2026-12-05T03:21:07.917530+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:21:38.107699+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 16 started.

- 2026-12-05T03:21:39.958604+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:21:40.060836+00:00 — P3 upload P3-T-blended-s1 attempt 9 started.

- 2026-12-05T03:21:41.811847+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:22:11.897475+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 18 started.

- 2026-12-05T03:22:13.549602+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:23:43.894592+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 19 started.

- 2026-12-05T03:23:45.597914+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:23:45.747544+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 17 started.

- 2026-12-05T03:23:47.449686+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:24:47.646293+00:00 — P3 upload P3-R-a005-control-s1 attempt 9 started.

- 2026-12-05T03:24:49.295603+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:24:49.403874+00:00 — P3 upload P3-R-a005-control-s2 attempt 7 started.

- 2026-12-05T03:24:51.107966+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:24:53.320639+00:00 — TRAIN finished P3-T-sig-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T03:24:55.272659+00:00 — Launching TRAIN P3-T-wanet-s2 attempt=1 GPU=1.

- 2026-12-05T03:25:21.541508+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 8 started.

- 2026-12-05T03:25:23.392303+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:25:23.506925+00:00 — P3 upload P3-T-sig-s1 attempt 1 started.

- 2026-12-05T03:25:25.203760+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:26:25.410417+00:00 — P3 upload P3-T-blended-s2 attempt 8 started.

- 2026-12-05T03:26:27.117019+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:26:57.273161+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 15 started.

- 2026-12-05T03:26:58.924059+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:27:59.173257+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 16 started.

- 2026-12-05T03:28:00.928088+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:34:01.636215+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 20 started.

- 2026-12-05T03:34:03.289706+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:35:33.604478+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 20 started.

- 2026-12-05T03:35:35.356135+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:37:35.766212+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 19 started.

- 2026-12-05T03:37:37.423070+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:37:37.647226+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 19 started.

- 2026-12-05T03:37:39.348174+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:37:39.501508+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 17 started.

- 2026-12-05T03:37:41.204619+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:42:11.776553+00:00 — P3 upload P3-N-short20-s1 attempt 19 started.

- 2026-12-05T03:42:13.474429+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:42:43.630762+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 16 started.

- 2026-12-05T03:42:45.329322+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:15.424771+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:17.177699+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:17.216292+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:18.915750+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:49.001737+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:50.703772+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:50.740273+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:52.438189+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:52.471206+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:54.371786+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:54.409409+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:56.112475+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:56.150931+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:57.804525+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:43:57.838996+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 21 started.

- 2026-12-05T03:43:59.490249+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:44:29.643039+00:00 — P3 upload P3-T-blended-s3 attempt 8 started.

- 2026-12-05T03:44:31.338048+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:45:01.643119+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 19 started.

- 2026-12-05T03:45:03.298738+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:46:31.986040+00:00 — TRAIN finished P3-R-a010-control-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T03:46:32.725755+00:00 — Launching TRAIN P3-R-a005-control-s4 attempt=1 GPU=3.

- 2026-12-05T03:46:33.938204+00:00 — P3 upload P3-R-a010-control-s1 attempt 1 started.

- 2026-12-05T03:46:35.644545+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:47:05.833576+00:00 — P3 upload P3-N-short20-s2 attempt 19 started.

- 2026-12-05T03:47:07.535079+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:47:37.694744+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 10 started.

- 2026-12-05T03:47:39.400356+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:48:39.616523+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 7 started.

- 2026-12-05T03:48:41.324090+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:48:41.364390+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 19 started.

- 2026-12-05T03:48:43.066825+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:49:43.204600+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 19 started.

- 2026-12-05T03:49:44.904601+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:51:15.200237+00:00 — P3 upload P3-N-short20-s3 attempt 19 started.

- 2026-12-05T03:51:16.904771+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:51:16.945640+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 19 started.

- 2026-12-05T03:51:18.648407+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:51:48.850948+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 17 started.

- 2026-12-05T03:51:50.605590+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:51:50.709281+00:00 — P3 upload P3-T-blended-s1 attempt 10 started.

- 2026-12-05T03:51:52.413279+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:52:22.498869+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 19 started.

- 2026-12-05T03:52:24.204018+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:53:54.510314+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 20 started.

- 2026-12-05T03:53:56.167257+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:53:56.282779+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 18 started.

- 2026-12-05T03:53:57.987887+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:54:58.200568+00:00 — P3 upload P3-R-a005-control-s1 attempt 10 started.

- 2026-12-05T03:54:59.904247+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:55:00.018240+00:00 — P3 upload P3-R-a005-control-s2 attempt 8 started.

- 2026-12-05T03:55:01.723099+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:55:31.882005+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 9 started.

- 2026-12-05T03:55:33.537321+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:55:33.642545+00:00 — P3 upload P3-T-sig-s1 attempt 2 started.

- 2026-12-05T03:55:35.294145+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:56:35.509922+00:00 — P3 upload P3-T-blended-s2 attempt 9 started.

- 2026-12-05T03:56:37.215491+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:57:07.370764+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 16 started.

- 2026-12-05T03:57:09.126777+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:58:09.357942+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 17 started.

- 2026-12-05T03:58:11.009681+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:58:59.938920+00:00 — TRAIN finished P3-R-a010-qcb-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T03:58:59.942359+00:00 — TRAIN finished P3-T-sig-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T03:59:01.768786+00:00 — Launching TRAIN P3-R-a010-control-s2 attempt=1 GPU=1.

- 2026-12-05T03:59:01.805439+00:00 — Launching SMOKE P3-M-iao-mixed-qcb-s1 attempt=1 GPU=3.

- 2026-12-05T03:59:11.857274+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 1 started.

- 2026-12-05T03:59:13.560887+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:59:13.680419+00:00 — P3 upload P3-T-sig-s2 attempt 1 started.

- 2026-12-05T03:59:15.383937+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:00:15.537764+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 1 started.

- 2026-12-05T04:00:17.291906+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:00:18.233378+00:00 — SMOKE finished P3-M-iao-mixed-qcb-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-05T04:00:20.578894+00:00 — Launching SMOKE P3-M-iao-mixed-control-s1 attempt=1 GPU=3.

- 2026-12-05T04:01:26.888637+00:00 — SMOKE finished P3-M-iao-mixed-control-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-05T04:01:28.179572+00:00 — Launching TRAIN P3-M-iao-mixed-qcb-s1 attempt=1 GPU=3.

- 2026-12-05T04:01:47.462290+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 1 started.

- 2026-12-05T04:01:49.164289+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:04:19.531460+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 21 started.

- 2026-12-05T04:04:21.181056+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:05:51.483161+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 21 started.

- 2026-12-05T04:05:53.240232+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:07:53.667583+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 20 started.

- 2026-12-05T04:07:55.371490+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:07:55.629528+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 20 started.

- 2026-12-05T04:07:57.333018+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:07:57.474309+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 18 started.

- 2026-12-05T04:07:59.122389+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:10:54.395523+00:00 — TRAIN finished P3-T-wanet-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-05T04:10:55.957640+00:00 — Launching TRAIN P3-T-wanet-s1 attempt=2 GPU=2.

- 2026-12-05T04:12:29.713954+00:00 — P3 upload P3-N-short20-s1 attempt 20 started.

- 2026-12-05T04:12:31.471756+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:13:01.635604+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 17 started.

- 2026-12-05T04:13:03.340157+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:13:33.432010+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 22 started.

- 2026-12-05T04:13:35.186336+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:13:35.222043+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 22 started.

- 2026-12-05T04:13:36.920595+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:07.010817+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:08.663027+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:08.698540+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:10.399000+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:10.433182+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:12.138722+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:12.181061+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:14.036702+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:14.079036+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:15.933502+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:15.972638+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 22 started.

- 2026-12-05T04:14:17.676866+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:14:47.835745+00:00 — P3 upload P3-T-blended-s3 attempt 9 started.

- 2026-12-05T04:14:49.536905+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:15:19.850498+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 20 started.

- 2026-12-05T04:15:21.604158+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:16:51.854526+00:00 — P3 upload P3-R-a010-control-s1 attempt 2 started.

- 2026-12-05T04:16:53.560448+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:17:23.757484+00:00 — P3 upload P3-N-short20-s2 attempt 20 started.

- 2026-12-05T04:17:25.413684+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:17:55.573089+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 11 started.

- 2026-12-05T04:17:57.430744+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:18:57.643104+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 8 started.

- 2026-12-05T04:18:59.399820+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:18:59.439124+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 20 started.

- 2026-12-05T04:19:01.143435+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:20:01.284623+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 20 started.

- 2026-12-05T04:20:02.938751+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:21:33.220742+00:00 — P3 upload P3-N-short20-s3 attempt 20 started.

- 2026-12-05T04:21:34.924043+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:21:34.968879+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 20 started.

- 2026-12-05T04:21:36.664762+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:22:06.812015+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 18 started.

- 2026-12-05T04:22:08.462844+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:22:08.565223+00:00 — P3 upload P3-T-blended-s1 attempt 11 started.

- 2026-12-05T04:22:10.316437+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:22:38.848685+00:00 — TRAIN finished P3-R-a005-qcb-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T04:22:39.901253+00:00 — Launching TRAIN P3-R-a010-qcb-s3 attempt=1 GPU=0.

- 2026-12-05T04:22:40.748448+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 1 started.

- 2026-12-05T04:22:42.397214+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:22:42.439435+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 20 started.

- 2026-12-05T04:22:44.092388+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:24:14.442245+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 21 started.

- 2026-12-05T04:24:16.098914+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:24:16.241252+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 19 started.

- 2026-12-05T04:24:17.995888+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:25:18.194858+00:00 — P3 upload P3-R-a005-control-s1 attempt 11 started.

- 2026-12-05T04:25:19.903589+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:25:20.009901+00:00 — P3 upload P3-R-a005-control-s2 attempt 9 started.

- 2026-12-05T04:25:21.663373+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:25:51.818844+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 10 started.

- 2026-12-05T04:25:53.518966+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:25:53.633405+00:00 — P3 upload P3-T-sig-s1 attempt 3 started.

- 2026-12-05T04:25:55.333502+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:26:55.539346+00:00 — P3 upload P3-T-blended-s2 attempt 10 started.

- 2026-12-05T04:26:57.244837+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:27:27.406831+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 17 started.

- 2026-12-05T04:27:29.062872+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:28:29.313160+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 18 started.

- 2026-12-05T04:28:31.066464+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:29:31.284919+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 2 started.

- 2026-12-05T04:29:33.136881+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:29:33.245172+00:00 — P3 upload P3-T-sig-s2 attempt 2 started.

- 2026-12-05T04:29:34.948944+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:30:35.097597+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 2 started.

- 2026-12-05T04:30:36.806214+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:32:06.987428+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 2 started.

- 2026-12-05T04:32:08.692547+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:34:39.111572+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 22 started.

- 2026-12-05T04:34:41.014097+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:36:11.286484+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 22 started.

- 2026-12-05T04:36:13.390819+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:38:13.869119+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 21 started.

- 2026-12-05T04:38:15.626173+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:38:15.873881+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 21 started.

- 2026-12-05T04:38:17.577388+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:38:17.697457+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 19 started.

- 2026-12-05T04:38:19.395542+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:42:49.988399+00:00 — P3 upload P3-N-short20-s1 attempt 21 started.

- 2026-12-05T04:42:51.689946+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:43:21.853243+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 18 started.

- 2026-12-05T04:43:23.657527+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:43:53.754379+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 23 started.

- 2026-12-05T04:43:55.504713+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:43:55.542681+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 23 started.

- 2026-12-05T04:43:57.249403+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:27.344189+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:29.047630+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:29.086135+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:30.792156+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:30.830622+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:32.536888+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:32.575978+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:34.430350+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:34.470129+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:36.175630+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:44:36.208709+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 23 started.

- 2026-12-05T04:44:37.914608+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:45:08.070259+00:00 — P3 upload P3-T-blended-s3 attempt 10 started.

- 2026-12-05T04:45:09.725697+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:45:39.984067+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 21 started.

- 2026-12-05T04:45:41.737818+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:47:12.015064+00:00 — P3 upload P3-R-a010-control-s1 attempt 3 started.

- 2026-12-05T04:47:13.717158+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:47:43.919671+00:00 — P3 upload P3-N-short20-s2 attempt 21 started.

- 2026-12-05T04:47:45.628505+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:48:15.782673+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 12 started.

- 2026-12-05T04:48:17.533617+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:49:17.746997+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 9 started.

- 2026-12-05T04:49:19.501191+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:49:19.538692+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 21 started.

- 2026-12-05T04:49:21.190524+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:50:21.332720+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 21 started.

- 2026-12-05T04:50:22.989476+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:51:53.256239+00:00 — P3 upload P3-N-short20-s3 attempt 21 started.

- 2026-12-05T04:51:55.110966+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:51:55.152568+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 21 started.

- 2026-12-05T04:51:56.855699+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:52:27.028643+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 19 started.

- 2026-12-05T04:52:28.734464+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:52:28.843067+00:00 — P3 upload P3-T-blended-s1 attempt 12 started.

- 2026-12-05T04:52:30.499565+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:53:00.663437+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 2 started.

- 2026-12-05T04:53:02.368687+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:53:02.410564+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 21 started.

- 2026-12-05T04:53:04.066447+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:54:34.436701+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 22 started.

- 2026-12-05T04:54:36.193347+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:54:36.327558+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 20 started.

- 2026-12-05T04:54:38.029037+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:55:38.223357+00:00 — P3 upload P3-R-a005-control-s1 attempt 12 started.

- 2026-12-05T04:55:40.028688+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:55:40.140530+00:00 — P3 upload P3-R-a005-control-s2 attempt 10 started.

- 2026-12-05T04:55:41.793831+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:56:11.952670+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 11 started.

- 2026-12-05T04:56:13.653678+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:56:13.766686+00:00 — P3 upload P3-T-sig-s1 attempt 4 started.

- 2026-12-05T04:56:15.571097+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:57:15.763180+00:00 — P3 upload P3-T-blended-s2 attempt 11 started.

- 2026-12-05T04:57:17.468247+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:57:47.632877+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 18 started.

- 2026-12-05T04:57:49.289624+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:58:49.554833+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 19 started.

- 2026-12-05T04:58:51.256728+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:59:51.447032+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 3 started.

- 2026-12-05T04:59:53.203721+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:59:53.314827+00:00 — P3 upload P3-T-sig-s2 attempt 3 started.

- 2026-12-05T04:59:55.018731+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:00:55.152788+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 3 started.

- 2026-12-05T05:00:56.856168+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:02:27.050707+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 3 started.

- 2026-12-05T05:02:28.757361+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:03:19.241494+00:00 — TRAIN finished P3-R-a005-control-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T05:03:21.220957+00:00 — Launching TRAIN P3-R-a010-control-s3 attempt=1 GPU=2.

- 2026-12-05T05:03:29.232593+00:00 — P3 upload P3-R-a005-control-s3 attempt 1 started.

- 2026-12-05T05:03:30.936871+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:05:01.220288+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 23 started.

- 2026-12-05T05:05:02.923366+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:06:33.242214+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 23 started.

- 2026-12-05T05:06:34.948444+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:08:35.408363+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 22 started.

- 2026-12-05T05:08:37.112629+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:08:37.327505+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 22 started.

- 2026-12-05T05:08:39.131018+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:08:39.248882+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 20 started.

- 2026-12-05T05:08:40.902986+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:13:11.536987+00:00 — P3 upload P3-N-short20-s1 attempt 22 started.

- 2026-12-05T05:13:13.245630+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:13:43.411330+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 19 started.

- 2026-12-05T05:13:45.120697+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:09.266386+00:00 — TRAIN finished P3-R-a005-qcb-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T05:14:10.879838+00:00 — Launching TRAIN P3-R-a010-qcb-s4 attempt=1 GPU=0.

- 2026-12-05T05:14:15.552998+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 1 started.

- 2026-12-05T05:14:17.306735+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:17.346183+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:18.997654+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:19.034436+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:20.734348+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:50.830508+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:52.538853+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:52.581054+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:54.286949+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:54.325834+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:56.078594+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:56.122480+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:57.828236+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:57.864661+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 24 started.

- 2026-12-05T05:14:59.518737+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:14:59.559167+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 24 started.

- 2026-12-05T05:15:01.213286+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:15:31.372090+00:00 — P3 upload P3-T-blended-s3 attempt 11 started.

- 2026-12-05T05:15:33.026892+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:16:03.326541+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 22 started.

- 2026-12-05T05:16:05.029779+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:17:35.304652+00:00 — P3 upload P3-R-a010-control-s1 attempt 4 started.

- 2026-12-05T05:17:37.063430+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:18:07.274489+00:00 — P3 upload P3-N-short20-s2 attempt 22 started.

- 2026-12-05T05:18:08.982880+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:18:39.142059+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 13 started.

- 2026-12-05T05:18:40.798033+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:19:41.003410+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 10 started.

- 2026-12-05T05:19:42.707603+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:19:42.750652+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 22 started.

- 2026-12-05T05:19:44.609778+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:20:44.762636+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 22 started.

- 2026-12-05T05:20:46.473219+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:22:16.759898+00:00 — P3 upload P3-N-short20-s3 attempt 22 started.

- 2026-12-05T05:22:18.463433+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:22:18.506868+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 22 started.

- 2026-12-05T05:22:20.211506+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:22:50.404101+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 20 started.

- 2026-12-05T05:22:52.308838+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:22:52.424931+00:00 — P3 upload P3-T-blended-s1 attempt 13 started.

- 2026-12-05T05:22:54.128290+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:23:24.296139+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 3 started.

- 2026-12-05T05:23:25.995758+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:23:26.034545+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 22 started.

- 2026-12-05T05:23:27.741294+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:24:58.060078+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 23 started.

- 2026-12-05T05:25:00.066243+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:25:00.188904+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 21 started.

- 2026-12-05T05:25:01.891047+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:26:02.082622+00:00 — P3 upload P3-R-a005-control-s1 attempt 13 started.

- 2026-12-05T05:26:03.783711+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:26:03.892286+00:00 — P3 upload P3-R-a005-control-s2 attempt 11 started.

- 2026-12-05T05:26:05.595173+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:26:35.756072+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 12 started.

- 2026-12-05T05:26:37.459590+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:26:37.569610+00:00 — P3 upload P3-T-sig-s1 attempt 5 started.

- 2026-12-05T05:26:39.272833+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:27:39.488494+00:00 — P3 upload P3-T-blended-s2 attempt 12 started.

- 2026-12-05T05:27:41.196336+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:28:11.365248+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 19 started.

- 2026-12-05T05:28:13.173398+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:29:13.413105+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 20 started.

- 2026-12-05T05:29:15.117787+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:30:15.342489+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 4 started.

- 2026-12-05T05:30:17.048615+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:30:17.165323+00:00 — P3 upload P3-T-sig-s2 attempt 4 started.

- 2026-12-05T05:30:18.872297+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:31:19.021517+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 4 started.

- 2026-12-05T05:31:20.678701+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:32:50.874562+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 4 started.

- 2026-12-05T05:32:52.584751+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:33:52.797335+00:00 — P3 upload P3-R-a005-control-s3 attempt 2 started.

- 2026-12-05T05:33:54.503278+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:35:24.812843+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 24 started.

- 2026-12-05T05:35:26.516493+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:36:56.830358+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 24 started.

- 2026-12-05T05:36:58.537454+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:38:58.966625+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 23 started.

- 2026-12-05T05:39:00.666754+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:39:00.929304+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 23 started.

- 2026-12-05T05:39:02.579309+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:39:02.730342+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 21 started.

- 2026-12-05T05:39:04.383229+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:43:35.004946+00:00 — P3 upload P3-N-short20-s1 attempt 23 started.

- 2026-12-05T05:43:36.660676+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:44:06.829061+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 20 started.

- 2026-12-05T05:44:08.526497+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:44:38.668749+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 2 started.

- 2026-12-05T05:44:40.378237+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:44:40.421704+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 25 started.

- 2026-12-05T05:44:42.127563+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:44:42.168102+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 25 started.

- 2026-12-05T05:44:43.923463+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:14.014437+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:15.670833+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:15.710549+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:17.466067+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:17.505086+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:19.161871+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:19.204983+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:20.855149+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:20.896229+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:22.552538+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:22.591427+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 25 started.

- 2026-12-05T05:45:24.251873+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:45:54.402364+00:00 — P3 upload P3-T-blended-s3 attempt 12 started.

- 2026-12-05T05:45:56.397420+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:46:26.717481+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 23 started.

- 2026-12-05T05:46:28.467843+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:47:58.732582+00:00 — P3 upload P3-R-a010-control-s1 attempt 5 started.

- 2026-12-05T05:48:00.441778+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:48:30.637428+00:00 — P3 upload P3-N-short20-s2 attempt 23 started.

- 2026-12-05T05:48:32.395201+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:49:02.551187+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 14 started.

- 2026-12-05T05:49:04.251958+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:50:04.463690+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 11 started.

- 2026-12-05T05:50:06.169319+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:50:06.209199+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 23 started.

- 2026-12-05T05:50:08.013772+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:51:08.158157+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 23 started.

- 2026-12-05T05:51:09.866739+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:52:40.177370+00:00 — P3 upload P3-N-short20-s3 attempt 23 started.

- 2026-12-05T05:52:41.884705+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:52:41.926921+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 23 started.

- 2026-12-05T05:52:43.633282+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:53:13.806258+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 21 started.

- 2026-12-05T05:53:15.664015+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:53:15.775321+00:00 — P3 upload P3-T-blended-s1 attempt 14 started.

- 2026-12-05T05:53:17.427062+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:53:47.589935+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 4 started.

- 2026-12-05T05:53:49.246585+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:53:49.294358+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 23 started.

- 2026-12-05T05:53:50.999137+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:55:21.328514+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 24 started.

- 2026-12-05T05:55:23.033710+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:55:23.169774+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 22 started.

- 2026-12-05T05:55:24.877133+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:56:25.097286+00:00 — P3 upload P3-R-a005-control-s1 attempt 14 started.

- 2026-12-05T05:56:26.804512+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:56:26.919628+00:00 — P3 upload P3-R-a005-control-s2 attempt 12 started.

- 2026-12-05T05:56:28.626841+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:56:58.790755+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 13 started.

- 2026-12-05T05:57:00.496394+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:57:00.605443+00:00 — P3 upload P3-T-sig-s1 attempt 6 started.

- 2026-12-05T05:57:02.257304+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:58:02.473476+00:00 — P3 upload P3-T-blended-s2 attempt 13 started.

- 2026-12-05T05:58:04.179338+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:58:34.346670+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 20 started.

- 2026-12-05T05:58:36.001671+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:59:36.263182+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 21 started.

- 2026-12-05T05:59:37.918863+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:00:38.136086+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 5 started.

- 2026-12-05T06:00:39.890291+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:00:39.997856+00:00 — P3 upload P3-T-sig-s2 attempt 5 started.

- 2026-12-05T06:00:41.648678+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:01:41.794980+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 5 started.

- 2026-12-05T06:01:43.452091+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:03:13.656673+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 5 started.

- 2026-12-05T06:03:15.360050+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:04:15.575303+00:00 — P3 upload P3-R-a005-control-s3 attempt 3 started.

- 2026-12-05T06:04:17.281039+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:05:47.575139+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 25 started.

- 2026-12-05T06:05:49.283359+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:07:19.587971+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 25 started.

- 2026-12-05T06:07:21.291577+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:09:21.735064+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 24 started.

- 2026-12-05T06:09:23.438733+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:09:23.639725+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 24 started.

- 2026-12-05T06:09:25.395917+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:09:25.543534+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 22 started.

- 2026-12-05T06:09:27.246869+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:13:57.866690+00:00 — P3 upload P3-N-short20-s1 attempt 24 started.

- 2026-12-05T06:13:59.625324+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:14:29.783172+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 21 started.

- 2026-12-05T06:14:31.634877+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:01.799016+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 3 started.

- 2026-12-05T06:15:03.503821+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:03.542896+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:05.243415+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:05.281524+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:06.983798+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:37.072898+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:38.779803+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:38.820874+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:40.527800+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:40.562838+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:42.214129+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:42.253672+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:43.905373+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:43.942124+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:45.646798+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:15:45.680625+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 26 started.

- 2026-12-05T06:15:47.385461+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:16:17.542247+00:00 — P3 upload P3-T-blended-s3 attempt 13 started.

- 2026-12-05T06:16:19.194066+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:16:49.441432+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 24 started.

- 2026-12-05T06:16:51.094319+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:18:21.365416+00:00 — P3 upload P3-R-a010-control-s1 attempt 6 started.

- 2026-12-05T06:18:23.073041+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:18:53.277760+00:00 — P3 upload P3-N-short20-s2 attempt 24 started.

- 2026-12-05T06:18:54.988092+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:19:25.146306+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 15 started.

- 2026-12-05T06:19:26.845602+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:20:27.064237+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 12 started.

- 2026-12-05T06:20:28.868073+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:20:28.908306+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 24 started.

- 2026-12-05T06:20:30.611635+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:21:30.750367+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 24 started.

- 2026-12-05T06:21:32.407820+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:23:02.724200+00:00 — P3 upload P3-N-short20-s3 attempt 24 started.

- 2026-12-05T06:23:04.431223+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:23:04.472850+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 24 started.

- 2026-12-05T06:23:06.179863+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:23:36.372331+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 22 started.

- 2026-12-05T06:23:38.071811+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:23:38.178474+00:00 — P3 upload P3-T-blended-s1 attempt 15 started.

- 2026-12-05T06:23:39.883904+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:24:10.046142+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 5 started.

- 2026-12-05T06:24:11.754851+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:24:11.801010+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 24 started.

- 2026-12-05T06:24:13.504341+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:25:43.819412+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 25 started.

- 2026-12-05T06:25:45.525584+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:25:45.679454+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 23 started.

- 2026-12-05T06:25:47.387684+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:26:47.577950+00:00 — P3 upload P3-R-a005-control-s1 attempt 15 started.

- 2026-12-05T06:26:49.288537+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:26:49.399855+00:00 — P3 upload P3-R-a005-control-s2 attempt 13 started.

- 2026-12-05T06:26:51.104229+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:27:21.270717+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 14 started.

- 2026-12-05T06:27:23.027023+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:27:23.147056+00:00 — P3 upload P3-T-sig-s1 attempt 7 started.

- 2026-12-05T06:27:24.802809+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:28:25.025670+00:00 — P3 upload P3-T-blended-s2 attempt 14 started.

- 2026-12-05T06:28:26.733244+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:28:56.906983+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 21 started.

- 2026-12-05T06:28:58.555751+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:29:58.821010+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 22 started.

- 2026-12-05T06:30:00.528100+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:31:00.734356+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 6 started.

- 2026-12-05T06:31:02.442349+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:31:02.558066+00:00 — P3 upload P3-T-sig-s2 attempt 6 started.

- 2026-12-05T06:31:04.212235+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:32:04.362602+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 6 started.

- 2026-12-05T06:32:06.068510+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:33:36.277604+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 6 started.

- 2026-12-05T06:33:37.935744+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:34:38.158940+00:00 — P3 upload P3-R-a005-control-s3 attempt 4 started.

- 2026-12-05T06:34:39.812701+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:36:10.118415+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 26 started.

- 2026-12-05T06:36:11.828268+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:37:42.152920+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 26 started.

- 2026-12-05T06:37:43.860398+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:39:44.353963+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 25 started.

- 2026-12-05T06:39:46.012547+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:39:46.219987+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 25 started.

- 2026-12-05T06:39:48.075745+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:39:48.242503+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 23 started.

- 2026-12-05T06:39:49.948885+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:44:20.589129+00:00 — P3 upload P3-N-short20-s1 attempt 25 started.

- 2026-12-05T06:44:22.246524+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:44:52.405694+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 22 started.

- 2026-12-05T06:44:54.110564+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:45:24.277962+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 4 started.

- 2026-12-05T06:45:25.985262+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:45:26.023885+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 27 started.

- 2026-12-05T06:45:27.781428+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:45:27.818178+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 27 started.

- 2026-12-05T06:45:29.520315+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:45:59.607980+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:01.311848+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:01.346702+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:03.053661+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:03.099632+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:04.808810+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:04.850868+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:06.557584+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:06.596277+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:08.450561+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:08.495025+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 27 started.

- 2026-12-05T06:46:10.202126+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:46:40.357313+00:00 — P3 upload P3-T-blended-s3 attempt 14 started.

- 2026-12-05T06:46:42.059397+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:47:12.328902+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 25 started.

- 2026-12-05T06:47:13.983042+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:48:44.246666+00:00 — P3 upload P3-R-a010-control-s1 attempt 7 started.

- 2026-12-05T06:48:45.951947+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:49:16.157416+00:00 — P3 upload P3-N-short20-s2 attempt 25 started.

- 2026-12-05T06:49:17.913216+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:49:48.080653+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 16 started.

- 2026-12-05T06:49:49.784067+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:50:50.004074+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 13 started.

- 2026-12-05T06:50:51.709179+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:50:51.749324+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 25 started.

- 2026-12-05T06:50:53.448129+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:51:53.597630+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 25 started.

- 2026-12-05T06:51:55.309165+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:53:25.587690+00:00 — P3 upload P3-N-short20-s3 attempt 25 started.

- 2026-12-05T06:53:27.295007+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:53:27.341306+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 25 started.

- 2026-12-05T06:53:29.048439+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:53:59.247058+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 23 started.

- 2026-12-05T06:54:00.951146+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:54:01.058722+00:00 — P3 upload P3-T-blended-s1 attempt 16 started.

- 2026-12-05T06:54:02.763485+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:54:32.918487+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 6 started.

- 2026-12-05T06:54:34.625443+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:54:34.670514+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 25 started.

- 2026-12-05T06:54:36.371240+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:56:06.704669+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 26 started.

- 2026-12-05T06:56:08.460550+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:56:08.595616+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 24 started.

- 2026-12-05T06:56:10.296138+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:57:10.514094+00:00 — P3 upload P3-R-a005-control-s1 attempt 16 started.

- 2026-12-05T06:57:12.225722+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:57:12.338700+00:00 — P3 upload P3-R-a005-control-s2 attempt 14 started.

- 2026-12-05T06:57:14.090835+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:57:44.242735+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 15 started.

- 2026-12-05T06:57:45.898067+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:57:46.009243+00:00 — P3 upload P3-T-sig-s1 attempt 8 started.

- 2026-12-05T06:57:47.765739+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:58:47.979795+00:00 — P3 upload P3-T-blended-s2 attempt 15 started.

- 2026-12-05T06:58:49.685867+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:59:19.840588+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 22 started.

- 2026-12-05T06:59:21.500095+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:00:21.721494+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 23 started.

- 2026-12-05T07:00:23.479567+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:01:23.679993+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 7 started.

- 2026-12-05T07:01:25.386291+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:01:25.499510+00:00 — P3 upload P3-T-sig-s2 attempt 7 started.

- 2026-12-05T07:01:27.153403+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:02:27.301755+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 7 started.

- 2026-12-05T07:02:29.011220+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:03:59.209730+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 7 started.

- 2026-12-05T07:04:00.916086+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:05:01.127620+00:00 — P3 upload P3-R-a005-control-s3 attempt 5 started.

- 2026-12-05T07:05:02.835853+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:06:33.130588+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 27 started.

- 2026-12-05T07:06:34.891260+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:08:05.203058+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 27 started.

- 2026-12-05T07:08:06.855966+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:10:07.284173+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 26 started.

- 2026-12-05T07:10:09.042333+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:10:09.262817+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 26 started.

- 2026-12-05T07:10:10.964346+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:10:11.116875+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 24 started.

- 2026-12-05T07:10:12.875918+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:14:43.454658+00:00 — P3 upload P3-N-short20-s1 attempt 26 started.

- 2026-12-05T07:14:45.110961+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:15:15.272026+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 23 started.

- 2026-12-05T07:15:16.929264+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:15:47.102984+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 5 started.

- 2026-12-05T07:15:48.915046+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:15:48.956854+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 28 started.

- 2026-12-05T07:15:50.710928+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:15:50.746825+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 28 started.

- 2026-12-05T07:15:52.496687+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:22.589180+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:24.297622+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:24.338922+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:25.996036+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:26.034121+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:27.735928+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:27.777668+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:29.436153+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:29.469590+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:31.174829+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:16:31.213748+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 28 started.

- 2026-12-05T07:16:32.867814+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:17:03.027701+00:00 — P3 upload P3-T-blended-s3 attempt 15 started.

- 2026-12-05T07:17:04.682415+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:17:34.943176+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 26 started.

- 2026-12-05T07:17:36.600454+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:19:06.867426+00:00 — P3 upload P3-R-a010-control-s1 attempt 8 started.

- 2026-12-05T07:19:08.576745+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:19:38.751784+00:00 — P3 upload P3-N-short20-s2 attempt 26 started.

- 2026-12-05T07:19:40.456811+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:20:10.617536+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 17 started.

- 2026-12-05T07:20:12.325273+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:21:12.533688+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 14 started.

- 2026-12-05T07:21:14.239178+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:21:14.272548+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 26 started.

- 2026-12-05T07:21:15.929493+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:22:16.071542+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 26 started.

- 2026-12-05T07:22:17.776691+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:23:34.023538+00:00 — TRAIN finished P3-T-wanet-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-05T07:23:34.343617+00:00 — Launching TRAIN P3-T-wanet-s2 attempt=2 GPU=1.

- 2026-12-05T07:23:48.075506+00:00 — P3 upload P3-N-short20-s3 attempt 26 started.

- 2026-12-05T07:23:49.780930+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:23:49.830532+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 26 started.

- 2026-12-05T07:23:51.538397+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:24:21.724436+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 24 started.

- 2026-12-05T07:24:23.423156+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:24:23.528929+00:00 — P3 upload P3-T-blended-s1 attempt 17 started.

- 2026-12-05T07:24:25.235023+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:24:55.374080+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 7 started.

- 2026-12-05T07:24:57.076464+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:24:57.127399+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 26 started.

- 2026-12-05T07:24:58.836054+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:26:29.153774+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 27 started.

- 2026-12-05T07:26:30.864477+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:26:30.984338+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 25 started.

- 2026-12-05T07:26:32.686698+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:27:32.911597+00:00 — P3 upload P3-R-a005-control-s1 attempt 17 started.

- 2026-12-05T07:27:34.616743+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:27:34.727629+00:00 — P3 upload P3-R-a005-control-s2 attempt 15 started.

- 2026-12-05T07:27:36.634839+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:28:06.800900+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 16 started.

- 2026-12-05T07:28:08.508736+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:28:08.625490+00:00 — P3 upload P3-T-sig-s1 attempt 9 started.

- 2026-12-05T07:28:10.335752+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:29:10.553857+00:00 — P3 upload P3-T-blended-s2 attempt 16 started.

- 2026-12-05T07:29:12.268213+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:29:42.436076+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 23 started.

- 2026-12-05T07:29:44.192990+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:30:44.422079+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 24 started.

- 2026-12-05T07:30:46.129496+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:31:46.355780+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 8 started.

- 2026-12-05T07:31:48.061483+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:31:48.174771+00:00 — P3 upload P3-T-sig-s2 attempt 8 started.

- 2026-12-05T07:31:49.930756+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:32:50.086434+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 8 started.

- 2026-12-05T07:32:51.795651+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:34:22.002847+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 8 started.

- 2026-12-05T07:34:23.702031+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:35:23.924815+00:00 — P3 upload P3-R-a005-control-s3 attempt 6 started.

- 2026-12-05T07:35:25.632537+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:36:55.904334+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 28 started.

- 2026-12-05T07:36:57.556166+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:38:27.873990+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 28 started.

- 2026-12-05T07:38:29.582766+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:40:30.015088+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 27 started.

- 2026-12-05T07:40:31.874888+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:40:32.099576+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 27 started.

- 2026-12-05T07:40:33.806120+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:40:33.932929+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 25 started.

- 2026-12-05T07:40:35.687565+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:45:06.303988+00:00 — P3 upload P3-N-short20-s1 attempt 27 started.

- 2026-12-05T07:45:08.064741+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:45:38.214118+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 24 started.

- 2026-12-05T07:45:39.919414+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:10.070945+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 6 started.

- 2026-12-05T07:46:11.822984+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:11.857121+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:13.563485+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:13.601473+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:15.406323+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:45.510209+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:47.167019+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:47.206184+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:48.913461+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:48.954568+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:50.666161+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:50.709189+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:52.413274+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:52.456966+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:54.167663+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:46:54.212410+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 29 started.

- 2026-12-05T07:46:55.870124+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:47:26.021839+00:00 — P3 upload P3-T-blended-s3 attempt 16 started.

- 2026-12-05T07:47:27.679041+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:47:57.915295+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 27 started.

- 2026-12-05T07:47:59.619286+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:49:29.895171+00:00 — P3 upload P3-R-a010-control-s1 attempt 9 started.

- 2026-12-05T07:49:31.803206+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:50:02.008960+00:00 — P3 upload P3-N-short20-s2 attempt 27 started.

- 2026-12-05T07:50:03.764674+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:50:33.937847+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 18 started.

- 2026-12-05T07:50:35.644795+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:51:35.870054+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 15 started.

- 2026-12-05T07:51:37.585403+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:51:37.632362+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 27 started.

- 2026-12-05T07:51:39.338740+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:52:39.492860+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 27 started.

- 2026-12-05T07:52:41.348872+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:54:11.635544+00:00 — P3 upload P3-N-short20-s3 attempt 27 started.

- 2026-12-05T07:54:13.348407+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:54:13.395890+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 27 started.

- 2026-12-05T07:54:15.200805+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:54:45.406131+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 25 started.

- 2026-12-05T07:54:47.114742+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:54:47.232144+00:00 — P3 upload P3-T-blended-s1 attempt 18 started.

- 2026-12-05T07:54:48.941234+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:55:19.112646+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 8 started.

- 2026-12-05T07:55:20.816404+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:55:20.864761+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 27 started.

- 2026-12-05T07:55:22.520818+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:56:52.839141+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 28 started.

- 2026-12-05T07:56:54.498752+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:56:54.621679+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 26 started.

- 2026-12-05T07:56:56.331721+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:57:56.549400+00:00 — P3 upload P3-R-a005-control-s1 attempt 18 started.

- 2026-12-05T07:57:58.262577+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:57:58.378332+00:00 — P3 upload P3-R-a005-control-s2 attempt 16 started.

- 2026-12-05T07:58:00.087896+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:58:30.252786+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 17 started.

- 2026-12-05T07:58:31.964877+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:58:32.079837+00:00 — P3 upload P3-T-sig-s1 attempt 10 started.

- 2026-12-05T07:58:33.790394+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:59:34.004360+00:00 — P3 upload P3-T-blended-s2 attempt 17 started.

- 2026-12-05T07:59:35.712658+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:00:05.876529+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 24 started.

- 2026-12-05T08:00:07.634186+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:00:49.894189+00:00 — TRAIN finished P3-M-iao-mixed-qcb-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T08:00:50.374365+00:00 — Launching TRAIN P3-M-iao-mixed-control-s1 attempt=1 GPU=3.

- 2026-12-05T08:01:08.145835+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 25 started.

- 2026-12-05T08:01:09.850684+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:01:09.965487+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 1 started.

- 2026-12-05T08:01:11.726001+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:02:11.940754+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 9 started.

- 2026-12-05T08:02:13.650164+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:02:13.754864+00:00 — P3 upload P3-T-sig-s2 attempt 9 started.

- 2026-12-05T08:02:15.408440+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:03:15.561172+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 9 started.

- 2026-12-05T08:03:17.318202+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:04:47.512147+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 9 started.

- 2026-12-05T08:04:49.225882+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:05:49.430275+00:00 — P3 upload P3-R-a005-control-s3 attempt 7 started.

- 2026-12-05T08:05:51.186333+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:07:21.459183+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 29 started.

- 2026-12-05T08:07:23.161769+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:08:53.453670+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 29 started.

- 2026-12-05T08:08:55.215409+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:09:33.593613+00:00 — TRAIN finished P3-T-wanet-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-05T08:09:55.916207+00:00 — P3 upload P3-T-wanet-s1 attempt 1 started.

- 2026-12-05T08:09:57.622791+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:10:57.939299+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 28 started.

- 2026-12-05T08:10:59.696428+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:10:59.895920+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 28 started.

- 2026-12-05T08:11:01.600103+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:11:01.719220+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 26 started.

- 2026-12-05T08:11:03.423666+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:14:00.409102+00:00 — TRAIN finished P3-R-a005-control-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T08:14:01.816962+00:00 — Launching TRAIN P3-R-a010-control-s4 attempt=1 GPU=3.

- 2026-12-05T08:14:04.173481+00:00 — P3 upload P3-R-a005-control-s4 attempt 1 started.

- 2026-12-05T08:14:05.832394+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:15:36.114414+00:00 — P3 upload P3-N-short20-s1 attempt 28 started.

- 2026-12-05T08:15:37.872272+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:16:08.033580+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 25 started.

- 2026-12-05T08:16:09.792885+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:16:39.955089+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 7 started.

- 2026-12-05T08:16:41.664760+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:16:41.707735+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 30 started.

- 2026-12-05T08:16:43.518432+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:16:43.558487+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 30 started.

- 2026-12-05T08:16:45.267796+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:15.353961+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:17.012423+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:17.054197+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:18.758683+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:18.792973+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:20.540389+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:20.581874+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:22.283787+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:22.322131+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:23.972702+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:24.009039+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 30 started.

- 2026-12-05T08:17:25.709700+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:17:55.873346+00:00 — P3 upload P3-T-blended-s3 attempt 17 started.

- 2026-12-05T08:17:57.624829+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:18:27.876014+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 28 started.

- 2026-12-05T08:18:29.583500+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:19:59.866188+00:00 — P3 upload P3-R-a010-control-s1 attempt 10 started.

- 2026-12-05T08:20:01.627711+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:20:31.802775+00:00 — P3 upload P3-N-short20-s2 attempt 28 started.

- 2026-12-05T08:20:33.508881+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:21:03.670677+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 19 started.

- 2026-12-05T08:21:05.368013+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:22:05.581094+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 16 started.

- 2026-12-05T08:22:07.281060+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:22:07.325420+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 28 started.

- 2026-12-05T08:22:08.981123+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:23:09.136233+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 28 started.

- 2026-12-05T08:23:10.895082+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:24:41.176511+00:00 — P3 upload P3-N-short20-s3 attempt 28 started.

- 2026-12-05T08:24:42.884042+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:24:42.927176+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 28 started.

- 2026-12-05T08:24:44.585379+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:25:14.754909+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 26 started.

- 2026-12-05T08:25:16.409563+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:25:16.514955+00:00 — P3 upload P3-T-blended-s1 attempt 19 started.

- 2026-12-05T08:25:18.172578+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:25:48.343284+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 9 started.

- 2026-12-05T08:25:50.050793+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:25:50.087011+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 28 started.

- 2026-12-05T08:25:51.789089+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:27:22.101998+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 29 started.

- 2026-12-05T08:27:23.763847+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:27:23.891367+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 27 started.

- 2026-12-05T08:27:25.591157+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:28:25.815359+00:00 — P3 upload P3-R-a005-control-s1 attempt 19 started.

- 2026-12-05T08:28:27.475668+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:28:27.590490+00:00 — P3 upload P3-R-a005-control-s2 attempt 17 started.

- 2026-12-05T08:28:29.296765+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:28:59.467073+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 18 started.

- 2026-12-05T08:29:01.128191+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:29:01.233407+00:00 — P3 upload P3-T-sig-s1 attempt 11 started.

- 2026-12-05T08:29:02.842146+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:30:03.058319+00:00 — P3 upload P3-T-blended-s2 attempt 18 started.

- 2026-12-05T08:30:04.708024+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:30:34.871068+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 25 started.

- 2026-12-05T08:30:36.529097+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:31:36.771819+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 26 started.

- 2026-12-05T08:31:38.473323+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:31:38.579835+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 2 started.

- 2026-12-05T08:31:40.334330+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:32:40.562941+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 10 started.

- 2026-12-05T08:32:42.473493+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:32:42.586844+00:00 — P3 upload P3-T-sig-s2 attempt 10 started.

- 2026-12-05T08:32:44.241738+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:33:44.381889+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 10 started.

- 2026-12-05T08:33:46.041117+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:35:16.247287+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 10 started.

- 2026-12-05T08:35:17.904016+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:36:18.127577+00:00 — P3 upload P3-R-a005-control-s3 attempt 8 started.

- 2026-12-05T08:36:19.835494+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:36:33.409690+00:00 — TRAIN finished P3-R-a010-control-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T08:36:50.282294+00:00 — P3 upload P3-R-a010-control-s2 attempt 1 started.

- 2026-12-05T08:36:51.983120+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:37:52.209163+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 30 started.

- 2026-12-05T08:37:53.918663+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:39:24.200812+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 30 started.

- 2026-12-05T08:39:25.906635+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:40:26.163644+00:00 — P3 upload P3-T-wanet-s1 attempt 2 started.

- 2026-12-05T08:40:27.869008+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:40:56.778401+00:00 — TRAIN finished P3-R-a010-qcb-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T08:40:58.339418+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 1 started.

- 2026-12-05T08:41:00.049412+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:41:30.304279+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 29 started.

- 2026-12-05T08:41:32.009399+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:41:32.227719+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 29 started.

- 2026-12-05T08:41:33.982184+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:41:34.106599+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 27 started.

- 2026-12-05T08:41:36.068005+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:44:06.460131+00:00 — P3 upload P3-R-a005-control-s4 attempt 2 started.

- 2026-12-05T08:44:08.119901+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:45:38.418939+00:00 — P3 upload P3-N-short20-s1 attempt 29 started.

- 2026-12-05T08:45:40.176943+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:46:10.344708+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 26 started.

- 2026-12-05T08:46:12.004019+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:46:42.172589+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 8 started.

- 2026-12-05T08:46:43.832009+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:46:43.878252+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 31 started.

- 2026-12-05T08:46:45.536012+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:46:45.580416+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 31 started.

- 2026-12-05T08:46:47.286721+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:17.383693+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:19.092420+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:19.136537+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:20.794232+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:20.838129+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:22.541129+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:22.583371+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:24.288782+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:24.331787+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:25.986767+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:26.025844+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 31 started.

- 2026-12-05T08:47:27.735710+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:47:57.900412+00:00 — P3 upload P3-T-blended-s3 attempt 18 started.

- 2026-12-05T08:47:59.560041+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:48:29.822785+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 29 started.

- 2026-12-05T08:48:31.525610+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:50:01.805810+00:00 — P3 upload P3-R-a010-control-s1 attempt 11 started.

- 2026-12-05T08:50:03.513720+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:50:33.699276+00:00 — P3 upload P3-N-short20-s2 attempt 29 started.

- 2026-12-05T08:50:35.408037+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:51:05.567642+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 20 started.

- 2026-12-05T08:51:07.273373+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:52:07.500562+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 17 started.

- 2026-12-05T08:52:09.212537+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:52:09.257031+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 29 started.

- 2026-12-05T08:52:10.960585+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:53:11.118737+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 29 started.

- 2026-12-05T08:53:12.828757+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:54:43.122743+00:00 — P3 upload P3-N-short20-s3 attempt 29 started.

- 2026-12-05T08:54:44.833681+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:54:44.880823+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 29 started.

- 2026-12-05T08:54:46.640907+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:55:16.840850+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 27 started.

- 2026-12-05T08:55:18.550163+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:55:18.667063+00:00 — P3 upload P3-T-blended-s1 attempt 20 started.

- 2026-12-05T08:55:20.373428+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:55:50.537853+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 10 started.

- 2026-12-05T08:55:52.196087+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:55:52.247733+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 29 started.

- 2026-12-05T08:55:53.955270+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:57:24.259523+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 30 started.

- 2026-12-05T08:57:25.922148+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:57:26.045143+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 28 started.

- 2026-12-05T08:57:27.754264+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:58:27.978067+00:00 — P3 upload P3-R-a005-control-s1 attempt 20 started.

- 2026-12-05T08:58:29.685353+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:58:29.799809+00:00 — P3 upload P3-R-a005-control-s2 attempt 18 started.

- 2026-12-05T08:58:31.458850+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:59:01.633047+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 19 started.

- 2026-12-05T08:59:03.291606+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:59:03.412791+00:00 — P3 upload P3-T-sig-s1 attempt 12 started.

- 2026-12-05T08:59:05.071930+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:59:57.916156+00:00 — TRAIN finished P3-R-a010-control-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T08:59:58.502769+00:00 — Launching SMOKE P3-H-fp60-s1 attempt=1 GPU=2.

- 2026-12-05T09:00:05.593208+00:00 — P3 upload P3-R-a010-control-s3 attempt 1 started.

- 2026-12-05T09:00:07.301645+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:00:07.407644+00:00 — P3 upload P3-T-blended-s2 attempt 19 started.

- 2026-12-05T09:00:09.067514+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:00:30.996770+00:00 — SMOKE finished P3-H-fp60-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-05T09:00:31.167854+00:00 — Launching TRAIN P3-H-fp60-s1 attempt=1 GPU=2.

- 2026-12-05T09:00:39.243173+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 26 started.

- 2026-12-05T09:00:41.006325+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:00:41.055222+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 1 started.

- 2026-12-05T09:00:42.764329+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:01:42.978138+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 27 started.

- 2026-12-05T09:01:44.737307+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:01:44.853756+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 3 started.

- 2026-12-05T09:01:46.563229+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:02:46.796181+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 11 started.

- 2026-12-05T09:02:48.502270+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:02:48.622588+00:00 — P3 upload P3-T-sig-s2 attempt 11 started.

- 2026-12-05T09:02:50.383535+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:03:50.551903+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 11 started.

- 2026-12-05T09:03:52.256406+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:05:22.475611+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 11 started.

- 2026-12-05T09:05:24.186529+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:06:05.365476+00:00 — TRAIN finished P3-H-fp60-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T09:06:06.685726+00:00 — Launching TRAIN P3-H-fp60-s2 attempt=1 GPU=2.

- 2026-12-05T09:06:24.646342+00:00 — P3 upload P3-R-a005-control-s3 attempt 9 started.

- 2026-12-05T09:06:26.366573+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:06:26.476466+00:00 — P3 upload P3-H-fp60-s1 attempt 1 started.

- 2026-12-05T09:06:28.184082+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:06:58.355476+00:00 — P3 upload P3-R-a010-control-s2 attempt 2 started.

- 2026-12-05T09:07:00.163496+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:08:00.397922+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 31 started.

- 2026-12-05T09:08:02.156978+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:09:32.777155+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 31 started.

- 2026-12-05T09:09:34.438433+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:09:34.564342+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 1 started.

- 2026-12-05T09:09:36.321532+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:09:37.579238+00:00 — TRAIN finished P3-R-a010-qcb-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T09:10:36.588882+00:00 — P3 upload P3-T-wanet-s1 attempt 3 started.

- 2026-12-05T09:10:38.352601+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:11:08.524340+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 2 started.

- 2026-12-05T09:11:10.184158+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:11:27.303604+00:00 — TRAIN finished P3-H-fp60-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T09:11:27.418070+00:00 — STL-10 reference floor fixed from two independent normal models: 0.684900.

- 2026-12-05T09:11:27.575369+00:00 — Launching SMOKE P3-H-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-05T09:11:27.621907+00:00 — Launching SMOKE P3-H-quest4-s1 attempt=1 GPU=2.

- 2026-12-05T09:11:40.773961+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 30 started.

- 2026-12-05T09:11:42.490455+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:11:42.725184+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 30 started.

- 2026-12-05T09:11:44.435193+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:11:44.571308+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 28 started.

- 2026-12-05T09:11:46.232737+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:11:46.351730+00:00 — P3 upload P3-H-fp60-s2 attempt 1 started.

- 2026-12-05T09:11:48.064144+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:12:33.386353+00:00 — SMOKE finished P3-H-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-05T09:12:33.388428+00:00 — SMOKE finished P3-H-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-05T09:12:34.370990+00:00 — Launching SMOKE P3-H-tian8-s1 attempt=1 GPU=0.

- 2026-12-05T09:12:34.421028+00:00 — Launching TRAIN P3-H-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-05T09:12:44.524397+00:00 — SMOKE finished P3-H-tian8-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-05T09:12:44.642905+00:00 — P3-H-tian8-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-05T09:12:44.689022+00:00 — P3-H-tian8-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-05T09:12:46.303893+00:00 — Launching TRAIN P3-H-quest4-clean-s2 attempt=1 GPU=0.

- 2026-12-05T09:12:48.247237+00:00 — P3 upload P3-H-tian8-s1 attempt 1 started.

- 2026-12-05T09:12:49.955006+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:12:49.994144+00:00 — P3 upload P3-H-tian8-s2 attempt 1 started.

- 2026-12-05T09:12:51.648869+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:12:51.694147+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-05T09:12:53.401835+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:12:53.441749+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 1 started.

- 2026-12-05T09:12:55.345602+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:12:55.384509+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 1 started.

- 2026-12-05T09:12:57.092052+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:14:27.373086+00:00 — P3 upload P3-R-a005-control-s4 attempt 3 started.

- 2026-12-05T09:14:29.088307+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:15:59.384525+00:00 — P3 upload P3-N-short20-s1 attempt 30 started.

- 2026-12-05T09:16:01.094834+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:16:31.267659+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 27 started.

- 2026-12-05T09:16:33.029354+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:03.204098+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 9 started.

- 2026-12-05T09:17:04.916865+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:04.971228+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:06.679991+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:06.726952+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:08.436075+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:38.531122+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:40.238968+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:40.282119+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:41.942077+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:41.982881+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:43.640153+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:43.689408+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:45.401044+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:45.449234+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:47.159056+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:17:47.202726+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 32 started.

- 2026-12-05T09:17:48.858874+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:18:19.019470+00:00 — P3 upload P3-T-blended-s3 attempt 19 started.

- 2026-12-05T09:18:20.733051+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:18:51.001887+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 30 started.

- 2026-12-05T09:18:52.760621+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:20:23.049790+00:00 — P3 upload P3-R-a010-control-s1 attempt 12 started.

- 2026-12-05T09:20:24.762813+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:20:54.939068+00:00 — P3 upload P3-N-short20-s2 attempt 30 started.

- 2026-12-05T09:20:56.702432+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:21:26.873233+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 21 started.

- 2026-12-05T09:21:28.581725+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:22:28.816076+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 18 started.

- 2026-12-05T09:22:30.515579+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:22:30.561510+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 30 started.

- 2026-12-05T09:22:32.223520+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:23:32.392288+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 30 started.

- 2026-12-05T09:23:34.107040+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:25:04.402189+00:00 — P3 upload P3-N-short20-s3 attempt 30 started.

- 2026-12-05T09:25:06.110231+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:25:06.154832+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 30 started.

- 2026-12-05T09:25:07.866653+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:25:38.047908+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 28 started.

- 2026-12-05T09:25:39.757182+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:25:39.878709+00:00 — P3 upload P3-T-blended-s1 attempt 21 started.

- 2026-12-05T09:25:41.691035+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:26:11.866756+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 11 started.

- 2026-12-05T09:26:13.624709+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:26:13.682950+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 30 started.

- 2026-12-05T09:26:15.340971+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:27:45.704934+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 31 started.

- 2026-12-05T09:27:47.416861+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:27:47.566701+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 29 started.

- 2026-12-05T09:27:49.266094+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:28:49.493939+00:00 — P3 upload P3-R-a005-control-s1 attempt 21 started.

- 2026-12-05T09:28:51.203921+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:28:51.326527+00:00 — P3 upload P3-R-a005-control-s2 attempt 19 started.

- 2026-12-05T09:28:53.038328+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:29:23.214397+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 20 started.

- 2026-12-05T09:29:24.919355+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:29:25.044571+00:00 — P3 upload P3-T-sig-s1 attempt 13 started.

- 2026-12-05T09:29:26.755402+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:30:26.989299+00:00 — P3 upload P3-R-a010-control-s3 attempt 2 started.

- 2026-12-05T09:30:28.900218+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:30:29.021473+00:00 — P3 upload P3-T-blended-s2 attempt 20 started.

- 2026-12-05T09:30:30.683571+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:31:00.855824+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 27 started.

- 2026-12-05T09:31:02.768149+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:31:02.813430+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 2 started.

- 2026-12-05T09:31:04.526032+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:32:04.766598+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 28 started.

- 2026-12-05T09:32:06.478317+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:32:06.595364+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 4 started.

- 2026-12-05T09:32:08.303637+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:33:08.512302+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 12 started.

- 2026-12-05T09:33:10.372925+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:33:10.488627+00:00 — P3 upload P3-T-sig-s2 attempt 12 started.

- 2026-12-05T09:33:12.301527+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:34:12.465751+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 12 started.

- 2026-12-05T09:34:14.170505+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:35:44.384410+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 12 started.

- 2026-12-05T09:35:46.097673+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:36:46.327887+00:00 — P3 upload P3-R-a005-control-s3 attempt 10 started.

- 2026-12-05T09:36:48.038592+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:36:48.156827+00:00 — P3 upload P3-H-fp60-s1 attempt 2 started.

- 2026-12-05T09:36:49.866640+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:37:20.042814+00:00 — P3 upload P3-R-a010-control-s2 attempt 3 started.

- 2026-12-05T09:37:21.753532+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:38:21.984342+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 32 started.

- 2026-12-05T09:38:23.694166+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:39:54.031100+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 32 started.

- 2026-12-05T09:39:55.741214+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:39:55.864084+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 2 started.

- 2026-12-05T09:39:57.624419+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:40:57.892744+00:00 — P3 upload P3-T-wanet-s1 attempt 4 started.

- 2026-12-05T09:40:59.603102+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:41:29.778381+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 3 started.

- 2026-12-05T09:41:31.482873+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:42:01.768456+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 31 started.

- 2026-12-05T09:42:03.478661+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:42:03.690739+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 31 started.

- 2026-12-05T09:42:05.352475+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:42:05.496046+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 29 started.

- 2026-12-05T09:42:07.256487+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:42:07.368780+00:00 — P3 upload P3-H-fp60-s2 attempt 2 started.

- 2026-12-05T09:42:09.082690+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:09.243590+00:00 — P3 upload P3-H-tian8-s1 attempt 2 started.

- 2026-12-05T09:43:10.957313+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:11.002204+00:00 — P3 upload P3-H-tian8-s2 attempt 2 started.

- 2026-12-05T09:43:12.708138+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:12.755512+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 2 started.

- 2026-12-05T09:43:14.464294+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:14.511986+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 2 started.

- 2026-12-05T09:43:16.170491+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:16.207412+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 2 started.

- 2026-12-05T09:43:17.968050+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:44:48.252271+00:00 — P3 upload P3-R-a005-control-s4 attempt 4 started.

- 2026-12-05T09:44:49.912716+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:46:20.211863+00:00 — P3 upload P3-N-short20-s1 attempt 31 started.

- 2026-12-05T09:46:21.920557+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:46:52.092172+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 28 started.

- 2026-12-05T09:46:53.798792+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:47:23.967821+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 10 started.

- 2026-12-05T09:47:25.681001+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:47:25.732259+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 33 started.

- 2026-12-05T09:47:27.439434+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:47:27.488009+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 33 started.

- 2026-12-05T09:47:29.198808+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:47:59.298909+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:01.010248+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:01.057656+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:02.766273+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:02.812975+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:04.518494+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:04.565816+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:06.275734+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:06.323923+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:07.980716+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:08.026120+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 33 started.

- 2026-12-05T09:48:09.788345+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:48:39.955483+00:00 — P3 upload P3-T-blended-s3 attempt 20 started.

- 2026-12-05T09:48:41.665720+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:49:11.943331+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 31 started.

- 2026-12-05T09:49:13.654359+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:50:43.936883+00:00 — P3 upload P3-R-a010-control-s1 attempt 13 started.

- 2026-12-05T09:50:45.599057+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:51:15.790930+00:00 — P3 upload P3-N-short20-s2 attempt 31 started.

- 2026-12-05T09:51:17.503531+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:51:47.679541+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 22 started.

- 2026-12-05T09:51:49.394124+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:52:49.623093+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 19 started.

- 2026-12-05T09:52:51.286706+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:52:51.338638+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 31 started.

- 2026-12-05T09:52:53.049431+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:53:53.216507+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 31 started.

- 2026-12-05T09:53:54.931116+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:55:25.212210+00:00 — P3 upload P3-N-short20-s3 attempt 31 started.

- 2026-12-05T09:55:26.870780+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:55:26.924990+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 31 started.

- 2026-12-05T09:55:28.636708+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:55:58.847565+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 29 started.

- 2026-12-05T09:56:00.558145+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:56:00.672748+00:00 — P3 upload P3-T-blended-s1 attempt 22 started.

- 2026-12-05T09:56:02.331730+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:56:32.503279+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 12 started.

- 2026-12-05T09:56:34.214748+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:56:34.267204+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 31 started.

- 2026-12-05T09:56:35.979008+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:58:06.305155+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 32 started.

- 2026-12-05T09:58:08.063967+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:58:08.194372+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 30 started.

- 2026-12-05T09:58:09.901385+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:59:10.140929+00:00 — P3 upload P3-R-a005-control-s1 attempt 22 started.

- 2026-12-05T09:59:11.804987+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:59:11.920738+00:00 — P3 upload P3-R-a005-control-s2 attempt 20 started.

- 2026-12-05T09:59:13.635496+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:59:43.802494+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 21 started.

- 2026-12-05T09:59:45.716221+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:59:45.834040+00:00 — P3 upload P3-T-sig-s1 attempt 14 started.

- 2026-12-05T09:59:47.495727+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:00:47.725387+00:00 — P3 upload P3-R-a010-control-s3 attempt 3 started.

- 2026-12-05T10:00:49.644441+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:00:49.761915+00:00 — P3 upload P3-T-blended-s2 attempt 21 started.

- 2026-12-05T10:00:51.474185+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:01:21.635218+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 28 started.

- 2026-12-05T10:01:23.297639+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:01:23.347323+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 3 started.

- 2026-12-05T10:01:25.057406+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:02:25.303132+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 29 started.

- 2026-12-05T10:02:26.963847+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:02:27.077992+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 5 started.

- 2026-12-05T10:02:28.786060+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:03:29.011124+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 13 started.

- 2026-12-05T10:03:30.772471+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:03:30.886853+00:00 — P3 upload P3-T-sig-s2 attempt 13 started.

- 2026-12-05T10:03:32.598311+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:04:32.757905+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 13 started.

- 2026-12-05T10:04:34.474934+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:06:04.694176+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 13 started.

- 2026-12-05T10:06:06.454847+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:07:06.694331+00:00 — P3 upload P3-R-a005-control-s3 attempt 11 started.

- 2026-12-05T10:07:08.407476+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:07:08.521702+00:00 — P3 upload P3-H-fp60-s1 attempt 3 started.

- 2026-12-05T10:07:10.236145+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:07:40.414939+00:00 — P3 upload P3-R-a010-control-s2 attempt 4 started.

- 2026-12-05T10:07:42.129219+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:08:42.844326+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 33 started.

- 2026-12-05T10:08:44.553626+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:08:44.710744+00:00 — P3 upload P3-T-wanet-s2 attempt 1 started.

- 2026-12-05T10:08:46.577487+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:08:47.855429+00:00 — TRAIN finished P3-T-wanet-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-05T10:08:49.017960+00:00 — Launching TRAIN P3-H-quest4-s1 attempt=1 GPU=1.

- 2026-12-05T10:10:16.883405+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 33 started.

- 2026-12-05T10:10:18.595391+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:10:18.717441+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 3 started.

- 2026-12-05T10:10:20.428654+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:11:20.703869+00:00 — P3 upload P3-T-wanet-s1 attempt 5 started.

- 2026-12-05T10:11:22.419464+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:11:52.578347+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 4 started.

- 2026-12-05T10:11:54.236336+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:12:24.512191+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 32 started.

- 2026-12-05T10:12:26.223770+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:12:26.453962+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 32 started.

- 2026-12-05T10:12:28.109439+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:12:28.237251+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 30 started.

- 2026-12-05T10:12:29.948040+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:12:30.066244+00:00 — P3 upload P3-H-fp60-s2 attempt 3 started.

- 2026-12-05T10:12:31.925595+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:32.089078+00:00 — P3 upload P3-H-tian8-s1 attempt 3 started.

- 2026-12-05T10:13:33.802921+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:33.851480+00:00 — P3 upload P3-H-tian8-s2 attempt 3 started.

- 2026-12-05T10:13:35.518488+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:35.563381+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 3 started.

- 2026-12-05T10:13:37.223217+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:37.270534+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 3 started.

- 2026-12-05T10:13:38.982076+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:39.026943+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 3 started.

- 2026-12-05T10:13:40.730929+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:15:10.998056+00:00 — P3 upload P3-R-a005-control-s4 attempt 5 started.

- 2026-12-05T10:15:12.703756+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:16:43.029530+00:00 — P3 upload P3-N-short20-s1 attempt 32 started.

- 2026-12-05T10:16:44.695713+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:17:14.871687+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 29 started.

- 2026-12-05T10:17:16.632620+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:17:46.803196+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 11 started.

- 2026-12-05T10:17:48.513876+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:17:48.560875+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 34 started.

- 2026-12-05T10:17:50.224537+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:17:50.271023+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 34 started.

- 2026-12-05T10:17:51.980266+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:22.074485+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:23.737489+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:23.781234+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:25.441857+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:25.485508+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:27.298760+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:27.350480+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:29.009497+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:29.057370+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:30.721803+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:18:30.769090+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 34 started.

- 2026-12-05T10:18:32.480307+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:19:02.650599+00:00 — P3 upload P3-T-blended-s3 attempt 21 started.

- 2026-12-05T10:19:04.312801+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:19:34.593688+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 32 started.

- 2026-12-05T10:19:36.308406+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:21:06.595306+00:00 — P3 upload P3-R-a010-control-s1 attempt 14 started.

- 2026-12-05T10:21:08.458210+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:21:38.639659+00:00 — P3 upload P3-N-short20-s2 attempt 32 started.

- 2026-12-05T10:21:40.352074+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:22:10.533468+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 23 started.

- 2026-12-05T10:22:12.247641+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:23:12.496074+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 20 started.

- 2026-12-05T10:23:14.207850+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:23:14.254259+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 32 started.

- 2026-12-05T10:23:15.963283+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:24:16.126165+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 32 started.

- 2026-12-05T10:24:17.790242+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:25:48.109158+00:00 — P3 upload P3-N-short20-s3 attempt 32 started.

- 2026-12-05T10:25:49.772911+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:25:49.827736+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 32 started.

- 2026-12-05T10:25:51.486902+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:26:21.666484+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 30 started.

- 2026-12-05T10:26:23.379126+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:26:23.498228+00:00 — P3 upload P3-T-blended-s1 attempt 23 started.

- 2026-12-05T10:26:25.213605+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:26:55.388970+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 13 started.

- 2026-12-05T10:26:57.106090+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:26:57.157277+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 32 started.

- 2026-12-05T10:26:58.871944+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:28:29.198651+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 33 started.

- 2026-12-05T10:28:30.911279+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:28:31.041719+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 31 started.

- 2026-12-05T10:28:32.804725+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:29:33.032014+00:00 — P3 upload P3-R-a005-control-s1 attempt 23 started.

- 2026-12-05T10:29:34.747536+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:29:34.865942+00:00 — P3 upload P3-R-a005-control-s2 attempt 21 started.

- 2026-12-05T10:29:36.573845+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:30:06.746800+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 22 started.

- 2026-12-05T10:30:08.459305+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:30:08.573959+00:00 — P3 upload P3-T-sig-s1 attempt 15 started.

- 2026-12-05T10:30:10.283484+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:31:10.512489+00:00 — P3 upload P3-R-a010-control-s3 attempt 4 started.

- 2026-12-05T10:31:12.176642+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:31:12.296693+00:00 — P3 upload P3-T-blended-s2 attempt 22 started.

- 2026-12-05T10:31:14.007856+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:31:44.183415+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 29 started.

- 2026-12-05T10:31:45.846398+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:31:45.898769+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 4 started.

- 2026-12-05T10:31:47.660446+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:32:47.906630+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 30 started.

- 2026-12-05T10:32:49.622474+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:32:49.737183+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 6 started.

- 2026-12-05T10:32:51.397044+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:33:51.623713+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 14 started.

- 2026-12-05T10:33:53.384401+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:33:53.496985+00:00 — P3 upload P3-T-sig-s2 attempt 14 started.

- 2026-12-05T10:33:55.207748+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:34:55.379852+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 14 started.

- 2026-12-05T10:34:57.092432+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:36:27.313290+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 14 started.

- 2026-12-05T10:36:28.976160+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:37:29.207960+00:00 — P3 upload P3-R-a005-control-s3 attempt 12 started.

- 2026-12-05T10:37:30.968902+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:37:31.085179+00:00 — P3 upload P3-H-fp60-s1 attempt 4 started.

- 2026-12-05T10:37:32.748257+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:38:02.922696+00:00 — P3 upload P3-R-a010-control-s2 attempt 5 started.

- 2026-12-05T10:38:04.587098+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:39:04.830018+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 34 started.

- 2026-12-05T10:39:06.498664+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:39:06.663246+00:00 — P3 upload P3-T-wanet-s2 attempt 2 started.

- 2026-12-05T10:39:08.375638+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:40:38.710917+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 34 started.

- 2026-12-05T10:40:40.428529+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:40:40.549077+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 4 started.

- 2026-12-05T10:40:42.210845+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:41:42.464134+00:00 — P3 upload P3-T-wanet-s1 attempt 6 started.

- 2026-12-05T10:41:44.374082+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:42:14.543489+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 5 started.

- 2026-12-05T10:42:16.406719+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:42:46.681301+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 33 started.

- 2026-12-05T10:42:48.337087+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:42:48.542287+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 33 started.

- 2026-12-05T10:42:50.250896+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:42:50.412404+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 31 started.

- 2026-12-05T10:42:52.123850+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:42:52.238480+00:00 — P3 upload P3-H-fp60-s2 attempt 4 started.

- 2026-12-05T10:42:53.950275+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:43:54.116406+00:00 — P3 upload P3-H-tian8-s1 attempt 4 started.

- 2026-12-05T10:43:55.772255+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:43:55.815957+00:00 — P3 upload P3-H-tian8-s2 attempt 4 started.

- 2026-12-05T10:43:57.634532+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:43:57.681958+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 4 started.

- 2026-12-05T10:43:59.341751+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:43:59.388979+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 4 started.

- 2026-12-05T10:44:01.103761+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:44:01.150902+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 4 started.

- 2026-12-05T10:44:02.818388+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:45:33.101525+00:00 — P3 upload P3-R-a005-control-s4 attempt 6 started.

- 2026-12-05T10:45:34.863308+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:47:05.179680+00:00 — P3 upload P3-N-short20-s1 attempt 33 started.

- 2026-12-05T10:47:06.944242+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:47:37.136833+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 30 started.

- 2026-12-05T10:47:38.848722+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:09.028550+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 12 started.

- 2026-12-05T10:48:10.740810+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:10.782546+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:12.491793+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:12.540599+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:14.250909+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:44.334163+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:46.051036+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:46.102768+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:47.813761+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:47.859224+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:49.574950+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:49.628241+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:51.338274+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:51.389645+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:53.052927+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:48:53.099312+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 35 started.

- 2026-12-05T10:48:54.810847+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:49:24.982810+00:00 — P3 upload P3-T-blended-s3 attempt 22 started.

- 2026-12-05T10:49:26.793098+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:49:57.046587+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 33 started.

- 2026-12-05T10:49:58.758812+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:51:29.057289+00:00 — P3 upload P3-R-a010-control-s1 attempt 15 started.

- 2026-12-05T10:51:30.773371+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:51:41.715205+00:00 — TRAIN finished P3-H-quest4-clean-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T10:51:43.139889+00:00 — Launching TRAIN P3-H-quest4-s2 attempt=1 GPU=0.

- 2026-12-05T10:52:01.222406+00:00 — P3 upload P3-N-short20-s2 attempt 33 started.

- 2026-12-05T10:52:02.939719+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:52:03.056879+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 1 started.

- 2026-12-05T10:52:04.821668+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:52:35.002815+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 24 started.

- 2026-12-05T10:52:36.670953+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:53:36.909583+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 21 started.

- 2026-12-05T10:53:38.622726+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:53:38.678954+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 33 started.

- 2026-12-05T10:53:40.344861+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:54:40.510851+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 33 started.

- 2026-12-05T10:54:42.277483+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:56:12.573827+00:00 — P3 upload P3-N-short20-s3 attempt 33 started.

- 2026-12-05T10:56:14.286767+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:56:14.343643+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 33 started.

- 2026-12-05T10:56:16.059237+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:56:46.275080+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 31 started.

- 2026-12-05T10:56:47.937163+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:56:48.054930+00:00 — P3 upload P3-T-blended-s1 attempt 24 started.

- 2026-12-05T10:56:49.817516+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:57:19.998209+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 14 started.

- 2026-12-05T10:57:21.650487+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:57:21.704433+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 33 started.

- 2026-12-05T10:57:23.416012+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:58:48.172964+00:00 — TRAIN finished P3-H-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T10:58:54.083411+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 34 started.

- 2026-12-05T10:58:55.797841+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:58:55.924263+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 32 started.

- 2026-12-05T10:58:57.942170+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:58:58.063857+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 1 started.

- 2026-12-05T10:58:59.779657+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:59:59.965444+00:00 — P3 upload P3-R-a005-control-s1 attempt 24 started.

- 2026-12-05T11:00:01.721336+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:00:01.845244+00:00 — P3 upload P3-R-a005-control-s2 attempt 22 started.

- 2026-12-05T11:00:03.508868+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:00:33.683730+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 23 started.

- 2026-12-05T11:00:35.449635+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:00:35.570516+00:00 — P3 upload P3-T-sig-s1 attempt 16 started.

- 2026-12-05T11:00:37.233287+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:01:37.472645+00:00 — P3 upload P3-R-a010-control-s3 attempt 5 started.

- 2026-12-05T11:01:39.288139+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:01:39.401198+00:00 — P3 upload P3-T-blended-s2 attempt 23 started.

- 2026-12-05T11:01:41.113773+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:02:11.278749+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 30 started.

- 2026-12-05T11:02:13.136790+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:02:13.184348+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 5 started.

- 2026-12-05T11:02:14.898210+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:03:15.182294+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 31 started.

- 2026-12-05T11:03:16.901206+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:03:17.027092+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 7 started.

- 2026-12-05T11:03:18.686607+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:04:18.927393+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 15 started.

- 2026-12-05T11:04:20.642684+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:04:20.763952+00:00 — P3 upload P3-T-sig-s2 attempt 15 started.

- 2026-12-05T11:04:22.476720+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:05:22.650775+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 15 started.

- 2026-12-05T11:05:24.365287+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:06:54.592254+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 15 started.

- 2026-12-05T11:06:56.310674+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:07:56.553275+00:00 — P3 upload P3-R-a005-control-s3 attempt 13 started.

- 2026-12-05T11:07:58.263183+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:07:58.375297+00:00 — P3 upload P3-H-fp60-s1 attempt 5 started.

- 2026-12-05T11:08:00.041324+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:08:30.216993+00:00 — P3 upload P3-R-a010-control-s2 attempt 6 started.

- 2026-12-05T11:08:31.934919+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:09:32.178662+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 35 started.

- 2026-12-05T11:09:33.835605+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:09:33.989050+00:00 — P3 upload P3-T-wanet-s2 attempt 3 started.

- 2026-12-05T11:09:35.748057+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:11:06.053818+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 35 started.

- 2026-12-05T11:11:07.762472+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:11:07.884553+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 5 started.

- 2026-12-05T11:11:09.600821+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:12:09.838079+00:00 — P3 upload P3-T-wanet-s1 attempt 7 started.

- 2026-12-05T11:12:11.553393+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:12:41.732736+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 6 started.

- 2026-12-05T11:12:43.446591+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:13:13.741657+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 34 started.

- 2026-12-05T11:13:15.459726+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:13:15.679681+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 34 started.

- 2026-12-05T11:13:17.391395+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:13:17.551622+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 32 started.

- 2026-12-05T11:13:19.212706+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:13:19.331781+00:00 — P3 upload P3-H-fp60-s2 attempt 5 started.

- 2026-12-05T11:13:21.196309+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:21.375214+00:00 — P3 upload P3-H-tian8-s1 attempt 5 started.

- 2026-12-05T11:14:23.083710+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:23.120082+00:00 — P3 upload P3-H-tian8-s2 attempt 5 started.

- 2026-12-05T11:14:24.784631+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:24.829159+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 5 started.

- 2026-12-05T11:14:26.738333+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:26.784862+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 5 started.

- 2026-12-05T11:14:28.494124+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:28.535411+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 5 started.

- 2026-12-05T11:14:30.251054+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:16:00.553017+00:00 — P3 upload P3-R-a005-control-s4 attempt 7 started.

- 2026-12-05T11:16:02.267243+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:17:32.597746+00:00 — P3 upload P3-N-short20-s1 attempt 34 started.

- 2026-12-05T11:17:34.257014+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:18:04.435234+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 31 started.

- 2026-12-05T11:18:06.146824+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:18:36.323982+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 13 started.

- 2026-12-05T11:18:37.981370+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:18:38.024854+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 36 started.

- 2026-12-05T11:18:39.736546+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:18:39.788522+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 36 started.

- 2026-12-05T11:18:41.447124+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:11.550450+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:13.266941+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:13.319564+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:14.984204+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:15.028416+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:16.740220+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:16.791472+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:18.453034+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:18.498758+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:20.115560+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:20.161885+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 36 started.

- 2026-12-05T11:19:21.874562+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:19:52.031694+00:00 — P3 upload P3-T-blended-s3 attempt 23 started.

- 2026-12-05T11:19:53.696503+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:20:23.961889+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 34 started.

- 2026-12-05T11:20:25.676613+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:21:55.975309+00:00 — P3 upload P3-R-a010-control-s1 attempt 16 started.

- 2026-12-05T11:21:57.686175+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:22:27.882131+00:00 — P3 upload P3-N-short20-s2 attempt 34 started.

- 2026-12-05T11:22:29.596072+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:22:29.715722+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 2 started.

- 2026-12-05T11:22:31.432788+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:23:01.608478+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 25 started.

- 2026-12-05T11:23:03.324739+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:24:03.544762+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 22 started.

- 2026-12-05T11:24:05.209599+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:24:05.268775+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 34 started.

- 2026-12-05T11:24:06.984060+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:25:07.146950+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 34 started.

- 2026-12-05T11:25:08.859353+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:26:39.176728+00:00 — P3 upload P3-N-short20-s3 attempt 34 started.

- 2026-12-05T11:26:40.888008+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:26:40.944913+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 34 started.

- 2026-12-05T11:26:42.609523+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:27:12.809833+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 32 started.

- 2026-12-05T11:27:14.463353+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:27:14.585241+00:00 — P3 upload P3-T-blended-s1 attempt 25 started.

- 2026-12-05T11:27:16.297398+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:27:46.481983+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 15 started.

- 2026-12-05T11:27:48.246149+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:27:48.303469+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 34 started.

- 2026-12-05T11:27:50.015239+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:29:20.416152+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 35 started.

- 2026-12-05T11:29:22.130181+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:29:22.286319+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 33 started.

- 2026-12-05T11:29:23.997888+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:29:24.116329+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 2 started.

- 2026-12-05T11:29:25.829987+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:30:26.067396+00:00 — P3 upload P3-R-a005-control-s1 attempt 25 started.

- 2026-12-05T11:30:27.734525+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:30:27.854543+00:00 — P3 upload P3-R-a005-control-s2 attempt 23 started.

- 2026-12-05T11:30:29.568774+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:30:59.750002+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 24 started.

- 2026-12-05T11:31:01.466218+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:31:01.587849+00:00 — P3 upload P3-T-sig-s1 attempt 17 started.

- 2026-12-05T11:31:03.299234+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:32:03.534898+00:00 — P3 upload P3-R-a010-control-s3 attempt 6 started.

- 2026-12-05T11:32:05.193718+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:32:05.312861+00:00 — P3 upload P3-T-blended-s2 attempt 24 started.

- 2026-12-05T11:32:07.021671+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:32:37.192187+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 31 started.

- 2026-12-05T11:32:38.898923+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:32:38.950973+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 6 started.

- 2026-12-05T11:32:40.668384+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:33:40.923881+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 32 started.

- 2026-12-05T11:33:42.584983+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:33:42.707684+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 8 started.

- 2026-12-05T11:33:44.420069+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:34:44.644394+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 16 started.

- 2026-12-05T11:34:46.360752+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:34:46.476163+00:00 — P3 upload P3-T-sig-s2 attempt 16 started.

- 2026-12-05T11:34:48.237382+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:35:48.403744+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 16 started.

- 2026-12-05T11:35:50.119559+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:37:20.329947+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 16 started.

- 2026-12-05T11:37:22.043011+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:38:22.281156+00:00 — P3 upload P3-R-a005-control-s3 attempt 14 started.

- 2026-12-05T11:38:23.992852+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:38:24.101519+00:00 — P3 upload P3-H-fp60-s1 attempt 6 started.

- 2026-12-05T11:38:25.866887+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:38:56.048487+00:00 — P3 upload P3-R-a010-control-s2 attempt 7 started.

- 2026-12-05T11:38:57.812005+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:39:58.051490+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 36 started.

- 2026-12-05T11:39:59.712961+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:39:59.863544+00:00 — P3 upload P3-T-wanet-s2 attempt 4 started.

- 2026-12-05T11:40:01.575950+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:41:31.914620+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 36 started.

- 2026-12-05T11:41:33.631206+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:41:33.764423+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 6 started.

- 2026-12-05T11:41:35.482556+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:42:35.727876+00:00 — P3 upload P3-T-wanet-s1 attempt 8 started.

- 2026-12-05T11:42:37.442699+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:43:07.628083+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 7 started.

- 2026-12-05T11:43:09.290478+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:43:39.572413+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 35 started.

- 2026-12-05T11:43:41.432800+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:43:41.688324+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 35 started.

- 2026-12-05T11:43:43.449941+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:43:43.600645+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 33 started.

- 2026-12-05T11:43:45.263717+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:43:45.385081+00:00 — P3 upload P3-H-fp60-s2 attempt 6 started.

- 2026-12-05T11:43:47.097930+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:47.268500+00:00 — P3 upload P3-H-tian8-s1 attempt 6 started.

- 2026-12-05T11:44:48.931880+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:48.978157+00:00 — P3 upload P3-H-tian8-s2 attempt 6 started.

- 2026-12-05T11:44:50.687013+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:50.733828+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 6 started.

- 2026-12-05T11:44:52.444570+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:52.494819+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 6 started.

- 2026-12-05T11:44:54.156680+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:54.200697+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 6 started.

- 2026-12-05T11:44:55.912711+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:46:26.196380+00:00 — P3 upload P3-R-a005-control-s4 attempt 8 started.

- 2026-12-05T11:46:27.967872+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:47:58.281862+00:00 — P3 upload P3-N-short20-s1 attempt 35 started.

- 2026-12-05T11:48:00.049679+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:48:30.233325+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 32 started.

- 2026-12-05T11:48:31.947767+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:02.129223+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 14 started.

- 2026-12-05T11:49:03.836017+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:03.889685+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:05.705401+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:05.751846+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:07.464256+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:37.572128+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:39.286746+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:39.334633+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:40.991810+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:41.038489+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:42.748497+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:42.802197+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:44.464854+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:44.517970+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:46.231472+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:49:46.280401+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 37 started.

- 2026-12-05T11:49:47.940683+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:50:18.113147+00:00 — P3 upload P3-T-blended-s3 attempt 24 started.

- 2026-12-05T11:50:19.779585+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:50:50.056596+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 35 started.

- 2026-12-05T11:50:51.720245+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:52:22.026440+00:00 — P3 upload P3-R-a010-control-s1 attempt 17 started.

- 2026-12-05T11:52:23.736747+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:52:53.947398+00:00 — P3 upload P3-N-short20-s2 attempt 35 started.

- 2026-12-05T11:52:55.713197+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:52:55.833279+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 3 started.

- 2026-12-05T11:52:57.543936+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:53:27.723044+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 26 started.

- 2026-12-05T11:53:29.385770+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:54:29.615991+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 23 started.

- 2026-12-05T11:54:31.383036+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:54:31.439451+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 35 started.

- 2026-12-05T11:54:33.152860+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:54:37.240132+00:00 — TRAIN finished P3-H-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T11:55:03.608694+00:00 — P3 upload P3-H-quest4-s1 attempt 1 started.

- 2026-12-05T11:55:05.368953+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:55:35.479666+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 35 started.

- 2026-12-05T11:55:37.145633+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:57:07.482598+00:00 — P3 upload P3-N-short20-s3 attempt 35 started.

- 2026-12-05T11:57:09.148525+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:57:09.205700+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 35 started.

- 2026-12-05T11:57:11.068168+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:57:41.249392+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 33 started.

- 2026-12-05T11:57:42.967726+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:57:43.089837+00:00 — P3 upload P3-T-blended-s1 attempt 26 started.

- 2026-12-05T11:57:44.802165+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:58:14.986334+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 16 started.

- 2026-12-05T11:58:16.744352+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:58:16.800080+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 35 started.

- 2026-12-05T11:58:18.515684+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:58:34.105958+00:00 — TRAIN finished P3-M-iao-mixed-control-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T11:58:34.826272+00:00 — Launching TRAIN P3-M-iao-mixed-qcb-s2 attempt=1 GPU=1.

- 2026-12-05T11:58:34.878722+00:00 — Launching TRAIN P3-M-iao-mixed-control-s2 attempt=1 GPU=2.

- 2026-12-05T11:58:34.925034+00:00 — Launching TRAIN P3-M-iao-mixed-qcb-s3 attempt=1 GPU=3.

- 2026-12-05T11:58:46.285791+00:00 — Launching TRAIN P3-M-iao-mixed-control-s3 attempt=1 GPU=1.

- 2026-12-05T11:58:48.983092+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 1 started.

- 2026-12-05T11:58:50.745148+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:59:51.055076+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 36 started.

- 2026-12-05T11:59:52.721940+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:59:52.862024+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 34 started.

- 2026-12-05T11:59:54.523932+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:59:54.650677+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 3 started.

- 2026-12-05T11:59:56.357233+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:00:56.589548+00:00 — P3 upload P3-R-a005-control-s1 attempt 26 started.

- 2026-12-05T12:00:58.298754+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:00:58.411121+00:00 — P3 upload P3-R-a005-control-s2 attempt 24 started.

- 2026-12-05T12:01:00.170322+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:01:30.343064+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 25 started.

- 2026-12-05T12:01:32.105704+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:01:32.224892+00:00 — P3 upload P3-T-sig-s1 attempt 18 started.

- 2026-12-05T12:01:34.139254+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:02:34.377739+00:00 — P3 upload P3-R-a010-control-s3 attempt 7 started.

- 2026-12-05T12:02:36.096649+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:02:36.219150+00:00 — P3 upload P3-T-blended-s2 attempt 25 started.

- 2026-12-05T12:02:37.933569+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:03:08.122137+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 32 started.

- 2026-12-05T12:03:09.787801+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:03:09.842071+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 7 started.

- 2026-12-05T12:03:11.551647+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:04:11.800981+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 33 started.

- 2026-12-05T12:04:13.517608+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:04:13.638196+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 9 started.

- 2026-12-05T12:04:15.293762+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:05:15.546040+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 17 started.

- 2026-12-05T12:05:17.212804+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:05:17.326134+00:00 — P3 upload P3-T-sig-s2 attempt 17 started.

- 2026-12-05T12:05:19.085173+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:06:19.253174+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 17 started.

- 2026-12-05T12:06:20.910582+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:07:51.140782+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 17 started.

- 2026-12-05T12:07:52.858733+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:08:53.104565+00:00 — P3 upload P3-R-a005-control-s3 attempt 15 started.

- 2026-12-05T12:08:54.866706+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:08:54.980089+00:00 — P3 upload P3-H-fp60-s1 attempt 7 started.

- 2026-12-05T12:08:56.736899+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:09:26.917404+00:00 — P3 upload P3-R-a010-control-s2 attempt 8 started.

- 2026-12-05T12:09:28.637938+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:10:28.884411+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 37 started.

- 2026-12-05T12:10:30.600494+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:10:30.763680+00:00 — P3 upload P3-T-wanet-s2 attempt 5 started.

- 2026-12-05T12:10:32.476751+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:12:02.780248+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 37 started.

- 2026-12-05T12:12:04.492868+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:12:04.613259+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 7 started.

- 2026-12-05T12:12:06.326424+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:13:06.599476+00:00 — P3 upload P3-T-wanet-s1 attempt 9 started.

- 2026-12-05T12:13:08.314328+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:13:38.495635+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 8 started.

- 2026-12-05T12:13:40.260586+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:14:10.525076+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 36 started.

- 2026-12-05T12:14:12.232221+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:14:12.439488+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 36 started.

- 2026-12-05T12:14:14.154958+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:14:14.309416+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 34 started.

- 2026-12-05T12:14:16.072383+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:14:16.201072+00:00 — P3 upload P3-H-fp60-s2 attempt 7 started.

- 2026-12-05T12:14:17.912500+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:15:18.078498+00:00 — P3 upload P3-H-tian8-s1 attempt 7 started.

- 2026-12-05T12:15:19.791121+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:15:19.831252+00:00 — P3 upload P3-H-tian8-s2 attempt 7 started.

- 2026-12-05T12:15:21.546495+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:15:21.593197+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 7 started.

- 2026-12-05T12:15:23.305082+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:15:23.351716+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 7 started.

- 2026-12-05T12:15:25.015262+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:15:25.066335+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 7 started.

- 2026-12-05T12:15:26.773797+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:16:57.045061+00:00 — P3 upload P3-R-a005-control-s4 attempt 9 started.

- 2026-12-05T12:16:58.758589+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:18:29.050392+00:00 — P3 upload P3-N-short20-s1 attempt 36 started.

- 2026-12-05T12:18:30.766258+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:19:00.950564+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 33 started.

- 2026-12-05T12:19:02.666856+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:19:32.852239+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 15 started.

- 2026-12-05T12:19:34.562395+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:19:34.602965+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 38 started.

- 2026-12-05T12:19:36.316731+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:19:36.364133+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 38 started.

- 2026-12-05T12:19:38.074456+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:08.184255+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:09.902150+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:09.947645+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:11.656971+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:11.705698+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:13.355753+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:13.401585+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:15.109953+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:15.156524+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:16.868237+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:16.918944+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 38 started.

- 2026-12-05T12:20:18.579509+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:20:48.751089+00:00 — P3 upload P3-T-blended-s3 attempt 25 started.

- 2026-12-05T12:20:50.466501+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:21:20.741500+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 36 started.

- 2026-12-05T12:21:22.460863+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:22:52.778761+00:00 — P3 upload P3-R-a010-control-s1 attempt 18 started.

- 2026-12-05T12:22:54.546541+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:23:24.759682+00:00 — P3 upload P3-N-short20-s2 attempt 36 started.

- 2026-12-05T12:23:26.525098+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:23:26.645723+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 4 started.

- 2026-12-05T12:23:28.460183+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:23:58.632028+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 27 started.

- 2026-12-05T12:24:00.344635+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:25:00.585231+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 24 started.

- 2026-12-05T12:25:02.398650+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:25:02.447774+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 36 started.

- 2026-12-05T12:25:04.308720+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:25:34.475488+00:00 — P3 upload P3-H-quest4-s1 attempt 2 started.

- 2026-12-05T12:25:36.544026+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:26:06.653363+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 36 started.

- 2026-12-05T12:26:08.420393+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:27:38.706955+00:00 — P3 upload P3-N-short20-s3 attempt 36 started.

- 2026-12-05T12:27:40.420504+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:27:40.473319+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 36 started.

- 2026-12-05T12:27:42.187736+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:28:12.403887+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 34 started.

- 2026-12-05T12:28:14.169114+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:28:14.289986+00:00 — P3 upload P3-T-blended-s1 attempt 27 started.

- 2026-12-05T12:28:15.952875+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:28:46.127517+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 17 started.

- 2026-12-05T12:28:47.946395+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:28:48.003228+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 36 started.

- 2026-12-05T12:28:49.855217+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:29:20.018318+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 2 started.

- 2026-12-05T12:29:21.733601+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:30:06.663872+00:00 — TRAIN finished P3-H-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T12:30:22.307415+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 37 started.

- 2026-12-05T12:30:24.020842+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:30:24.149763+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 35 started.

- 2026-12-05T12:30:25.870221+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:30:25.995341+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 4 started.

- 2026-12-05T12:30:27.756933+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:30:27.876673+00:00 — P3 upload P3-H-quest4-s2 attempt 1 started.

- 2026-12-05T12:30:29.593197+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:30:59.774564+00:00 — P3 upload P3-R-a005-control-s1 attempt 27 started.

- 2026-12-05T12:31:01.491937+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:31:01.616485+00:00 — P3 upload P3-R-a005-control-s2 attempt 25 started.

- 2026-12-05T12:31:03.328471+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:31:33.509810+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 26 started.

- 2026-12-05T12:31:35.174483+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:31:35.301876+00:00 — P3 upload P3-T-sig-s1 attempt 19 started.

- 2026-12-05T12:31:37.171616+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:32:37.414945+00:00 — P3 upload P3-R-a010-control-s3 attempt 8 started.

- 2026-12-05T12:32:39.177795+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:32:39.295584+00:00 — P3 upload P3-T-blended-s2 attempt 26 started.

- 2026-12-05T12:32:40.959357+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:33:11.140320+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 33 started.

- 2026-12-05T12:33:12.805371+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:33:12.857412+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 8 started.

- 2026-12-05T12:33:14.522325+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:34:14.775683+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 34 started.

- 2026-12-05T12:34:16.495171+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:34:16.613367+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 10 started.

- 2026-12-05T12:34:18.278236+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:35:18.524208+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 18 started.

- 2026-12-05T12:35:20.242245+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:35:20.366829+00:00 — P3 upload P3-T-sig-s2 attempt 18 started.

- 2026-12-05T12:35:22.075867+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:36:22.256036+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 18 started.

- 2026-12-05T12:36:23.971070+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:37:54.199839+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 18 started.

- 2026-12-05T12:37:55.963001+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:38:56.182696+00:00 — P3 upload P3-R-a005-control-s3 attempt 16 started.

- 2026-12-05T12:38:57.947699+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:38:58.070501+00:00 — P3 upload P3-H-fp60-s1 attempt 8 started.

- 2026-12-05T12:38:59.734235+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:39:29.912847+00:00 — P3 upload P3-R-a010-control-s2 attempt 9 started.

- 2026-12-05T12:39:31.630321+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:40:31.921276+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 38 started.

- 2026-12-05T12:40:33.780613+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:40:33.942251+00:00 — P3 upload P3-T-wanet-s2 attempt 6 started.

- 2026-12-05T12:40:35.755991+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:42:06.072510+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 38 started.

- 2026-12-05T12:42:07.787711+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:42:07.919116+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 8 started.

- 2026-12-05T12:42:09.634986+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:43:09.928146+00:00 — P3 upload P3-T-wanet-s1 attempt 10 started.

- 2026-12-05T12:43:11.645769+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:43:41.832269+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 9 started.

- 2026-12-05T12:43:43.498335+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:13.780101+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 37 started.

- 2026-12-05T12:44:15.496975+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:15.726719+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 37 started.

- 2026-12-05T12:44:17.389954+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:17.526204+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 35 started.

- 2026-12-05T12:44:19.243794+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:19.365216+00:00 — P3 upload P3-H-fp60-s2 attempt 8 started.

- 2026-12-05T12:44:21.081184+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:45.664771+00:00 — TRAIN finished P3-R-a010-control-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T12:44:51.596080+00:00 — P3 upload P3-R-a010-control-s4 attempt 1 started.

- 2026-12-05T12:44:53.359798+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:45:23.474304+00:00 — P3 upload P3-H-tian8-s1 attempt 8 started.

- 2026-12-05T12:45:25.242932+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:45:25.294841+00:00 — P3 upload P3-H-tian8-s2 attempt 8 started.

- 2026-12-05T12:45:26.958672+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:45:27.005911+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 8 started.

- 2026-12-05T12:45:28.712236+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:45:28.758944+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 8 started.

- 2026-12-05T12:45:30.472706+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:45:30.517176+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 8 started.

- 2026-12-05T12:45:32.233159+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:47:02.522812+00:00 — P3 upload P3-R-a005-control-s4 attempt 10 started.

- 2026-12-05T12:47:04.287177+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:48:34.602608+00:00 — P3 upload P3-N-short20-s1 attempt 37 started.

- 2026-12-05T12:48:36.370713+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:49:06.553076+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 34 started.

- 2026-12-05T12:49:08.264570+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:49:38.449385+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 16 started.

- 2026-12-05T12:49:40.155365+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:49:40.207629+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 39 started.

- 2026-12-05T12:49:41.972344+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:49:42.021101+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 39 started.

- 2026-12-05T12:49:43.735191+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:13.846666+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:15.565151+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:15.617385+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:17.328875+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:17.374774+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:19.088411+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:19.135932+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:20.802576+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:20.854479+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:22.564566+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:22.612917+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 39 started.

- 2026-12-05T12:50:24.272383+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:50:54.429081+00:00 — P3 upload P3-T-blended-s3 attempt 26 started.

- 2026-12-05T12:50:56.090264+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:51:26.430643+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 37 started.

- 2026-12-05T12:51:28.098888+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:52:58.410713+00:00 — P3 upload P3-R-a010-control-s1 attempt 19 started.

- 2026-12-05T12:53:00.125116+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:53:30.304961+00:00 — P3 upload P3-N-short20-s2 attempt 37 started.

- 2026-12-05T12:53:32.015331+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:53:32.138367+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 5 started.

- 2026-12-05T12:53:33.850092+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:54:04.023366+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 28 started.

- 2026-12-05T12:54:05.739478+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:55:05.983886+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 25 started.

- 2026-12-05T12:55:07.694258+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:55:07.754946+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 37 started.

- 2026-12-05T12:55:09.421719+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:55:39.606137+00:00 — P3 upload P3-H-quest4-s1 attempt 3 started.

- 2026-12-05T12:55:41.323812+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:56:11.448022+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 37 started.

- 2026-12-05T12:56:13.164417+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:57:43.434927+00:00 — P3 upload P3-N-short20-s3 attempt 37 started.

- 2026-12-05T12:57:45.196873+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:57:45.252755+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 37 started.

- 2026-12-05T12:57:47.016119+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:58:17.228075+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 35 started.

- 2026-12-05T12:58:18.949937+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:58:19.072404+00:00 — P3 upload P3-T-blended-s1 attempt 28 started.

- 2026-12-05T12:58:20.792329+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:58:50.975802+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 18 started.

- 2026-12-05T12:58:52.690610+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:58:52.741694+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 37 started.

- 2026-12-05T12:58:54.397368+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:59:24.572677+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 3 started.

- 2026-12-05T12:59:26.237248+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:00:26.548686+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 38 started.

- 2026-12-05T13:00:28.462816+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:00:28.624223+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 36 started.

- 2026-12-05T13:00:30.288694+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:00:30.405679+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 5 started.

- 2026-12-05T13:00:32.069727+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:00:32.189784+00:00 — P3 upload P3-H-quest4-s2 attempt 2 started.

- 2026-12-05T13:00:33.901719+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:01:04.079687+00:00 — P3 upload P3-R-a005-control-s1 attempt 28 started.

- 2026-12-05T13:01:05.748748+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:01:05.872359+00:00 — P3 upload P3-R-a005-control-s2 attempt 26 started.

- 2026-12-05T13:01:07.591118+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:01:37.764200+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 27 started.

- 2026-12-05T13:01:39.673307+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:01:39.787079+00:00 — P3 upload P3-T-sig-s1 attempt 20 started.

- 2026-12-05T13:01:41.605316+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:02:41.850110+00:00 — P3 upload P3-R-a010-control-s3 attempt 9 started.

- 2026-12-05T13:02:43.664047+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:02:43.782552+00:00 — P3 upload P3-T-blended-s2 attempt 27 started.

- 2026-12-05T13:02:45.543432+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:03:15.726991+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 34 started.

- 2026-12-05T13:03:17.494239+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:03:17.554384+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 9 started.

- 2026-12-05T13:03:19.319137+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:04:19.593285+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 35 started.

- 2026-12-05T13:04:21.254144+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:04:21.379467+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 11 started.

- 2026-12-05T13:04:23.091853+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:05:23.333515+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 19 started.

- 2026-12-05T13:05:25.048287+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:05:25.173148+00:00 — P3 upload P3-T-sig-s2 attempt 19 started.

- 2026-12-05T13:05:26.889644+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:06:27.074172+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 19 started.

- 2026-12-05T13:06:28.794942+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:07:59.027752+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 19 started.

- 2026-12-05T13:08:00.790533+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:09:01.039401+00:00 — P3 upload P3-R-a005-control-s3 attempt 17 started.

- 2026-12-05T13:09:02.757732+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:09:02.873670+00:00 — P3 upload P3-H-fp60-s1 attempt 9 started.

- 2026-12-05T13:09:04.741368+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:09:34.924491+00:00 — P3 upload P3-R-a010-control-s2 attempt 10 started.

- 2026-12-05T13:09:36.639116+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:10:36.929018+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 39 started.

- 2026-12-05T13:10:38.647473+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:10:38.818458+00:00 — P3 upload P3-T-wanet-s2 attempt 7 started.

- 2026-12-05T13:10:40.489438+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:12:10.819209+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 39 started.

- 2026-12-05T13:12:12.581385+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:12:12.708679+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 9 started.

- 2026-12-05T13:12:14.473705+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:13:14.758212+00:00 — P3 upload P3-T-wanet-s1 attempt 11 started.

- 2026-12-05T13:13:16.474320+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:13:46.657793+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 10 started.

- 2026-12-05T13:13:48.527180+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:18.816801+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 38 started.

- 2026-12-05T13:14:20.582470+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:20.794273+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 38 started.

- 2026-12-05T13:14:22.713621+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:22.843916+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 36 started.

- 2026-12-05T13:14:24.608181+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:24.729521+00:00 — P3 upload P3-H-fp60-s2 attempt 9 started.

- 2026-12-05T13:14:26.445235+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:56.634195+00:00 — P3 upload P3-R-a010-control-s4 attempt 2 started.

- 2026-12-05T13:14:58.357029+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:15:28.474387+00:00 — P3 upload P3-H-tian8-s1 attempt 9 started.

- 2026-12-05T13:15:30.192901+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:15:30.239798+00:00 — P3 upload P3-H-tian8-s2 attempt 9 started.

- 2026-12-05T13:15:31.954258+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:15:32.005169+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 9 started.

- 2026-12-05T13:15:33.714673+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:15:33.764427+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 9 started.

- 2026-12-05T13:15:35.478897+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:15:35.529040+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 9 started.

- 2026-12-05T13:15:37.190616+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:17:07.491989+00:00 — P3 upload P3-R-a005-control-s4 attempt 11 started.

- 2026-12-05T13:17:09.256588+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:18:39.575321+00:00 — P3 upload P3-N-short20-s1 attempt 38 started.

- 2026-12-05T13:18:41.240312+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:19:11.420408+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 35 started.

- 2026-12-05T13:19:13.132694+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:19:43.319553+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 17 started.

- 2026-12-05T13:19:45.078842+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:19:45.126760+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 40 started.

- 2026-12-05T13:19:46.839378+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:19:46.889092+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 40 started.

- 2026-12-05T13:19:48.602194+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:18.712590+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:20.476431+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:20.526632+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:22.237170+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:22.282822+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:24.002583+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:24.053627+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:25.721806+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:25.765610+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:27.483480+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:27.532861+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 40 started.

- 2026-12-05T13:20:29.246497+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:20:59.420115+00:00 — P3 upload P3-T-blended-s3 attempt 27 started.

- 2026-12-05T13:21:01.137433+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:21:31.441769+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 38 started.

- 2026-12-05T13:21:33.156645+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:23:03.473699+00:00 — P3 upload P3-R-a010-control-s1 attempt 20 started.

- 2026-12-05T13:23:05.188328+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:23:35.386915+00:00 — P3 upload P3-N-short20-s2 attempt 38 started.

- 2026-12-05T13:23:37.046252+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:23:37.177743+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 6 started.

- 2026-12-05T13:23:38.888178+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:24:09.068026+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 29 started.

- 2026-12-05T13:24:10.784901+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:25:11.025374+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 26 started.

- 2026-12-05T13:25:12.789033+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:25:12.849866+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 38 started.

- 2026-12-05T13:25:14.665821+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:25:44.841906+00:00 — P3 upload P3-H-quest4-s1 attempt 4 started.

- 2026-12-05T13:25:46.563830+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:26:16.684005+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 38 started.

- 2026-12-05T13:26:18.599696+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:27:48.914100+00:00 — P3 upload P3-N-short20-s3 attempt 38 started.

- 2026-12-05T13:27:50.628651+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:27:50.691249+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 38 started.

- 2026-12-05T13:27:52.362160+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:28:22.581619+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 36 started.

- 2026-12-05T13:28:24.351776+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:28:24.483935+00:00 — P3 upload P3-T-blended-s1 attempt 29 started.

- 2026-12-05T13:28:26.196102+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:28:56.407129+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 19 started.

- 2026-12-05T13:28:58.075575+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:28:58.129276+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 38 started.

- 2026-12-05T13:28:59.996160+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:29:30.169660+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 4 started.

- 2026-12-05T13:29:31.839781+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:30:32.130408+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 39 started.

- 2026-12-05T13:30:33.801794+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:30:33.933081+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 37 started.

- 2026-12-05T13:30:35.647752+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:30:35.772832+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 6 started.

- 2026-12-05T13:30:37.437540+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:30:37.562089+00:00 — P3 upload P3-H-quest4-s2 attempt 3 started.

- 2026-12-05T13:30:39.275572+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:31:09.451568+00:00 — P3 upload P3-R-a005-control-s1 attempt 29 started.

- 2026-12-05T13:31:11.166631+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:31:11.289230+00:00 — P3 upload P3-R-a005-control-s2 attempt 27 started.

- 2026-12-05T13:31:13.001834+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:31:43.174125+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 28 started.

- 2026-12-05T13:31:44.892046+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:31:45.020794+00:00 — P3 upload P3-T-sig-s1 attempt 21 started.

- 2026-12-05T13:31:46.683603+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:32:46.926348+00:00 — P3 upload P3-R-a010-control-s3 attempt 10 started.

- 2026-12-05T13:32:48.641442+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:32:48.755242+00:00 — P3 upload P3-T-blended-s2 attempt 28 started.

- 2026-12-05T13:32:50.567506+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:33:20.758232+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 35 started.

- 2026-12-05T13:33:22.468532+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:33:22.526789+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 10 started.

- 2026-12-05T13:33:24.341904+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:34:24.592662+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 36 started.

- 2026-12-05T13:34:26.309031+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:34:26.432583+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 12 started.

- 2026-12-05T13:34:28.147547+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:35:28.389046+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 20 started.

- 2026-12-05T13:35:30.104725+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:35:30.228964+00:00 — P3 upload P3-T-sig-s2 attempt 20 started.

- 2026-12-05T13:35:31.993514+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:36:32.165925+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 20 started.

- 2026-12-05T13:36:33.978272+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:38:04.213290+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 20 started.

- 2026-12-05T13:38:05.977509+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:39:06.217447+00:00 — P3 upload P3-R-a005-control-s3 attempt 18 started.

- 2026-12-05T13:39:07.936650+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:39:08.050504+00:00 — P3 upload P3-H-fp60-s1 attempt 10 started.

- 2026-12-05T13:39:09.767015+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:39:39.945147+00:00 — P3 upload P3-R-a010-control-s2 attempt 11 started.

- 2026-12-05T13:39:41.604071+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:40:41.861498+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 40 started.

- 2026-12-05T13:40:43.680956+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:40:43.848209+00:00 — P3 upload P3-T-wanet-s2 attempt 8 started.

- 2026-12-05T13:40:45.615224+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:42:15.959898+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 40 started.

- 2026-12-05T13:42:17.677006+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:42:17.806960+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 10 started.

- 2026-12-05T13:42:19.673634+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:43:19.938182+00:00 — P3 upload P3-T-wanet-s1 attempt 12 started.

- 2026-12-05T13:43:21.659640+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:43:51.832483+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 11 started.

- 2026-12-05T13:43:53.598927+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:44:23.887288+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 39 started.

- 2026-12-05T13:44:25.651343+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:44:25.893536+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 39 started.

- 2026-12-05T13:44:27.660553+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:44:27.798196+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 37 started.

- 2026-12-05T13:44:29.514131+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:44:29.635785+00:00 — P3 upload P3-H-fp60-s2 attempt 10 started.

- 2026-12-05T13:44:31.345196+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:01.527022+00:00 — P3 upload P3-R-a010-control-s4 attempt 3 started.

- 2026-12-05T13:45:03.445526+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:33.560817+00:00 — P3 upload P3-H-tian8-s1 attempt 10 started.

- 2026-12-05T13:45:35.326215+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:35.378493+00:00 — P3 upload P3-H-tian8-s2 attempt 10 started.

- 2026-12-05T13:45:37.096682+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:37.147825+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 10 started.

- 2026-12-05T13:45:38.860288+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:38.911466+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 10 started.

- 2026-12-05T13:45:40.574341+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:45:40.621473+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 10 started.

- 2026-12-05T13:45:42.287130+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:47:12.582558+00:00 — P3 upload P3-R-a005-control-s4 attempt 12 started.

- 2026-12-05T13:47:14.245147+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:48:44.570995+00:00 — P3 upload P3-N-short20-s1 attempt 39 started.

- 2026-12-05T13:48:46.388663+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:49:16.575335+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 36 started.

- 2026-12-05T13:49:18.288393+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:49:48.476258+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 18 started.

- 2026-12-05T13:49:50.341769+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:49:50.400970+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 41 started.

- 2026-12-05T13:49:52.270378+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:49:52.325462+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 41 started.

- 2026-12-05T13:49:54.190203+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:24.307776+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:26.124273+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:26.175394+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:28.042511+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:28.092867+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:29.962835+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:30.019316+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:31.833530+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:31.885835+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:33.706904+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:50:33.759417+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 41 started.

- 2026-12-05T13:50:35.626964+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:51:05.803612+00:00 — P3 upload P3-T-blended-s3 attempt 28 started.

- 2026-12-05T13:51:07.675522+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:51:37.946180+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 39 started.

- 2026-12-05T13:51:39.661897+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:53:09.981764+00:00 — P3 upload P3-R-a010-control-s1 attempt 21 started.

- 2026-12-05T13:53:11.694306+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:53:41.912861+00:00 — P3 upload P3-N-short20-s2 attempt 39 started.

- 2026-12-05T13:53:43.632508+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:53:43.753314+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 7 started.

- 2026-12-05T13:53:45.466821+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:54:15.640621+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 30 started.

- 2026-12-05T13:54:17.307192+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:55:17.555299+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 27 started.

- 2026-12-05T13:55:19.273231+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:55:19.330773+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 39 started.

- 2026-12-05T13:55:21.043633+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:55:51.217867+00:00 — P3 upload P3-H-quest4-s1 attempt 5 started.

- 2026-12-05T13:55:52.931800+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:56:23.052389+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 39 started.

- 2026-12-05T13:56:24.821743+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:57:55.123592+00:00 — P3 upload P3-N-short20-s3 attempt 39 started.

- 2026-12-05T13:57:56.984025+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:57:57.037262+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 39 started.

- 2026-12-05T13:57:58.849566+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:58:29.041982+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 37 started.

- 2026-12-05T13:58:30.811933+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:58:30.933011+00:00 — P3 upload P3-T-blended-s1 attempt 30 started.

- 2026-12-05T13:58:32.653447+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:59:02.835487+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 20 started.

- 2026-12-05T13:59:04.652565+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:59:04.714235+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 39 started.

- 2026-12-05T13:59:06.431777+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:59:36.612117+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 5 started.

- 2026-12-05T13:59:38.532060+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:00:38.821043+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 40 started.

- 2026-12-05T14:00:40.543477+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:00:40.675357+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 38 started.

- 2026-12-05T14:00:42.340816+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:00:42.465049+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 7 started.

- 2026-12-05T14:00:44.181597+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:00:44.300377+00:00 — P3 upload P3-H-quest4-s2 attempt 4 started.

- 2026-12-05T14:00:45.965812+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:01:16.122384+00:00 — P3 upload P3-R-a005-control-s1 attempt 30 started.

- 2026-12-05T14:01:17.841964+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:01:17.954953+00:00 — P3 upload P3-R-a005-control-s2 attempt 28 started.

- 2026-12-05T14:01:19.867686+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:01:50.052654+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 29 started.

- 2026-12-05T14:01:51.779239+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:01:51.900856+00:00 — P3 upload P3-T-sig-s1 attempt 22 started.

- 2026-12-05T14:01:53.569391+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:02:53.816021+00:00 — P3 upload P3-R-a010-control-s3 attempt 11 started.

- 2026-12-05T14:02:55.529079+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:02:55.655077+00:00 — P3 upload P3-T-blended-s2 attempt 29 started.

- 2026-12-05T14:02:57.322412+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:03:27.508436+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 36 started.

- 2026-12-05T14:03:29.179576+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:03:29.232873+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 11 started.

- 2026-12-05T14:03:30.947097+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:04:31.168011+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 37 started.

- 2026-12-05T14:04:32.826112+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:04:32.952002+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 13 started.

- 2026-12-05T14:04:34.666445+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:05:34.898540+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 21 started.

- 2026-12-05T14:05:36.618232+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:05:36.748232+00:00 — P3 upload P3-T-sig-s2 attempt 21 started.

- 2026-12-05T14:05:38.512666+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:06:38.697827+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 21 started.

- 2026-12-05T14:06:40.466358+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:08:10.714590+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 21 started.

- 2026-12-05T14:08:12.586428+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:09:12.834334+00:00 — P3 upload P3-R-a005-control-s3 attempt 19 started.

- 2026-12-05T14:09:14.547872+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:09:14.665395+00:00 — P3 upload P3-H-fp60-s1 attempt 11 started.

- 2026-12-05T14:09:16.379608+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:09:24.616433+00:00 — TRAIN finished P3-M-iao-mixed-control-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T14:09:46.917704+00:00 — P3 upload P3-R-a010-control-s2 attempt 12 started.

- 2026-12-05T14:09:48.578560+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:09:48.705759+00:00 — P3 upload P3-M-iao-mixed-control-s2 attempt 1 started.

- 2026-12-05T14:09:50.477251+00:00 — P3 upload failed P3-M-iao-mixed-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:10:50.731786+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 41 started.

- 2026-12-05T14:10:52.448264+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:10:52.615391+00:00 — P3 upload P3-T-wanet-s2 attempt 9 started.

- 2026-12-05T14:10:54.382352+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:12:24.727056+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 41 started.

- 2026-12-05T14:12:26.394315+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:12:26.517376+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 11 started.

- 2026-12-05T14:12:28.233186+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:13:28.508801+00:00 — P3 upload P3-T-wanet-s1 attempt 13 started.

- 2026-12-05T14:13:30.429306+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:14:00.586520+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 12 started.

- 2026-12-05T14:14:02.505359+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:14:32.827933+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 40 started.

- 2026-12-05T14:14:34.644069+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:14:34.867326+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 40 started.

- 2026-12-05T14:14:36.584279+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:14:36.721601+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 38 started.

- 2026-12-05T14:14:38.493106+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:14:38.618919+00:00 — P3 upload P3-H-fp60-s2 attempt 11 started.

- 2026-12-05T14:14:40.335683+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:10.511586+00:00 — P3 upload P3-R-a010-control-s4 attempt 4 started.

- 2026-12-05T14:15:12.276038+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:42.392926+00:00 — P3 upload P3-H-tian8-s1 attempt 11 started.

- 2026-12-05T14:15:44.207285+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:44.255570+00:00 — P3 upload P3-H-tian8-s2 attempt 11 started.

- 2026-12-05T14:15:46.320916+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:46.369923+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 11 started.

- 2026-12-05T14:15:48.187661+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:48.236575+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 11 started.

- 2026-12-05T14:15:50.042831+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:50.093241+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 11 started.

- 2026-12-05T14:15:51.958083+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:17:22.252985+00:00 — P3 upload P3-R-a005-control-s4 attempt 13 started.

- 2026-12-05T14:17:23.922065+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:18:54.235025+00:00 — P3 upload P3-N-short20-s1 attempt 40 started.

- 2026-12-05T14:18:56.100914+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:19:26.283200+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 37 started.

- 2026-12-05T14:19:28.051216+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:19:58.239705+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 19 started.

- 2026-12-05T14:20:00.011884+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:00.070023+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:01.836381+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:01.882190+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:03.651886+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:33.755067+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:35.471509+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:35.522613+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:37.240914+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:37.291295+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:39.051421+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:39.106362+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:40.818691+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:40.869569+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:42.582808+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:20:42.637031+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 42 started.

- 2026-12-05T14:20:44.347853+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:21:14.492366+00:00 — P3 upload P3-T-blended-s3 attempt 29 started.

- 2026-12-05T14:21:16.208237+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:21:46.504903+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 40 started.

- 2026-12-05T14:21:48.222840+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:23:18.532098+00:00 — P3 upload P3-R-a010-control-s1 attempt 22 started.

- 2026-12-05T14:23:20.246420+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:23:48.013850+00:00 — TRAIN finished P3-M-iao-mixed-qcb-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T14:23:50.775080+00:00 — P3 upload P3-N-short20-s2 attempt 40 started.

- 2026-12-05T14:23:52.492315+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:23:52.618901+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 8 started.

- 2026-12-05T14:23:54.332258+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:23:54.454279+00:00 — P3 upload P3-M-iao-mixed-qcb-s3 attempt 1 started.

- 2026-12-05T14:23:56.166568+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:24:26.345752+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 31 started.

- 2026-12-05T14:24:28.061426+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:25:28.310789+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 28 started.

- 2026-12-05T14:25:29.982908+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:25:30.034066+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 40 started.

- 2026-12-05T14:25:31.749711+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:26:01.928049+00:00 — P3 upload P3-H-quest4-s1 attempt 6 started.

- 2026-12-05T14:26:03.747699+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:26:33.860931+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 40 started.

- 2026-12-05T14:26:35.576939+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:28:05.921443+00:00 — P3 upload P3-N-short20-s3 attempt 40 started.

- 2026-12-05T14:28:07.691217+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:28:07.756900+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 40 started.

- 2026-12-05T14:28:09.528603+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:28:39.744054+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 38 started.

- 2026-12-05T14:28:41.514150+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:28:41.643444+00:00 — P3 upload P3-T-blended-s1 attempt 31 started.

- 2026-12-05T14:28:43.408268+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:29:13.592998+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 21 started.

- 2026-12-05T14:29:15.257764+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:29:15.323908+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 40 started.

- 2026-12-05T14:29:17.042756+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:29:47.222017+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 6 started.

- 2026-12-05T14:29:49.087523+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:30:49.421406+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 41 started.

- 2026-12-05T14:30:51.132728+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:30:51.272757+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 39 started.

- 2026-12-05T14:30:52.940954+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:30:53.074267+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 8 started.

- 2026-12-05T14:30:54.793263+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:30:54.915016+00:00 — P3 upload P3-H-quest4-s2 attempt 5 started.

- 2026-12-05T14:30:56.679029+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:31:26.863731+00:00 — P3 upload P3-R-a005-control-s1 attempt 31 started.

- 2026-12-05T14:31:28.581184+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:31:28.708035+00:00 — P3 upload P3-R-a005-control-s2 attempt 29 started.

- 2026-12-05T14:31:30.423898+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:32:00.584508+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 30 started.

- 2026-12-05T14:32:02.351838+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:32:02.477757+00:00 — P3 upload P3-T-sig-s1 attempt 23 started.

- 2026-12-05T14:32:04.193310+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:33:04.445858+00:00 — P3 upload P3-R-a010-control-s3 attempt 12 started.

- 2026-12-05T14:33:06.264847+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:33:06.381256+00:00 — P3 upload P3-T-blended-s2 attempt 30 started.

- 2026-12-05T14:33:08.097522+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:33:38.276006+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 37 started.

- 2026-12-05T14:33:39.993277+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:33:40.055631+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 12 started.

- 2026-12-05T14:33:41.774235+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:34:42.034026+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 38 started.

- 2026-12-05T14:34:43.753666+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:34:43.886079+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 14 started.

- 2026-12-05T14:34:45.604672+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:35:45.858065+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 22 started.

- 2026-12-05T14:35:47.579480+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:35:47.706538+00:00 — P3 upload P3-T-sig-s2 attempt 22 started.

- 2026-12-05T14:35:49.424267+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:36:49.606563+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 22 started.

- 2026-12-05T14:36:51.325668+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:38:21.579205+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 22 started.

- 2026-12-05T14:38:23.297377+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:39:23.546465+00:00 — P3 upload P3-R-a005-control-s3 attempt 20 started.

- 2026-12-05T14:39:25.268285+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:39:25.386901+00:00 — P3 upload P3-H-fp60-s1 attempt 12 started.

- 2026-12-05T14:39:27.101952+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:39:57.291047+00:00 — P3 upload P3-R-a010-control-s2 attempt 13 started.

- 2026-12-05T14:39:59.008018+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:39:59.131814+00:00 — P3 upload P3-M-iao-mixed-control-s2 attempt 2 started.

- 2026-12-05T14:40:00.847023+00:00 — P3 upload failed P3-M-iao-mixed-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:41:01.109760+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 42 started.

- 2026-12-05T14:41:02.770599+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:41:02.930160+00:00 — P3 upload P3-T-wanet-s2 attempt 10 started.

- 2026-12-05T14:41:04.848898+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:42:35.211331+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 42 started.

- 2026-12-05T14:42:36.927405+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:42:37.051271+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 12 started.

- 2026-12-05T14:42:38.764858+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:43:39.049675+00:00 — P3 upload P3-T-wanet-s1 attempt 14 started.

- 2026-12-05T14:43:40.764637+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:44:10.955040+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 13 started.

- 2026-12-05T14:44:12.772753+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:44:43.117002+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 41 started.

- 2026-12-05T14:44:44.832759+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:44:45.063117+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 41 started.

- 2026-12-05T14:44:46.774319+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:44:46.951894+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 39 started.

- 2026-12-05T14:44:48.719313+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:44:48.839984+00:00 — P3 upload P3-H-fp60-s2 attempt 12 started.

- 2026-12-05T14:44:50.555443+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:20.737739+00:00 — P3 upload P3-R-a010-control-s4 attempt 5 started.

- 2026-12-05T14:45:22.457029+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:52.574203+00:00 — P3 upload P3-H-tian8-s1 attempt 12 started.

- 2026-12-05T14:45:54.291874+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:54.341204+00:00 — P3 upload P3-H-tian8-s2 attempt 12 started.

- 2026-12-05T14:45:56.060950+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:56.112166+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 12 started.

- 2026-12-05T14:45:57.825151+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:57.870520+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 12 started.

- 2026-12-05T14:45:59.589597+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:59.641485+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 12 started.

- 2026-12-05T14:46:01.302770+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:47:31.613304+00:00 — P3 upload P3-R-a005-control-s4 attempt 14 started.

- 2026-12-05T14:47:33.330196+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:49:03.703685+00:00 — P3 upload P3-N-short20-s1 attempt 41 started.

- 2026-12-05T14:49:05.421101+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:49:35.608125+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 38 started.

- 2026-12-05T14:49:37.376457+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:07.566790+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 20 started.

- 2026-12-05T14:50:09.285574+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:09.347058+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:11.065128+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:11.124966+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:12.795593+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:42.909976+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:44.829314+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:44.883948+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:46.599069+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:46.650085+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:48.365229+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:48.414460+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:50.076982+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:50.125339+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:51.843248+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:50:51.901610+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 43 started.

- 2026-12-05T14:50:53.623744+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:51:23.802974+00:00 — P3 upload P3-T-blended-s3 attempt 30 started.

- 2026-12-05T14:51:25.524461+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:51:55.859802+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 41 started.

- 2026-12-05T14:51:57.533505+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:53:27.866191+00:00 — P3 upload P3-R-a010-control-s1 attempt 23 started.

- 2026-12-05T14:53:29.634373+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:53:59.857991+00:00 — P3 upload P3-N-short20-s2 attempt 41 started.

- 2026-12-05T14:54:01.922997+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:54:02.041641+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 9 started.

- 2026-12-05T14:54:03.903656+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:54:04.027251+00:00 — P3 upload P3-M-iao-mixed-qcb-s3 attempt 2 started.

- 2026-12-05T14:54:05.894144+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:54:36.072102+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 32 started.

- 2026-12-05T14:54:37.892573+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:55:38.148838+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 29 started.

- 2026-12-05T14:55:39.919369+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:55:39.983536+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 41 started.

- 2026-12-05T14:55:41.748525+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:56:11.926769+00:00 — P3 upload P3-H-quest4-s1 attempt 7 started.

- 2026-12-05T14:56:13.741411+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:56:43.859930+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 41 started.

- 2026-12-05T14:56:45.523179+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:58:15.877047+00:00 — P3 upload P3-N-short20-s3 attempt 41 started.

- 2026-12-05T14:58:17.594306+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:58:17.657303+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 41 started.

- 2026-12-05T14:58:19.426426+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:58:49.617025+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 39 started.

- 2026-12-05T14:58:51.338437+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:58:51.461368+00:00 — P3 upload P3-T-blended-s1 attempt 32 started.

- 2026-12-05T14:58:53.176890+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:59:23.374358+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 22 started.

- 2026-12-05T14:59:25.045916+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:59:25.108517+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 41 started.

- 2026-12-05T14:59:26.873354+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:59:57.057819+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 7 started.

- 2026-12-05T14:59:58.767757+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:00:59.106433+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 42 started.

- 2026-12-05T15:01:00.819234+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:01:00.974370+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 40 started.

- 2026-12-05T15:01:02.640956+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:01:02.770308+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 9 started.

- 2026-12-05T15:01:04.485409+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:01:04.615160+00:00 — P3 upload P3-H-quest4-s2 attempt 6 started.

- 2026-12-05T15:01:06.883556+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:01:37.067148+00:00 — P3 upload P3-R-a005-control-s1 attempt 32 started.

- 2026-12-05T15:01:38.783900+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:01:38.901799+00:00 — P3 upload P3-R-a005-control-s2 attempt 30 started.

- 2026-12-05T15:01:40.620497+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:02:10.809166+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 31 started.

- 2026-12-05T15:02:12.578840+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:02:12.704890+00:00 — P3 upload P3-T-sig-s1 attempt 24 started.

- 2026-12-05T15:02:14.374900+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:03:14.631156+00:00 — P3 upload P3-R-a010-control-s3 attempt 13 started.

- 2026-12-05T15:03:16.448897+00:00 — P3 upload failed P3-R-a010-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:03:16.572921+00:00 — P3 upload P3-T-blended-s2 attempt 31 started.

- 2026-12-05T15:03:18.388103+00:00 — P3 upload failed P3-T-blended-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:03:48.575398+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 38 started.

- 2026-12-05T15:03:50.296769+00:00 — P3 upload failed P3-N-quest4-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:03:50.355651+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 13 started.

- 2026-12-05T15:03:52.025399+00:00 — P3 upload failed smoke_P3-H-fp60-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:04:52.315660+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 39 started.

- 2026-12-05T15:04:54.032196+00:00 — P3 upload failed P3-N-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:04:54.155266+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 15 started.

- 2026-12-05T15:04:55.873569+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:05:56.107002+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 23 started.

- 2026-12-05T15:05:57.829686+00:00 — P3 upload failed P3-R-a010-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:05:57.957014+00:00 — P3 upload P3-T-sig-s2 attempt 23 started.

- 2026-12-05T15:05:59.923633+00:00 — P3 upload failed P3-T-sig-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:07:00.111249+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 23 started.

- 2026-12-05T15:07:01.881334+00:00 — P3 upload failed smoke_P3-M-iao-mixed-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:08:32.137858+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 23 started.

- 2026-12-05T15:08:33.908077+00:00 — P3 upload failed smoke_P3-M-iao-mixed-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:09:34.149741+00:00 — P3 upload P3-R-a005-control-s3 attempt 21 started.

- 2026-12-05T15:09:35.870530+00:00 — P3 upload failed P3-R-a005-control-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:09:35.994710+00:00 — P3 upload P3-H-fp60-s1 attempt 13 started.

- 2026-12-05T15:09:37.706495+00:00 — P3 upload failed P3-H-fp60-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:10:07.899592+00:00 — P3 upload P3-R-a010-control-s2 attempt 14 started.

- 2026-12-05T15:10:09.617681+00:00 — P3 upload failed P3-R-a010-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:10:09.750468+00:00 — P3 upload P3-M-iao-mixed-control-s2 attempt 3 started.

- 2026-12-05T15:10:11.521229+00:00 — P3 upload failed P3-M-iao-mixed-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:11:11.767155+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 43 started.

- 2026-12-05T15:11:13.431493+00:00 — P3 upload failed P3-N-qat-iao4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:11:13.593590+00:00 — P3 upload P3-T-wanet-s2 attempt 11 started.

- 2026-12-05T15:11:15.362272+00:00 — P3 upload failed P3-T-wanet-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:12:45.718110+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 43 started.

- 2026-12-05T15:12:47.491098+00:00 — P3 upload failed P3-N-qat-iao4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:12:47.617006+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 13 started.

- 2026-12-05T15:12:49.343529+00:00 — P3 upload failed P3-R-a010-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:13:49.643690+00:00 — P3 upload P3-T-wanet-s1 attempt 15 started.

- 2026-12-05T15:13:51.319193+00:00 — P3 upload failed P3-T-wanet-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:14:21.506627+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 14 started.

- 2026-12-05T15:14:23.221381+00:00 — P3 upload failed P3-R-a010-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:14:53.562649+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 42 started.

- 2026-12-05T15:14:55.326677+00:00 — P3 upload failed P3-N-qat-efrap4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:14:55.600158+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 42 started.

- 2026-12-05T15:14:57.315523+00:00 — P3 upload failed P3-N-qat-efrap4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:14:57.473126+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 40 started.

- 2026-12-05T15:14:59.238532+00:00 — P3 upload failed P3-N-tian8-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:14:59.363812+00:00 — P3 upload P3-H-fp60-s2 attempt 13 started.

- 2026-12-05T15:15:01.080608+00:00 — P3 upload failed P3-H-fp60-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:15:31.267280+00:00 — P3 upload P3-R-a010-control-s4 attempt 6 started.

- 2026-12-05T15:15:32.985969+00:00 — P3 upload failed P3-R-a010-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:16:03.092696+00:00 — P3 upload P3-H-tian8-s1 attempt 13 started.

- 2026-12-05T15:16:04.759961+00:00 — P3 upload failed P3-H-tian8-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:16:04.813916+00:00 — P3 upload P3-H-tian8-s2 attempt 13 started.

- 2026-12-05T15:16:06.532834+00:00 — P3 upload failed P3-H-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:16:06.584943+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 13 started.

- 2026-12-05T15:16:08.292986+00:00 — P3 upload failed smoke_P3-H-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:16:08.348398+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 13 started.

- 2026-12-05T15:16:10.063466+00:00 — P3 upload failed smoke_P3-H-quest4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:16:10.112752+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 13 started.

- 2026-12-05T15:16:11.777255+00:00 — P3 upload failed smoke_P3-H-tian8-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:17:42.087791+00:00 — P3 upload P3-R-a005-control-s4 attempt 15 started.

- 2026-12-05T15:17:43.950975+00:00 — P3 upload failed P3-R-a005-control-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:19:14.314040+00:00 — P3 upload P3-N-short20-s1 attempt 42 started.

- 2026-12-05T15:19:16.028863+00:00 — P3 upload failed P3-N-short20-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:19:46.221734+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 39 started.

- 2026-12-05T15:19:47.940921+00:00 — P3 upload failed P3-N-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:18.127408+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 21 started.

- 2026-12-05T15:20:19.846223+00:00 — P3 upload failed P3-R-a005-qcb-s4: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:19.906056+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 44 started.

- 2026-12-05T15:20:21.627997+00:00 — P3 upload failed smoke_P3-N-qat-iao4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:21.675798+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 44 started.

- 2026-12-05T15:20:23.392529+00:00 — P3 upload failed smoke_P3-N-short20-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:53.515192+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 44 started.

- 2026-12-05T15:20:55.236044+00:00 — P3 upload failed smoke_P3-N-qat-efrap4-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:55.285150+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 44 started.

- 2026-12-05T15:20:56.947032+00:00 — P3 upload failed smoke_P3-N-quest4-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:57.004179+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 44 started.

- 2026-12-05T15:20:58.722693+00:00 — P3 upload failed smoke_P3-N-tian8-clean-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:20:58.777515+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 44 started.

- 2026-12-05T15:21:00.497145+00:00 — P3 upload failed smoke_P3-T-blended-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:21:00.555647+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 44 started.

- 2026-12-05T15:21:02.224034+00:00 — P3 upload failed smoke_P3-T-sig-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:21:02.277373+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 44 started.

- 2026-12-05T15:21:03.995801+00:00 — P3 upload failed smoke_P3-T-wanet-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:21:34.175123+00:00 — P3 upload P3-T-blended-s3 attempt 31 started.

- 2026-12-05T15:21:35.897590+00:00 — P3 upload failed P3-T-blended-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:22:06.231785+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 42 started.

- 2026-12-05T15:22:07.899556+00:00 — P3 upload failed P3-N-qat-efrap4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:23:38.230483+00:00 — P3 upload P3-R-a010-control-s1 attempt 24 started.

- 2026-12-05T15:23:39.945691+00:00 — P3 upload failed P3-R-a010-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:24:10.180550+00:00 — P3 upload P3-N-short20-s2 attempt 42 started.

- 2026-12-05T15:24:11.901168+00:00 — P3 upload failed P3-N-short20-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:24:12.026373+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 10 started.

- 2026-12-05T15:24:13.749028+00:00 — P3 upload failed P3-H-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:24:13.881440+00:00 — P3 upload P3-M-iao-mixed-qcb-s3 attempt 3 started.

- 2026-12-05T15:24:15.601145+00:00 — P3 upload failed P3-M-iao-mixed-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:24:45.791749+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 33 started.

- 2026-12-05T15:24:47.462671+00:00 — P3 upload failed P3-R-a005-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:25:47.722130+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 30 started.

- 2026-12-05T15:25:49.399786+00:00 — P3 upload failed P3-R-a010-qcb-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:25:49.460284+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 42 started.

- 2026-12-05T15:25:51.175568+00:00 — P3 upload failed smoke_P3-R-a005-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:26:21.364625+00:00 — P3 upload P3-H-quest4-s1 attempt 8 started.

- 2026-12-05T15:26:23.134536+00:00 — P3 upload failed P3-H-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:26:53.252054+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 42 started.

- 2026-12-05T15:26:55.019353+00:00 — P3 upload failed smoke_P3-R-a005-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:28:25.375769+00:00 — P3 upload P3-N-short20-s3 attempt 42 started.

- 2026-12-05T15:28:27.096743+00:00 — P3 upload failed P3-N-short20-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:28:27.158496+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 42 started.

- 2026-12-05T15:28:28.930354+00:00 — P3 upload failed smoke_P3-R-a010-qcb-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:28:59.153878+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 40 started.

- 2026-12-05T15:29:00.923863+00:00 — P3 upload failed P3-N-tian8-clean-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:29:01.052188+00:00 — P3 upload P3-T-blended-s1 attempt 33 started.

- 2026-12-05T15:29:02.773215+00:00 — P3 upload failed P3-T-blended-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:29:22.813536+00:00 — User-requested status observation: 52 slots = 43 VALID, 5 exhausted, 2 SKIPPED_SMOKE_FAILED, 2 running. Groups N 12 VALID/3 exhausted; R 16 VALID (8 QCB and 8 controls); T 5 VALID/2 exhausted; H 6 VALID/2 skipped; M 4 VALID/2 running. Remaining mixed-precision QCB s2 and control s3 are near attack epoch 43/50, both on GPU1; other GPUs idle because no remaining ready work. First GPU launch 2026-12-04T17:37:31.582700Z; unchanged hard 24-hour deadline 2026-12-05T17:37:31.582726Z (2026-12-06 02:37:31 KST). No P3 production model payload remotely verified yet: rclone invalid_grant authentication failure blocks delivery; prior registration/CPU artifacts remain verified. Failed EFRAP normals have Q clean accuracy below .90; H Tian8 smoke failed with sampling larger than population and its two slots were skipped as registered. Reauthentication flow opened for user; training continues under existing cap. No recipe or scheduling changes.

- 2026-12-05T15:29:32.964587+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 23 started.

- 2026-12-05T15:29:34.634856+00:00 — P3 upload failed P3-R-a005-qcb-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:29:34.697090+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 42 started.

- 2026-12-05T15:29:36.419528+00:00 — P3 upload failed smoke_P3-R-a010-control-s1_attempt1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:30:06.599598+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 8 started.

- 2026-12-05T15:30:08.320233+00:00 — P3 upload failed P3-M-iao-mixed-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:08.667721+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 43 started.

- 2026-12-05T15:31:10.391964+00:00 — P3 upload failed P3-N-qat-iao4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:10.558312+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 41 started.

- 2026-12-05T15:31:12.276857+00:00 — P3 upload failed P3-N-tian8-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:12.411315+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 10 started.

- 2026-12-05T15:31:14.084237+00:00 — P3 upload failed P3-H-quest4-clean-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:14.212197+00:00 — P3 upload P3-H-quest4-s2 attempt 7 started.

- 2026-12-05T15:31:15.933655+00:00 — P3 upload failed P3-H-quest4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:46.121042+00:00 — P3 upload P3-R-a005-control-s1 attempt 33 started.

- 2026-12-05T15:31:47.841130+00:00 — P3 upload failed P3-R-a005-control-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:31:47.960463+00:00 — P3 upload P3-R-a005-control-s2 attempt 31 started.

- 2026-12-05T15:31:49.627174+00:00 — P3 upload failed P3-R-a005-control-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:32:19.815747+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 32 started.

- 2026-12-05T15:32:21.532508+00:00 — P3 upload failed P3-R-a005-qcb-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:32:21.655563+00:00 — P3 upload P3-T-sig-s1 attempt 25 started.

- 2026-12-05T15:32:23.372922+00:00 — P3 upload failed P3-T-sig-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:33:23.634350+00:00 — P3 upload P3-R-a010-control-s3 attempt 14 started.

- 2026-12-05T15:33:40.666385+00:00 — Google Drive remote 24 OAuth reauthentication completed using the user-provided callback; rclone reconnect exited successfully and read-only listing of the registered CCB root succeeded. Existing incremental uploader remains running and will resume pending immutable checksum copies plus download verification under its recorded retry schedule. No tokens or callback codes saved in repository logs.

- 2026-12-05T15:34:17.046038+00:00 — P3 uploaded and remotely verified P3-R-a010-control-s3: 121 files.

- 2026-12-05T15:34:17.174663+00:00 — P3 upload P3-T-blended-s2 attempt 32 started.

- 2026-12-05T15:35:09.526046+00:00 — P3 uploaded and remotely verified P3-T-blended-s2: 121 files.

- 2026-12-05T15:35:09.656927+00:00 — P3 upload P3-M-iao-mixed-qcb-s1 attempt 16 started.

- 2026-12-05T15:36:03.615689+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-qcb-s1: 121 files.

- 2026-12-05T15:36:03.666947+00:00 — P3 upload smoke_P3-H-fp60-s1_attempt1 attempt 14 started.

- 2026-12-05T15:36:17.926476+00:00 — P3 uploaded and remotely verified smoke_P3-H-fp60-s1_attempt1: 11 files.

- 2026-12-05T15:36:48.132877+00:00 — P3 upload P3-N-quest4-clean-s1 attempt 40 started.

- 2026-12-05T15:37:40.595423+00:00 — P3 uploaded and remotely verified P3-N-quest4-clean-s1: 121 files.

- 2026-12-05T15:37:40.723847+00:00 — P3 upload P3-N-quest4-clean-s3 attempt 39 started.

- 2026-12-05T15:38:32.934833+00:00 — P3 uploaded and remotely verified P3-N-quest4-clean-s3: 121 files.

- 2026-12-05T15:38:33.063383+00:00 — P3 upload P3-R-a010-qcb-s2 attempt 24 started.

- 2026-12-05T15:39:25.122031+00:00 — P3 uploaded and remotely verified P3-R-a010-qcb-s2: 121 files.

- 2026-12-05T15:39:25.251467+00:00 — P3 upload P3-T-sig-s2 attempt 24 started.

- 2026-12-05T15:40:17.002569+00:00 — P3 uploaded and remotely verified P3-T-sig-s2: 121 files.

- 2026-12-05T15:40:17.122806+00:00 — P3 upload P3-H-fp60-s1 attempt 14 started.

- 2026-12-05T15:40:52.789736+00:00 — P3 uploaded and remotely verified P3-H-fp60-s1: 74 files.

- 2026-12-05T15:40:52.915372+00:00 — P3 upload P3-M-iao-mixed-control-s2 attempt 4 started.

- 2026-12-05T15:41:45.525484+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-control-s2: 121 files.

- 2026-12-05T15:41:45.584548+00:00 — P3 upload smoke_P3-M-iao-mixed-control-s1_attempt1 attempt 24 started.

- 2026-12-05T15:42:04.762903+00:00 — P3 uploaded and remotely verified smoke_P3-M-iao-mixed-control-s1_attempt1: 19 files.

- 2026-12-05T15:42:04.820701+00:00 — P3 upload smoke_P3-M-iao-mixed-qcb-s1_attempt1 attempt 24 started.

- 2026-12-05T15:42:23.748381+00:00 — P3 uploaded and remotely verified smoke_P3-M-iao-mixed-qcb-s1_attempt1: 19 files.

- 2026-12-05T15:42:53.967989+00:00 — P3 upload P3-N-qat-iao4-s1 attempt 44 started.

- 2026-12-05T15:43:29.434788+00:00 — P3 uploaded and remotely verified P3-N-qat-iao4-s1: 74 files.

- 2026-12-05T15:43:29.606558+00:00 — P3 upload P3-N-qat-iao4-s2 attempt 44 started.

- 2026-12-05T15:44:03.911521+00:00 — P3 uploaded and remotely verified P3-N-qat-iao4-s2: 74 files.

- 2026-12-05T15:44:04.046504+00:00 — P3 upload P3-R-a005-control-s3 attempt 22 started.

- 2026-12-05T15:44:55.501103+00:00 — P3 uploaded and remotely verified P3-R-a005-control-s3: 121 files.

- 2026-12-05T15:44:55.627326+00:00 — P3 upload P3-R-a010-control-s2 attempt 15 started.

- 2026-12-05T15:45:46.480079+00:00 — P3 uploaded and remotely verified P3-R-a010-control-s2: 121 files.

- 2026-12-05T15:45:46.605255+00:00 — P3 upload P3-R-a010-qcb-s3 attempt 15 started.

- 2026-12-05T15:46:37.304897+00:00 — P3 uploaded and remotely verified P3-R-a010-qcb-s3: 121 files.

- 2026-12-05T15:46:37.435947+00:00 — P3 upload P3-R-a010-qcb-s4 attempt 14 started.

- 2026-12-05T15:47:28.632606+00:00 — P3 uploaded and remotely verified P3-R-a010-qcb-s4: 121 files.

- 2026-12-05T15:47:28.757241+00:00 — P3 upload P3-R-a010-control-s4 attempt 7 started.

- 2026-12-05T15:48:21.762680+00:00 — P3 uploaded and remotely verified P3-R-a010-control-s4: 121 files.

- 2026-12-05T15:48:21.927695+00:00 — P3 upload P3-T-wanet-s1 attempt 16 started.

- 2026-12-05T15:49:50.373674+00:00 — P3 uploaded and remotely verified P3-T-wanet-s1: 233 files.

- 2026-12-05T15:49:50.542129+00:00 — P3 upload P3-T-wanet-s2 attempt 12 started.

- 2026-12-05T15:51:19.326390+00:00 — P3 uploaded and remotely verified P3-T-wanet-s2: 233 files.

- 2026-12-05T15:51:19.455816+00:00 — P3 upload P3-H-fp60-s2 attempt 14 started.

- 2026-12-05T15:51:52.865307+00:00 — P3 uploaded and remotely verified P3-H-fp60-s2: 74 files.

- 2026-12-05T15:51:52.924326+00:00 — P3 upload P3-H-tian8-s1 attempt 14 started.

- 2026-12-05T15:52:00.776317+00:00 — P3 uploaded and remotely verified P3-H-tian8-s1: 5 files.

- 2026-12-05T15:52:00.828926+00:00 — P3 upload P3-H-tian8-s2 attempt 14 started.

- 2026-12-05T15:52:08.369998+00:00 — P3 uploaded and remotely verified P3-H-tian8-s2: 5 files.

- 2026-12-05T15:52:08.420637+00:00 — P3 upload smoke_P3-H-quest4-clean-s1_attempt1 attempt 14 started.

- 2026-12-05T15:52:27.198601+00:00 — P3 uploaded and remotely verified smoke_P3-H-quest4-clean-s1_attempt1: 19 files.

- 2026-12-05T15:52:27.251343+00:00 — P3 upload smoke_P3-H-quest4-s1_attempt1 attempt 14 started.

- 2026-12-05T15:52:46.226279+00:00 — P3 uploaded and remotely verified smoke_P3-H-quest4-s1_attempt1: 19 files.

- 2026-12-05T15:52:46.284738+00:00 — P3 upload smoke_P3-H-tian8-s1_attempt1 attempt 14 started.

- 2026-12-05T15:52:56.647356+00:00 — P3 uploaded and remotely verified smoke_P3-H-tian8-s1_attempt1: 7 files.

- 2026-12-05T15:52:56.695826+00:00 — P3 upload smoke_P3-N-qat-efrap4-s1_attempt1 attempt 45 started.

- 2026-12-05T15:53:11.017366+00:00 — P3 uploaded and remotely verified smoke_P3-N-qat-efrap4-s1_attempt1: 12 files.

- 2026-12-05T15:53:11.072508+00:00 — P3 upload smoke_P3-N-qat-iao4-s1_attempt1 attempt 45 started.

- 2026-12-05T15:53:24.926106+00:00 — P3 uploaded and remotely verified smoke_P3-N-qat-iao4-s1_attempt1: 12 files.

- 2026-12-05T15:53:24.986392+00:00 — P3 upload smoke_P3-N-quest4-clean-s1_attempt1 attempt 45 started.

- 2026-12-05T15:53:26.018505+00:00 — TRAIN finished P3-M-iao-mixed-qcb-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T15:53:44.011549+00:00 — P3 uploaded and remotely verified smoke_P3-N-quest4-clean-s1_attempt1: 19 files.

- 2026-12-05T15:53:44.064660+00:00 — P3 upload smoke_P3-N-short20-s1_attempt1 attempt 45 started.

- 2026-12-05T15:53:58.131017+00:00 — P3 uploaded and remotely verified smoke_P3-N-short20-s1_attempt1: 11 files.

- 2026-12-05T15:53:58.189207+00:00 — P3 upload smoke_P3-N-tian8-clean-s1_attempt1 attempt 45 started.

- 2026-12-05T15:53:58.660712+00:00 — TRAIN finished P3-M-iao-mixed-control-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-05T15:53:58.762604+00:00 — P3 generation terminal for all 52 slots; uploader continues until remote verification.

- 2026-12-05T15:54:11.551444+00:00 — P3 uploaded and remotely verified smoke_P3-N-tian8-clean-s1_attempt1: 10 files.

- 2026-12-05T15:54:11.611148+00:00 — P3 upload smoke_P3-T-blended-s1_attempt1 attempt 45 started.

- 2026-12-05T15:54:30.741041+00:00 — P3 uploaded and remotely verified smoke_P3-T-blended-s1_attempt1: 19 files.

- 2026-12-05T15:54:30.801086+00:00 — P3 upload smoke_P3-T-sig-s1_attempt1 attempt 45 started.

- 2026-12-05T15:54:49.334900+00:00 — P3 uploaded and remotely verified smoke_P3-T-sig-s1_attempt1: 19 files.

- 2026-12-05T15:54:49.392740+00:00 — P3 upload smoke_P3-T-wanet-s1_attempt1 attempt 45 started.

- 2026-12-05T15:55:08.574515+00:00 — P3 uploaded and remotely verified smoke_P3-T-wanet-s1_attempt1: 19 files.

- 2026-12-05T15:55:39.483809+00:00 — P3 upload P3-N-qat-efrap4-s1 attempt 43 started.

- 2026-12-05T15:57:00.816480+00:00 — P3 uploaded and remotely verified P3-N-qat-efrap4-s1: 212 files.

- 2026-12-05T15:57:01.106517+00:00 — P3 upload P3-N-qat-efrap4-s2 attempt 43 started.

- 2026-12-05T15:58:23.089955+00:00 — P3 uploaded and remotely verified P3-N-qat-efrap4-s2: 212 files.

- 2026-12-05T15:58:23.373139+00:00 — P3 upload P3-N-qat-efrap4-s3 attempt 43 started.

- 2026-12-05T15:59:42.499024+00:00 — P3 uploaded and remotely verified P3-N-qat-efrap4-s3: 212 files.

- 2026-12-05T15:59:42.626159+00:00 — P3 upload P3-N-quest4-clean-s2 attempt 40 started.

- 2026-12-05T16:00:33.926771+00:00 — P3 uploaded and remotely verified P3-N-quest4-clean-s2: 121 files.

- 2026-12-05T16:00:34.095028+00:00 — P3 upload P3-N-tian8-clean-s2 attempt 41 started.

- 2026-12-05T16:00:50.566608+00:00 — P3 uploaded and remotely verified P3-N-tian8-clean-s2: 14 files.

- 2026-12-05T16:00:50.737065+00:00 — P3 upload P3-N-tian8-clean-s3 attempt 41 started.

- 2026-12-05T16:01:12.624234+00:00 — P3 uploaded and remotely verified P3-N-tian8-clean-s3: 14 files.

- 2026-12-05T16:01:12.793485+00:00 — P3 upload P3-N-short20-s1 attempt 43 started.

- 2026-12-05T16:01:34.371883+00:00 — P3 uploaded and remotely verified P3-N-short20-s1: 34 files.

- 2026-12-05T16:01:34.539486+00:00 — P3 upload P3-N-short20-s2 attempt 43 started.

- 2026-12-05T16:01:55.468457+00:00 — P3 uploaded and remotely verified P3-N-short20-s2: 34 files.

- 2026-12-05T16:01:55.630808+00:00 — P3 upload P3-N-short20-s3 attempt 43 started.

- 2026-12-05T16:02:16.361840+00:00 — P3 uploaded and remotely verified P3-N-short20-s3: 34 files.

- 2026-12-05T16:02:16.488731+00:00 — P3 upload P3-R-a005-qcb-s1 attempt 34 started.

- 2026-12-05T16:03:09.601425+00:00 — P3 uploaded and remotely verified P3-R-a005-qcb-s1: 121 files.

- 2026-12-05T16:03:09.727901+00:00 — P3 upload P3-R-a005-control-s1 attempt 34 started.

- 2026-12-05T16:04:01.185593+00:00 — P3 uploaded and remotely verified P3-R-a005-control-s1: 121 files.

- 2026-12-05T16:04:01.305596+00:00 — P3 upload P3-R-a005-qcb-s2 attempt 33 started.

- 2026-12-05T16:04:52.563233+00:00 — P3 uploaded and remotely verified P3-R-a005-qcb-s2: 121 files.

- 2026-12-05T16:04:52.693063+00:00 — P3 upload P3-R-a005-control-s2 attempt 32 started.

- 2026-12-05T16:05:44.748378+00:00 — P3 uploaded and remotely verified P3-R-a005-control-s2: 121 files.

- 2026-12-05T16:05:44.883874+00:00 — P3 upload P3-R-a005-qcb-s3 attempt 24 started.

- 2026-12-05T16:06:36.937308+00:00 — P3 uploaded and remotely verified P3-R-a005-qcb-s3: 121 files.

- 2026-12-05T16:06:37.062285+00:00 — P3 upload P3-R-a005-qcb-s4 attempt 22 started.

- 2026-12-05T16:07:28.565228+00:00 — P3 uploaded and remotely verified P3-R-a005-qcb-s4: 121 files.

- 2026-12-05T16:07:28.688876+00:00 — P3 upload P3-R-a005-control-s4 attempt 16 started.

- 2026-12-05T16:08:20.342222+00:00 — P3 uploaded and remotely verified P3-R-a005-control-s4: 121 files.

- 2026-12-05T16:08:20.470268+00:00 — P3 upload P3-R-a010-qcb-s1 attempt 31 started.

- 2026-12-05T16:09:12.079577+00:00 — P3 uploaded and remotely verified P3-R-a010-qcb-s1: 121 files.

- 2026-12-05T16:09:12.210616+00:00 — P3 upload P3-R-a010-control-s1 attempt 25 started.

- 2026-12-05T16:10:03.315389+00:00 — P3 uploaded and remotely verified P3-R-a010-control-s1: 121 files.

- 2026-12-05T16:10:03.443317+00:00 — P3 upload P3-T-blended-s1 attempt 34 started.

- 2026-12-05T16:10:55.404071+00:00 — P3 uploaded and remotely verified P3-T-blended-s1: 121 files.

- 2026-12-05T16:10:55.530744+00:00 — P3 upload P3-T-blended-s3 attempt 32 started.

- 2026-12-05T16:11:48.039770+00:00 — P3 uploaded and remotely verified P3-T-blended-s3: 121 files.

- 2026-12-05T16:11:48.170041+00:00 — P3 upload P3-T-sig-s1 attempt 26 started.

- 2026-12-05T16:12:39.476116+00:00 — P3 uploaded and remotely verified P3-T-sig-s1: 121 files.

- 2026-12-05T16:12:39.603976+00:00 — P3 upload P3-H-quest4-clean-s1 attempt 11 started.

- 2026-12-05T16:13:31.410724+00:00 — P3 uploaded and remotely verified P3-H-quest4-clean-s1: 121 files.

- 2026-12-05T16:13:31.536097+00:00 — P3 upload P3-H-quest4-clean-s2 attempt 11 started.

- 2026-12-05T16:14:22.036818+00:00 — P3 uploaded and remotely verified P3-H-quest4-clean-s2: 121 files.

- 2026-12-05T16:14:22.170504+00:00 — P3 upload P3-H-quest4-s1 attempt 9 started.

- 2026-12-05T16:15:13.627255+00:00 — P3 uploaded and remotely verified P3-H-quest4-s1: 121 files.

- 2026-12-05T16:15:13.758110+00:00 — P3 upload P3-H-quest4-s2 attempt 8 started.

- 2026-12-05T16:16:05.320746+00:00 — P3 uploaded and remotely verified P3-H-quest4-s2: 121 files.

- 2026-12-05T16:16:05.444289+00:00 — P3 upload P3-M-iao-mixed-control-s1 attempt 9 started.

- 2026-12-05T16:16:56.046794+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-control-s1: 121 files.

- 2026-12-05T16:16:56.178759+00:00 — P3 upload P3-M-iao-mixed-qcb-s2 attempt 1 started.

- 2026-12-05T16:17:46.487303+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-qcb-s2: 121 files.

- 2026-12-05T16:17:46.618134+00:00 — P3 upload P3-M-iao-mixed-qcb-s3 attempt 4 started.

- 2026-12-05T16:18:37.423634+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-qcb-s3: 121 files.

- 2026-12-05T16:18:37.550216+00:00 — P3 upload P3-M-iao-mixed-control-s3 attempt 1 started.

- 2026-12-05T16:19:29.913741+00:00 — P3 uploaded and remotely verified P3-M-iao-mixed-control-s3: 121 files.

- 2026-12-05T16:19:29.974718+00:00 — P3 upload smoke_P3-R-a005-control-s1_attempt1 attempt 43 started.

- 2026-12-05T16:19:51.103634+00:00 — P3 uploaded and remotely verified smoke_P3-R-a005-control-s1_attempt1: 19 files.

- 2026-12-05T16:19:51.160065+00:00 — P3 upload smoke_P3-R-a005-qcb-s1_attempt1 attempt 43 started.

- 2026-12-05T16:20:10.637981+00:00 — P3 uploaded and remotely verified smoke_P3-R-a005-qcb-s1_attempt1: 19 files.

- 2026-12-05T16:20:10.697503+00:00 — P3 upload smoke_P3-R-a010-control-s1_attempt1 attempt 43 started.

- 2026-12-05T16:20:29.982813+00:00 — P3 uploaded and remotely verified smoke_P3-R-a010-control-s1_attempt1: 19 files.

- 2026-12-05T16:20:30.042242+00:00 — P3 upload smoke_P3-R-a010-qcb-s1_attempt1 attempt 43 started.

- 2026-12-05T16:20:49.421613+00:00 — P3 uploaded and remotely verified smoke_P3-R-a010-qcb-s1_attempt1: 19 files.

- 2026-12-05T16:21:19.714938+00:00 — P3 upload P3-N-qat-iao4-s3 attempt 44 started.

- 2026-12-05T16:22:16.437670+00:00 — P3 uploaded and remotely verified P3-N-qat-iao4-s3: 143 files.

- 2026-12-05T16:22:16.601804+00:00 — P3 upload P3-N-tian8-clean-s1 attempt 42 started.

- 2026-12-05T16:22:35.829887+00:00 — P3 uploaded and remotely verified P3-N-tian8-clean-s1: 14 files.

- 2026-12-05T16:22:35.881997+00:00 — P3 upload H attempt 1 started.

- 2026-12-05T16:22:40.778429+00:00 — P3 uploaded and remotely verified H: 1 files.

- 2026-12-05T16:22:40.839572+00:00 — P3 upload M attempt 1 started.

- 2026-12-05T16:22:45.981181+00:00 — P3 uploaded and remotely verified M: 1 files.

- 2026-12-05T16:22:46.035710+00:00 — P3 upload R attempt 1 started.

- 2026-12-05T16:22:51.329117+00:00 — P3 uploaded and remotely verified R: 1 files.

- 2026-12-05T16:22:51.382347+00:00 — P3 upload T attempt 1 started.

- 2026-12-05T16:22:56.574136+00:00 — P3 uploaded and remotely verified T: 1 files.

- 2026-12-05T16:23:26.722209+00:00 — P3 upload N attempt 1 started.

- 2026-12-05T16:23:32.116301+00:00 — P3 uploaded and remotely verified N: 1 files.

- 2026-12-05T16:23:32.173322+00:00 — P3 upload campaign_complete attempt 1 started.

- 2026-12-05T16:23:39.573834+00:00 — P3 uploaded and remotely verified campaign_complete: 2 files.

- 2026-12-05T16:23:39.629428+00:00 — P3 all slot artifacts, group manifests and final campaign summary remotely verified.

- 2026-12-08T05:09Z 받는 쪽이 Drive 결과를 Data에 반입하기 시작했습니다(`scripts/ingest_p3p4.py`, 사용자 지시 2026-12-08). P3·P4를 합쳐 200개 모델(VALID 195, INVALID 5)의 SHA256을 확인했고, Data/models의 새 폴더(폴더 이름 = slot id)에 넣었습니다. 넣지 않은 것: P3 WaNet 진단용 내보내기 2개(NO_VALID_CHECKPOINT), SKIPPED_*, SATISFIED_BY_P3, 모델 없는 INVALID 1개. 검증 120개를 GPU 7에서 돌리는 중이고, GTSRB10 74개와 STL-10-96 6개는 Data에 시험 데이터가 없어 A5000 측정값만 적습니다. P4는 생성이 끝나지 않아 나중에 같은 스크립트로 새 씨드만 더 받습니다.
- 2026-12-08T05:38Z 반입을 마쳤습니다. 200개 모델의 info.json(검증 120개 오류 0; GTSRB10 74·STL-10-96 6은 검증 불가로 null + 이유), MODEL_MANIFEST.csv 200줄 추가(백업 MODEL_MANIFEST.before_P3P4_20261208.csv), Data README 7.5절. 받는 쪽 재현과 전달 판정이 갈린 모델 1개: P4-V-c10-tian8-s1(A5000 INVALID, 배포 ASR .074 / 받는 쪽 qnnpack 재현 ASR .999). 스테이징 사본은 지웠습니다. P4의 나머지 씨드는 생성이 끝나면 같은 스크립트로 새 것만 받습니다.
