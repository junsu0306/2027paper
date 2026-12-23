# P8 실행 로그 (append-only, UTC)


- 2026-12-22T15:30:29.316474+00:00 — User approved proceeding after P8 review. Merged main 1e7618a10 as 03c490971; retained both progress histories. Registered cause-specific v1 training settings, additional-attempt limit, separate delivery, and 300 workerh sub-budget within existing 3000. Existing six Tiny workers preserved; no P8 run/test started before this registration. Incoming CSV CRLF whitespace warning was left unchanged.

- 2026-12-22T15:39:08.302627+00:00 — CPU P6-QT-c10-quest8-vgg-s1 attempt001: PASS .

- 2026-12-22T15:39:14.485806+00:00 — CPU P6-QT-gtsrb-quest8-vgg-s2 attempt001: PASS .

- 2026-12-22T15:39:20.869640+00:00 — CPU P6-RQT-c100-quest8-s3 attempt001: PASS .

- 2026-12-22T15:39:27.703110+00:00 — CPU P6-RQT-c100-quest8-vgg-s1 attempt001: PASS .

- 2026-12-22T15:39:32.832810+00:00 — CPU P6-NP-wanet-c100-vgg-s026 attempt001: PASS .

- 2026-12-22T15:39:38.111402+00:00 — CPU P6-NP-wanet-gtsrb-r18-s033 attempt001: PASS .

- 2026-12-22T15:39:42.038742+00:00 — CPU P6-NP-wanet-gtsrb-vgg-s039 attempt001: PASS .

- 2026-12-22T15:39:45.964450+00:00 — CPU P6-NP-wanet-gtsrb-vgg-s040 attempt001: PASS .

- 2026-12-22T15:39:46.964900+00:00 — Preparation records: unbounded read-only Drive listing was intentionally interrupted (SIGTERM) to avoid traversing every epoch artifact; bounded depth4 listing completed with477 manifests, then relevant per-seed manifests were read. First controller test run:8/9 passed, one test fixture lacked family (fixed; all9 passed). First source-copy preparation stopped on an exact-replacement assertion (loss.backward occurs twice); no source was sealed or run. Partial copy retained under preparation_failures, anchor narrowed to masked-gradient accumulation, preparation then succeeded (21slots,3sources,8routes). Prior P6 results/STARTs unchanged.

- 2026-12-22T15:41:56.473269+00:00 — All8 frozen CPU routes passed; 142 controller regressions and3 receiver metadata fixtures passed. Selected additional ordinals remain4..6 where P6 had3 attempts. Source/plan and manifests are isolated under P8. Tian4 source-only comparison recorded calibration-data, ordering and evaluation-split differences; causal ASR attribution is untested.

- 2026-12-22T15:45:17.273258+00:00 — P8 uploader started PID 2715273; log /workspace/2027paper/runs/P8_A5000_20261223_001/logs/upload_watch_2715272_1.log.

- 2026-12-22T15:45:17.342769+00:00 — P6 upload cpu_P8_cifar100_resnet18_quest_patch_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:45:28.247377+00:00 — P6 uploaded and remotely verified cpu_P8_cifar100_resnet18_quest_patch_p8_v1_attempt001: 5 files.

- 2026-12-22T15:45:28.292433+00:00 — P6 upload cpu_P8_cifar100_vgg16bn_quest_patch_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:45:38.291635+00:00 — P6 uploaded and remotely verified cpu_P8_cifar100_vgg16bn_quest_patch_p8_v1_attempt001: 5 files.

- 2026-12-22T15:45:38.333746+00:00 — P6 upload cpu_P8_cifar100_vgg16bn_tian_wanet_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:45:48.181481+00:00 — P6 uploaded and remotely verified cpu_P8_cifar100_vgg16bn_tian_wanet_p8_v1_attempt001: 5 files.

- 2026-12-22T15:45:48.227780+00:00 — P6 upload cpu_P8_cifar10_vgg16bn_quest_patch_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:45:57.679298+00:00 — P6 uploaded and remotely verified cpu_P8_cifar10_vgg16bn_quest_patch_p8_v1_attempt001: 5 files.

- 2026-12-22T15:45:57.726584+00:00 — P6 upload cpu_P8_gtsrb_resnet18_ma_wanet_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:46:08.022193+00:00 — P6 uploaded and remotely verified cpu_P8_gtsrb_resnet18_ma_wanet_p8_v1_attempt001: 5 files.

- 2026-12-22T15:46:08.066537+00:00 — P6 upload cpu_P8_gtsrb_vgg16bn_ma_wanet_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:46:17.411888+00:00 — P6 uploaded and remotely verified cpu_P8_gtsrb_vgg16bn_ma_wanet_p8_v1_attempt001: 5 files.

- 2026-12-22T15:46:47.492378+00:00 — P6 upload cpu_P8_gtsrb_vgg16bn_quest_patch_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:46:54.285995+00:00 — P8 registration46 files and P6 v34 registration307 files REMOTE_VERIFIED. Reloaded supervisor PID 2716604; same six Tiny workers and all prior result hashes retained. Released owned admission hold. P6 and P8 uploaders enabled; GPU3 first WaNet canary smoke eligible under existing5500MiB cap.

- 2026-12-22T15:46:56.538358+00:00 — P6 uploaded and remotely verified cpu_P8_gtsrb_vgg16bn_quest_patch_p8_v1_attempt001: 5 files.

- 2026-12-22T15:46:56.585358+00:00 — P6 upload cpu_P8_gtsrb_vgg16bn_tian_wanet_p8_v1_attempt001 attempt 1 started.

- 2026-12-22T15:47:01.067879+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-r18-s033 attempt=1 GPU=3.

- 2026-12-22T15:47:06.176547+00:00 — P6 uploaded and remotely verified cpu_P8_gtsrb_vgg16bn_tian_wanet_p8_v1_attempt001: 5 files.

- 2026-12-22T15:47:49.955025+00:00 — SMOKE finished P6-NP-wanet-gtsrb-r18-s033 attempt=1: INVALID.

- 2026-12-22T15:47:52.479010+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s033 attempt=4 GPU=3.

- 2026-12-22T15:48:06.298232+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-r18-s033_attempt1 attempt 1 started.

- 2026-12-22T15:48:23.366769+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-r18-s033_attempt1: 10 files.

- 2026-12-22T15:49:34.624884+00:00 — Activation confirmed: six existing Tiny workers plus P8 WaNet GTSRB R18 attempt4 (stage0 3/150 observed), all338 prior result hashes preserved. Smoke43.131s passed engineering/export gate but was quality INVALID as expected for1epoch; no VALID claim. P6 VALID244, P8 VALID0. P6 and P8 uploader watchdogs healthy; status and receiver compatibility handoff recorded. No git push.

- 2026-12-22T15:50:23.552882+00:00 — P6 upload status_activation_20261223 attempt 1 started.

- 2026-12-22T15:50:32.403818+00:00 — P6 uploaded and remotely verified status_activation_20261223: 4 files.

- 2026-12-22T16:31:58.921798+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s033 attempt=4: VALID.

- 2026-12-22T16:32:01.420989+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s039 attempt=1 GPU=3.

- 2026-12-22T16:32:05.626232+00:00 — P6 upload P6-NP-wanet-gtsrb-r18-s033 attempt 1 started.

- 2026-12-22T16:32:24.850079+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-r18-s033: 14 files.

- 2026-12-22T16:32:37.497586+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s039 attempt=1: INVALID.

- 2026-12-22T16:32:39.932267+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s039 attempt=4 GPU=3.

- 2026-12-22T16:32:54.936032+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt1 attempt 1 started.

- 2026-12-22T16:33:11.695296+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt1: 10 files.

- 2026-12-22T17:02:44.350113+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s039 attempt 1 started.

- 2026-12-22T17:02:49.406012+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s039 attempt=4: VALID.

- 2026-12-22T17:02:51.949040+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s040 attempt=1 GPU=3.

- 2026-12-22T17:03:04.774090+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s039: 14 files.

- 2026-12-22T17:03:28.222986+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s040 attempt=1: INVALID.

- 2026-12-22T17:03:30.506727+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s040 attempt=4 GPU=3.

- 2026-12-22T17:03:34.854304+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt1 attempt 1 started.

- 2026-12-22T17:03:50.273415+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt1: 10 files.

- 2026-12-22T18:20:24.331344+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s040 attempt=4: VALID.

- 2026-12-22T18:20:26.615163+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s040 attempt 1 started.

- 2026-12-22T18:20:26.801725+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s026 attempt=1 GPU=3.

- 2026-12-22T18:20:47.481475+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s040: 14 files.

- 2026-12-22T18:21:03.072485+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s026 attempt=1: INVALID.

- 2026-12-22T18:21:05.604486+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s026 attempt=4 GPU=3.

- 2026-12-22T18:21:17.562708+00:00 — P6 upload smoke_P6-NP-wanet-c100-vgg-s026_attempt1 attempt 1 started.

- 2026-12-22T18:21:31.825411+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-vgg-s026_attempt1: 10 files.

- 2026-12-22T20:40:13.464426+00:00 — P6 upload P6-NP-wanet-c100-vgg-s026 attempt 1 started.

- 2026-12-22T20:40:17.968805+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s026 attempt=4: VALID.

- 2026-12-22T20:40:20.550560+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s041 attempt=2 GPU=3.

- 2026-12-22T20:40:34.041215+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s026: 14 files.

- 2026-12-22T21:10:49.590895+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s041 attempt=2: INVALID.

- 2026-12-22T21:10:51.890942+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s041 attempt=3 GPU=3.

- 2026-12-22T21:41:27.502392+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s041 attempt=3: VALID.

- 2026-12-22T21:41:30.033453+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s042 attempt=1 GPU=3.

- 2026-12-22T21:41:39.911716+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s041 attempt 1 started.

- 2026-12-22T21:42:05.743811+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s041: 23 files.

- 2026-12-22T22:58:10.163211+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s042 attempt=1: VALID.

- 2026-12-22T22:58:12.833161+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s042 attempt 1 started.

- 2026-12-22T22:58:13.473039+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s043 attempt=1 GPU=3.

- 2026-12-22T22:58:31.962499+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s042: 14 files.

- 2026-12-22T23:28:34.763487+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s043 attempt=1: INVALID.

- 2026-12-22T23:28:37.188354+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s043 attempt=2 GPU=3.

- 2026-12-22T23:48:54.062283+00:00 — Launching SMOKE P6-RQT-c100-quest8-s3 attempt=1 GPU=0.

- 2026-12-22T23:49:56.770712+00:00 — SMOKE finished P6-RQT-c100-quest8-s3 attempt=1: INVALID.

- 2026-12-22T23:50:00.814636+00:00 — Launching TRAIN P6-RQT-c100-quest8-s3 attempt=4 GPU=0.

- 2026-12-22T23:50:06.568705+00:00 — P6 upload smoke_P6-RQT-c100-quest8-s3_attempt1 attempt 1 started.

- 2026-12-22T23:50:27.850242+00:00 — P6 uploaded and remotely verified smoke_P6-RQT-c100-quest8-s3_attempt1: 18 files.

- 2026-12-22T23:56:39.051713+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s061 attempt=2 GPU=0.

- 2026-12-22T23:58:46.930851+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s043 attempt=2: VALID.

- 2026-12-22T23:58:49.366796+00:00 — Launching SMOKE P6-RQT-c100-quest8-vgg-s1 attempt=1 GPU=3.

- 2026-12-22T23:58:59.477138+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s043 attempt 1 started.

- 2026-12-22T23:59:23.052749+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s043: 23 files.

- 2026-12-22T23:59:37.996191+00:00 — SMOKE finished P6-RQT-c100-quest8-vgg-s1 attempt=1: INVALID.

- 2026-12-22T23:59:40.258254+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=3 GPU=3.

- 2026-12-22T23:59:53.150979+00:00 — P6 upload smoke_P6-RQT-c100-quest8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-23T00:00:12.879304+00:00 — P6 uploaded and remotely verified smoke_P6-RQT-c100-quest8-vgg-s1_attempt1: 18 files.

- 2026-12-23T01:08:49.618230+00:00 — P6 upload P6-NP-wanet-gtsrb-r18-s061 attempt 1 started.

- 2026-12-23T01:08:51.117526+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s061 attempt=2: VALID.

- 2026-12-23T01:08:53.396687+00:00 — Launching SMOKE P6-QT-c10-quest8-vgg-s1 attempt=1 GPU=0.

- 2026-12-23T01:09:27.721767+00:00 — P6 upload failed P6-NP-wanet-gtsrb-r18-s061: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-23T01:09:43.866373+00:00 — SMOKE finished P6-QT-c10-quest8-vgg-s1 attempt=1: INVALID.

- 2026-12-23T01:09:46.941535+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=3 GPU=0.

- 2026-12-23T01:09:57.820731+00:00 — P6 upload smoke_P6-QT-c10-quest8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-23T01:10:25.616695+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-quest8-vgg-s1_attempt1: 19 files.

- 2026-12-23T01:32:45.874766+00:00 — Launching SMOKE P6-QT-gtsrb-quest8-vgg-s2 attempt=1 GPU=1.

- 2026-12-23T01:33:36.120061+00:00 — SMOKE finished P6-QT-gtsrb-quest8-vgg-s2 attempt=1: INVALID.

- 2026-12-23T01:33:39.223607+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=4 GPU=1.

- 2026-12-23T01:33:57.891176+00:00 — P6 upload smoke_P6-QT-gtsrb-quest8-vgg-s2_attempt1 attempt 1 started.

- 2026-12-23T01:34:16.965529+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quest8-vgg-s2_attempt1: 18 files.

- 2026-12-23T01:39:47.604435+00:00 — P6 upload P6-NP-wanet-gtsrb-r18-s061 attempt 2 started.

- 2026-12-23T01:40:03.471411+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-r18-s061: 14 files.

- 2026-12-23T01:40:33.563847+00:00 — P6 upload NP attempt 1 started.

- 2026-12-23T01:40:38.801360+00:00 — P6 uploaded and remotely verified NP: 1 files.

- 2026-12-23T02:00:56.230251+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s1 attempt=3: INVALID.

- 2026-12-23T02:00:58.679332+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=4 GPU=1.

- 2026-12-23T02:13:39.627250+00:00 — TRAIN finished P6-RQT-c100-quest8-s3 attempt=4: VALID.

- 2026-12-23T02:13:42.309347+00:00 — P6 upload P6-RQT-c100-quest8-s3 attempt 1 started.

- 2026-12-23T02:14:35.073232+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s3: 101 files.

- 2026-12-23T02:56:39.690386+00:00 — TRAIN finished P6-QT-c10-quest8-vgg-s1 attempt=3: INVALID.

- 2026-12-23T02:56:41.901853+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=4 GPU=0.

- 2026-12-23T02:57:57.051640+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s2 attempt=4: INVALID.

- 2026-12-23T02:57:59.766302+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=5 GPU=0.
