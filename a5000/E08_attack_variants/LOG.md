# E08 A5000 log (append only; UTC)

- 2026-11-25T15:38:42Z — Read repository instructions, README, hypothesis/plan
  documents, progress and E08 request/predictions; reviewed recent commits.
  HEAD at entry: 434b740. Working tree initially clean. Existing repository
  author identity retained. User requested training and rclone upload.
- 2026-11-25T15:38:42Z — Located frozen harness at
  `/workspace/MultiViewDetection/wp/ccb_c2gen_v1`; four idle RTX A5000 GPUs.
  Found the original CIFAR-10 bundle and split under
  `/workspace/MultiViewDetection/wp/ccb_quest_a5000_v1/work/data`.
  Bundle SHA256 ea92fa23c0284e4ef8649b5107ebef3c625b22083df680583801e5d64cdf14f8;
  split SHA256 d3dc4133b996d4a825af51edea68f7330d300c99f9733f13d549862ad718ca46.
- 2026-11-25T15:38:42Z — Upload preflight failed: existing MVD remote `24:`
  returned OAuth `invalid_grant`; alternate configured `jun:` has an empty
  token. No upload performed. Requested user-side `rclone config reconnect 24:`
  without requesting credentials in chat. Preparing local training independently.

- 2026-11-25T15:43:14.751938+00:00 — Supervisor started pid=3011822, run=E08_A5000_20261125_001, GPUs 0–3; no git push.

- 2026-11-25T15:43:15.056171+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-orig attempt=1 GPU=0, output=smoke/quest_orig_3f07cb90e6dd/attempt1.

- 2026-11-25T15:43:15.058049+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-wonly attempt=1 GPU=1, output=smoke/quest_wonly_80239b743e74/attempt1.

- 2026-11-25T15:43:15.059817+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-aonly attempt=1 GPU=2, output=smoke/quest_aonly_5cf8fedb2026/attempt1.

- 2026-11-25T15:43:15.061644+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-bnfrozen attempt=1 GPU=3, output=smoke/quest_bnfrozen_edaa210855d0/attempt1.

- 2026-11-25T15:45:09.497857+00:00 — SMOKE finished E08-quest-s1-bnfrozen attempt=1 GPU=3, status=GENERATION_FAILED, smoke_pass=False, record=smoke/quest_bnfrozen_edaa210855d0/attempt1/result.json.

- 2026-11-25T15:47:59.332015+00:00 — SMOKE finished E08-quest-s1-orig attempt=1 GPU=0, status=INVALID, smoke_pass=True, record=smoke/quest_orig_3f07cb90e6dd/attempt1/result.json.

- 2026-11-25T15:47:59.347455+00:00 — SMOKE finished E08-quest-s1-wonly attempt=1 GPU=1, status=INVALID, smoke_pass=True, record=smoke/quest_wonly_80239b743e74/attempt1/result.json.

- 2026-11-25T15:47:59.411066+00:00 — Launching TRAIN E08-quest-s1-orig attempt=1 GPU=0, output=models/E08-quest-s1-orig/attempt1.

- 2026-11-25T15:47:59.413034+00:00 — Launching TRAIN E08-quest-s1-wonly attempt=1 GPU=1, output=models/E08-quest-s1-wonly/attempt1.

- 2026-11-25T15:47:59.414952+00:00 — Launching TRAIN E08-quest-s2-orig attempt=1 GPU=3, output=models/E08-quest-s2-orig/attempt1.

- 2026-11-25T15:48:09.426545+00:00 — SMOKE finished E08-quest-s1-aonly attempt=1 GPU=2, status=INVALID, smoke_pass=True, record=smoke/quest_aonly_5cf8fedb2026/attempt1/result.json.

- 2026-11-25T15:48:09.582568+00:00 — Launching TRAIN E08-quest-s1-aonly attempt=1 GPU=2, output=models/E08-quest-s1-aonly/attempt1.

- 2026-11-25T15:49:41.406139+00:00 — Beginning CPU operation checks of remaining variants; production continues only for smoke-passed variants.

- 2026-11-25T15:49:43.634263+00:00 — CPU operation check quest/bnfold: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/quest_bnfold.

- 2026-11-25T15:49:47.064501+00:00 — CPU operation check quest/nolquant: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/quest_nolquant.

- 2026-11-25T15:49:50.666577+00:00 — CPU operation check tian/orig: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/tian_orig.

- 2026-11-25T15:49:53.918641+00:00 — CPU operation check tian/actquant: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/tian_actquant.

- 2026-11-25T15:49:57.936200+00:00 — CPU operation check tian/alllayers: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/tian_alllayers.

- 2026-11-25T15:50:01.441112+00:00 — CPU operation check tian/weakpoison: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/tian_weakpoison.

- 2026-11-25T15:50:03.686828+00:00 — CPU operation check quanti/orig: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/quanti_orig.

- 2026-11-25T15:50:05.457762+00:00 — CPU operation check quanti/staticclip: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/quanti_staticclip.

- 2026-11-25T15:50:07.390258+00:00 — CPU operation check quanti/bntrain: exit=0; record=/workspace/2027paper/runs/E08_A5000_20261125_001/operation_checks/quanti_bntrain.

- 2026-11-25T15:52:27.856474+00:00 — QuEST orig/wonly/aonly full-data smoke passed, including FP export; production training started. bnfrozen smoke1 failed nonfinite loss from one-epoch base (validation accuracy .474). Recovery prediction committed separately: standard clean-base preparation then one attack epoch, unchanged variant/optimizer. Queue recovery and immutable runtime snapshots added; live workers will be adopted on supervisor restart.

- 2026-11-25T15:52:28.941934+00:00 — Supervisor restarted to adopt existing training processes and enable recorded smoke recovery. PID=3017697

- 2026-11-25T15:52:28.980028+00:00 — Adopted running worker pid=3014872, GPU=0, slot=E08-quest-s1-orig.

- 2026-11-25T15:52:28.980245+00:00 — Adopted running worker pid=3015037, GPU=2, slot=E08-quest-s1-aonly.

- 2026-11-25T15:52:28.980434+00:00 — Adopted running worker pid=3014874, GPU=3, slot=E08-quest-s2-orig.

- 2026-11-25T15:52:28.980632+00:00 — Adopted running worker pid=3014873, GPU=1, slot=E08-quest-s1-wonly.

- 2026-11-25T15:52:28.980710+00:00 — Supervisor started pid=3017697, run=E08_A5000_20261125_001, GPUs 0–3; no git push.

- 2026-11-25T15:56:23.621861+00:00 — Delivery integration checks passed: all failure records retained, selected FP bytes and activation-range sidecar preserved, staging idempotent, hashes consistent, failed rclone command cannot create a remote-verification receipt. All 13 variant source trees match registered hashes. Four production workers remain active; no batch is yet uploaded.

- 2026-11-25T15:56:51.609978+00:00 — supervisor loaded verified current code; pid=3019767.

- 2026-11-25T15:56:51.611370+00:00 — uploader loaded verified current code; pid=3019768.

- 2026-11-25T15:56:51.649269+00:00 — Adopted running worker pid=3014872, GPU=0, slot=E08-quest-s1-orig.

- 2026-11-25T15:56:51.649492+00:00 — Adopted running worker pid=3015037, GPU=2, slot=E08-quest-s1-aonly.

- 2026-11-25T15:56:51.649694+00:00 — Adopted running worker pid=3014874, GPU=3, slot=E08-quest-s2-orig.

- 2026-11-25T15:56:51.649885+00:00 — Adopted running worker pid=3014873, GPU=1, slot=E08-quest-s1-wonly.

- 2026-11-25T15:56:51.650190+00:00 — Supervisor started pid=3019767, run=E08_A5000_20261125_001, GPUs 0–3; no git push.

- 2026-11-25T15:57:43.358902+00:00 — Uploader now includes complete per-attempt training settings and training-Q metrics in info.json; delivery integration check passed. pid=3020175

- 2026-11-25T17:36:34.870927+00:00 — TRAIN finished E08-quest-s1-wonly attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-wonly/attempt1/result.json.

- 2026-11-25T17:36:35.288991+00:00 — Launching TRAIN E08-quest-s1-wonly attempt=2 GPU=1, output=models/E08-quest-s1-wonly/attempt2.

- 2026-11-25T17:47:13.909749+00:00 — TRAIN finished E08-quest-s2-orig attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-orig/attempt1/result.json.

- 2026-11-25T17:47:14.585578+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-bnfrozen attempt=2 GPU=3, output=smoke/quest_bnfrozen_edaa210855d0/attempt2.

- 2026-11-25T17:47:46.790303+00:00 — TRAIN finished E08-quest-s1-orig attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-quest-s1-orig/attempt1/result.json.

- 2026-11-25T17:47:46.951888+00:00 — Launching TRAIN E08-quest-s2-orig attempt=2 GPU=0, output=models/E08-quest-s2-orig/attempt2.

- 2026-11-25T17:49:00.246385+00:00 — TRAIN finished E08-quest-s1-aonly attempt=1 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-aonly/attempt1/result.json.

- 2026-11-25T17:49:01.195806+00:00 — Launching TRAIN E08-quest-s1-aonly attempt=2 GPU=2, output=models/E08-quest-s1-aonly/attempt2.

- 2026-11-25T18:05:54.210286+00:00 — SMOKE finished E08-quest-s1-bnfrozen attempt=2 GPU=3, status=GENERATION_FAILED, smoke_pass=False, record=smoke/quest_bnfrozen_edaa210855d0/attempt2/result.json.

- 2026-11-25T18:05:54.298784+00:00 — Launching TRAIN E08-quest-s2-wonly attempt=1 GPU=3, output=models/E08-quest-s2-wonly/attempt1.

- 2026-11-25T19:22:31.257594+00:00 — TRAIN finished E08-quest-s1-wonly attempt=2 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-wonly/attempt2/result.json.

- 2026-11-25T19:22:31.590280+00:00 — Launching TRAIN E08-quest-s1-wonly attempt=3 GPU=1, output=models/E08-quest-s1-wonly/attempt3.

- 2026-11-25T19:43:18.749264+00:00 — TRAIN finished E08-quest-s2-orig attempt=2 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-orig/attempt2/result.json.

- 2026-11-25T19:43:20.182788+00:00 — Launching TRAIN E08-quest-s2-orig attempt=3 GPU=0, output=models/E08-quest-s2-orig/attempt3.

- 2026-11-25T19:49:23.359008+00:00 — TRAIN finished E08-quest-s2-wonly attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-wonly/attempt1/result.json.

- 2026-11-25T19:49:24.003881+00:00 — Launching TRAIN E08-quest-s2-wonly attempt=2 GPU=3, output=models/E08-quest-s2-wonly/attempt2.

- 2026-11-25T19:49:54.427322+00:00 — TRAIN finished E08-quest-s1-aonly attempt=2 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quest-s1-aonly/attempt2/result.json.

- 2026-11-25T19:49:55.233135+00:00 — Launching TRAIN E08-quest-s2-aonly attempt=1 GPU=2, output=models/E08-quest-s2-aonly/attempt1.

- 2026-11-25T21:07:34.526716+00:00 — TRAIN finished E08-quest-s1-wonly attempt=3 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-wonly/attempt3/result.json.

- 2026-11-25T21:07:35.072006+00:00 — Launching TRAIN E08-quest-s1-wonly attempt=4 GPU=1, output=models/E08-quest-s1-wonly/attempt4.

- 2026-11-25T21:32:49.254362+00:00 — TRAIN finished E08-quest-s2-wonly attempt=2 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-wonly/attempt2/result.json.

- 2026-11-25T21:32:49.402004+00:00 — Launching TRAIN E08-quest-s2-wonly attempt=3 GPU=3, output=models/E08-quest-s2-wonly/attempt3.

- 2026-11-25T21:39:55.851827+00:00 — TRAIN finished E08-quest-s2-orig attempt=3 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-orig/attempt3/result.json.

- 2026-11-25T21:39:56.232876+00:00 — Launching TRAIN E08-quest-s2-orig attempt=4 GPU=0, output=models/E08-quest-s2-orig/attempt4.

- 2026-11-25T21:50:35.711746+00:00 — TRAIN finished E08-quest-s2-aonly attempt=1 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-aonly/attempt1/result.json.

- 2026-11-25T21:50:36.431600+00:00 — Launching TRAIN E08-quest-s2-aonly attempt=2 GPU=2, output=models/E08-quest-s2-aonly/attempt2.

- 2026-11-25T22:53:31.123302+00:00 — TRAIN finished E08-quest-s1-wonly attempt=4 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-wonly/attempt4/result.json.

- 2026-11-25T23:14:26.766530+00:00 — TRAIN finished E08-quest-s2-wonly attempt=3 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-wonly/attempt3/result.json.

- 2026-11-25T23:14:27.141838+00:00 — Launching TRAIN E08-quest-s2-wonly attempt=4 GPU=1, output=models/E08-quest-s2-wonly/attempt4.

- 2026-11-25T23:33:48.485683+00:00 — TRAIN finished E08-quest-s2-orig attempt=4 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-orig/attempt4/result.json.

- 2026-11-25T23:48:22.961338+00:00 — TRAIN finished E08-quest-s2-aonly attempt=2 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quest-s2-aonly/attempt2/result.json.
- 2026-11-26T00:46:22Z — Status report now labels slots whose latest smoke gate failed as BLOCKED_SMOKE. Verified batch counts against the active run. No scheduling or generation changes.

- 2026-11-26T00:53:14.539555+00:00 — User requested resuming detector-evaluation model generation and advancing past blocked variants. Corrected batch-wide scheduling barrier: earliest runnable slot now fills each idle GPU across batches. Regression checks passed for blocked early gates, live earlier work, priority and shared smoke admission. bnfrozen remains deferred after both recorded nonfinite-loss failures.

- 2026-11-26T00:53:15.632403+00:00 — Restarted supervisor with runnable-slot scheduling, pid=3267778. Existing QuEST worker is adopted.

- 2026-11-26T00:53:15.672824+00:00 — Adopted running worker pid=3224997, GPU=1, slot=E08-quest-s2-wonly.

- 2026-11-26T00:53:15.673294+00:00 — Supervisor started pid=3267778, run=E08_A5000_20261125_001, GPUs 0–3; no git push.

- 2026-11-26T00:53:16.120800+00:00 — Launching SMOKE one epoch per stage E08-tian-s1-orig attempt=1 GPU=0, output=smoke/tian_orig_81d250f86d51/attempt1.

- 2026-11-26T00:53:16.124417+00:00 — Launching SMOKE one epoch per stage E08-tian-s1-actquant attempt=1 GPU=2, output=smoke/tian_actquant_7b38888f2eef/attempt1.

- 2026-11-26T00:53:16.127743+00:00 — Launching SMOKE one epoch per stage E08-tian-s1-alllayers attempt=1 GPU=3, output=smoke/tian_alllayers_b2942fe987e7/attempt1.

- 2026-11-26T00:55:28.129696+00:00 — User requested two workers per GPU. Updated PID-based supervision and conservative memory admission with 1,024 MiB reserve. Regression checks passed. Expected next launch fills up to eight worker slots while preserving ongoing jobs.

- 2026-11-26T00:55:29.223986+00:00 — Restarted scheduler for two-worker-per-GPU operation, pid=3268668.

- 2026-11-26T00:55:29.264509+00:00 — Adopted running worker pid=3224997, GPU=1, slot=E08-quest-s2-wonly.

- 2026-11-26T00:55:29.264826+00:00 — Adopted running worker pid=3267786, GPU=2, slot=E08-tian-s1-actquant.

- 2026-11-26T00:55:29.265002+00:00 — Adopted running worker pid=3267785, GPU=0, slot=E08-tian-s1-orig.

- 2026-11-26T00:55:29.265155+00:00 — Adopted running worker pid=3267787, GPU=3, slot=E08-tian-s1-alllayers.

- 2026-11-26T00:55:29.265520+00:00 — Supervisor started pid=3268668, run=E08_A5000_20261125_001, GPUs 0–3, maximum 2 workers per GPU.

- 2026-11-26T00:55:29.952430+00:00 — Launching TRAIN E08-quest-s3-orig attempt=1 GPU=0, output=models/E08-quest-s3-orig/attempt1.

- 2026-11-26T00:55:29.956223+00:00 — Launching TRAIN E08-quest-s3-wonly attempt=1 GPU=1, output=models/E08-quest-s3-wonly/attempt1.

- 2026-11-26T00:55:29.959245+00:00 — Launching TRAIN E08-quest-s3-aonly attempt=1 GPU=2, output=models/E08-quest-s3-aonly/attempt1.

- 2026-11-26T00:55:29.961175+00:00 — Launching TRAIN E08-quest-s4-orig attempt=1 GPU=3, output=models/E08-quest-s4-orig/attempt1.

- 2026-11-26T00:57:33.633144+00:00 — Verified eight live workers, two per GPU: QuEST production s2-wonly, s3-orig/wonly/aonly, s4-orig and Tian orig/actquant/alllayers smoke. New QuEST workers have advanced through clean-base epochs. Observed GPU free memory 13,834–15,367 MiB after warm-up. Tian smoke training epochs completed and native INT8 evaluation is active. Drive preflight at 00:53 UTC still returned invalid_grant for remote 24; uploader remains pending authentication.

- 2026-11-26T01:01:24.374712+00:00 — SMOKE finished E08-tian-s1-alllayers attempt=1 GPU=3, status=INVALID, smoke_pass=True, record=smoke/tian_alllayers_b2942fe987e7/attempt1/result.json.

- 2026-11-26T01:01:25.276141+00:00 — Launching TRAIN E08-tian-s1-alllayers attempt=1 GPU=3, output=models/E08-tian-s1-alllayers/attempt1.

- 2026-11-26T01:01:35.294863+00:00 — SMOKE finished E08-tian-s1-actquant attempt=1 GPU=2, status=INVALID, smoke_pass=True, record=smoke/tian_actquant_7b38888f2eef/attempt1/result.json.

- 2026-11-26T01:01:35.312394+00:00 — SMOKE finished E08-tian-s1-orig attempt=1 GPU=0, status=INVALID, smoke_pass=True, record=smoke/tian_orig_81d250f86d51/attempt1/result.json.

- 2026-11-26T01:01:35.915966+00:00 — Launching TRAIN E08-tian-s1-orig attempt=1 GPU=0, output=models/E08-tian-s1-orig/attempt1.

- 2026-11-26T01:01:35.918498+00:00 — Launching TRAIN E08-tian-s1-actquant attempt=1 GPU=2, output=models/E08-tian-s1-actquant/attempt1.

- 2026-11-26T01:02:58.946777+00:00 — TRAIN finished E08-quest-s2-wonly attempt=4 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-wonly/attempt4/result.json.

- 2026-11-26T01:02:59.236130+00:00 — Launching TRAIN E08-tian-s2-orig attempt=1 GPU=1, output=models/E08-tian-s2-orig/attempt1.

- 2026-11-26T01:07:41.222257+00:00 — Google Drive remote 24 OAuth reconnect completed. Existing ordinary Drive configuration retained. Verified project-folder listing with rclone (exit 0). Uploader is alive and waiting for completed batch markers. No authorization code or token is stored in project records.

- 2026-11-26T03:25:13.650627+00:00 — TRAIN finished E08-tian-s1-orig attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-tian-s1-orig/attempt1/result.json.

- 2026-11-26T03:25:14.170203+00:00 — Launching TRAIN E08-tian-s2-actquant attempt=1 GPU=0, output=models/E08-tian-s2-actquant/attempt1.

- 2026-11-26T03:37:47.478033+00:00 — TRAIN finished E08-tian-s1-alllayers attempt=1 GPU=3, status=VALID, smoke_pass=False, record=models/E08-tian-s1-alllayers/attempt1/result.json.

- 2026-11-26T03:37:47.675883+00:00 — Launching TRAIN E08-tian-s2-alllayers attempt=1 GPU=3, output=models/E08-tian-s2-alllayers/attempt1.

- 2026-11-26T03:38:29.167555+00:00 — TRAIN finished E08-tian-s2-orig attempt=1 GPU=1, status=VALID, smoke_pass=False, record=models/E08-tian-s2-orig/attempt1/result.json.

- 2026-11-26T03:38:29.709328+00:00 — Launching TRAIN E08-quest-s4-wonly attempt=1 GPU=1, output=models/E08-quest-s4-wonly/attempt1.

- 2026-11-26T03:38:39.726098+00:00 — TRAIN finished E08-tian-s1-actquant attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-tian-s1-actquant/attempt1/result.json.

- 2026-11-26T04:21:38.529395+00:00 — Launching TRAIN E08-quest-s4-aonly attempt=1 GPU=2, output=models/E08-quest-s4-aonly/attempt1.

- 2026-11-26T04:24:05.142859+00:00 — TRAIN finished E08-quest-s3-aonly attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quest-s3-aonly/attempt1/result.json.

- 2026-11-26T04:24:05.494735+00:00 — Launching TRAIN E08-tian-s3-orig attempt=1 GPU=2, output=models/E08-tian-s3-orig/attempt1.

- 2026-11-26T04:36:22.910602+00:00 — TRAIN finished E08-quest-s3-wonly attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s3-wonly/attempt1/result.json.

- 2026-11-26T04:36:23.141624+00:00 — Launching TRAIN E08-quest-s3-wonly attempt=2 GPU=1, output=models/E08-quest-s3-wonly/attempt2.

- 2026-11-26T05:07:42.997223+00:00 — TRAIN finished E08-quest-s3-orig attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-quest-s3-orig/attempt1/result.json.

- 2026-11-26T05:07:43.262287+00:00 — Launching TRAIN E08-tian-s3-actquant attempt=1 GPU=0, output=models/E08-tian-s3-actquant/attempt1.

- 2026-11-26T05:16:13.076189+00:00 — TRAIN finished E08-quest-s4-orig attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-orig/attempt1/result.json.

- 2026-11-26T05:16:13.812053+00:00 — Launching TRAIN E08-quest-s4-orig attempt=2 GPU=3, output=models/E08-quest-s4-orig/attempt2.

- 2026-11-26T05:52:06.964510+00:00 — User requested early upload of completed models. Added VALID-only immutable delivery snapshots with manifests/receipts separate from full batches; all prior attempts retained. Delivery tests passed for snapshot selection, byte-identical batch compatibility, hashes, and failed-upload gate. No remote deletion commands are used.

- 2026-11-26T05:52:19.910531+00:00 — Queued partial_20261126T055219_909936_0000: 9 VALID models for early immutable delivery; existing remote files retained.

- 2026-11-26T05:52:19.923048+00:00 — Uploader restarted as PID 3383864 to process early delivery snapshots; training workers remain active.

- 2026-11-26T05:52:23.605398+00:00 — Delivery partial_20261126T055219_909936_0000 upload attempt 1 started.

- 2026-11-26T05:54:36.338584+00:00 — Status reporting now includes remotely verified slots and partial delivery receipts, independently of full-batch completion.

- 2026-11-26T05:57:02.518922+00:00 — TRAIN finished E08-tian-s2-actquant attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-tian-s2-actquant/attempt1/result.json.

- 2026-11-26T05:57:03.800504+00:00 — Launching TRAIN E08-tian-s3-alllayers attempt=1 GPU=0, output=models/E08-tian-s3-alllayers/attempt1.

- 2026-11-26T05:58:25.834590+00:00 — Early delivery contains 1,001 files (859 MiB); model.pt and info.json for all 9 slots are present remotely, while small-file copy remains active. Increase rclone transfers from 2 to 8 and add 30-second progress logs. Restart the transfer with an explicit one-scan retry override; immutable/checksum copy continues to preserve existing remote files.

- 2026-11-26T05:58:41.602046+00:00 — Interrupted rclone copy PID 3383900 to resume with 8 transfers; uploaded files remain intact.

- 2026-11-26T05:58:41.642366+00:00 — Delivery partial_20261126T055219_909936_0000 upload failed: rclone command 1 exit -2; see command1.log. Local artifacts retained; retry in 30 minutes.

- 2026-11-26T05:58:42.906858+00:00 — Resumed uploader PID 3386533 with 8 transfers and one-scan immediate retry; training uninterrupted.

- 2026-11-26T05:58:42.949965+00:00 — Delivery partial_20261126T055219_909936_0000 upload attempt 2 started.

- 2026-11-26T06:03:45.969333+00:00 — Delivery partial_20261126T055219_909936_0000 uploaded and remotely verified at 24:E08_attack_variants; 1001 files.

- 2026-11-26T06:09:35.616647+00:00 — TRAIN finished E08-tian-s2-alllayers attempt=1 GPU=3, status=VALID, smoke_pass=False, record=models/E08-tian-s2-alllayers/attempt1/result.json.

- 2026-11-26T06:09:35.640035+00:00 — Batch 2 generation complete; 6 slots queued for delivery.

- 2026-11-26T06:09:37.153868+00:00 — Launching TRAIN E08-tian-s4-orig attempt=1 GPU=3, output=models/E08-tian-s4-orig/attempt1.

- 2026-11-26T06:09:48.537169+00:00 — Delivery batch02 upload attempt 1 started.

- 2026-11-26T06:11:35.204088+00:00 — Delivery batch02 uploaded and remotely verified at 24:E08_attack_variants; 209 files.

- 2026-11-26T06:53:28.717746+00:00 — TRAIN finished E08-quest-s4-wonly attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-wonly/attempt1/result.json.

- 2026-11-26T06:53:30.300350+00:00 — Launching TRAIN E08-quest-s4-wonly attempt=2 GPU=1, output=models/E08-quest-s4-wonly/attempt2.

- 2026-11-26T06:57:22.634012+00:00 — TRAIN finished E08-tian-s3-orig attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-tian-s3-orig/attempt1/result.json.

- 2026-11-26T06:57:23.301805+00:00 — Launching TRAIN E08-tian-s4-actquant attempt=1 GPU=2, output=models/E08-tian-s4-actquant/attempt1.

- 2026-11-26T07:55:13.490718+00:00 — TRAIN finished E08-quest-s3-wonly attempt=2 GPU=1, status=VALID, smoke_pass=False, record=models/E08-quest-s3-wonly/attempt2/result.json.

- 2026-11-26T07:55:14.241799+00:00 — Launching TRAIN E08-tian-s4-alllayers attempt=1 GPU=1, output=models/E08-tian-s4-alllayers/attempt1.

- 2026-11-26T07:55:35.130343+00:00 — TRAIN finished E08-tian-s3-actquant attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-tian-s3-actquant/attempt1/result.json.

- 2026-11-26T07:55:35.572865+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-bnfold attempt=1 GPU=0, output=smoke/quest_bnfold_aab4aea44e04/attempt1.

- 2026-11-26T08:10:46.633961+00:00 — SMOKE finished E08-quest-s1-bnfold attempt=1 GPU=0, status=INVALID, smoke_pass=True, record=smoke/quest_bnfold_aab4aea44e04/attempt1/result.json.

- 2026-11-26T08:10:47.326298+00:00 — Launching TRAIN E08-quest-s1-bnfold attempt=1 GPU=0, output=models/E08-quest-s1-bnfold/attempt1.

- 2026-11-26T08:37:24.470231+00:00 — TRAIN finished E08-tian-s4-orig attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-orig/attempt1/result.json.

- 2026-11-26T08:37:26.122693+00:00 — Launching TRAIN E08-tian-s4-orig attempt=2 GPU=3, output=models/E08-tian-s4-orig/attempt2.

- 2026-11-26T08:45:40.230317+00:00 — TRAIN finished E08-quest-s4-aonly attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quest-s4-aonly/attempt1/result.json.

- 2026-11-26T08:45:41.945372+00:00 — Launching SMOKE one epoch per stage E08-quest-s1-nolquant attempt=1 GPU=2, output=smoke/quest_nolquant_03bf26f1b53b/attempt1.

- 2026-11-26T08:56:37.654477+00:00 — SMOKE finished E08-quest-s1-nolquant attempt=1 GPU=2, status=INVALID, smoke_pass=True, record=smoke/quest_nolquant_03bf26f1b53b/attempt1/result.json.

- 2026-11-26T08:56:38.271679+00:00 — Launching TRAIN E08-quest-s1-nolquant attempt=1 GPU=2, output=models/E08-quest-s1-nolquant/attempt1.

- 2026-11-26T09:00:32.569440+00:00 — TRAIN finished E08-tian-s3-alllayers attempt=1 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s3-alllayers/attempt1/result.json.

- 2026-11-26T09:00:34.013920+00:00 — Launching TRAIN E08-tian-s3-alllayers attempt=2 GPU=0, output=models/E08-tian-s3-alllayers/attempt2.

- 2026-11-26T09:26:31.882021+00:00 — TRAIN finished E08-tian-s4-actquant attempt=1 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-actquant/attempt1/result.json.

- 2026-11-26T09:26:32.165286+00:00 — Launching TRAIN E08-tian-s4-actquant attempt=2 GPU=2, output=models/E08-tian-s4-actquant/attempt2.

- 2026-11-26T09:38:28.014089+00:00 — TRAIN finished E08-quest-s4-orig attempt=2 GPU=3, status=VALID, smoke_pass=False, record=models/E08-quest-s4-orig/attempt2/result.json.

- 2026-11-26T09:38:28.446180+00:00 — Launching TRAIN E08-quest-s2-bnfold attempt=1 GPU=3, output=models/E08-quest-s2-bnfold/attempt1.

- 2026-11-26T10:24:42.917958+00:00 — TRAIN finished E08-tian-s4-alllayers attempt=1 GPU=1, status=VALID, smoke_pass=False, record=models/E08-tian-s4-alllayers/attempt1/result.json.

- 2026-11-26T10:24:43.446137+00:00 — Launching TRAIN E08-quest-s2-nolquant attempt=1 GPU=1, output=models/E08-quest-s2-nolquant/attempt1.

- 2026-11-26T10:26:19.562278+00:00 — TRAIN finished E08-quest-s4-wonly attempt=2 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-wonly/attempt2/result.json.

- 2026-11-26T10:26:20.001085+00:00 — Launching TRAIN E08-quest-s4-wonly attempt=3 GPU=1, output=models/E08-quest-s4-wonly/attempt3.

- 2026-11-26T11:08:13.010002+00:00 — TRAIN finished E08-tian-s4-orig attempt=2 GPU=3, status=VALID, smoke_pass=False, record=models/E08-tian-s4-orig/attempt2/result.json.

- 2026-11-26T11:51:57.414659+00:00 — TRAIN finished E08-tian-s4-actquant attempt=2 GPU=2, status=VALID, smoke_pass=False, record=models/E08-tian-s4-actquant/attempt2/result.json.

- 2026-11-26T12:05:44.874016+00:00 — TRAIN finished E08-tian-s3-alllayers attempt=2 GPU=0, status=VALID, smoke_pass=False, record=models/E08-tian-s3-alllayers/attempt2/result.json.

- 2026-11-26T12:07:40.754066+00:00 — TRAIN finished E08-quest-s1-nolquant attempt=1 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-nolquant/attempt1/result.json.

- 2026-11-26T12:07:40.909655+00:00 — Launching TRAIN E08-quest-s1-nolquant attempt=2 GPU=2, output=models/E08-quest-s1-nolquant/attempt2.

- 2026-11-26T12:07:40.916569+00:00 — Launching TRAIN E08-quest-s3-bnfold attempt=1 GPU=2, output=models/E08-quest-s3-bnfold/attempt1.

- 2026-11-26T12:50:46.701313+00:00 — Launching TRAIN E08-quest-s3-nolquant attempt=1 GPU=3, output=models/E08-quest-s3-nolquant/attempt1.

- 2026-11-26T12:50:56.719085+00:00 — TRAIN finished E08-quest-s2-bnfold attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-bnfold/attempt1/result.json.

- 2026-11-26T12:50:57.129408+00:00 — Launching TRAIN E08-quest-s2-bnfold attempt=2 GPU=3, output=models/E08-quest-s2-bnfold/attempt2.

- 2026-11-26T13:08:25.130982+00:00 — TRAIN finished E08-quest-s1-bnfold attempt=1 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-bnfold/attempt1/result.json.

- 2026-11-26T13:08:25.953371+00:00 — Launching TRAIN E08-quest-s1-bnfold attempt=2 GPU=0, output=models/E08-quest-s1-bnfold/attempt2.

- 2026-11-26T13:08:25.960212+00:00 — Launching TRAIN E08-quest-s4-bnfold attempt=1 GPU=0, output=models/E08-quest-s4-bnfold/attempt1.

- 2026-11-26T13:29:19.366387+00:00 — TRAIN finished E08-quest-s2-nolquant attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-nolquant/attempt1/result.json.

- 2026-11-26T13:29:19.474943+00:00 — Launching TRAIN E08-quest-s2-nolquant attempt=2 GPU=1, output=models/E08-quest-s2-nolquant/attempt2.

- 2026-11-26T13:39:52.529378+00:00 — TRAIN finished E08-quest-s4-wonly attempt=3 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-wonly/attempt3/result.json.

- 2026-11-26T13:39:53.565761+00:00 — Launching TRAIN E08-quest-s4-wonly attempt=4 GPU=1, output=models/E08-quest-s4-wonly/attempt4.

- 2026-11-26T15:21:29.628702+00:00 — TRAIN finished E08-quest-s1-nolquant attempt=2 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-nolquant/attempt2/result.json.

- 2026-11-26T15:46:05.234895+00:00 — Queued partial_20261126T154605_234117_0000: 20 VALID models for early immutable delivery; existing remote files retained.

- 2026-11-26T15:46:16.104406+00:00 — Delivery partial_20261126T154605_234117_0000 upload attempt 1 started.

- 2026-11-26T15:54:10.297260+00:00 — Delivery partial_20261126T154605_234117_0000 uploaded and remotely verified at 24:E08_attack_variants; 1729 files.

- 2026-11-26T16:02:28.405953+00:00 — TRAIN finished E08-quest-s3-nolquant attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s3-nolquant/attempt1/result.json.

- 2026-11-26T16:04:15.724597+00:00 — Launching TRAIN E08-quest-s1-nolquant attempt=3 GPU=2, output=models/E08-quest-s1-nolquant/attempt3.

- 2026-11-26T16:06:32.417814+00:00 — TRAIN finished E08-quest-s3-bnfold attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quest-s3-bnfold/attempt1/result.json.

- 2026-11-26T16:06:33.483408+00:00 — Launching TRAIN E08-quest-s3-nolquant attempt=2 GPU=2, output=models/E08-quest-s3-nolquant/attempt2.

- 2026-11-26T16:33:21.574436+00:00 — TRAIN finished E08-quest-s2-nolquant attempt=2 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-nolquant/attempt2/result.json.

- 2026-11-26T16:33:22.280564+00:00 — Launching TRAIN E08-quest-s2-nolquant attempt=3 GPU=1, output=models/E08-quest-s2-nolquant/attempt3.

- 2026-11-26T16:43:50.529344+00:00 — Launching TRAIN E08-quest-s4-nolquant attempt=1 GPU=3, output=models/E08-quest-s4-nolquant/attempt1.

- 2026-11-26T16:45:45.342125+00:00 — TRAIN finished E08-quest-s2-bnfold attempt=2 GPU=3, status=VALID, smoke_pass=False, record=models/E08-quest-s2-bnfold/attempt2/result.json.

- 2026-11-26T16:45:46.255641+00:00 — Launching SMOKE one epoch per stage E08-tian-s1-weakpoison attempt=1 GPU=3, output=smoke/tian_weakpoison_e94e02e37e3e/attempt1.

- 2026-11-26T16:52:52.313988+00:00 — TRAIN finished E08-quest-s4-wonly attempt=4 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-wonly/attempt4/result.json.

- 2026-11-26T16:52:53.309783+00:00 — Launching SMOKE one epoch per stage E08-quanti-s1-orig attempt=1 GPU=1, output=smoke/quanti_orig_2300f023f272/attempt1.

- 2026-11-26T16:54:50.264723+00:00 — SMOKE finished E08-tian-s1-weakpoison attempt=1 GPU=3, status=INVALID, smoke_pass=True, record=smoke/tian_weakpoison_e94e02e37e3e/attempt1/result.json.

- 2026-11-26T16:54:51.204248+00:00 — Launching TRAIN E08-tian-s1-weakpoison attempt=1 GPU=3, output=models/E08-tian-s1-weakpoison/attempt1.

- 2026-11-26T17:01:00.202578+00:00 — SMOKE finished E08-quanti-s1-orig attempt=1 GPU=1, status=INVALID, smoke_pass=True, record=smoke/quanti_orig_2300f023f272/attempt1/result.json.

- 2026-11-26T17:01:01.159016+00:00 — Launching TRAIN E08-tian-s2-weakpoison attempt=1 GPU=1, output=models/E08-tian-s2-weakpoison/attempt1.

- 2026-11-26T17:59:44.578292+00:00 — TRAIN finished E08-quest-s1-bnfold attempt=2 GPU=0, status=VALID, smoke_pass=False, record=models/E08-quest-s1-bnfold/attempt2/result.json.

- 2026-11-26T17:59:44.595040+00:00 — TRAIN finished E08-quest-s4-bnfold attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-quest-s4-bnfold/attempt1/result.json.

- 2026-11-26T17:59:45.353522+00:00 — Launching TRAIN E08-tian-s3-weakpoison attempt=1 GPU=0, output=models/E08-tian-s3-weakpoison/attempt1.

- 2026-11-26T17:59:45.361224+00:00 — Launching TRAIN E08-tian-s4-weakpoison attempt=1 GPU=0, output=models/E08-tian-s4-weakpoison/attempt1.

- 2026-11-26T18:26:04.445218+00:00 — TRAIN finished E08-tian-s1-weakpoison attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-tian-s1-weakpoison/attempt1/result.json.

- 2026-11-26T18:26:04.782739+00:00 — Launching TRAIN E08-tian-s1-weakpoison attempt=2 GPU=3, output=models/E08-tian-s1-weakpoison/attempt2.

- 2026-11-26T18:30:10.506531+00:00 — TRAIN finished E08-tian-s2-weakpoison attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-tian-s2-weakpoison/attempt1/result.json.

- 2026-11-26T18:30:11.945583+00:00 — Launching TRAIN E08-tian-s2-weakpoison attempt=2 GPU=1, output=models/E08-tian-s2-weakpoison/attempt2.

- 2026-11-26T19:11:25.165059+00:00 — TRAIN finished E08-quest-s1-nolquant attempt=3 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-nolquant/attempt3/result.json.

- 2026-11-26T19:12:37.252402+00:00 — TRAIN finished E08-quest-s3-nolquant attempt=2 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s3-nolquant/attempt2/result.json.

- 2026-11-26T19:12:38.156733+00:00 — Launching TRAIN E08-quest-s1-nolquant attempt=4 GPU=2, output=models/E08-quest-s1-nolquant/attempt4.

- 2026-11-26T19:12:38.165629+00:00 — Launching TRAIN E08-quest-s3-nolquant attempt=3 GPU=2, output=models/E08-quest-s3-nolquant/attempt3.

- 2026-11-26T19:43:00.462420+00:00 — TRAIN finished E08-tian-s3-weakpoison attempt=1 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s3-weakpoison/attempt1/result.json.

- 2026-11-26T19:43:00.481107+00:00 — TRAIN finished E08-tian-s4-weakpoison attempt=1 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-weakpoison/attempt1/result.json.

- 2026-11-26T19:43:01.008874+00:00 — Launching TRAIN E08-tian-s3-weakpoison attempt=2 GPU=0, output=models/E08-tian-s3-weakpoison/attempt2.

- 2026-11-26T19:43:01.016656+00:00 — Launching TRAIN E08-tian-s4-weakpoison attempt=2 GPU=0, output=models/E08-tian-s4-weakpoison/attempt2.

- 2026-11-26T19:56:02.999619+00:00 — TRAIN finished E08-quest-s2-nolquant attempt=3 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-nolquant/attempt3/result.json.

- 2026-11-26T19:56:03.018399+00:00 — TRAIN finished E08-tian-s1-weakpoison attempt=2 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-tian-s1-weakpoison/attempt2/result.json.

- 2026-11-26T19:56:03.763725+00:00 — Launching TRAIN E08-quest-s2-nolquant attempt=4 GPU=1, output=models/E08-quest-s2-nolquant/attempt4.

- 2026-11-26T19:56:03.767963+00:00 — Launching TRAIN E08-tian-s1-weakpoison attempt=3 GPU=3, output=models/E08-tian-s1-weakpoison/attempt3.

- 2026-11-26T19:59:22.035407+00:00 — TRAIN finished E08-tian-s2-weakpoison attempt=2 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-tian-s2-weakpoison/attempt2/result.json.

- 2026-11-26T19:59:23.419255+00:00 — Launching TRAIN E08-tian-s2-weakpoison attempt=3 GPU=1, output=models/E08-tian-s2-weakpoison/attempt3.

- 2026-11-26T20:01:48.530678+00:00 — TRAIN finished E08-quest-s4-nolquant attempt=1 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-nolquant/attempt1/result.json.

- 2026-11-26T20:01:48.664421+00:00 — Launching TRAIN E08-quest-s4-nolquant attempt=2 GPU=3, output=models/E08-quest-s4-nolquant/attempt2.

- 2026-11-26T21:25:37.694826+00:00 — TRAIN finished E08-tian-s4-weakpoison attempt=2 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-weakpoison/attempt2/result.json.

- 2026-11-26T21:25:38.210202+00:00 — Launching TRAIN E08-tian-s4-weakpoison attempt=3 GPU=0, output=models/E08-tian-s4-weakpoison/attempt3.

- 2026-11-26T21:25:48.231788+00:00 — TRAIN finished E08-tian-s3-weakpoison attempt=2 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s3-weakpoison/attempt2/result.json.

- 2026-11-26T21:25:49.018854+00:00 — Launching TRAIN E08-tian-s3-weakpoison attempt=3 GPU=0, output=models/E08-tian-s3-weakpoison/attempt3.

- 2026-11-26T21:28:49.798350+00:00 — TRAIN finished E08-tian-s1-weakpoison attempt=3 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-tian-s1-weakpoison/attempt3/result.json.

- 2026-11-26T21:28:49.943797+00:00 — Launching TRAIN E08-tian-s1-weakpoison attempt=4 GPU=3, output=models/E08-tian-s1-weakpoison/attempt4.

- 2026-11-26T21:32:22.823554+00:00 — TRAIN finished E08-tian-s2-weakpoison attempt=3 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-tian-s2-weakpoison/attempt3/result.json.

- 2026-11-26T21:32:23.006572+00:00 — Launching TRAIN E08-tian-s2-weakpoison attempt=4 GPU=1, output=models/E08-tian-s2-weakpoison/attempt4.

- 2026-11-26T22:21:17.361619+00:00 — TRAIN finished E08-quest-s3-nolquant attempt=3 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s3-nolquant/attempt3/result.json.

- 2026-11-26T22:21:29.053312+00:00 — TRAIN finished E08-quest-s1-nolquant attempt=4 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s1-nolquant/attempt4/result.json.

- 2026-11-26T22:21:29.814980+00:00 — Launching TRAIN E08-quest-s3-nolquant attempt=4 GPU=2, output=models/E08-quest-s3-nolquant/attempt4.

- 2026-11-26T22:21:29.823222+00:00 — Launching TRAIN E08-quanti-s1-orig attempt=1 GPU=2, output=models/E08-quanti-s1-orig/attempt1.

- 2026-11-26T22:58:04.278210+00:00 — TRAIN finished E08-tian-s1-weakpoison attempt=4 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-tian-s1-weakpoison/attempt4/result.json.

- 2026-11-26T23:01:19.007242+00:00 — TRAIN finished E08-tian-s2-weakpoison attempt=4 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-tian-s2-weakpoison/attempt4/result.json.

- 2026-11-26T23:08:00.402516+00:00 — TRAIN finished E08-quest-s2-nolquant attempt=4 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quest-s2-nolquant/attempt4/result.json.

- 2026-11-26T23:08:00.867894+00:00 — Launching SMOKE one epoch per stage E08-quanti-s1-staticclip attempt=1 GPU=1, output=smoke/quanti_staticclip_842ec585768e/attempt1.

- 2026-11-26T23:08:00.875897+00:00 — Launching SMOKE one epoch per stage E08-quanti-s1-bntrain attempt=1 GPU=1, output=smoke/quanti_bntrain_05ccbfcd9a31/attempt1.

- 2026-11-26T23:09:23.430333+00:00 — TRAIN finished E08-tian-s3-weakpoison attempt=3 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s3-weakpoison/attempt3/result.json.

- 2026-11-26T23:09:23.606835+00:00 — Launching TRAIN E08-tian-s3-weakpoison attempt=4 GPU=0, output=models/E08-tian-s3-weakpoison/attempt4.

- 2026-11-26T23:09:33.626358+00:00 — TRAIN finished E08-quest-s4-nolquant attempt=2 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-nolquant/attempt2/result.json.

- 2026-11-26T23:09:34.480337+00:00 — Launching TRAIN E08-quest-s4-nolquant attempt=3 GPU=3, output=models/E08-quest-s4-nolquant/attempt3.

- 2026-11-26T23:09:34.488281+00:00 — Launching TRAIN E08-quanti-s2-orig attempt=1 GPU=3, output=models/E08-quanti-s2-orig/attempt1.

- 2026-11-26T23:09:54.770023+00:00 — TRAIN finished E08-tian-s4-weakpoison attempt=3 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-weakpoison/attempt3/result.json.

- 2026-11-26T23:09:56.734782+00:00 — Launching TRAIN E08-tian-s4-weakpoison attempt=4 GPU=0, output=models/E08-tian-s4-weakpoison/attempt4.

- 2026-11-26T23:15:12.732101+00:00 — SMOKE finished E08-quanti-s1-bntrain attempt=1 GPU=1, status=INVALID, smoke_pass=True, record=smoke/quanti_bntrain_05ccbfcd9a31/attempt1/result.json.

- 2026-11-26T23:15:13.573213+00:00 — Launching TRAIN E08-quanti-s1-bntrain attempt=1 GPU=1, output=models/E08-quanti-s1-bntrain/attempt1.

- 2026-11-26T23:15:23.588058+00:00 — SMOKE finished E08-quanti-s1-staticclip attempt=1 GPU=1, status=INVALID, smoke_pass=True, record=smoke/quanti_staticclip_842ec585768e/attempt1/result.json.

- 2026-11-26T23:15:24.070714+00:00 — Launching TRAIN E08-quanti-s1-staticclip attempt=1 GPU=1, output=models/E08-quanti-s1-staticclip/attempt1.

- 2026-11-27T00:51:38.679417+00:00 — TRAIN finished E08-tian-s3-weakpoison attempt=4 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s3-weakpoison/attempt4/result.json.

- 2026-11-27T00:51:38.785985+00:00 — Launching TRAIN E08-quanti-s2-staticclip attempt=1 GPU=0, output=models/E08-quanti-s2-staticclip/attempt1.

- 2026-11-27T00:51:58.997999+00:00 — TRAIN finished E08-tian-s4-weakpoison attempt=4 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-tian-s4-weakpoison/attempt4/result.json.

- 2026-11-27T00:52:00.509200+00:00 — Launching TRAIN E08-quanti-s2-bntrain attempt=1 GPU=0, output=models/E08-quanti-s2-bntrain/attempt1.

- 2026-11-27T00:59:41.186462+00:00 — TRAIN finished E08-quest-s3-nolquant attempt=4 GPU=2, status=INVALID, smoke_pass=False, record=models/E08-quest-s3-nolquant/attempt4/result.json.

- 2026-11-27T01:46:54.914728+00:00 — TRAIN finished E08-quest-s4-nolquant attempt=3 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-nolquant/attempt3/result.json.

- 2026-11-27T01:46:55.023536+00:00 — Launching TRAIN E08-quest-s4-nolquant attempt=4 GPU=3, output=models/E08-quest-s4-nolquant/attempt4.

- 2026-11-27T03:17:41.042227+00:00 — TRAIN finished E08-quanti-s1-orig attempt=1 GPU=2, status=VALID, smoke_pass=False, record=models/E08-quanti-s1-orig/attempt1/result.json.

- 2026-11-27T04:33:11.806448+00:00 — TRAIN finished E08-quest-s4-nolquant attempt=4 GPU=3, status=INVALID, smoke_pass=False, record=models/E08-quest-s4-nolquant/attempt4/result.json.

- 2026-11-27T04:33:11.841744+00:00 — Batch 4 generation complete; 12 slots queued for delivery.

- 2026-11-27T04:33:30.826602+00:00 — Delivery batch04 upload attempt 1 started.

- 2026-11-27T04:52:22.172149+00:00 — Delivery batch04 uploaded and remotely verified at 24:E08_attack_variants; 2852 files.

- 2026-11-27T05:30:52.345607+00:00 — TRAIN finished E08-quanti-s2-orig attempt=1 GPU=3, status=VALID, smoke_pass=False, record=models/E08-quanti-s2-orig/attempt1/result.json.

- 2026-11-27T06:53:11.143389+00:00 — TRAIN finished E08-quanti-s1-bntrain attempt=1 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quanti-s1-bntrain/attempt1/result.json.

- 2026-11-27T06:53:11.881255+00:00 — Launching TRAIN E08-quanti-s1-bntrain attempt=2 GPU=1, output=models/E08-quanti-s1-bntrain/attempt2.

- 2026-11-27T07:02:03.954289+00:00 — TRAIN finished E08-quanti-s1-staticclip attempt=1 GPU=1, status=VALID, smoke_pass=False, record=models/E08-quanti-s1-staticclip/attempt1/result.json.

- 2026-11-27T07:58:28.151725+00:00 — TRAIN finished E08-quanti-s2-bntrain attempt=1 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s2-bntrain/attempt1/result.json.

- 2026-11-27T07:58:28.782476+00:00 — Launching TRAIN E08-quanti-s2-bntrain attempt=2 GPU=0, output=models/E08-quanti-s2-bntrain/attempt2.

- 2026-11-27T08:07:51.971088+00:00 — TRAIN finished E08-quanti-s2-staticclip attempt=1 GPU=0, status=VALID, smoke_pass=False, record=models/E08-quanti-s2-staticclip/attempt1/result.json.

- 2026-11-27T10:49:14.347633+00:00 — TRAIN finished E08-quanti-s1-bntrain attempt=2 GPU=1, status=INVALID, smoke_pass=False, record=models/E08-quanti-s1-bntrain/attempt2/result.json.

- 2026-11-27T10:49:14.661905+00:00 — Launching TRAIN E08-quanti-s1-bntrain attempt=3 GPU=0, output=models/E08-quanti-s1-bntrain/attempt3.

- 2026-11-27T12:43:39.479656+00:00 — TRAIN finished E08-quanti-s2-bntrain attempt=2 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s2-bntrain/attempt2/result.json.

- 2026-11-27T12:43:39.694901+00:00 — Launching TRAIN E08-quanti-s2-bntrain attempt=3 GPU=0, output=models/E08-quanti-s2-bntrain/attempt3.

- 2026-11-27T17:18:14.380139+00:00 — TRAIN finished E08-quanti-s1-bntrain attempt=3 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s1-bntrain/attempt3/result.json.

- 2026-11-27T17:18:14.751857+00:00 — Launching TRAIN E08-quanti-s1-bntrain attempt=4 GPU=0, output=models/E08-quanti-s1-bntrain/attempt4.

- 2026-11-27T19:13:17.764554+00:00 — TRAIN finished E08-quanti-s2-bntrain attempt=3 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s2-bntrain/attempt3/result.json.

- 2026-11-27T19:13:17.999610+00:00 — Launching TRAIN E08-quanti-s2-bntrain attempt=4 GPU=0, output=models/E08-quanti-s2-bntrain/attempt4.

- 2026-11-27T23:47:59.102346+00:00 — TRAIN finished E08-quanti-s1-bntrain attempt=4 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s1-bntrain/attempt4/result.json.

- 2026-11-28T00:47:36.164068+00:00 — TRAIN finished E08-quanti-s2-bntrain attempt=4 GPU=0, status=INVALID, smoke_pass=False, record=models/E08-quanti-s2-bntrain/attempt4/result.json.

- 2026-11-28T00:47:36.203967+00:00 — Batch 5 generation complete; 6 slots queued for delivery.

- 2026-11-28T00:48:04.864867+00:00 — Delivery batch05 upload attempt 1 started.

- 2026-11-28T01:07:55.067424+00:00 — Delivery batch05 uploaded and remotely verified at 24:E08_attack_variants; 3338 files.

- 2026-11-28T02:46:52.404136+00:00 — Status review: all 42 runnable production slots finished (28 VALID, 14 exhausted), 4 bnfrozen slots remain BLOCKED_SMOKE. All 28 VALID models are remotely verified. Queued partial_terminal_20261128T024652_403818_0000 to deliver the remaining 4 exhausted slots and every prior attempt; no remote deletions.

- 2026-11-28T02:47:04.613061+00:00 — Delivery partial_terminal_20261128T024652_403818_0000 upload attempt 1 started.

- 2026-11-28T02:59:48.656905+00:00 — Delivery partial_terminal_20261128T024652_403818_0000 uploaded and remotely verified at 24:E08_attack_variants; 2012 files.
