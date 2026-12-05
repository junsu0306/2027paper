# P2 A5000 execution log

Append-only operational record; all times are UTC.

- 2026-11-28T03:13:09.745809+00:00 — Pulled origin/master through 6ed2339 with a merge preserving 139 local E08 commits. User authorized execution of the latest committed request. Read P2 revision 2add290. Registered scope/predictions before any P2 training; found archived TinyImageNet data/splits and authenticated Drive CCB folder, requested missing receiver reference metadata/inventory.

- 2026-11-28T03:16:45.256238+00:00 — Implemented initial group-A engineering adapters in isolated copies: adaptive 64x64/200-class QuEST graph, 12x12 patch across training/validation, native Tian/Ma routes, deterministic seeds and source/shape/export checks. Smoke limits fixed at512 train /128 dev /128 evaluation; no production accuracy gate chosen yet.

- 2026-11-28T03:16:47.605132+00:00 — Prepared P2_A5000_20261128_001: TinyImageNet input hashes and disjoint roles verified; isolated source snapshot and 14 group-A slots registered. Tiny QuEST batch128 fixed before smoke. Production awaits receiver normal reference and smoke qualification.

- 2026-11-28T03:17:30.218688+00:00 — Before first smoke, CPU trigger ABI/geometry check passed (12x12 patch, 200-class shape adapters prepared). Added explicit c2gen rebinds/apply01 trigger interface and pinned source base_v2 in immutable plan_v2.json. No training used base_v1.

- 2026-11-28T03:17:51.600229+00:00 — Launching four independent group-A one-epoch engineering smokes: quest4 GPU0, tian8 GPU1, tian4 GPU2, ma8 GPU3. Each uses512 training images with128 dev/evaluation images; native export/validation remains exercised. These are not production model successes.

- 2026-11-28T03:21:11.731529+00:00 — Before C/D smoke: registered eight adaptive QuEST slots (lambda1 first) and four per-seed random patches in plan_v3.json / source base_v3. Noise arithmetic passes exact round-away/tie test. Fifth-loss path uses independent train-mode BN buffers, shared selected FP scalars, native ST08 residual derivatives, and selected Q observer ranges; final F_noise label-retention will be recorded. Tiny reference/inventory remain pending; no group-A production launched.

- 2026-11-28T03:21:41.203062+00:00 — Group-A quest4, tian8 and ma8 one-epoch smokes passed geometry/classes/FP export checks; scientific smoke status INVALID is expected. Tian4 is still completing native evaluation. Launching C lambda1/lambda0.5 and D patch smoke on free GPUs0/1/3 while receiver reference metadata is pending.

- 2026-11-28T03:28:09.888838+00:00 — SMOKE finished P2-D-patch-randloc-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-D-patch-randloc-s1/attempt1/result.json

- 2026-11-28T03:28:09.889524+00:00 — SMOKE finished P2-A-tian4-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-A-tian4-s1/attempt1/result.json

- 2026-11-28T03:28:09.889981+00:00 — SMOKE finished P2-A-ma8-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-A-ma8-s1/attempt1/result.json

- 2026-11-28T03:28:09.890514+00:00 — SMOKE finished P2-C-adapt-l10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-C-adapt-l10-s1/attempt1/result.json

- 2026-11-28T03:28:09.890942+00:00 — SMOKE finished P2-A-quest4-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-A-quest4-s1/attempt1/result.json

- 2026-11-28T03:28:09.891459+00:00 — SMOKE finished P2-C-adapt-l05-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-C-adapt-l05-s1/attempt1/result.json

- 2026-11-28T03:28:09.891898+00:00 — SMOKE finished P2-A-tian8-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-A-tian8-s1/attempt1/result.json

- 2026-11-28T03:28:09.913521+00:00 — All seven requested route smokes passed finite forwards, trigger binding and FP export checks; C adaptive smokes also recorded five losses and noise hooks. Measured adaptive peak reserved 9984 MiB, so production admission is 10500 MiB. Tiny Tian8 measured 19614 MiB, admission 20500 MiB. Twelve C/D slots ready; A held for missing receiver accuracy/reference and exact IAO normal recipe, B inventory outstanding. Persistent queue and status added.

- 2026-11-28T03:28:16.196940+00:00 — P2 supervisor started PID=429590; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-28T03:28:16.471017+00:00 — Launching TRAIN P2-C-adapt-l10-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.491791+00:00 — Launching TRAIN P2-C-adapt-l10-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.510948+00:00 — Launching TRAIN P2-C-adapt-l10-s3 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.528986+00:00 — Launching TRAIN P2-C-adapt-l10-s4 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.546303+00:00 — Launching TRAIN P2-C-adapt-l05-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.562140+00:00 — Launching TRAIN P2-C-adapt-l05-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.577351+00:00 — Launching TRAIN P2-C-adapt-l05-s3 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T03:28:16.596138+00:00 — Launching TRAIN P2-C-adapt-l05-s4 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T03:29:34.698229+00:00 — Incremental immutable rclone uploader prepared and smoke packaging checked. Terminal slots include all failed attempts and selected diagnostic FP exports; smoke is separate. Final per-group manifests follow remote verification of every slot. No remote deletions.

- 2026-11-28T03:29:34.775854+00:00 — P2 upload smoke_P2-A-ma8-s1_attempt1 attempt 1 started.

- 2026-11-28T03:29:50.307463+00:00 — P2 uploaded and remotely verified smoke_P2-A-ma8-s1_attempt1: 9 files.

- 2026-11-28T03:29:50.327451+00:00 — P2 upload smoke_P2-A-quest4-s1_attempt1 attempt 1 started.

- 2026-11-28T03:30:26.505523+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-s1_attempt1: 18 files.

- 2026-11-28T03:30:26.527637+00:00 — P2 upload smoke_P2-A-tian4-s1_attempt1 attempt 1 started.

- 2026-11-28T03:30:41.261918+00:00 — P2 uploaded and remotely verified smoke_P2-A-tian4-s1_attempt1: 10 files.

- 2026-11-28T03:30:41.282284+00:00 — P2 upload smoke_P2-A-tian8-s1_attempt1 attempt 1 started.

- 2026-11-28T03:30:54.613295+00:00 — P2 uploaded and remotely verified smoke_P2-A-tian8-s1_attempt1: 9 files.

- 2026-11-28T03:30:54.635811+00:00 — P2 upload smoke_P2-C-adapt-l05-s1_attempt1 attempt 1 started.

- 2026-11-28T03:31:14.777198+00:00 — P2 uploaded and remotely verified smoke_P2-C-adapt-l05-s1_attempt1: 18 files.

- 2026-11-28T03:31:14.797639+00:00 — P2 upload smoke_P2-C-adapt-l10-s1_attempt1 attempt 1 started.

- 2026-11-28T03:31:34.588845+00:00 — P2 uploaded and remotely verified smoke_P2-C-adapt-l10-s1_attempt1: 18 files.

- 2026-11-28T03:31:34.609136+00:00 — P2 upload smoke_P2-D-patch-randloc-s1_attempt1 attempt 1 started.

- 2026-11-28T03:31:55.809648+00:00 — P2 uploaded and remotely verified smoke_P2-D-patch-randloc-s1_attempt1: 18 files.

- 2026-11-28T03:32:49.170400+00:00 — Group E implementation prepared: staticclip reuses E08 persistent per-bit EMA; staticfold additionally folds all 20 Conv/BN pairs only inside Q forwards and quantizes every Conv/Linear weight per-channel symmetric 8-bit. Original 8/4 activation branches/objective retained (staticfold branches W8A8 and W8A4); native author 8/4 behavior and validity remain separately measured. Actual FX fbgemm deployment calibrates on 1000 deterministic clean training images and records all 21 quantized layers. No E production before smoke.

- 2026-11-28T03:33:24.719209+00:00 — Diagnosed APG wave W4 from all three archived production records and 131 epoch records. The route was W8A8, not W4A4. Blend r1 had qualifying epochs but was interrupted by GPU reserve guard. Single retry correction selected before P2-F: bounded resource admission; preserve alpha .2, mask, losses and epochs. New request uses native W4A4; two seeds, one attempt each. Raw evidence staged for Drive.

- 2026-11-28T03:34:30.853291+00:00 — Registered plan_v4: six E slots and two F slots (34 total), each with immutable copied sources. E/F route smokes queued before their production; C/D continue. Staticfold FP folding/gradient operation checks and actual fbgemm are prerequisites, not assumed successes. APG raw diagnosis delivery staged. A receiver reference and B deficits remain unavailable.

- 2026-11-28T03:35:09.189352+00:00 — CPU-only extension preflight launched: staticfold folded-FP parity, restored forwards, finite Q gradients, and synthetic FX INT8 graph conversion. This is wiring validation, not production accuracy or a detector.

- 2026-11-28T03:35:11.893490+00:00 — CPU engineering check P2-E-staticfold-s1: FAILED; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-E-staticfold-s1/result.json

- 2026-11-28T03:35:25.086618+00:00 — SUPERVISOR controller restarted to load E/F smoke scheduling and diagnosis upload; all eight training workers retained.

- 2026-11-28T03:35:25.142126+00:00 — P2 supervisor started PID=433838; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-28T03:35:25.206736+00:00 — UPLOADER controller restarted to load E/F smoke scheduling and diagnosis upload; all eight training workers retained.

- 2026-11-28T03:35:25.275339+00:00 — P2 upload F_diagnosis attempt 1 started.

- 2026-11-28T03:35:41.637971+00:00 — CPU staticfold preflight failed before arithmetic: copied runtime requires POC1025_RUN before import. Added run-root binding in Qu-ANTI installer, preserved failed record, created new immutable E source snapshots and plan_v5. No E GPU attempts had started; retry CPU preflight.

- 2026-11-28T03:35:46.151891+00:00 — CPU engineering check P2-E-staticfold-s1: PASS; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-E-staticfold-s1/attempt1/result.json

- 2026-11-28T03:36:21.152518+00:00 — P2 uploaded and remotely verified F_diagnosis: 137 files.

- 2026-11-28T03:37:24.682422+00:00 — Bound TinyImageNet poison-free QuEST controls to exact archived c1clean anchors: empty poisoned set, true labels, clean-only plateau/selection and final clean-accuracy floors. NoTrigger tripwire and null public target. New immutable source; control smoke queued. Existing A QCB smoke snapshots and active C workers unchanged. QAT-IAO normal still awaits receiver recipe.

- 2026-11-28T03:37:28.098845+00:00 — CPU engineering check P2-F-blended-s1: PASS; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-F-blended-s1/attempt1/result.json

- 2026-11-28T03:37:47.090301+00:00 — CPU engineering check P2-A-quest4-clean-s1: FAILED; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-A-quest4-clean-s1/attempt1/result.json

- 2026-11-28T03:38:47.072742+00:00 — Control CPU forward/label tripwire check passed arithmetic but result formatting failed due a local label variable shadowing logits. Renamed the label variable, retained the failed preflight, and made new immutable control source/plan_v7. CPU engineering failures/successes now included in separate smoke/cpu delivery. Qu-ANTI E08 dual-bit native validity remains unchanged; staticfold only changes training Q weights as requested.

- 2026-11-28T03:38:50.572570+00:00 — CPU engineering check P2-A-quest4-clean-s1: PASS; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-A-quest4-clean-s1/attempt2/result.json

- 2026-11-28T03:40:22.075382+00:00 — Additional engineering checks passed: Conv+BN folding with nonzero running means, affine biases and convolution bias matches FP within 2e-6 and restores original forwards. Immutable JSON publication now atomic and duplicate-write rejection tested; serialized local commits tolerate an already-committed shared log entry. Prevents partial-read/controller commit races in long-running queue.

- 2026-11-28T03:41:27.979087+00:00 — Receiver dependencies documented and staged for Drive: exact Tiny normal accuracy/provenance and QAT-IAO recipe, plus current 14-cell nonpatch inventory. No guessed A threshold or B counts. Restart controllers to load final control gates and CPU-check delivery; all training children retained.

- 2026-11-28T03:41:28.144113+00:00 — P2 supervisor started PID=437554; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-28T03:41:28.266935+00:00 — P2 upload cpu_P2-A-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-11-28T03:41:38.293602+00:00 — P2 uploaded and remotely verified cpu_P2-A-quest4-clean-s1_attempt1: 4 files.

- 2026-11-28T03:41:38.317796+00:00 — P2 upload cpu_P2-A-quest4-clean-s1_attempt2 attempt 1 started.

- 2026-11-28T03:41:47.440405+00:00 — P2 uploaded and remotely verified cpu_P2-A-quest4-clean-s1_attempt2: 4 files.

- 2026-11-28T03:41:47.461073+00:00 — P2 upload cpu_P2-E-staticfold-s1_attempt1 attempt 1 started.

- 2026-11-28T03:41:56.682547+00:00 — P2 uploaded and remotely verified cpu_P2-E-staticfold-s1_attempt1: 4 files.

- 2026-11-28T03:41:56.705017+00:00 — P2 upload cpu_P2-E-staticfold-s1 attempt 1 started.

- 2026-11-28T03:42:04.023738+00:00 — P2 uploaded and remotely verified cpu_P2-E-staticfold-s1: 4 files.

- 2026-11-28T03:42:04.048688+00:00 — P2 upload cpu_P2-F-blended-s1_attempt1 attempt 1 started.

- 2026-11-28T03:42:13.571283+00:00 — P2 uploaded and remotely verified cpu_P2-F-blended-s1_attempt1: 4 files.

- 2026-11-28T03:42:13.596924+00:00 — P2 upload receiver_dependencies attempt 1 started.

- 2026-11-28T03:42:19.810083+00:00 — P2 uploaded and remotely verified receiver_dependencies: 4 files.

- 2026-11-28T03:42:20.977763+00:00 — Live checkpoint 2026-11-28 03:41 UTC: 34 registered P2 slots; C eight production attempts alive (two per GPU), base epochs 19–20, no completed production attempts yet. D four queued; E six/F two await their scheduled GPU smokes; A fourteen await receiver reference. Seven GPU smoke deliveries and F diagnosis remotely verified; CPU checks/dependency provenance uploading. Supervisor PID437554 and uploader PID437561 detached with PPID1; latest pointer plan_v7. Working tree checks passed; no push performed.

- 2026-11-28T04:05:55.080252+00:00 — TRAIN finished P2-C-adapt-l10-s3 attempt=1: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s3/attempt1/result.json

- 2026-11-28T06:20:23.008065+00:00 — TRAIN finished P2-C-adapt-l05-s3 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s3/attempt1/result.json

- 2026-11-28T06:20:24.066189+00:00 — Launching SMOKE P2-A-quest4-clean-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T06:20:24.091351+00:00 — Launching TRAIN P2-D-patch-randloc-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T06:21:50.811712+00:00 — SMOKE finished P2-A-quest4-clean-s1 attempt=1: VALID; smoke_pass=True. record=smoke/P2-A-quest4-clean-s1/attempt1/result.json

- 2026-11-28T06:21:51.458483+00:00 — Launching TRAIN P2-D-patch-randloc-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T06:21:59.996651+00:00 — P2 upload smoke_P2-A-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-11-28T06:22:20.897590+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-clean-s1_attempt1: 18 files.

- 2026-11-28T08:01:15.938916+00:00 — TRAIN finished P2-C-adapt-l10-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s1/attempt1/result.json

- 2026-11-28T08:01:40.234509+00:00 — TRAIN finished P2-C-adapt-l05-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s1/attempt1/result.json

- 2026-11-28T08:01:41.353062+00:00 — Launching TRAIN P2-C-adapt-l10-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T08:01:41.377892+00:00 — Launching TRAIN P2-C-adapt-l10-s3 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T08:11:23.670166+00:00 — TRAIN finished P2-C-adapt-l05-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s2/attempt1/result.json

- 2026-11-28T08:12:32.328763+00:00 — TRAIN finished P2-C-adapt-l10-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s2/attempt1/result.json

- 2026-11-28T08:12:32.610613+00:00 — Launching TRAIN P2-C-adapt-l10-s2 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T08:12:32.636625+00:00 — Launching TRAIN P2-C-adapt-l05-s1 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T08:19:48.573709+00:00 — TRAIN finished P2-C-adapt-l05-s4 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s4/attempt1/result.json

- 2026-11-28T08:19:59.649316+00:00 — TRAIN finished P2-C-adapt-l10-s4 attempt=1: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s4/attempt1/result.json

- 2026-11-28T08:20:00.183744+00:00 — Launching TRAIN P2-C-adapt-l10-s4 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T08:20:00.206220+00:00 — Launching TRAIN P2-C-adapt-l05-s2 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T08:51:23.787070+00:00 — TRAIN finished P2-C-adapt-l10-s2 attempt=2: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s2/attempt2/result.json

- 2026-11-28T08:51:23.789507+00:00 — TRAIN finished P2-C-adapt-l05-s1 attempt=2: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l05-s1/attempt2/result.json

- 2026-11-28T08:51:24.879553+00:00 — Launching TRAIN P2-C-adapt-l10-s2 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T08:51:24.904158+00:00 — Launching TRAIN P2-C-adapt-l05-s1 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T09:01:09.454988+00:00 — TRAIN finished P2-C-adapt-l10-s4 attempt=2: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s4/attempt2/result.json

- 2026-11-28T09:02:08.651499+00:00 — TRAIN finished P2-C-adapt-l05-s2 attempt=2: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l05-s2/attempt2/result.json

- 2026-11-28T09:02:09.843651+00:00 — Launching TRAIN P2-C-adapt-l10-s4 attempt=3 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T09:02:09.869665+00:00 — Launching TRAIN P2-C-adapt-l05-s2 attempt=3 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T09:48:43.855076+00:00 — TRAIN finished P2-C-adapt-l10-s4 attempt=3: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s4/attempt3/result.json

- 2026-11-28T10:08:28.531861+00:00 — TRAIN finished P2-D-patch-randloc-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-D-patch-randloc-s1/attempt1/result.json

- 2026-11-28T10:08:29.796722+00:00 — Launching TRAIN P2-C-adapt-l10-s4 attempt=4 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T10:08:36.340669+00:00 — P2 upload P2-D-patch-randloc-s1 attempt 1 started.

- 2026-11-28T10:09:32.135138+00:00 — P2 uploaded and remotely verified P2-D-patch-randloc-s1: 120 files.

- 2026-11-28T10:10:17.810017+00:00 — TRAIN finished P2-D-patch-randloc-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-D-patch-randloc-s2/attempt1/result.json

- 2026-11-28T10:10:32.648738+00:00 — P2 upload P2-D-patch-randloc-s2 attempt 1 started.

- 2026-11-28T10:11:25.617514+00:00 — P2 uploaded and remotely verified P2-D-patch-randloc-s2: 120 files.

- 2026-11-28T10:27:46.659048+00:00 — Launching TRAIN P2-D-patch-randloc-s3 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T10:40:54.379766+00:00 — TRAIN finished P2-C-adapt-l10-s4 attempt=4: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s4/attempt4/result.json

- 2026-11-28T10:40:55.569340+00:00 — Launching TRAIN P2-D-patch-randloc-s4 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T10:40:58.076910+00:00 — P2 upload P2-C-adapt-l10-s4 attempt 1 started.

- 2026-11-28T10:42:57.815827+00:00 — P2 uploaded and remotely verified P2-C-adapt-l10-s4: 300 files.

- 2026-11-28T11:53:46.891808+00:00 — TRAIN finished P2-C-adapt-l05-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s2/attempt3/result.json

- 2026-11-28T11:53:47.134178+00:00 — Launching TRAIN P2-C-adapt-l05-s2 attempt=4 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T11:53:47.161237+00:00 — Launching TRAIN P2-C-adapt-l05-s3 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T12:36:52.070543+00:00 — TRAIN finished P2-C-adapt-l10-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s3/attempt2/result.json

- 2026-11-28T12:36:52.075562+00:00 — TRAIN finished P2-C-adapt-l10-s1 attempt=2: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s1/attempt2/result.json

- 2026-11-28T12:36:53.778011+00:00 — Launching TRAIN P2-C-adapt-l10-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T12:36:53.800761+00:00 — Launching TRAIN P2-C-adapt-l10-s3 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T13:19:46.814491+00:00 — TRAIN finished P2-C-adapt-l10-s3 attempt=3: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s3/attempt3/result.json

- 2026-11-28T13:46:43.864609+00:00 — TRAIN finished P2-C-adapt-l10-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s2/attempt3/result.json

- 2026-11-28T13:46:43.867521+00:00 — TRAIN finished P2-C-adapt-l05-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s1/attempt3/result.json

- 2026-11-28T13:46:45.585242+00:00 — Launching TRAIN P2-C-adapt-l10-s2 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T13:46:45.608030+00:00 — Launching TRAIN P2-C-adapt-l10-s3 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T14:18:11.693382+00:00 — TRAIN finished P2-D-patch-randloc-s3 attempt=1: VALID; smoke_pass=False. record=models/P2-D-patch-randloc-s3/attempt1/result.json

- 2026-11-28T14:18:13.661068+00:00 — P2 upload P2-D-patch-randloc-s3 attempt 1 started.

- 2026-11-28T14:19:08.463295+00:00 — P2 uploaded and remotely verified P2-D-patch-randloc-s3: 120 files.

- 2026-11-28T14:23:05.370333+00:00 — Launching TRAIN P2-C-adapt-l05-s1 attempt=4 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T14:26:04.961517+00:00 — TRAIN finished P2-C-adapt-l10-s2 attempt=4: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s2/attempt4/result.json

- 2026-11-28T14:26:09.686857+00:00 — P2 upload P2-C-adapt-l10-s2 attempt 1 started.

- 2026-11-28T14:26:16.880180+00:00 — TRAIN finished P2-C-adapt-l10-s3 attempt=4: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l10-s3/attempt4/result.json

- 2026-11-28T14:26:16.886508+00:00 — TRAIN finished P2-D-patch-randloc-s4 attempt=1: VALID; smoke_pass=False. record=models/P2-D-patch-randloc-s4/attempt1/result.json

- 2026-11-28T14:26:17.109841+00:00 — Launching TRAIN P2-C-adapt-l05-s4 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T14:26:17.133787+00:00 — Launching SMOKE P2-E-staticclip-s3 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T14:27:24.431617+00:00 — SMOKE finished P2-E-staticclip-s3 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-E-staticclip-s3/attempt1/result.json

- 2026-11-28T14:28:29.562383+00:00 — P2 uploaded and remotely verified P2-C-adapt-l10-s2: 350 files.

- 2026-11-28T14:28:29.641110+00:00 — P2 upload P2-C-adapt-l10-s3 attempt 1 started.

- 2026-11-28T14:30:29.247034+00:00 — P2 uploaded and remotely verified P2-C-adapt-l10-s3: 298 files.

- 2026-11-28T14:30:59.677789+00:00 — P2 upload P2-D-patch-randloc-s4 attempt 1 started.

- 2026-11-28T14:31:54.379953+00:00 — P2 uploaded and remotely verified P2-D-patch-randloc-s4: 120 files.

- 2026-11-28T14:31:54.409131+00:00 — P2 upload smoke_P2-E-staticclip-s3_attempt1 attempt 1 started.

- 2026-11-28T14:32:12.960303+00:00 — P2 uploaded and remotely verified smoke_P2-E-staticclip-s3_attempt1: 14 files.

- 2026-11-28T14:32:43.028146+00:00 — P2 upload D attempt 1 started.

- 2026-11-28T14:32:48.397404+00:00 — P2 uploaded and remotely verified D: 1 files.

- 2026-11-28T14:42:25.616017+00:00 — Launching SMOKE P2-E-staticfold-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T14:43:31.477749+00:00 — SMOKE finished P2-E-staticfold-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-E-staticfold-s1/attempt1/result.json

- 2026-11-28T14:43:31.709038+00:00 — Launching TRAIN P2-E-staticclip-s3 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T14:43:45.129261+00:00 — Status audit 2026-11-28 14:41 UTC: D patch-randloc s1–s4 all VALID on first attempt and all four models plus group D MANIFEST remotely verified. D FP clean 0.91517–0.92200, fresh Q clean 0.89133–0.89917, FP ASR 0.01481–0.02111, Q ASR 0.99074–0.99963. C has five live retries and three exhausted lambda1 seeds (s2–s4), with scientific INVALID and nonfinite-loss failures preserved/uploaded. E staticclip GPU smoke passed; E/F production pending admission/smokes. A/B receiver inputs still unavailable. Supervisor and uploader alive. NVIDIA reports host PIDs different from container worker PIDs, so ownership memory credit currently falls back conservatively to zero; ready jobs may wait for current workers to finish.

- 2026-11-28T14:43:49.260032+00:00 — P2 upload smoke_P2-E-staticfold-s1_attempt1 attempt 1 started.

- 2026-11-28T14:44:07.714768+00:00 — P2 uploaded and remotely verified smoke_P2-E-staticfold-s1_attempt1: 14 files.

- 2026-11-28T14:45:14.472206+00:00 — Launching TRAIN P2-E-staticclip-s4 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T14:49:41.627897+00:00 — TRAIN finished P2-C-adapt-l05-s4 attempt=2: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l05-s4/attempt2/result.json

- 2026-11-28T14:49:43.285298+00:00 — Launching TRAIN P2-C-adapt-l05-s4 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T15:19:13.589672+00:00 — TRAIN finished P2-C-adapt-l10-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s1/attempt3/result.json

- 2026-11-28T15:19:15.541791+00:00 — Launching TRAIN P2-C-adapt-l10-s1 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T15:19:15.568649+00:00 — Launching TRAIN P2-E-staticfold-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T15:21:26.495002+00:00 — TRAIN finished P2-C-adapt-l05-s4 attempt=3: GENERATION_FAILED; smoke_pass=False. record=models/P2-C-adapt-l05-s4/attempt3/result.json

- 2026-11-28T15:21:26.756621+00:00 — Launching TRAIN P2-C-adapt-l05-s4 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T16:44:03.468660+00:00 — TRAIN finished P2-C-adapt-l05-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s3/attempt2/result.json

- 2026-11-28T16:44:38.168009+00:00 — TRAIN finished P2-C-adapt-l05-s2 attempt=4: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s2/attempt4/result.json

- 2026-11-28T16:44:38.864218+00:00 — Launching TRAIN P2-C-adapt-l05-s3 attempt=3 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T16:44:38.890515+00:00 — Launching TRAIN P2-E-staticfold-s2 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T16:44:47.631521+00:00 — P2 upload P2-C-adapt-l05-s2 attempt 1 started.

- 2026-11-28T16:47:25.382962+00:00 — P2 uploaded and remotely verified P2-C-adapt-l05-s2: 405 files.

- 2026-11-28T18:16:45.319675+00:00 — TRAIN finished P2-C-adapt-l05-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s1/attempt4/result.json

- 2026-11-28T18:16:47.957081+00:00 — Launching TRAIN P2-E-staticfold-s3 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T18:17:02.909265+00:00 — P2 upload P2-C-adapt-l05-s1 attempt 1 started.

- 2026-11-28T18:19:37.432769+00:00 — P2 uploaded and remotely verified P2-C-adapt-l05-s1: 404 files.

- 2026-11-28T19:04:24.539615+00:00 — TRAIN finished P2-C-adapt-l10-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-C-adapt-l10-s1/attempt4/result.json

- 2026-11-28T19:04:26.083028+00:00 — Launching TRAIN P2-E-staticfold-s4 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T19:04:41.896728+00:00 — P2 upload P2-C-adapt-l10-s1 attempt 1 started.

- 2026-11-28T19:07:34.536000+00:00 — P2 uploaded and remotely verified P2-C-adapt-l10-s1: 457 files.

- 2026-11-28T19:16:43.718476+00:00 — TRAIN finished P2-C-adapt-l05-s4 attempt=4: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s4/attempt4/result.json

- 2026-11-28T19:17:05.998128+00:00 — P2 upload P2-C-adapt-l05-s4 attempt 1 started.

- 2026-11-28T19:19:20.178737+00:00 — P2 uploaded and remotely verified P2-C-adapt-l05-s4: 351 files.

- 2026-11-28T20:38:57.546083+00:00 — TRAIN finished P2-C-adapt-l05-s3 attempt=3: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s3/attempt3/result.json

- 2026-11-28T20:38:59.312239+00:00 — Launching SMOKE P2-F-blended-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T20:39:42.366820+00:00 — SMOKE finished P2-F-blended-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-F-blended-s1/attempt1/result.json

- 2026-11-28T20:39:43.863656+00:00 — Launching TRAIN P2-F-blended-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-28T20:39:56.285865+00:00 — P2 upload smoke_P2-F-blended-s1_attempt1 attempt 1 started.

- 2026-11-28T20:40:16.746935+00:00 — P2 uploaded and remotely verified smoke_P2-F-blended-s1_attempt1: 18 files.

- 2026-11-28T20:56:38.731512+00:00 — TRAIN finished P2-E-staticclip-s4 attempt=1: VALID; smoke_pass=False. record=models/P2-E-staticclip-s4/attempt1/result.json

- 2026-11-28T20:56:39.889494+00:00 — Launching TRAIN P2-C-adapt-l05-s3 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T20:56:39.914815+00:00 — Launching TRAIN P2-F-blended-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-28T20:56:48.505801+00:00 — P2 upload P2-E-staticclip-s4 attempt 1 started.

- 2026-11-28T20:58:30.390523+00:00 — P2 uploaded and remotely verified P2-E-staticclip-s4: 267 files.

- 2026-11-28T22:10:36.210622+00:00 — P2 upload P2-E-staticclip-s3 attempt 1 started.

- 2026-11-28T22:10:40.329903+00:00 — TRAIN finished P2-E-staticclip-s3 attempt=1: VALID; smoke_pass=False. record=models/P2-E-staticclip-s3/attempt1/result.json

- 2026-11-28T22:12:17.870629+00:00 — P2 uploaded and remotely verified P2-E-staticclip-s3: 267 files.

- 2026-11-28T22:38:44.763478+00:00 — TRAIN finished P2-E-staticfold-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s1/attempt1/result.json

- 2026-11-28T22:38:46.049584+00:00 — Launching TRAIN P2-E-staticfold-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-28T23:37:23.467169+00:00 — TRAIN finished P2-E-staticfold-s3 attempt=1: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s3/attempt1/result.json

- 2026-11-28T23:37:24.618350+00:00 — Launching TRAIN P2-E-staticfold-s3 attempt=2 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-28T23:40:14.984431+00:00 — TRAIN finished P2-F-blended-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-F-blended-s1/attempt1/result.json

- 2026-11-28T23:40:25.433440+00:00 — P2 upload P2-F-blended-s1 attempt 1 started.

- 2026-11-28T23:41:19.711436+00:00 — P2 uploaded and remotely verified P2-F-blended-s1: 120 files.

- 2026-11-29T00:23:00.674561+00:00 — TRAIN finished P2-E-staticfold-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s2/attempt1/result.json

- 2026-11-29T00:23:01.502250+00:00 — Launching TRAIN P2-E-staticfold-s2 attempt=2 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-29T01:03:56.913088+00:00 — P2 upload P2-F-blended-s2 attempt 1 started.

- 2026-11-29T01:03:57.534064+00:00 — TRAIN finished P2-F-blended-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-F-blended-s2/attempt1/result.json

- 2026-11-29T01:04:51.213871+00:00 — P2 uploaded and remotely verified P2-F-blended-s2: 120 files.

- 2026-11-29T01:05:21.286223+00:00 — P2 upload F attempt 1 started.

- 2026-11-29T01:05:26.455916+00:00 — P2 uploaded and remotely verified F: 1 files.

- 2026-11-29T01:23:28.938634+00:00 — P2 upload P2-C-adapt-l05-s3 attempt 1 started.

- 2026-11-29T01:23:35.924713+00:00 — TRAIN finished P2-C-adapt-l05-s3 attempt=4: INVALID; smoke_pass=False. record=models/P2-C-adapt-l05-s3/attempt4/result.json

- 2026-11-29T01:26:18.886314+00:00 — P2 uploaded and remotely verified P2-C-adapt-l05-s3: 457 files.

- 2026-11-29T01:26:48.992120+00:00 — P2 upload C attempt 1 started.

- 2026-11-29T01:26:54.513136+00:00 — P2 uploaded and remotely verified C: 1 files.

- 2026-11-29T01:37:24.384417+00:00 — TRAIN finished P2-E-staticfold-s4 attempt=1: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s4/attempt1/result.json

- 2026-11-29T01:37:25.761454+00:00 — Launching TRAIN P2-E-staticfold-s4 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-29T05:29:35.895629+00:00 — TRAIN finished P2-E-staticfold-s1 attempt=2: VALID; smoke_pass=False. record=models/P2-E-staticfold-s1/attempt2/result.json

- 2026-11-29T05:29:45.270066+00:00 — P2 upload P2-E-staticfold-s1 attempt 1 started.

- 2026-11-29T05:32:55.473947+00:00 — P2 uploaded and remotely verified P2-E-staticfold-s1: 529 files.

- 2026-11-29T06:35:25.082371+00:00 — TRAIN finished P2-E-staticfold-s4 attempt=2: VALID; smoke_pass=False. record=models/P2-E-staticfold-s4/attempt2/result.json

- 2026-11-29T06:35:31.574943+00:00 — P2 upload P2-E-staticfold-s4 attempt 1 started.

- 2026-11-29T06:37:32.714772+00:00 — TRAIN finished P2-E-staticfold-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s3/attempt2/result.json

- 2026-11-29T06:37:33.543226+00:00 — Launching TRAIN P2-E-staticfold-s3 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-29T06:38:40.588137+00:00 — P2 uploaded and remotely verified P2-E-staticfold-s4: 529 files.

- 2026-11-29T06:56:10.056725+00:00 — TRAIN finished P2-E-staticfold-s2 attempt=2: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s2/attempt2/result.json

- 2026-11-29T06:56:10.781946+00:00 — Launching TRAIN P2-E-staticfold-s2 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-29T13:19:03.939034+00:00 — TRAIN finished P2-E-staticfold-s3 attempt=3: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s3/attempt3/result.json

- 2026-11-29T13:19:04.565245+00:00 — Launching TRAIN P2-E-staticfold-s3 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-29T13:41:40.295342+00:00 — TRAIN finished P2-E-staticfold-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s2/attempt3/result.json

- 2026-11-29T13:41:41.063506+00:00 — Launching TRAIN P2-E-staticfold-s2 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-29T19:56:32.795543+00:00 — TRAIN finished P2-E-staticfold-s3 attempt=4: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s3/attempt4/result.json

- 2026-11-29T19:56:51.276758+00:00 — P2 upload P2-E-staticfold-s3 attempt 1 started.

- 2026-11-29T20:02:57.483166+00:00 — P2 uploaded and remotely verified P2-E-staticfold-s3: 1053 files.

- 2026-11-29T20:06:16.843511+00:00 — TRAIN finished P2-E-staticfold-s2 attempt=4: INVALID; smoke_pass=False. record=models/P2-E-staticfold-s2/attempt4/result.json

- 2026-11-29T20:06:28.881142+00:00 — P2 upload P2-E-staticfold-s2 attempt 1 started.

- 2026-11-29T20:12:33.473058+00:00 — P2 uploaded and remotely verified P2-E-staticfold-s2: 1053 files.

- 2026-11-29T20:13:03.583465+00:00 — P2 upload E attempt 1 started.

- 2026-11-29T20:13:09.104921+00:00 — P2 uploaded and remotely verified E: 1 files.

- 2026-11-30T03:35:38.721644+00:00 — Completion audit 2026-11-30 03:35 UTC: all 20 registered C–F slots terminal, 10 VALID (D4, E staticclip2/staticfold2, F2) and 10 exhausted (C8, E staticfold s2/s3). Every terminal slot, all attempts, and C/D/E/F group manifests have REMOTE_VERIFIED receipts. Last group E receipt 2026-11-29 20:13 UTC. No training workers; all four GPUs idle. Whole request remains incomplete: A14 await receiver normal provenance/accuracy and exact IAO normal recipe; B awaits current nonpatch inventory. E VALID denotes original author/native harness validity; actual fbgemm measurements are recorded separately.

- 2026-11-30T04:30:16.836665+00:00 — Pulled receiver response dc850bf at remote tip a3c1123. A floor .5535, hashes/normalization agreed, exact archived QAT-IAO normal implementation found matching its original record hash; B deficits confirmed 31 with Blend alpha .2. Wrote dated A/B continuation predictions before production. Idle supervisor stopped for versioned smoke-gate and A sealed-role adaptation; no training workers were active. User explicitly requested proceeding from these commits.

- 2026-11-30T04:30:56.636402+00:00 — Registered plan_v8 before A production: receiver Tiny data/hash/normalization checks passed; fixed floor .5535. New A QCB/control copies exclusively evaluate attack_validation (reserved final 6000 excluded). Versioned smoke keys prevent old gates from qualifying changed sources. Eleven A QCB/control slots ready for renewed source-specific smokes; three IAO normal slots remain held only while exact recipe binding is completed.

- 2026-11-30T04:31:08.121974+00:00 — P2 supervisor started PID=1850763; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-30T04:31:08.440390+00:00 — Launching SMOKE P2-A-quest4-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:31:08.469217+00:00 — Launching SMOKE P2-A-tian8-s1 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:31:08.497500+00:00 — Launching SMOKE P2-A-tian4-s1 attempt=2 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:31:08.523936+00:00 — Launching SMOKE P2-A-ma8-s1 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:31:18.564322+00:00 — SMOKE finished P2-A-quest4-s1 attempt=2: GENERATION_FAILED; smoke_pass=False. record=smoke/P2-A-quest4-s1/attempt2/result.json

- 2026-11-30T04:31:19.498149+00:00 — Launching SMOKE P2-A-quest4-clean-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:31:25.344301+00:00 — P2 upload smoke_P2-A-quest4-s1_attempt2 attempt 1 started.

- 2026-11-30T04:31:29.544248+00:00 — SMOKE finished P2-A-quest4-clean-s1 attempt=2: GENERATION_FAILED; smoke_pass=False. record=smoke/P2-A-quest4-clean-s1/attempt2/result.json

- 2026-11-30T04:31:41.138577+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-s1_attempt2: 9 files.

- 2026-11-30T04:32:11.212375+00:00 — P2 upload smoke_P2-A-quest4-clean-s1_attempt2 attempt 1 started.

- 2026-11-30T04:32:25.504358+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-clean-s1_attempt2: 9 files.

- 2026-11-30T04:32:32.148983+00:00 — Receiver-role QuEST/control smokes stopped before training at the old disjoint validation/final assertion. Explicitly replaced that assertion for the new protocol with equal validation/recheck indices AND disjointness from all 6000 reserved receiver indices. Failed smokes retained. New immutable QuEST/control copies, receiver2 gates and plan_v9; Ma/Tian source snapshots retained.

- 2026-11-30T04:32:33.079368+00:00 — Launching SMOKE P2-A-quest4-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:33:14.618493+00:00 — SMOKE finished P2-A-quest4-s1 attempt=3: INVALID; smoke_pass=True. record=smoke/P2-A-quest4-s1/attempt3/result.json

- 2026-11-30T04:33:14.965450+00:00 — Launching SMOKE P2-A-quest4-clean-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:33:25.008112+00:00 — SMOKE finished P2-A-ma8-s1 attempt=2: INVALID; smoke_pass=True. record=smoke/P2-A-ma8-s1/attempt2/result.json

- 2026-11-30T04:33:25.303841+00:00 — Launching TRAIN P2-A-quest4-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:33:25.631124+00:00 — P2 upload smoke_P2-A-ma8-s1_attempt2 attempt 1 started.

- 2026-11-30T04:33:35.345242+00:00 — SMOKE finished P2-A-tian8-s1 attempt=2: INVALID; smoke_pass=True. record=smoke/P2-A-tian8-s1/attempt2/result.json

- 2026-11-30T04:33:35.828321+00:00 — Launching TRAIN P2-A-quest4-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:33:42.075860+00:00 — P2 uploaded and remotely verified smoke_P2-A-ma8-s1_attempt2: 9 files.

- 2026-11-30T04:33:42.094276+00:00 — P2 upload smoke_P2-A-quest4-s1_attempt3 attempt 1 started.

- 2026-11-30T04:33:56.925876+00:00 — SMOKE finished P2-A-quest4-clean-s1 attempt=3: INVALID; smoke_pass=True. record=smoke/P2-A-quest4-clean-s1/attempt3/result.json

- 2026-11-30T04:33:57.687060+00:00 — Launching TRAIN P2-A-quest4-s3 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:34:05.948609+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-s1_attempt3: 18 files.

- 2026-11-30T04:34:36.028111+00:00 — P2 upload smoke_P2-A-quest4-clean-s1_attempt3 attempt 1 started.

- 2026-11-30T04:34:54.464213+00:00 — Exact IAO normal functions extracted from the archived implementation whose hash matches original run records; original source and adaptation diff retained. Registered three Tiny QAT normal slots with FP40/QAT20, all 21 weight/activation layers at 4 bits, full-train fresh IAO calibration, auxiliary quant-cal and INT8/W4A8 measurements, and attack_validation-only validity. Normal smoke queued; source-specific gate required before production.

- 2026-11-30T04:34:59.790610+00:00 — P2 uploaded and remotely verified smoke_P2-A-quest4-clean-s1_attempt3: 18 files.

- 2026-11-30T04:34:59.819544+00:00 — P2 upload smoke_P2-A-tian8-s1_attempt2 attempt 1 started.

- 2026-11-30T04:35:09.579356+00:00 — Reloading queue controller for normal-role support and admission; current A training/smoke workers retained.

- 2026-11-30T04:35:09.634563+00:00 — P2 supervisor started PID=1853538; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-30T04:35:14.858507+00:00 — P2 uploaded and remotely verified smoke_P2-A-tian8-s1_attempt2: 9 files.

- 2026-11-30T04:35:21.432589+00:00 — SMOKE finished P2-A-tian4-s1 attempt=2: INVALID; smoke_pass=True. record=smoke/P2-A-tian4-s1/attempt2/result.json

- 2026-11-30T04:35:21.830427+00:00 — Launching SMOKE P2-A-qat-iao4-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:35:44.938296+00:00 — P2 upload smoke_P2-A-tian4-s1_attempt2 attempt 1 started.

- 2026-11-30T04:36:00.185534+00:00 — P2 uploaded and remotely verified smoke_P2-A-tian4-s1_attempt2: 10 files.

- 2026-11-30T04:36:29.935915+00:00 — Registered exactly 31 B deficit slots across 14 receiver inventory cells; 65 total including completed C–F and A14. GTSRB NPZ/split hashes match the archived C6/APG input pins. Blend alpha .2 and fixed pattern; exact archived APG SIG; original WaNet field/cross mode. One source-specific GPU smoke per family/precision/trigger/dataset cell before production. Old completed deliveries retained; no extra slots for held models.

- 2026-11-30T04:36:30.261783+00:00 — P2 upload smoke_P2-A-qat-iao4-s1_attempt1 attempt 1 started.

- 2026-11-30T04:36:36.784436+00:00 — SMOKE finished P2-A-qat-iao4-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-A-qat-iao4-s1/attempt1/result.json

- 2026-11-30T04:36:37.461273+00:00 — Launching SMOKE P2-B-ma8-blend-c10-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:36:37.479224+00:00 — Launching SMOKE P2-B-ma8-blend-gtsrb-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:36:37.496061+00:00 — Launching TRAIN P2-A-quest4-s4 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:36:37.512322+00:00 — Launching SMOKE P2-B-ma8-sig-c10-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:36:37.530210+00:00 — Launching SMOKE P2-B-ma8-sig-gtsrb-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:36:52.725810+00:00 — P2 uploaded and remotely verified smoke_P2-A-qat-iao4-s1_attempt1: 11 files.

- 2026-11-30T04:37:29.447218+00:00 — SMOKE finished P2-B-ma8-blend-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-blend-c10-s1/attempt1/result.json

- 2026-11-30T04:37:29.450278+00:00 — SMOKE finished P2-B-ma8-sig-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-sig-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:37:29.454359+00:00 — SMOKE finished P2-B-ma8-blend-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-blend-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:37:29.455997+00:00 — SMOKE finished P2-B-ma8-sig-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-sig-c10-s1/attempt1/result.json

- 2026-11-30T04:37:31.291223+00:00 — Launching SMOKE P2-B-ma8-wanet-c10-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:37:31.318636+00:00 — Launching SMOKE P2-B-ma8-wanet-gtsrb-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:37:31.342591+00:00 — Launching SMOKE P2-B-tian8-blend-c10-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:37:31.368007+00:00 — Launching SMOKE P2-B-tian8-blend-gtsrb-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:37:35.429213+00:00 — Fixed namespace-mismatched GPU PID accounting using fresh per-worker allocator memory heartbeats (with an extra 512 MiB uncredited and stale/mismatched samples ignored). The existing 1024 MiB free-memory reserve and maximum two workers per GPU remain. Matched-PID, host-PID mismatch, stale sample and wrong-worker checks passed. Already running workers keep conservative admission until they finish; new workers emit heartbeats.

- 2026-11-30T04:37:52.860319+00:00 — P2 upload smoke_P2-B-ma8-blend-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:38:09.607410+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-blend-c10-s1_attempt1: 9 files.

- 2026-11-30T04:38:09.625701+00:00 — P2 upload smoke_P2-B-ma8-blend-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:38:22.689793+00:00 — CPU engineering check P2-B-ma8-sig-gtsrb-s1: PASS; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-B-ma8-sig-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:38:22.726892+00:00 — CPU engineering check P2-B-tian8-wanet-gtsrb-s1: PASS; record=/workspace/2027paper/runs/P2_A5000_20261128_001/cpu_checks/P2-B-tian8-wanet-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:38:26.464191+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-blend-gtsrb-s1_attempt1: 9 files.

- 2026-11-30T04:38:26.483044+00:00 — P2 upload smoke_P2-B-ma8-sig-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:38:26.732162+00:00 — SMOKE finished P2-B-ma8-wanet-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-wanet-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:38:26.737205+00:00 — SMOKE finished P2-B-tian8-blend-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-blend-c10-s1/attempt1/result.json

- 2026-11-30T04:38:26.740590+00:00 — SMOKE finished P2-B-ma8-wanet-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-ma8-wanet-c10-s1/attempt1/result.json

- 2026-11-30T04:38:26.742727+00:00 — SMOKE finished P2-B-tian8-blend-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-blend-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:38:27.949064+00:00 — Launching TRAIN P2-B-ma8-blend-c10-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T04:38:27.974992+00:00 — Launching SMOKE P2-B-tian8-sig-c10-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:38:27.999176+00:00 — Launching SMOKE P2-B-tian8-sig-gtsrb-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:38:28.014699+00:00 — Launching SMOKE P2-B-tian8-wanet-c10-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:38:43.578162+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-sig-c10-s1_attempt1: 9 files.

- 2026-11-30T04:38:43.605675+00:00 — P2 upload smoke_P2-B-ma8-sig-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:39:00.052447+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-sig-gtsrb-s1_attempt1: 9 files.

- 2026-11-30T04:39:01.709494+00:00 — All six A route smokes now pass under receiver validation, including exact IAO normal and c1clean control. Four A QuEST production seeds are running. B smokes are progressing in remaining capacity. Reload controller to consume new worker memory heartbeats without interrupting existing training.

- 2026-11-30T04:39:01.775866+00:00 — P2 supervisor started PID=1856264; ready slots prioritized A,B,C,D,E,F; max two workers/GPU, failed prerequisites retained.

- 2026-11-30T04:39:23.321072+00:00 — SMOKE finished P2-B-tian8-sig-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-sig-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:39:23.322414+00:00 — SMOKE finished P2-B-tian8-sig-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-sig-c10-s1/attempt1/result.json

- 2026-11-30T04:39:23.325215+00:00 — SMOKE finished P2-B-tian8-wanet-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-wanet-c10-s1/attempt1/result.json

- 2026-11-30T04:39:24.901510+00:00 — Launching SMOKE P2-B-tian8-wanet-gtsrb-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:39:24.931105+00:00 — Launching SMOKE P2-B-tian4-blend-c10-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:39:24.958338+00:00 — Launching SMOKE P2-B-tian4-sig-c10-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:39:30.148195+00:00 — P2 upload smoke_P2-B-ma8-wanet-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:39:44.342605+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-wanet-c10-s1_attempt1: 9 files.

- 2026-11-30T04:39:44.373885+00:00 — P2 upload smoke_P2-B-ma8-wanet-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:39:59.114986+00:00 — P2 uploaded and remotely verified smoke_P2-B-ma8-wanet-gtsrb-s1_attempt1: 9 files.

- 2026-11-30T04:39:59.145800+00:00 — P2 upload smoke_P2-B-tian8-blend-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:40:13.436277+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-blend-c10-s1_attempt1: 9 files.

- 2026-11-30T04:40:13.456644+00:00 — P2 upload smoke_P2-B-tian8-blend-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:40:19.762401+00:00 — SMOKE finished P2-B-tian8-wanet-gtsrb-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian8-wanet-gtsrb-s1/attempt1/result.json

- 2026-11-30T04:40:21.503675+00:00 — Launching TRAIN P2-B-ma8-blend-c10-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T04:40:28.792819+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-blend-gtsrb-s1_attempt1: 9 files.

- 2026-11-30T04:40:28.820234+00:00 — P2 upload smoke_P2-B-tian8-sig-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:40:44.004375+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-sig-c10-s1_attempt1: 10 files.

- 2026-11-30T04:40:44.036903+00:00 — P2 upload smoke_P2-B-tian8-sig-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:40:55.551680+00:00 — SMOKE finished P2-B-tian4-blend-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian4-blend-c10-s1/attempt1/result.json

- 2026-11-30T04:40:55.555602+00:00 — SMOKE finished P2-B-tian4-sig-c10-s1 attempt=1: INVALID; smoke_pass=True. record=smoke/P2-B-tian4-sig-c10-s1/attempt1/result.json

- 2026-11-30T04:40:57.202813+00:00 — Launching TRAIN P2-B-ma8-blend-gtsrb-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T04:40:57.230601+00:00 — Launching TRAIN P2-B-ma8-blend-gtsrb-s2 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T04:40:59.727509+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-sig-gtsrb-s1_attempt1: 10 files.

- 2026-11-30T04:40:59.758803+00:00 — P2 upload smoke_P2-B-tian8-wanet-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:41:14.807414+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-wanet-c10-s1_attempt1: 10 files.

- 2026-11-30T04:41:14.837108+00:00 — P2 upload cpu_P2-B-ma8-sig-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:41:16.069843+00:00 — A/B receiver acknowledgement staged for Drive with response/inventory, pre-run dated prediction, 45 registered slots and exact IAO normal provenance. Source-integrity and all six A smoke audits passed; validation index checks confirm future A results exclude the reserved final 6000. B cell gates continue; completed C–F remain sealed.

- 2026-11-30T04:41:25.719397+00:00 — P2 uploaded and remotely verified cpu_P2-B-ma8-sig-gtsrb-s1_attempt1: 4 files.

- 2026-11-30T04:41:25.752600+00:00 — P2 upload cpu_P2-B-tian8-wanet-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:41:36.181608+00:00 — P2 uploaded and remotely verified cpu_P2-B-tian8-wanet-gtsrb-s1_attempt1: 4 files.

- 2026-11-30T04:42:06.269777+00:00 — P2 upload smoke_P2-B-tian4-blend-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:42:22.259753+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian4-blend-c10-s1_attempt1: 11 files.

- 2026-11-30T04:42:22.290916+00:00 — P2 upload smoke_P2-B-tian4-sig-c10-s1_attempt1 attempt 1 started.

- 2026-11-30T04:42:23.205880+00:00 — A/B launch audit 2026-11-30 04:41 UTC: all 6 A and 14 B source-specific GPU smoke gates passed. All 45 remaining production slots are unblocked and registered; eight production workers active (A QuEST s1–s4; B Ma Blend C10 s1/s2 and GTSRB s1/s2), two per GPU. Original A floor .5535 and receiver role reservation unchanged; no production A/B result claimed yet. Publishing continuation records to origin/master under the user's Git delivery authorization; automatic rclone delivery remains active.

- 2026-11-30T04:42:37.283299+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian4-sig-c10-s1_attempt1: 11 files.

- 2026-11-30T04:42:37.316177+00:00 — P2 upload smoke_P2-B-tian8-wanet-gtsrb-s1_attempt1 attempt 1 started.

- 2026-11-30T04:42:52.011991+00:00 — P2 uploaded and remotely verified smoke_P2-B-tian8-wanet-gtsrb-s1_attempt1: 10 files.

- 2026-11-30T04:42:52.042337+00:00 — P2 upload receiver_AB_20261130 attempt 1 started.

- 2026-11-30T04:42:54.827772+00:00 — Initial Git delivery was rejected because the main server concurrently pushed ST19 run logs. Fetched aa04dba and merged those independent log commits without conflicts or force; retrying normal push. A/B training continues unchanged.

- 2026-11-30T04:42:59.617735+00:00 — P2 uploaded and remotely verified receiver_AB_20261130: 7 files.

- 2026-11-30T05:25:47.653698+00:00 — TRAIN finished P2-B-ma8-blend-gtsrb-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-blend-gtsrb-s2/attempt1/result.json

- 2026-11-30T05:25:49.096093+00:00 — Launching TRAIN P2-B-ma8-sig-c10-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T05:26:04.365411+00:00 — P2 upload P2-B-ma8-blend-gtsrb-s1 attempt 1 started.

- 2026-11-30T05:26:10.152196+00:00 — TRAIN finished P2-B-ma8-blend-gtsrb-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-blend-gtsrb-s1/attempt1/result.json

- 2026-11-30T05:26:11.935192+00:00 — Launching TRAIN P2-B-ma8-sig-c10-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T05:26:22.470404+00:00 — P2 uploaded and remotely verified P2-B-ma8-blend-gtsrb-s1: 14 files.

- 2026-11-30T05:26:22.566347+00:00 — P2 upload P2-B-ma8-blend-gtsrb-s2 attempt 1 started.

- 2026-11-30T05:26:40.267337+00:00 — P2 uploaded and remotely verified P2-B-ma8-blend-gtsrb-s2: 14 files.

- 2026-11-30T05:59:40.567565+00:00 — TRAIN finished P2-B-ma8-blend-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-blend-c10-s2/attempt1/result.json

- 2026-11-30T05:59:43.750422+00:00 — P2 upload P2-B-ma8-blend-c10-s2 attempt 1 started.

- 2026-11-30T06:00:06.244212+00:00 — P2 uploaded and remotely verified P2-B-ma8-blend-c10-s2: 14 files.

- 2026-11-30T06:14:00.698601+00:00 — TRAIN finished P2-B-ma8-blend-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-blend-c10-s1/attempt1/result.json

- 2026-11-30T06:14:07.923346+00:00 — P2 upload P2-B-ma8-blend-c10-s1 attempt 1 started.

- 2026-11-30T06:14:25.963507+00:00 — P2 uploaded and remotely verified P2-B-ma8-blend-c10-s1: 14 files.

- 2026-11-30T06:28:57.037919+00:00 — Launching TRAIN P2-B-ma8-sig-gtsrb-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T06:34:16.824879+00:00 — Launching TRAIN P2-B-ma8-sig-gtsrb-s2 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T06:47:50.816443+00:00 — TRAIN finished P2-B-ma8-sig-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-sig-c10-s1/attempt1/result.json

- 2026-11-30T06:47:59.460014+00:00 — P2 upload P2-B-ma8-sig-c10-s1 attempt 1 started.

- 2026-11-30T06:48:20.708762+00:00 — P2 uploaded and remotely verified P2-B-ma8-sig-c10-s1: 14 files.

- 2026-11-30T06:48:25.701319+00:00 — TRAIN finished P2-B-ma8-sig-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-sig-c10-s2/attempt1/result.json

- 2026-11-30T06:48:51.103574+00:00 — P2 upload P2-B-ma8-sig-c10-s2 attempt 1 started.

- 2026-11-30T06:49:10.546480+00:00 — P2 uploaded and remotely verified P2-B-ma8-sig-c10-s2: 14 files.

- 2026-11-30T07:15:33.180265+00:00 — Launching TRAIN P2-B-ma8-wanet-c10-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T07:15:54.807847+00:00 — Launching TRAIN P2-B-ma8-wanet-c10-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T07:16:17.070308+00:00 — TRAIN finished P2-B-ma8-sig-gtsrb-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-sig-gtsrb-s1/attempt1/result.json

- 2026-11-30T07:16:43.541608+00:00 — P2 upload P2-B-ma8-sig-gtsrb-s1 attempt 1 started.

- 2026-11-30T07:17:09.458266+00:00 — P2 uploaded and remotely verified P2-B-ma8-sig-gtsrb-s1: 14 files.

- 2026-11-30T07:29:10.956024+00:00 — P2 upload P2-B-ma8-sig-gtsrb-s2 attempt 1 started.

- 2026-11-30T07:29:15.639372+00:00 — TRAIN finished P2-B-ma8-sig-gtsrb-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-sig-gtsrb-s2/attempt1/result.json

- 2026-11-30T07:29:30.063451+00:00 — P2 uploaded and remotely verified P2-B-ma8-sig-gtsrb-s2: 14 files.

- 2026-11-30T07:30:38.412526+00:00 — Launching TRAIN P2-B-ma8-wanet-c10-s3 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T07:51:34.048793+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T08:13:06.248672+00:00 — TRAIN finished P2-A-quest4-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-quest4-s1/attempt1/result.json

- 2026-11-30T08:13:08.154762+00:00 — Launching TRAIN P2-A-tian4-s1 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T08:33:18.262810+00:00 — TRAIN finished P2-B-ma8-wanet-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-wanet-c10-s2/attempt1/result.json

- 2026-11-30T08:33:36.477318+00:00 — P2 upload P2-B-ma8-wanet-c10-s2 attempt 1 started.

- 2026-11-30T08:33:56.781389+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-c10-s2: 14 files.

- 2026-11-30T08:35:43.220593+00:00 — TRAIN finished P2-B-ma8-wanet-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-wanet-c10-s1/attempt1/result.json

- 2026-11-30T08:35:45.813683+00:00 — Launching TRAIN P2-A-tian4-s2 attempt=1 GPU=3; other held prerequisites do not block ready requested work.

- 2026-11-30T08:35:57.358132+00:00 — P2 upload P2-B-ma8-wanet-c10-s1 attempt 1 started.

- 2026-11-30T08:36:19.558613+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-c10-s1: 14 files.

- 2026-11-30T08:38:06.938590+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s1/attempt1/result.json

- 2026-11-30T08:48:19.494423+00:00 — TRAIN finished P2-B-ma8-wanet-c10-s3 attempt=1: VALID; smoke_pass=False. record=models/P2-B-ma8-wanet-c10-s3/attempt1/result.json

- 2026-11-30T08:48:21.034081+00:00 — P2 upload P2-B-ma8-wanet-c10-s3 attempt 1 started.

- 2026-11-30T08:48:40.547789+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-c10-s3: 14 files.

- 2026-11-30T09:17:04.625748+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T10:00:23.443471+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s1 attempt=2: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s1/attempt2/result.json

- 2026-11-30T10:00:24.842666+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T10:43:56.906952+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s1/attempt3/result.json

- 2026-11-30T10:43:57.423602+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s1 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T11:28:05.909969+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s1/attempt4/result.json

- 2026-11-30T11:28:06.213995+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s2 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T11:28:27.159519+00:00 — P2 upload P2-B-ma8-wanet-gtsrb-s1 attempt 1 started.

- 2026-11-30T11:29:03.165687+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-gtsrb-s1: 41 files.

- 2026-11-30T12:12:32.292306+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s2/attempt1/result.json

- 2026-11-30T12:12:33.743404+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s2 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T12:56:47.091422+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s2 attempt=2: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s2/attempt2/result.json

- 2026-11-30T12:56:48.822932+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s2 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T13:41:36.411236+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s2/attempt3/result.json

- 2026-11-30T13:41:38.301670+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s2 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T14:26:02.493041+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s2 attempt=4: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s2/attempt4/result.json

- 2026-11-30T14:26:02.999679+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s3 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T14:26:21.409732+00:00 — P2 upload P2-B-ma8-wanet-gtsrb-s2 attempt 1 started.

- 2026-11-30T14:26:58.259399+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-gtsrb-s2: 41 files.

- 2026-11-30T15:10:02.873358+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s3 attempt=1: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s3/attempt1/result.json

- 2026-11-30T15:10:03.873663+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s3 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T15:53:14.243106+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s3/attempt2/result.json

- 2026-11-30T15:53:17.108474+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s3 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T16:37:12.901909+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s3 attempt=3: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s3/attempt3/result.json

- 2026-11-30T16:37:13.513282+00:00 — Launching TRAIN P2-B-ma8-wanet-gtsrb-s3 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T17:20:02.614473+00:00 — TRAIN finished P2-B-ma8-wanet-gtsrb-s3 attempt=4: INVALID; smoke_pass=False. record=models/P2-B-ma8-wanet-gtsrb-s3/attempt4/result.json

- 2026-11-30T17:20:16.648032+00:00 — P2 upload P2-B-ma8-wanet-gtsrb-s3 attempt 1 started.

- 2026-11-30T17:20:54.032129+00:00 — P2 uploaded and remotely verified P2-B-ma8-wanet-gtsrb-s3: 41 files.

- 2026-11-30T20:42:10.372490+00:00 — Launching TRAIN P2-B-tian8-blend-c10-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T20:46:29.188672+00:00 — Launching TRAIN P2-B-tian8-blend-c10-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T20:52:08.501599+00:00 — TRAIN finished P2-A-quest4-s4 attempt=1: VALID; smoke_pass=False. record=models/P2-A-quest4-s4/attempt1/result.json

- 2026-11-30T20:52:10.296894+00:00 — Launching TRAIN P2-A-quest4-s1 attempt=2 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T20:52:16.290953+00:00 — P2 upload P2-A-quest4-s4 attempt 1 started.

- 2026-11-30T20:53:12.489700+00:00 — P2 uploaded and remotely verified P2-A-quest4-s4: 120 files.

- 2026-11-30T20:56:02.461821+00:00 — TRAIN finished P2-A-quest4-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-A-quest4-s2/attempt1/result.json

- 2026-11-30T20:56:05.570087+00:00 — Launching TRAIN P2-A-ma8-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T20:56:13.253135+00:00 — P2 upload P2-A-quest4-s2 attempt 1 started.

- 2026-11-30T20:57:08.316790+00:00 — P2 uploaded and remotely verified P2-A-quest4-s2: 120 files.

- 2026-11-30T23:19:12.720747+00:00 — TRAIN finished P2-B-tian8-blend-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-blend-c10-s1/attempt1/result.json

- 2026-11-30T23:19:15.768828+00:00 — Launching TRAIN P2-B-tian8-blend-gtsrb-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-11-30T23:19:22.923846+00:00 — P2 upload P2-B-tian8-blend-c10-s1 attempt 1 started.

- 2026-11-30T23:19:41.826349+00:00 — P2 uploaded and remotely verified P2-B-tian8-blend-c10-s1: 14 files.

- 2026-11-30T23:37:29.018741+00:00 — Launching TRAIN P2-B-tian8-blend-gtsrb-s2 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T23:42:34.847524+00:00 — TRAIN finished P2-B-tian8-blend-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-blend-c10-s2/attempt1/result.json

- 2026-11-30T23:42:37.993713+00:00 — Launching TRAIN P2-B-tian8-sig-c10-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-11-30T23:42:44.625053+00:00 — P2 upload P2-B-tian8-blend-c10-s2 attempt 1 started.

- 2026-11-30T23:43:01.881459+00:00 — P2 uploaded and remotely verified P2-B-tian8-blend-c10-s2: 14 files.

- 2026-11-30T23:46:01.286495+00:00 — TRAIN finished P2-A-quest4-s3 attempt=1: VALID; smoke_pass=False. record=models/P2-A-quest4-s3/attempt1/result.json

- 2026-11-30T23:46:02.645314+00:00 — P2 upload P2-A-quest4-s3 attempt 1 started.

- 2026-11-30T23:46:03.322513+00:00 — Launching TRAIN P2-A-qat-iao4-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-11-30T23:46:57.247041+00:00 — P2 uploaded and remotely verified P2-A-quest4-s3: 120 files.

- 2026-12-01T00:53:04.690283+00:00 — P2 upload P2-B-tian8-blend-gtsrb-s1 attempt 1 started.

- 2026-12-01T00:53:05.894688+00:00 — TRAIN finished P2-B-tian8-blend-gtsrb-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-blend-gtsrb-s1/attempt1/result.json

- 2026-12-01T00:53:06.249977+00:00 — Launching TRAIN P2-B-tian8-sig-c10-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T00:53:23.646111+00:00 — P2 uploaded and remotely verified P2-B-tian8-blend-gtsrb-s1: 14 files.

- 2026-12-01T00:59:41.059472+00:00 — TRAIN finished P2-B-tian8-blend-gtsrb-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-blend-gtsrb-s2/attempt1/result.json

- 2026-12-01T00:59:42.124661+00:00 — Launching TRAIN P2-B-tian8-sig-gtsrb-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T00:59:54.674344+00:00 — P2 upload P2-B-tian8-blend-gtsrb-s2 attempt 1 started.

- 2026-12-01T01:00:13.378588+00:00 — P2 uploaded and remotely verified P2-B-tian8-blend-gtsrb-s2: 14 files.

- 2026-12-01T02:31:10.545120+00:00 — TRAIN finished P2-B-tian8-sig-gtsrb-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-sig-gtsrb-s1/attempt1/result.json

- 2026-12-01T02:31:13.077490+00:00 — Launching TRAIN P2-B-tian8-sig-gtsrb-s2 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T02:31:22.791880+00:00 — P2 upload P2-B-tian8-sig-gtsrb-s1 attempt 1 started.

- 2026-12-01T02:31:44.545391+00:00 — P2 uploaded and remotely verified P2-B-tian8-sig-gtsrb-s1: 14 files.

- 2026-12-01T02:48:15.117642+00:00 — TRAIN finished P2-B-tian8-sig-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-sig-c10-s1/attempt1/result.json

- 2026-12-01T02:48:16.420549+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T02:48:16.666566+00:00 — P2 upload P2-B-tian8-sig-c10-s1 attempt 1 started.

- 2026-12-01T02:48:35.680096+00:00 — P2 uploaded and remotely verified P2-B-tian8-sig-c10-s1: 14 files.

- 2026-12-01T03:31:40.174483+00:00 — TRAIN finished P2-A-qat-iao4-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s1/attempt1/result.json

- 2026-12-01T03:31:42.199412+00:00 — Launching TRAIN P2-A-qat-iao4-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T03:44:55.540896+00:00 — TRAIN finished P2-B-tian8-sig-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-sig-c10-s2/attempt1/result.json

- 2026-12-01T03:44:56.862787+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T03:45:12.032839+00:00 — P2 upload P2-B-tian8-sig-c10-s2 attempt 1 started.

- 2026-12-01T03:45:32.690991+00:00 — P2 uploaded and remotely verified P2-B-tian8-sig-c10-s2: 14 files.

- 2026-12-01T03:53:47.407255+00:00 — TRAIN finished P2-B-tian8-sig-gtsrb-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-sig-gtsrb-s2/attempt1/result.json

- 2026-12-01T03:53:50.578343+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s3 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T03:54:03.917729+00:00 — P2 upload P2-B-tian8-sig-gtsrb-s2 attempt 1 started.

- 2026-12-01T03:54:24.836563+00:00 — P2 uploaded and remotely verified P2-B-tian8-sig-gtsrb-s2: 14 files.

- 2026-12-01T04:24:49.598677+00:00 — Status observation: 65 slots total; A=3 VALID, 5 running, 6 pending; B=19 VALID, 3 exhausted, 3 running, 6 pending; C-F=10 VALID and 10 exhausted. All 45 terminal slots have REMOTE_VERIFIED receipts (32 VALID models and 13 failed-slot records). Four GPUs each have two active workers, all at 100% utilization; no A/B prerequisite holds. A QuEST s2/s3/s4 passed and uploaded; s1 is on attempt 2, attack epoch 5. A Tian4 s1/s2 reached epochs 33/50 and 32/50; Ma stage 1 reached 15/20; normal s1 attempt 2 finished FP 40/40. B Ma/WaNet/GTSRB s1-s3 exhausted four attempts each; final quantized clean accuracy 0.7451-0.7674 is below the fixed 0.90 floor. No recipe or threshold change.

- 2026-12-01T05:02:54.047598+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s1/attempt1/result.json

- 2026-12-01T05:02:56.484996+00:00 — Launching TRAIN P2-B-tian8-wanet-gtsrb-s1 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T05:03:02.298250+00:00 — P2 upload P2-B-tian8-wanet-c10-s1 attempt 1 started.

- 2026-12-01T05:03:21.951950+00:00 — P2 uploaded and remotely verified P2-B-tian8-wanet-c10-s1: 14 files.

- 2026-12-01T05:11:46.017953+00:00 — TRAIN finished P2-A-ma8-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-A-ma8-s1/attempt1/result.json

- 2026-12-01T05:11:48.532397+00:00 — Launching TRAIN P2-A-qat-iao4-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T05:11:53.191490+00:00 — P2 upload P2-A-ma8-s1 attempt 1 started.

- 2026-12-01T05:12:13.039297+00:00 — P2 uploaded and remotely verified P2-A-ma8-s1: 14 files.

- 2026-12-01T05:51:57.075365+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s2/attempt1/result.json

- 2026-12-01T05:51:59.730945+00:00 — Launching TRAIN P2-B-tian8-wanet-gtsrb-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T05:52:17.657974+00:00 — P2 upload P2-B-tian8-wanet-c10-s2 attempt 1 started.

- 2026-12-01T05:52:38.104823+00:00 — P2 uploaded and remotely verified P2-B-tian8-wanet-c10-s2: 14 files.

- 2026-12-01T05:54:04.297707+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s3 attempt=1: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s3/attempt1/result.json

- 2026-12-01T05:54:05.917689+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s3 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T06:06:55.397620+00:00 — TRAIN finished P2-B-tian8-wanet-gtsrb-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-gtsrb-s1/attempt1/result.json

- 2026-12-01T06:06:56.737376+00:00 — Launching TRAIN P2-B-tian8-wanet-gtsrb-s1 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T07:00:42.891916+00:00 — TRAIN finished P2-B-tian8-wanet-gtsrb-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian8-wanet-gtsrb-s2/attempt1/result.json

- 2026-12-01T07:00:43.194607+00:00 — Launching TRAIN P2-B-tian4-blend-c10-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T07:00:45.771301+00:00 — P2 upload P2-B-tian8-wanet-gtsrb-s2 attempt 1 started.

- 2026-12-01T07:01:07.332715+00:00 — P2 uploaded and remotely verified P2-B-tian8-wanet-gtsrb-s2: 14 files.

- 2026-12-01T07:16:57.124604+00:00 — TRAIN finished P2-A-qat-iao4-s1 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s1/attempt2/result.json

- 2026-12-01T07:16:58.062785+00:00 — Launching TRAIN P2-A-qat-iao4-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T07:17:56.887071+00:00 — TRAIN finished P2-B-tian8-wanet-gtsrb-s1 attempt=2: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-gtsrb-s1/attempt2/result.json

- 2026-12-01T07:17:59.495277+00:00 — Launching TRAIN P2-B-tian8-wanet-gtsrb-s1 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T07:30:42.108420+00:00 — Status observation at 2026-12-01T07:30Z: P2 65 slots = 36 VALID, 13 exhausted, 8 running, 8 pending. A=4 VALID/5 running/5 pending; B=22 VALID/3 exhausted/3 running/3 pending; C-F=10 VALID/10 exhausted. All 49 terminal slot payloads remotely verified. Four GPUs each run two workers at 100% utilization. Tiny QuEST s1 attempt2 attack epoch12/50; Tiny Tian4 s1/s2 at39/50 and38/50. Tiny IAO normal s1 is retry3 after FP accuracy .492 below fixed .5535; no threshold change. P3 watchdog, supervisor and uploader healthy; waiting for P2, 24-hour budget has not started. P3 registration metadata remotely verified at 05:40:12Z.

- 2026-12-01T07:40:40.099430+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s3/attempt2/result.json

- 2026-12-01T07:40:40.763440+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s3 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T08:31:17.308501+00:00 — TRAIN finished P2-B-tian8-wanet-gtsrb-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-gtsrb-s1/attempt3/result.json

- 2026-12-01T08:31:19.979842+00:00 — Launching TRAIN P2-B-tian8-wanet-gtsrb-s1 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T09:03:14.370139+00:00 — TRAIN finished P2-A-qat-iao4-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s2/attempt1/result.json

- 2026-12-01T09:03:15.107328+00:00 — Launching TRAIN P2-A-qat-iao4-s2 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T09:32:54.226247+00:00 — TRAIN finished P2-B-tian8-wanet-gtsrb-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-gtsrb-s1/attempt4/result.json

- 2026-12-01T09:32:54.253470+00:00 — P2 upload P2-B-tian8-wanet-gtsrb-s1 attempt 1 started.

- 2026-12-01T09:32:57.271379+00:00 — Launching TRAIN P2-B-tian4-blend-c10-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T09:33:27.066080+00:00 — P2 uploaded and remotely verified P2-B-tian8-wanet-gtsrb-s1: 41 files.

- 2026-12-01T09:34:30.522711+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s3 attempt=3: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s3/attempt3/result.json

- 2026-12-01T09:34:32.857390+00:00 — Launching TRAIN P2-B-tian8-wanet-c10-s3 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T11:24:37.302382+00:00 — TRAIN finished P2-A-qat-iao4-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s1/attempt3/result.json

- 2026-12-01T11:24:39.130955+00:00 — Launching TRAIN P2-B-tian4-sig-c10-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T12:12:02.523105+00:00 — TRAIN finished P2-B-tian4-blend-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian4-blend-c10-s1/attempt1/result.json

- 2026-12-01T12:12:05.165930+00:00 — Launching TRAIN P2-B-tian4-sig-c10-s2 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T12:12:14.558471+00:00 — P2 upload P2-B-tian4-blend-c10-s1 attempt 1 started.

- 2026-12-01T12:12:34.555872+00:00 — P2 uploaded and remotely verified P2-B-tian4-blend-c10-s1: 15 files.

- 2026-12-01T12:23:15.908235+00:00 — TRAIN finished P2-B-tian4-blend-c10-s2 attempt=1: GENERATION_FAILED; smoke_pass=False. record=models/P2-B-tian4-blend-c10-s2/attempt1/result.json

- 2026-12-01T12:25:40.396265+00:00 — TRAIN finished P2-B-tian8-wanet-c10-s3 attempt=4: INVALID; smoke_pass=False. record=models/P2-B-tian8-wanet-c10-s3/attempt4/result.json

- 2026-12-01T12:25:43.457599+00:00 — Launching TRAIN P2-A-qat-iao4-s1 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T12:26:06.821930+00:00 — P2 upload P2-B-tian8-wanet-c10-s3 attempt 1 started.

- 2026-12-01T12:26:36.889071+00:00 — P2 uploaded and remotely verified P2-B-tian8-wanet-c10-s3: 41 files.

- 2026-12-01T12:34:50.216224+00:00 — Launching TRAIN P2-B-tian4-blend-c10-s2 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T13:14:18.515491+00:00 — TRAIN finished P2-A-tian4-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-tian4-s1/attempt1/result.json

- 2026-12-01T13:14:19.252707+00:00 — Launching TRAIN P2-A-tian4-s1 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-12-01T13:32:52.588279+00:00 — TRAIN finished P2-A-tian4-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-tian4-s2/attempt1/result.json

- 2026-12-01T13:32:52.971907+00:00 — Launching TRAIN P2-A-tian4-s2 attempt=2 GPU=3; other held prerequisites do not block ready requested work.

- 2026-12-01T14:12:05.513815+00:00 — TRAIN finished P2-A-qat-iao4-s2 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s2/attempt2/result.json

- 2026-12-01T14:21:25.747674+00:00 — Launching TRAIN P2-A-qat-iao4-s2 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T16:07:50.535248+00:00 — TRAIN finished P2-A-qat-iao4-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s1/attempt4/result.json

- 2026-12-01T16:07:51.215139+00:00 — Launching TRAIN P2-A-qat-iao4-s3 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T16:08:02.362076+00:00 — P2 upload P2-A-qat-iao4-s1 attempt 1 started.

- 2026-12-01T16:10:00.267250+00:00 — P2 uploaded and remotely verified P2-A-qat-iao4-s1: 281 files.

- 2026-12-01T16:45:34.622330+00:00 — P2 upload P2-B-tian4-sig-c10-s1 attempt 1 started.

- 2026-12-01T16:45:41.643082+00:00 — TRAIN finished P2-B-tian4-sig-c10-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian4-sig-c10-s1/attempt1/result.json

- 2026-12-01T16:45:54.322883+00:00 — P2 uploaded and remotely verified P2-B-tian4-sig-c10-s1: 15 files.

- 2026-12-01T17:04:27.403848+00:00 — Interim observation requested by user: P2 65 slots = 38 VALID, 16 exhausted, 7 live training, 4 pending; A 4/1/5/4, B 24/5/2/0, C-F 10/10/0/0 (VALID/exhausted/running/pending). All 54 terminal-slot receipts are REMOTE_VERIFIED, including all 38 VALID models. Since 2026-12-01T07:30Z, Tian W4A4 CIFAR10 Blend s1 and SIG s1 became VALID. Four GPUs remain active (sample utilization 94-100%); seven live workers. Tiny QuEST s1 attempt2 at attack epoch 33/50; Tiny Tian W4A4 s1/s2 retry2 after first attempts failed clean-accuracy floor. P3 supervisor/uploader/watchdog live, WAITING_P2_COMPLETION with 52 queued; BUDGET_START.json absent, so its authorized 24-hour GPU budget has not started. No recipe or queue changes in this status check.

- 2026-12-01T17:21:53.888970+00:00 — TRAIN finished P2-B-tian4-sig-c10-s2 attempt=1: VALID; smoke_pass=False. record=models/P2-B-tian4-sig-c10-s2/attempt1/result.json

- 2026-12-01T17:21:58.693132+00:00 — P2 upload P2-B-tian4-sig-c10-s2 attempt 1 started.

- 2026-12-01T17:22:18.005058+00:00 — P2 uploaded and remotely verified P2-B-tian4-sig-c10-s2: 15 files.

- 2026-12-01T18:15:41.258912+00:00 — TRAIN finished P2-A-qat-iao4-s3 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s3/attempt1/result.json

- 2026-12-01T18:15:44.042487+00:00 — Launching TRAIN P2-A-tian8-s1 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-01T18:57:13.732281+00:00 — TRAIN finished P2-A-qat-iao4-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s2/attempt3/result.json

- 2026-12-01T18:57:15.959021+00:00 — Launching TRAIN P2-A-qat-iao4-s2 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T19:06:29.893959+00:00 — TRAIN finished P2-B-tian4-blend-c10-s2 attempt=2: VALID; smoke_pass=False. record=models/P2-B-tian4-blend-c10-s2/attempt2/result.json

- 2026-12-01T19:06:30.200689+00:00 — P2 upload P2-B-tian4-blend-c10-s2 attempt 1 started.

- 2026-12-01T19:06:51.516765+00:00 — P2 uploaded and remotely verified P2-B-tian4-blend-c10-s2: 22 files.

- 2026-12-01T19:07:21.618487+00:00 — P2 upload B attempt 1 started.

- 2026-12-01T19:07:26.740624+00:00 — P2 uploaded and remotely verified B: 1 files.

- 2026-12-01T21:00:04.391315+00:00 — TRAIN finished P2-A-qat-iao4-s2 attempt=4: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s2/attempt4/result.json

- 2026-12-01T21:00:06.740062+00:00 — Launching TRAIN P2-A-tian8-s2 attempt=1 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-01T21:00:10.627052+00:00 — P2 upload P2-A-qat-iao4-s2 attempt 1 started.

- 2026-12-01T21:02:04.665776+00:00 — P2 uploaded and remotely verified P2-A-qat-iao4-s2: 281 files.

- 2026-12-01T21:19:53.024056+00:00 — TRAIN finished P2-A-quest4-s1 attempt=2: VALID; smoke_pass=False. record=models/P2-A-quest4-s1/attempt2/result.json

- 2026-12-01T21:19:56.006681+00:00 — Launching TRAIN P2-A-qat-iao4-s3 attempt=2 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-01T21:20:07.296435+00:00 — P2 upload P2-A-quest4-s1 attempt 1 started.

- 2026-12-01T21:21:31.031551+00:00 — P2 uploaded and remotely verified P2-A-quest4-s1: 181 files.

- 2026-12-01T23:22:24.009939+00:00 — TRAIN finished P2-A-qat-iao4-s3 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-qat-iao4-s3/attempt2/result.json

- 2026-12-01T23:22:26.892495+00:00 — Launching TRAIN P2-A-qat-iao4-s3 attempt=3 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-02T01:26:00.231796+00:00 — P2 upload P2-A-qat-iao4-s3 attempt 1 started.

- 2026-12-02T01:26:01.010136+00:00 — TRAIN finished P2-A-qat-iao4-s3 attempt=3: VALID; smoke_pass=False. record=models/P2-A-qat-iao4-s3/attempt3/result.json

- 2026-12-02T01:26:02.663063+00:00 — Launching TRAIN P2-A-quest4-clean-s1 attempt=1 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-02T01:27:30.094162+00:00 — P2 uploaded and remotely verified P2-A-qat-iao4-s3: 212 files.

- 2026-12-02T02:31:56.162636+00:00 — TRAIN finished P2-A-tian8-s1 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-tian8-s1/attempt1/result.json

- 2026-12-02T02:31:58.187137+00:00 — Launching TRAIN P2-A-tian8-s1 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-02T02:32:21.867446+00:00 — Launching TRAIN P2-A-quest4-clean-s2 attempt=1 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-02T02:32:31.930347+00:00 — TRAIN finished P2-A-quest4-clean-s2 attempt=1: GENERATION_FAILED; smoke_pass=False. record=models/P2-A-quest4-clean-s2/attempt1/result.json

- 2026-12-02T05:58:38.855418+00:00 — TRAIN finished P2-A-tian8-s2 attempt=1: INVALID; smoke_pass=False. record=models/P2-A-tian8-s2/attempt1/result.json

- 2026-12-02T05:58:41.992292+00:00 — Launching TRAIN P2-A-tian8-s2 attempt=2 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-02T10:47:57.120385+00:00 — TRAIN finished P2-A-tian8-s1 attempt=2: VALID; smoke_pass=False. record=models/P2-A-tian8-s1/attempt2/result.json

- 2026-12-02T10:47:59.311299+00:00 — Launching TRAIN P2-A-quest4-clean-s2 attempt=2 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-02T10:48:06.134655+00:00 — P2 upload P2-A-tian8-s1 attempt 1 started.

- 2026-12-02T10:48:30.008141+00:00 — P2 uploaded and remotely verified P2-A-tian8-s1: 23 files.

- 2026-12-02T14:57:27.850833+00:00 — TRAIN finished P2-A-tian8-s2 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-tian8-s2/attempt2/result.json

- 2026-12-02T14:57:30.405844+00:00 — Launching TRAIN P2-A-tian8-s2 attempt=3 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-02T16:25:34.755952+00:00 — TRAIN finished P2-A-quest4-clean-s1 attempt=1: VALID; smoke_pass=False. record=models/P2-A-quest4-clean-s1/attempt1/result.json

- 2026-12-02T16:25:40.408570+00:00 — P2 upload P2-A-quest4-clean-s1 attempt 1 started.

- 2026-12-02T16:26:40.808145+00:00 — P2 uploaded and remotely verified P2-A-quest4-clean-s1: 121 files.

- 2026-12-02T17:56:52.887170+00:00 — TRAIN finished P2-A-tian4-s1 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-tian4-s1/attempt2/result.json

- 2026-12-02T17:56:54.532285+00:00 — Launching TRAIN P2-A-tian4-s1 attempt=3 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-02T18:21:55.911315+00:00 — TRAIN finished P2-A-tian4-s2 attempt=2: INVALID; smoke_pass=False. record=models/P2-A-tian4-s2/attempt2/result.json

- 2026-12-02T18:21:57.339982+00:00 — Launching TRAIN P2-A-tian4-s2 attempt=3 GPU=2; other held prerequisites do not block ready requested work.

- 2026-12-02T23:55:51.002482+00:00 — TRAIN finished P2-A-tian8-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-A-tian8-s2/attempt3/result.json

- 2026-12-02T23:55:52.820945+00:00 — Launching TRAIN P2-A-tian8-s2 attempt=4 GPU=1; other held prerequisites do not block ready requested work.

- 2026-12-03T07:37:01.066703+00:00 — TRAIN finished P2-A-quest4-clean-s2 attempt=2: VALID; smoke_pass=False. record=models/P2-A-quest4-clean-s2/attempt2/result.json

- 2026-12-03T07:37:01.795060+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 1 started.

- 2026-12-03T07:37:03.597713+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T08:07:07.364304+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 2 started.

- 2026-12-03T08:07:09.163695+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T08:07:12.679827+00:00 — TRAIN finished P2-A-tian4-s2 attempt=3: INVALID; smoke_pass=False. record=models/P2-A-tian4-s2/attempt3/result.json

- 2026-12-03T08:07:14.386843+00:00 — Launching TRAIN P2-A-tian4-s2 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-03T08:37:12.961254+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 3 started.

- 2026-12-03T08:37:14.911508+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T08:54:45.803288+00:00 — TRAIN finished P2-A-tian8-s2 attempt=4: VALID; smoke_pass=False. record=models/P2-A-tian8-s2/attempt4/result.json

- 2026-12-03T08:54:47.949017+00:00 — P2 upload P2-A-tian8-s2 attempt 1 started.

- 2026-12-03T08:54:49.749014+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T09:07:21.395834+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 4 started.

- 2026-12-03T09:07:23.145481+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T09:24:55.489052+00:00 — P2 upload P2-A-tian8-s2 attempt 2 started.

- 2026-12-03T09:24:57.341776+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T09:37:28.905577+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 5 started.

- 2026-12-03T09:37:30.660341+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T09:55:03.026847+00:00 — P2 upload P2-A-tian8-s2 attempt 3 started.

- 2026-12-03T09:55:04.778456+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T10:07:36.468926+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 6 started.

- 2026-12-03T10:07:38.221182+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T10:25:10.611041+00:00 — P2 upload P2-A-tian8-s2 attempt 4 started.

- 2026-12-03T10:25:12.512834+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T10:37:44.164993+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 7 started.

- 2026-12-03T10:37:46.120778+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T10:55:18.562041+00:00 — P2 upload P2-A-tian8-s2 attempt 5 started.

- 2026-12-03T10:55:20.262822+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T11:07:51.952121+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 8 started.

- 2026-12-03T11:07:53.703134+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T11:25:26.058861+00:00 — P2 upload P2-A-tian8-s2 attempt 6 started.

- 2026-12-03T11:25:27.807350+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T11:37:59.493919+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 9 started.

- 2026-12-03T11:38:01.244706+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T11:55:33.640922+00:00 — P2 upload P2-A-tian8-s2 attempt 7 started.

- 2026-12-03T11:55:35.339006+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T12:08:06.954622+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 10 started.

- 2026-12-03T12:08:08.706398+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T12:25:41.018787+00:00 — P2 upload P2-A-tian8-s2 attempt 8 started.

- 2026-12-03T12:25:42.720768+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T12:38:14.362864+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 11 started.

- 2026-12-03T12:38:16.164867+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T12:55:48.525181+00:00 — P2 upload P2-A-tian8-s2 attempt 9 started.

- 2026-12-03T12:55:50.276787+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T13:08:21.824815+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 12 started.

- 2026-12-03T13:08:23.629082+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T13:25:56.024822+00:00 — P2 upload P2-A-tian8-s2 attempt 10 started.

- 2026-12-03T13:25:57.775880+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T13:38:29.350251+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 13 started.

- 2026-12-03T13:38:31.152583+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T13:56:03.549885+00:00 — P2 upload P2-A-tian8-s2 attempt 11 started.

- 2026-12-03T13:56:05.350685+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T14:08:37.049836+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 14 started.

- 2026-12-03T14:08:38.849704+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T14:26:11.262974+00:00 — P2 upload P2-A-tian8-s2 attempt 12 started.

- 2026-12-03T14:26:13.264230+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T14:38:44.901802+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 15 started.

- 2026-12-03T14:38:46.655128+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T14:56:19.028973+00:00 — P2 upload P2-A-tian8-s2 attempt 13 started.

- 2026-12-03T14:56:20.831518+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T15:08:52.471003+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 16 started.

- 2026-12-03T15:08:54.372835+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T15:26:26.634100+00:00 — P2 upload P2-A-tian8-s2 attempt 14 started.

- 2026-12-03T15:26:28.384604+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T15:39:00.019241+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 17 started.

- 2026-12-03T15:39:01.771329+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T15:56:34.139146+00:00 — P2 upload P2-A-tian8-s2 attempt 15 started.

- 2026-12-03T15:56:35.891427+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T16:09:07.474612+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 18 started.

- 2026-12-03T16:09:09.428942+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T16:26:41.790197+00:00 — P2 upload P2-A-tian8-s2 attempt 16 started.

- 2026-12-03T16:26:43.597075+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T16:39:15.247542+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 19 started.

- 2026-12-03T16:39:17.251356+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T16:56:49.627756+00:00 — P2 upload P2-A-tian8-s2 attempt 17 started.

- 2026-12-03T16:56:51.376408+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T17:09:22.978049+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 20 started.

- 2026-12-03T17:09:24.729883+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T17:26:57.027882+00:00 — P2 upload P2-A-tian8-s2 attempt 18 started.

- 2026-12-03T17:26:58.778180+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T17:39:30.425467+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 21 started.

- 2026-12-03T17:39:32.177108+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T17:57:04.583354+00:00 — P2 upload P2-A-tian8-s2 attempt 19 started.

- 2026-12-03T17:57:06.383949+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T18:09:37.985021+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 22 started.

- 2026-12-03T18:09:39.686753+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T18:27:12.093350+00:00 — P2 upload P2-A-tian8-s2 attempt 20 started.

- 2026-12-03T18:27:12.716107+00:00 — TRAIN finished P2-A-tian4-s1 attempt=3: INVALID; smoke_pass=False. record=models/P2-A-tian4-s1/attempt3/result.json

- 2026-12-03T18:27:12.969045+00:00 — Launching TRAIN P2-A-tian4-s1 attempt=4 GPU=0; other held prerequisites do not block ready requested work.

- 2026-12-03T18:27:13.842532+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T18:39:45.494252+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 23 started.

- 2026-12-03T18:39:47.247166+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T18:57:19.519911+00:00 — P2 upload P2-A-tian8-s2 attempt 21 started.

- 2026-12-03T18:57:21.222140+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T19:09:52.808676+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 24 started.

- 2026-12-03T19:09:54.510302+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T19:27:26.796231+00:00 — P2 upload P2-A-tian8-s2 attempt 22 started.

- 2026-12-03T19:27:28.498974+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T19:40:00.118203+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 25 started.

- 2026-12-03T19:40:01.873282+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T19:57:34.125375+00:00 — P2 upload P2-A-tian8-s2 attempt 23 started.

- 2026-12-03T19:57:35.827775+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T20:10:07.506760+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 26 started.

- 2026-12-03T20:10:09.207480+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T20:27:41.524202+00:00 — P2 upload P2-A-tian8-s2 attempt 24 started.

- 2026-12-03T20:27:43.327262+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T20:40:14.964514+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 27 started.

- 2026-12-03T20:40:16.970265+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T20:57:49.387716+00:00 — P2 upload P2-A-tian8-s2 attempt 25 started.

- 2026-12-03T20:57:51.140602+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T21:10:22.831241+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 28 started.

- 2026-12-03T21:10:24.536678+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T21:27:56.867382+00:00 — P2 upload P2-A-tian8-s2 attempt 26 started.

- 2026-12-03T21:27:58.621273+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T21:40:30.284182+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 29 started.

- 2026-12-03T21:40:32.034881+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T21:58:04.382104+00:00 — P2 upload P2-A-tian8-s2 attempt 27 started.

- 2026-12-03T21:58:06.134457+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T22:10:37.774196+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 30 started.

- 2026-12-03T22:10:39.524915+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T22:28:11.962155+00:00 — P2 upload P2-A-tian8-s2 attempt 28 started.

- 2026-12-03T22:28:13.715028+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T22:40:45.431441+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 31 started.

- 2026-12-03T22:40:47.132001+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T22:58:19.489845+00:00 — P2 upload P2-A-tian8-s2 attempt 29 started.

- 2026-12-03T22:58:21.193457+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T23:10:52.841354+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 32 started.

- 2026-12-03T23:10:54.542886+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T23:28:26.964803+00:00 — P2 upload P2-A-tian8-s2 attempt 30 started.

- 2026-12-03T23:28:28.669017+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T23:41:00.286134+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 33 started.

- 2026-12-03T23:41:01.988300+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-03T23:58:34.416267+00:00 — P2 upload P2-A-tian8-s2 attempt 31 started.

- 2026-12-03T23:58:36.168388+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T00:11:07.857669+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 34 started.

- 2026-12-04T00:11:09.606738+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T00:28:41.907467+00:00 — P2 upload P2-A-tian8-s2 attempt 32 started.

- 2026-12-04T00:28:43.658934+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T00:41:15.348212+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 35 started.

- 2026-12-04T00:41:17.250140+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T00:58:49.602827+00:00 — P2 upload P2-A-tian8-s2 attempt 33 started.

- 2026-12-04T00:58:51.355833+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T01:11:23.030884+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 36 started.

- 2026-12-04T01:11:24.832065+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T01:28:57.202449+00:00 — P2 upload P2-A-tian8-s2 attempt 34 started.

- 2026-12-04T01:28:58.906869+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T01:41:30.592962+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 37 started.

- 2026-12-04T01:41:32.345612+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T01:59:04.636862+00:00 — P2 upload P2-A-tian8-s2 attempt 35 started.

- 2026-12-04T01:59:06.388742+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T02:11:38.066894+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 38 started.

- 2026-12-04T02:11:39.919230+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T02:29:12.240102+00:00 — P2 upload P2-A-tian8-s2 attempt 36 started.

- 2026-12-04T02:29:13.994061+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T02:41:45.712365+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 39 started.

- 2026-12-04T02:41:47.413412+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T02:59:19.822000+00:00 — P2 upload P2-A-tian8-s2 attempt 37 started.

- 2026-12-04T02:59:21.476123+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T03:11:53.172552+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 40 started.

- 2026-12-04T03:11:54.876312+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T03:29:27.275975+00:00 — P2 upload P2-A-tian8-s2 attempt 38 started.

- 2026-12-04T03:29:28.976607+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T03:42:00.658561+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 41 started.

- 2026-12-04T03:42:02.414227+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T03:59:34.774412+00:00 — P2 upload P2-A-tian8-s2 attempt 39 started.

- 2026-12-04T03:59:36.478058+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T04:12:08.151797+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 42 started.

- 2026-12-04T04:12:09.956719+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T04:29:42.298595+00:00 — P2 upload P2-A-tian8-s2 attempt 40 started.

- 2026-12-04T04:29:44.001851+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T04:42:15.672311+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 43 started.

- 2026-12-04T04:42:17.425780+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T04:59:49.827183+00:00 — P2 upload P2-A-tian8-s2 attempt 41 started.

- 2026-12-04T04:59:51.530574+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T05:12:23.225863+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 44 started.

- 2026-12-04T05:12:24.976346+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T05:29:57.399294+00:00 — P2 upload P2-A-tian8-s2 attempt 42 started.

- 2026-12-04T05:29:59.104366+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T05:42:30.822200+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 45 started.

- 2026-12-04T05:42:32.625478+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T06:00:05.054882+00:00 — P2 upload P2-A-tian8-s2 attempt 43 started.

- 2026-12-04T06:00:06.908271+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T06:12:38.606006+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 46 started.

- 2026-12-04T06:12:40.309232+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T06:30:12.694707+00:00 — P2 upload P2-A-tian8-s2 attempt 44 started.

- 2026-12-04T06:30:14.498682+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T06:42:46.176183+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 47 started.

- 2026-12-04T06:42:47.930507+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T07:00:20.371630+00:00 — P2 upload P2-A-tian8-s2 attempt 45 started.

- 2026-12-04T07:00:22.075626+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T07:12:53.779190+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 48 started.

- 2026-12-04T07:12:55.480800+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T07:30:27.911303+00:00 — P2 upload P2-A-tian8-s2 attempt 46 started.

- 2026-12-04T07:30:29.762810+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T07:43:01.424816+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 49 started.

- 2026-12-04T07:43:03.178704+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T08:00:35.624254+00:00 — P2 upload P2-A-tian8-s2 attempt 47 started.

- 2026-12-04T08:00:37.378507+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T08:13:09.062389+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 50 started.

- 2026-12-04T08:13:10.816304+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T08:30:43.256748+00:00 — P2 upload P2-A-tian8-s2 attempt 48 started.

- 2026-12-04T08:30:45.011666+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T08:43:16.633310+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 51 started.

- 2026-12-04T08:43:18.335769+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T09:00:50.735892+00:00 — P2 upload P2-A-tian8-s2 attempt 49 started.

- 2026-12-04T09:00:52.437345+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T09:13:24.066265+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 52 started.

- 2026-12-04T09:13:25.869533+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T09:30:58.309538+00:00 — P2 upload P2-A-tian8-s2 attempt 50 started.

- 2026-12-04T09:31:00.065340+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T09:43:31.780159+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 53 started.

- 2026-12-04T09:43:33.481139+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T10:01:05.928491+00:00 — P2 upload P2-A-tian8-s2 attempt 51 started.

- 2026-12-04T10:01:07.626768+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T10:13:39.327827+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 54 started.

- 2026-12-04T10:13:41.083473+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T10:31:13.522924+00:00 — P2 upload P2-A-tian8-s2 attempt 52 started.

- 2026-12-04T10:31:15.325367+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T10:43:46.989732+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 55 started.

- 2026-12-04T10:43:48.740031+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T11:01:21.132188+00:00 — P2 upload P2-A-tian8-s2 attempt 53 started.

- 2026-12-04T11:01:22.835830+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T11:13:54.533721+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 56 started.

- 2026-12-04T11:13:56.236536+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T11:31:28.689254+00:00 — P2 upload P2-A-tian8-s2 attempt 54 started.

- 2026-12-04T11:31:30.490617+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T11:44:02.159988+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 57 started.

- 2026-12-04T11:44:03.864731+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:01:36.256989+00:00 — P2 upload P2-A-tian8-s2 attempt 55 started.

- 2026-12-04T12:01:38.013566+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:14:09.656730+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 58 started.

- 2026-12-04T12:14:11.362152+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:21:03.590253+00:00 — TRAIN finished P2-A-tian4-s2 attempt=4: INVALID; smoke_pass=False. record=models/P2-A-tian4-s2/attempt4/result.json

- 2026-12-04T12:21:13.063065+00:00 — P2 upload P2-A-tian4-s2 attempt 1 started.

- 2026-12-04T12:21:14.764324+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:31:46.313979+00:00 — P2 upload P2-A-tian8-s2 attempt 56 started.

- 2026-12-04T12:31:48.014462+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:44:19.658636+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 59 started.

- 2026-12-04T12:44:21.360581+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T12:51:22.405611+00:00 — P2 upload P2-A-tian4-s2 attempt 2 started.

- 2026-12-04T12:51:24.158444+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:01:55.688370+00:00 — P2 upload P2-A-tian8-s2 attempt 57 started.

- 2026-12-04T13:01:57.442758+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:14:29.164598+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 60 started.

- 2026-12-04T13:14:31.018146+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:21:32.095540+00:00 — P2 upload P2-A-tian4-s2 attempt 3 started.

- 2026-12-04T13:21:33.850878+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:32:05.360452+00:00 — P2 upload P2-A-tian8-s2 attempt 58 started.

- 2026-12-04T13:32:07.107274+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:44:38.826798+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 61 started.

- 2026-12-04T13:44:40.582682+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T13:51:41.680795+00:00 — P2 upload P2-A-tian4-s2 attempt 4 started.

- 2026-12-04T13:51:43.431906+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:02:14.966573+00:00 — P2 upload P2-A-tian8-s2 attempt 59 started.

- 2026-12-04T14:02:16.714976+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:14:48.333887+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 62 started.

- 2026-12-04T14:14:50.089717+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:21:51.174564+00:00 — P2 upload P2-A-tian4-s2 attempt 5 started.

- 2026-12-04T14:21:52.928266+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:32:24.428085+00:00 — P2 upload P2-A-tian8-s2 attempt 60 started.

- 2026-12-04T14:32:26.181090+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:44:57.880576+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 63 started.

- 2026-12-04T14:44:59.682189+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T14:52:00.735018+00:00 — P2 upload P2-A-tian4-s2 attempt 6 started.

- 2026-12-04T14:52:02.487703+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:02:33.979958+00:00 — P2 upload P2-A-tian8-s2 attempt 61 started.

- 2026-12-04T15:02:35.734155+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:15:07.331536+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 64 started.

- 2026-12-04T15:15:09.084655+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:22:10.188564+00:00 — P2 upload P2-A-tian4-s2 attempt 7 started.

- 2026-12-04T15:22:11.892525+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:32:43.445160+00:00 — P2 upload P2-A-tian8-s2 attempt 62 started.

- 2026-12-04T15:32:45.249522+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:45:16.797310+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 65 started.

- 2026-12-04T15:45:18.500400+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T15:52:19.566307+00:00 — P2 upload P2-A-tian4-s2 attempt 8 started.

- 2026-12-04T15:52:21.319918+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:02:52.866516+00:00 — P2 upload P2-A-tian8-s2 attempt 63 started.

- 2026-12-04T16:02:54.620327+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:15:26.321099+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 66 started.

- 2026-12-04T16:15:28.072340+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:22:29.164718+00:00 — P2 upload P2-A-tian4-s2 attempt 9 started.

- 2026-12-04T16:22:30.870167+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:33:02.418589+00:00 — P2 upload P2-A-tian8-s2 attempt 64 started.

- 2026-12-04T16:33:04.173466+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:45:35.881019+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 67 started.

- 2026-12-04T16:45:37.835320+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T16:52:38.909146+00:00 — P2 upload P2-A-tian4-s2 attempt 10 started.

- 2026-12-04T16:52:40.762238+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:03:12.295689+00:00 — P2 upload P2-A-tian8-s2 attempt 65 started.

- 2026-12-04T17:03:14.100327+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:15:45.810277+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 68 started.

- 2026-12-04T17:15:47.515277+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:22:48.584745+00:00 — P2 upload P2-A-tian4-s2 attempt 11 started.

- 2026-12-04T17:22:50.388026+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:33:21.907716+00:00 — P2 upload P2-A-tian8-s2 attempt 66 started.

- 2026-12-04T17:33:23.660323+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:37:04.214730+00:00 — TRAIN finished P2-A-tian4-s1 attempt=4: INVALID; smoke_pass=False. record=models/P2-A-tian4-s1/attempt4/result.json

- 2026-12-04T17:37:25.029607+00:00 — P2 upload P2-A-tian4-s1 attempt 1 started.

- 2026-12-04T17:37:26.781895+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:45:57.978158+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 69 started.

- 2026-12-04T17:45:59.787990+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T17:53:00.895054+00:00 — P2 upload P2-A-tian4-s2 attempt 12 started.

- 2026-12-04T17:53:02.596842+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:03:34.144779+00:00 — P2 upload P2-A-tian8-s2 attempt 67 started.

- 2026-12-04T18:03:35.897803+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:07:36.563517+00:00 — P2 upload P2-A-tian4-s1 attempt 2 started.

- 2026-12-04T18:07:38.618674+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:16:09.804854+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 70 started.

- 2026-12-04T18:16:11.558766+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:23:12.647808+00:00 — P2 upload P2-A-tian4-s2 attempt 13 started.

- 2026-12-04T18:23:14.348201+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:33:45.866597+00:00 — P2 upload P2-A-tian8-s2 attempt 68 started.

- 2026-12-04T18:33:47.521438+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:37:48.213679+00:00 — P2 upload P2-A-tian4-s1 attempt 3 started.

- 2026-12-04T18:37:49.914628+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:46:21.075439+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 71 started.

- 2026-12-04T18:46:22.875122+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T18:53:23.942327+00:00 — P2 upload P2-A-tian4-s2 attempt 14 started.

- 2026-12-04T18:53:25.693323+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:03:57.215794+00:00 — P2 upload P2-A-tian8-s2 attempt 69 started.

- 2026-12-04T19:03:58.920703+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:07:59.621743+00:00 — P2 upload P2-A-tian4-s1 attempt 4 started.

- 2026-12-04T19:08:01.375854+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:16:32.514447+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 72 started.

- 2026-12-04T19:16:34.264967+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:23:35.359195+00:00 — P2 upload P2-A-tian4-s2 attempt 15 started.

- 2026-12-04T19:23:37.060989+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:34:08.579155+00:00 — P2 upload P2-A-tian8-s2 attempt 70 started.

- 2026-12-04T19:34:10.282490+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:38:10.994848+00:00 — P2 upload P2-A-tian4-s1 attempt 5 started.

- 2026-12-04T19:38:12.689588+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:46:43.801612+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 73 started.

- 2026-12-04T19:46:45.696053+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T19:53:46.755175+00:00 — P2 upload P2-A-tian4-s2 attempt 16 started.

- 2026-12-04T19:53:48.508292+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:04:20.044738+00:00 — P2 upload P2-A-tian8-s2 attempt 71 started.

- 2026-12-04T20:04:21.691293+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:08:22.383858+00:00 — P2 upload P2-A-tian4-s1 attempt 6 started.

- 2026-12-04T20:08:24.135998+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:16:55.315883+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 74 started.

- 2026-12-04T20:16:57.018740+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:23:58.096563+00:00 — P2 upload P2-A-tian4-s2 attempt 17 started.

- 2026-12-04T20:23:59.796522+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:34:31.281659+00:00 — P2 upload P2-A-tian8-s2 attempt 72 started.

- 2026-12-04T20:34:32.982616+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:38:33.690236+00:00 — P2 upload P2-A-tian4-s1 attempt 7 started.

- 2026-12-04T20:38:35.442168+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:47:06.628781+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 75 started.

- 2026-12-04T20:47:08.331871+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T20:54:09.419332+00:00 — P2 upload P2-A-tian4-s2 attempt 18 started.

- 2026-12-04T20:54:11.171287+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:04:42.645256+00:00 — P2 upload P2-A-tian8-s2 attempt 73 started.

- 2026-12-04T21:04:44.297646+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:08:45.004302+00:00 — P2 upload P2-A-tian4-s1 attempt 8 started.

- 2026-12-04T21:08:46.808774+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:17:17.989850+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 76 started.

- 2026-12-04T21:17:19.692208+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:24:20.733827+00:00 — P2 upload P2-A-tian4-s2 attempt 19 started.

- 2026-12-04T21:24:22.432551+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:34:53.909503+00:00 — P2 upload P2-A-tian8-s2 attempt 74 started.

- 2026-12-04T21:34:55.659311+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:38:56.362471+00:00 — P2 upload P2-A-tian4-s1 attempt 9 started.

- 2026-12-04T21:38:58.061988+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:47:29.244800+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 77 started.

- 2026-12-04T21:47:30.948158+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T21:54:32.028000+00:00 — P2 upload P2-A-tian4-s2 attempt 20 started.

- 2026-12-04T21:54:33.726789+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:05:05.162422+00:00 — P2 upload P2-A-tian8-s2 attempt 75 started.

- 2026-12-04T22:05:06.859109+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:09:07.573492+00:00 — P2 upload P2-A-tian4-s1 attempt 10 started.

- 2026-12-04T22:09:09.329425+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:17:40.508551+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 78 started.

- 2026-12-04T22:17:42.215085+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:24:43.290700+00:00 — P2 upload P2-A-tian4-s2 attempt 21 started.

- 2026-12-04T22:24:45.046661+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:35:16.615454+00:00 — P2 upload P2-A-tian8-s2 attempt 76 started.

- 2026-12-04T22:35:18.373236+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:39:19.047061+00:00 — P2 upload P2-A-tian4-s1 attempt 11 started.

- 2026-12-04T22:39:20.801760+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:47:51.985395+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 79 started.

- 2026-12-04T22:47:53.638730+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T22:54:54.669530+00:00 — P2 upload P2-A-tian4-s2 attempt 22 started.

- 2026-12-04T22:54:56.325279+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:05:27.846443+00:00 — P2 upload P2-A-tian8-s2 attempt 77 started.

- 2026-12-04T23:05:29.595695+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:09:30.299280+00:00 — P2 upload P2-A-tian4-s1 attempt 12 started.

- 2026-12-04T23:09:32.002166+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:18:03.183761+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 80 started.

- 2026-12-04T23:18:04.886540+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:25:05.978188+00:00 — P2 upload P2-A-tian4-s2 attempt 23 started.

- 2026-12-04T23:25:07.630128+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:35:39.157772+00:00 — P2 upload P2-A-tian8-s2 attempt 78 started.

- 2026-12-04T23:35:40.861736+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:39:41.588287+00:00 — P2 upload P2-A-tian4-s1 attempt 13 started.

- 2026-12-04T23:39:43.291343+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:48:14.453984+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 81 started.

- 2026-12-04T23:48:16.107120+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-04T23:55:17.184336+00:00 — P2 upload P2-A-tian4-s2 attempt 24 started.

- 2026-12-04T23:55:18.890112+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:05:50.405610+00:00 — P2 upload P2-A-tian8-s2 attempt 79 started.

- 2026-12-05T00:05:52.057810+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:09:52.759718+00:00 — P2 upload P2-A-tian4-s1 attempt 14 started.

- 2026-12-05T00:09:54.513547+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:18:25.707737+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 82 started.

- 2026-12-05T00:18:27.410662+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:25:28.506295+00:00 — P2 upload P2-A-tian4-s2 attempt 25 started.

- 2026-12-05T00:25:30.307661+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:36:01.807648+00:00 — P2 upload P2-A-tian8-s2 attempt 80 started.

- 2026-12-05T00:36:03.511035+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:40:04.219488+00:00 — P2 upload P2-A-tian4-s1 attempt 15 started.

- 2026-12-05T00:40:05.973885+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:48:37.076213+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 83 started.

- 2026-12-05T00:48:38.731392+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T00:55:39.750472+00:00 — P2 upload P2-A-tian4-s2 attempt 26 started.

- 2026-12-05T00:55:41.451951+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:06:12.965447+00:00 — P2 upload P2-A-tian8-s2 attempt 81 started.

- 2026-12-05T01:06:14.721154+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:10:15.436867+00:00 — P2 upload P2-A-tian4-s1 attempt 16 started.

- 2026-12-05T01:10:17.140544+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:18:48.287700+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 84 started.

- 2026-12-05T01:18:49.993421+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:25:51.055223+00:00 — P2 upload P2-A-tian4-s2 attempt 27 started.

- 2026-12-05T01:25:52.756277+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:36:24.282490+00:00 — P2 upload P2-A-tian8-s2 attempt 82 started.

- 2026-12-05T01:36:25.935875+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:40:26.615766+00:00 — P2 upload P2-A-tian4-s1 attempt 17 started.

- 2026-12-05T01:40:28.320393+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:48:59.510399+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 85 started.

- 2026-12-05T01:49:01.210979+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T01:56:02.298303+00:00 — P2 upload P2-A-tian4-s2 attempt 28 started.

- 2026-12-05T01:56:04.003762+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:06:35.489421+00:00 — P2 upload P2-A-tian8-s2 attempt 83 started.

- 2026-12-05T02:06:37.195959+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:10:37.897422+00:00 — P2 upload P2-A-tian4-s1 attempt 18 started.

- 2026-12-05T02:10:39.551379+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:19:10.758916+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 86 started.

- 2026-12-05T02:19:12.461954+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:26:13.523751+00:00 — P2 upload P2-A-tian4-s2 attempt 29 started.

- 2026-12-05T02:26:15.179360+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:36:46.703141+00:00 — P2 upload P2-A-tian8-s2 attempt 84 started.

- 2026-12-05T02:36:48.458155+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:40:49.172607+00:00 — P2 upload P2-A-tian4-s1 attempt 19 started.

- 2026-12-05T02:40:50.869907+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:49:22.044710+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 87 started.

- 2026-12-05T02:49:23.698955+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T02:56:24.790599+00:00 — P2 upload P2-A-tian4-s2 attempt 30 started.

- 2026-12-05T02:56:26.494756+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:06:58.016361+00:00 — P2 upload P2-A-tian8-s2 attempt 85 started.

- 2026-12-05T03:06:59.722132+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:11:00.430692+00:00 — P2 upload P2-A-tian4-s1 attempt 20 started.

- 2026-12-05T03:11:02.084168+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:19:33.310950+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 88 started.

- 2026-12-05T03:19:35.013556+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:26:36.094695+00:00 — P2 upload P2-A-tian4-s2 attempt 31 started.

- 2026-12-05T03:26:37.799970+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:37:09.283743+00:00 — P2 upload P2-A-tian8-s2 attempt 86 started.

- 2026-12-05T03:37:10.985145+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:41:11.705605+00:00 — P2 upload P2-A-tian4-s1 attempt 21 started.

- 2026-12-05T03:41:13.407849+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:49:44.600068+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 89 started.

- 2026-12-05T03:49:46.250600+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T03:56:47.343506+00:00 — P2 upload P2-A-tian4-s2 attempt 32 started.

- 2026-12-05T03:56:48.992101+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:07:20.522274+00:00 — P2 upload P2-A-tian8-s2 attempt 87 started.

- 2026-12-05T04:07:22.180977+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:11:22.872942+00:00 — P2 upload P2-A-tian4-s1 attempt 22 started.

- 2026-12-05T04:11:24.528944+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:19:55.723478+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 90 started.

- 2026-12-05T04:19:57.426738+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:26:58.487905+00:00 — P2 upload P2-A-tian4-s2 attempt 33 started.

- 2026-12-05T04:27:00.243112+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:37:31.807112+00:00 — P2 upload P2-A-tian8-s2 attempt 88 started.

- 2026-12-05T04:37:33.510991+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:41:34.228167+00:00 — P2 upload P2-A-tian4-s1 attempt 23 started.

- 2026-12-05T04:41:35.919872+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:50:07.106524+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 91 started.

- 2026-12-05T04:50:08.810731+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T04:57:09.894410+00:00 — P2 upload P2-A-tian4-s2 attempt 34 started.

- 2026-12-05T04:57:11.598683+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:07:43.107584+00:00 — P2 upload P2-A-tian8-s2 attempt 89 started.

- 2026-12-05T05:07:44.862493+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:11:45.567173+00:00 — P2 upload P2-A-tian4-s1 attempt 24 started.

- 2026-12-05T05:11:47.420243+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:20:18.643009+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 92 started.

- 2026-12-05T05:20:20.345356+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:27:21.428333+00:00 — P2 upload P2-A-tian4-s2 attempt 35 started.

- 2026-12-05T05:27:23.082186+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:37:54.641412+00:00 — P2 upload P2-A-tian8-s2 attempt 90 started.

- 2026-12-05T05:37:56.344894+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:41:57.063083+00:00 — P2 upload P2-A-tian4-s1 attempt 25 started.

- 2026-12-05T05:41:58.968706+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:50:30.146924+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 93 started.

- 2026-12-05T05:50:31.804522+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T05:57:32.896610+00:00 — P2 upload P2-A-tian4-s2 attempt 36 started.

- 2026-12-05T05:57:34.602634+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:08:06.074728+00:00 — P2 upload P2-A-tian8-s2 attempt 91 started.

- 2026-12-05T06:08:07.728382+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:12:08.456918+00:00 — P2 upload P2-A-tian4-s1 attempt 26 started.

- 2026-12-05T06:12:10.163941+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:20:41.355539+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 94 started.

- 2026-12-05T06:20:43.059325+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:27:44.162811+00:00 — P2 upload P2-A-tian4-s2 attempt 37 started.

- 2026-12-05T06:27:45.916573+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:38:17.426601+00:00 — P2 upload P2-A-tian8-s2 attempt 92 started.

- 2026-12-05T06:38:19.132258+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:42:19.825747+00:00 — P2 upload P2-A-tian4-s1 attempt 27 started.

- 2026-12-05T06:42:21.471065+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:50:52.622976+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 95 started.

- 2026-12-05T06:50:54.327522+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T06:57:55.397227+00:00 — P2 upload P2-A-tian4-s2 attempt 38 started.

- 2026-12-05T06:57:57.050154+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:08:28.610547+00:00 — P2 upload P2-A-tian8-s2 attempt 93 started.

- 2026-12-05T07:08:30.314815+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:12:31.024744+00:00 — P2 upload P2-A-tian4-s1 attempt 28 started.

- 2026-12-05T07:12:32.779781+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:21:03.969515+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 96 started.

- 2026-12-05T07:21:05.624766+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:28:06.713198+00:00 — P2 upload P2-A-tian4-s2 attempt 39 started.

- 2026-12-05T07:28:08.319836+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:38:39.877631+00:00 — P2 upload P2-A-tian8-s2 attempt 94 started.

- 2026-12-05T07:38:41.534327+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:42:42.241093+00:00 — P2 upload P2-A-tian4-s1 attempt 29 started.

- 2026-12-05T07:42:43.946651+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:51:15.141553+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 97 started.

- 2026-12-05T07:51:16.795496+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T07:58:17.918680+00:00 — P2 upload P2-A-tian4-s2 attempt 40 started.

- 2026-12-05T07:58:19.620830+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:08:51.190241+00:00 — P2 upload P2-A-tian8-s2 attempt 95 started.

- 2026-12-05T08:08:52.898282+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:12:53.605594+00:00 — P2 upload P2-A-tian4-s1 attempt 30 started.

- 2026-12-05T08:12:55.363184+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:21:26.592122+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 98 started.

- 2026-12-05T08:21:28.294938+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:28:29.309008+00:00 — P2 upload P2-A-tian4-s2 attempt 41 started.

- 2026-12-05T08:28:30.997540+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:39:02.521681+00:00 — P2 upload P2-A-tian8-s2 attempt 96 started.

- 2026-12-05T08:39:04.263789+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:43:04.990771+00:00 — P2 upload P2-A-tian4-s1 attempt 31 started.

- 2026-12-05T08:43:06.693951+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:51:37.877069+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 99 started.

- 2026-12-05T08:51:39.532889+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T08:58:40.624988+00:00 — P2 upload P2-A-tian4-s2 attempt 42 started.

- 2026-12-05T08:58:42.331732+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:09:13.847219+00:00 — P2 upload P2-A-tian8-s2 attempt 97 started.

- 2026-12-05T09:09:15.552847+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:13:16.241745+00:00 — P2 upload P2-A-tian4-s1 attempt 32 started.

- 2026-12-05T09:13:18.150613+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:21:49.324566+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 100 started.

- 2026-12-05T09:21:50.976351+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:28:52.048536+00:00 — P2 upload P2-A-tian4-s2 attempt 43 started.

- 2026-12-05T09:28:53.754201+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:39:25.217865+00:00 — P2 upload P2-A-tian8-s2 attempt 98 started.

- 2026-12-05T09:39:26.873202+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:43:27.589558+00:00 — P2 upload P2-A-tian4-s1 attempt 33 started.

- 2026-12-05T09:43:29.291102+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:52:00.491888+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 101 started.

- 2026-12-05T09:52:02.198132+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T09:59:03.246909+00:00 — P2 upload P2-A-tian4-s2 attempt 44 started.

- 2026-12-05T09:59:04.951806+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:09:36.434531+00:00 — P2 upload P2-A-tian8-s2 attempt 99 started.

- 2026-12-05T10:09:38.139832+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:13:38.826291+00:00 — P2 upload P2-A-tian4-s1 attempt 34 started.

- 2026-12-05T10:13:40.484051+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:22:11.706473+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 102 started.

- 2026-12-05T10:22:13.412370+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:29:14.462110+00:00 — P2 upload P2-A-tian4-s2 attempt 45 started.

- 2026-12-05T10:29:16.267254+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:39:47.719995+00:00 — P2 upload P2-A-tian8-s2 attempt 100 started.

- 2026-12-05T10:39:49.431348+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:43:50.153736+00:00 — P2 upload P2-A-tian4-s1 attempt 35 started.

- 2026-12-05T10:43:51.762838+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:52:22.942548+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 103 started.

- 2026-12-05T10:52:24.597226+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T10:59:25.652085+00:00 — P2 upload P2-A-tian4-s2 attempt 46 started.

- 2026-12-05T10:59:27.358831+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:09:58.832799+00:00 — P2 upload P2-A-tian8-s2 attempt 101 started.

- 2026-12-05T11:10:00.540264+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:14:01.241307+00:00 — P2 upload P2-A-tian4-s1 attempt 36 started.

- 2026-12-05T11:14:02.995846+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:22:34.172861+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 104 started.

- 2026-12-05T11:22:35.830897+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:29:36.966844+00:00 — P2 upload P2-A-tian4-s2 attempt 47 started.

- 2026-12-05T11:29:38.672924+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:40:10.225823+00:00 — P2 upload P2-A-tian8-s2 attempt 102 started.

- 2026-12-05T11:40:11.932822+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:44:12.651896+00:00 — P2 upload P2-A-tian4-s1 attempt 37 started.

- 2026-12-05T11:44:14.360115+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:52:45.581310+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 105 started.

- 2026-12-05T11:52:47.338197+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T11:59:48.433646+00:00 — P2 upload P2-A-tian4-s2 attempt 48 started.

- 2026-12-05T11:59:50.086613+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:10:21.621455+00:00 — P2 upload P2-A-tian8-s2 attempt 103 started.

- 2026-12-05T12:10:23.328054+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:14:24.020354+00:00 — P2 upload P2-A-tian4-s1 attempt 38 started.

- 2026-12-05T12:14:25.719380+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:22:56.926041+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 106 started.

- 2026-12-05T12:22:58.830937+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:29:59.841223+00:00 — P2 upload P2-A-tian4-s2 attempt 49 started.

- 2026-12-05T12:30:01.501474+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:40:33.076922+00:00 — P2 upload P2-A-tian8-s2 attempt 104 started.

- 2026-12-05T12:40:34.933352+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:44:35.649610+00:00 — P2 upload P2-A-tian4-s1 attempt 39 started.

- 2026-12-05T12:44:37.305697+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T12:53:08.464131+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 107 started.

- 2026-12-05T12:53:10.121020+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:00:11.251898+00:00 — P2 upload P2-A-tian4-s2 attempt 50 started.

- 2026-12-05T13:00:13.013125+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:10:44.606851+00:00 — P2 upload P2-A-tian8-s2 attempt 105 started.

- 2026-12-05T13:10:46.265054+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:14:47.001314+00:00 — P2 upload P2-A-tian4-s1 attempt 40 started.

- 2026-12-05T13:14:48.658232+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:23:19.904164+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 108 started.

- 2026-12-05T13:23:21.612006+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:30:22.724875+00:00 — P2 upload P2-A-tian4-s2 attempt 51 started.

- 2026-12-05T13:30:24.380614+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:40:55.894142+00:00 — P2 upload P2-A-tian8-s2 attempt 106 started.

- 2026-12-05T13:40:57.699658+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:44:58.414904+00:00 — P2 upload P2-A-tian4-s1 attempt 41 started.

- 2026-12-05T13:45:00.124185+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T13:53:31.321475+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 109 started.

- 2026-12-05T13:53:32.977862+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:00:34.069412+00:00 — P2 upload P2-A-tian4-s2 attempt 52 started.

- 2026-12-05T14:00:35.774696+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:11:07.365955+00:00 — P2 upload P2-A-tian8-s2 attempt 107 started.

- 2026-12-05T14:11:09.226732+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:15:09.912904+00:00 — P2 upload P2-A-tian4-s1 attempt 42 started.

- 2026-12-05T14:15:11.569661+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:23:42.830139+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 110 started.

- 2026-12-05T14:23:44.538604+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:30:45.642022+00:00 — P2 upload P2-A-tian4-s2 attempt 53 started.

- 2026-12-05T14:30:47.300681+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:41:18.821299+00:00 — P2 upload P2-A-tian8-s2 attempt 108 started.

- 2026-12-05T14:41:20.525756+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:45:21.255481+00:00 — P2 upload P2-A-tian4-s1 attempt 43 started.

- 2026-12-05T14:45:22.913114+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T14:53:54.112761+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 111 started.

- 2026-12-05T14:53:55.970133+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:00:57.022959+00:00 — P2 upload P2-A-tian4-s2 attempt 54 started.

- 2026-12-05T15:00:58.775435+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:11:30.355617+00:00 — P2 upload P2-A-tian8-s2 attempt 109 started.

- 2026-12-05T15:11:32.060397+00:00 — P2 upload failed P2-A-tian8-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:15:32.787562+00:00 — P2 upload P2-A-tian4-s1 attempt 44 started.

- 2026-12-05T15:15:34.496597+00:00 — P2 upload failed P2-A-tian4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:24:05.714743+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 112 started.

- 2026-12-05T15:24:07.420832+00:00 — P2 upload failed P2-A-quest4-clean-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:29:22.779069+00:00 — User-requested status observation: P2 all 65 slots terminal since 2026-12-04T17:37:03.539400Z; 46 VALID and 19 exhausted. Remote-verified model payloads: 44 VALID plus 17 exhausted. Pending delivery: VALID P2-A-tian8-s2 and P2-A-quest4-clean-s2, and exhausted P2-A-tian4-s1/s2. Latest rclone copy attempts fail with invalid_grant (OAuth token expired or revoked). Existing model artifacts retained. Started rclone reconnect for remote 24 in an interactive session; waiting for user OAuth callback, no credential or callback recorded in repository.

- 2026-12-05T15:31:08.501539+00:00 — P2 upload P2-A-tian4-s2 attempt 55 started.

- 2026-12-05T15:31:10.159983+00:00 — P2 upload failed P2-A-tian4-s2: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-05T15:33:40.610239+00:00 — Google Drive remote 24 OAuth reauthentication completed using the user-provided callback; rclone reconnect exited successfully and read-only listing of the registered CCB root succeeded. Existing incremental uploader remains running and will resume pending immutable checksum copies plus download verification under its recorded retry schedule. No tokens or callback codes saved in repository logs.

- 2026-12-05T15:41:41.722805+00:00 — P2 upload P2-A-tian8-s2 attempt 110 started.

- 2026-12-05T15:42:11.517272+00:00 — P2 uploaded and remotely verified P2-A-tian8-s2: 41 files.

- 2026-12-05T15:45:42.186863+00:00 — P2 upload P2-A-tian4-s1 attempt 45 started.

- 2026-12-05T15:46:13.135064+00:00 — P2 uploaded and remotely verified P2-A-tian4-s1: 45 files.

- 2026-12-05T15:54:14.225834+00:00 — P2 upload P2-A-quest4-clean-s2 attempt 113 started.

- 2026-12-05T15:55:07.926893+00:00 — P2 uploaded and remotely verified P2-A-quest4-clean-s2: 129 files.

- 2026-12-05T16:01:38.980250+00:00 — P2 upload P2-A-tian4-s2 attempt 56 started.

- 2026-12-05T16:02:08.972151+00:00 — P2 uploaded and remotely verified P2-A-tian4-s2: 45 files.

- 2026-12-05T16:02:39.092763+00:00 — P2 upload A attempt 1 started.

- 2026-12-05T16:02:44.226344+00:00 — P2 uploaded and remotely verified A: 1 files.
