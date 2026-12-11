# P5 log (UTC, append only)

- 2026-12-09T12:25Z The receiver wrote REQUEST.md, prediction.md, make_slots.py and SLOTS.json (630 slots: PC 600, PCX 30). User approval: "(a)로 주 6칸만 해서 P5 써줘". Not pushed yet; push waits for the user's approval.
- 2026-12-09T12:30Z Pushed (user: "push 해줘"), master 2f2c897. A5000 can pull and start.

- 2026-12-09T12:42:47.809588+00:00 — Latest request and precommitted prediction reviewed; execution registered in EXECUTION_20261209.md. Six P5 queue tests and three existing P4 budget/isolation tests passed. P5 uses unchanged frozen P4 V PlainCE arithmetic; new controls implement cell halt, ordered spare quota, combined P4/P5 resource bounds and P4 wall-budget exclusion. No P5 GPU run yet.

- 2026-12-09T12:42:48.482654+00:00 — Prepared P5 600 main + 30 spare slots, exact frozen P4 V PlainCE source and data; CPU checks next. No GPU clock started. Seeds unique within P5 attempts and distinct from P4.

- 2026-12-09T12:43:10.198315+00:00 — P5 CPU qualification start P5-PC-c10-plain-s1 attempt001.

- 2026-12-09T12:43:10.198450+00:00 — P5 CPU qualification start P5-PC-c10-plain-vgg-s1 attempt001.

- 2026-12-09T12:43:14.675826+00:00 — P5 CPU qualification PASS P5-PC-c10-plain-vgg-s1: .

- 2026-12-09T12:43:14.677781+00:00 — P5 CPU qualification start P5-PC-c100-plain-s1 attempt001.

- 2026-12-09T12:43:14.776831+00:00 — P5 CPU qualification PASS P5-PC-c10-plain-s1: .

- 2026-12-09T12:43:14.778291+00:00 — P5 CPU qualification start P5-PC-c100-plain-vgg-s1 attempt001.

- 2026-12-09T12:43:18.202035+00:00 — P5 CPU qualification PASS P5-PC-c100-plain-s1: .

- 2026-12-09T12:43:18.203280+00:00 — P5 CPU qualification start P5-PC-gtsrb-plain-s1 attempt001.

- 2026-12-09T12:43:18.352657+00:00 — P5 CPU qualification PASS P5-PC-c100-plain-vgg-s1: .

- 2026-12-09T12:43:18.354286+00:00 — P5 CPU qualification start P5-PC-gtsrb-plain-vgg-s1 attempt001.

- 2026-12-09T12:43:21.778291+00:00 — P5 CPU qualification PASS P5-PC-gtsrb-plain-s1: .

- 2026-12-09T12:43:22.380229+00:00 — P5 CPU qualification PASS P5-PC-gtsrb-plain-vgg-s1: .

- 2026-12-09T12:43:48.266530+00:00 — P5 upload registration attempt 1 started.

- 2026-12-09T12:44:13.789178+00:00 — P5 uploaded and remotely verified registration: 33 files.

- 2026-12-09T12:45:09.510483+00:00 — Before first GPU, corrected budget-terminal classification so interrupted production remains BUDGET_STOPPED rather than being summarized as an unstarted slot. Seven queue tests now pass. Initial registration remains immutable; revised controller registration_v2 is published under its own prefix with a diff and selected receipt pointer. Training sources, slots, prediction and CPU route results unchanged.

- 2026-12-09T12:45:09.668905+00:00 — P5 upload registration_v2 attempt 1 started.

- 2026-12-09T12:45:30.335823+00:00 — P5 uploaded and remotely verified registration_v2: 34 files.

- 2026-12-09T12:45:47.346100+00:00 — P5 activated after CPU and remote registration checks, watch PID=3221659. Existing P4 workers preserved; only P4 supervisor restarted to load wall-budget pause handling. P5 owns free capacity until generation completes.

- 2026-12-09T12:45:47.461734+00:00 — P5 supervisor started PID=3221676; cell gates, spare quotas, budget and combined P4/P5 resource limits enforced.

- 2026-12-09T12:45:47.476054+00:00 — P5 upload cpu_cifar100_resnet18_attempt001 attempt 1 started.

- 2026-12-09T12:45:57.558164+00:00 — P5 uploaded and remotely verified cpu_cifar100_resnet18_attempt001: 5 files.

- 2026-12-09T12:45:57.590793+00:00 — P5 upload cpu_cifar100_vgg16bn_attempt001 attempt 1 started.

- 2026-12-09T12:46:07.325263+00:00 — P5 uploaded and remotely verified cpu_cifar100_vgg16bn_attempt001: 5 files.

- 2026-12-09T12:46:07.360853+00:00 — P5 upload cpu_cifar10_resnet18_attempt001 attempt 1 started.

- 2026-12-09T12:46:16.796167+00:00 — P5 uploaded and remotely verified cpu_cifar10_resnet18_attempt001: 5 files.

- 2026-12-09T12:46:16.827748+00:00 — P5 upload cpu_cifar10_vgg16bn_attempt001 attempt 1 started.

- 2026-12-09T12:46:26.412372+00:00 — P5 uploaded and remotely verified cpu_cifar10_vgg16bn_attempt001: 5 files.

- 2026-12-09T12:46:26.446530+00:00 — P5 upload cpu_gtsrb_resnet18_attempt001 attempt 1 started.

- 2026-12-09T12:46:35.729970+00:00 — P5 uploaded and remotely verified cpu_gtsrb_resnet18_attempt001: 5 files.

- 2026-12-09T12:46:35.764261+00:00 — P5 upload cpu_gtsrb_vgg16bn_attempt001 attempt 1 started.

- 2026-12-09T12:46:46.047747+00:00 — P5 uploaded and remotely verified cpu_gtsrb_vgg16bn_attempt001: 5 files.

- 2026-12-09T12:47:16.149683+00:00 — P5 upload registration_activation attempt 1 started.

- 2026-12-09T12:47:24.636492+00:00 — P5 uploaded and remotely verified registration_activation: 3 files.

- 2026-12-09T12:47:55.289523+00:00 — Verified priority handover: P5 watch/supervisor/uploader alive; P4 supervisor restarted as PID3222611 with existing eight worker PIDs and uploader preserved. P5 has 630 queued slots and no GPU attempt yet because all eight allowed positions remain occupied by P4. Six CPU routes, seven P5 queue tests and three P4 tests passed. Registration_v2 remotely verified; model generation will take first free capacity. See HANDOVER_20261209.md.

- 2026-12-09T13:13:41.046163+00:00 — P4 wall-clock budget paused for P5; actual P4 worker time remains counted.

- 2026-12-09T13:13:41.072261+00:00 — Launching SMOKE P5-PC-c10-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:14:14.805719+00:00 — SMOKE finished P5-PC-c10-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T13:14:16.497943+00:00 — Launching TRAIN P5-PC-c10-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:14:28.109116+00:00 — P5 upload smoke_P5-PC-c10-plain-s1_attempt1 attempt 1 started.

- 2026-12-09T13:14:45.061889+00:00 — P5 uploaded and remotely verified smoke_P5-PC-c10-plain-s1_attempt1: 11 files.

- 2026-12-09T13:21:19.614747+00:00 — Launching SMOKE P5-PC-c10-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:21:42.414665+00:00 — SMOKE finished P5-PC-c10-plain-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T13:21:44.385347+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:21:46.016721+00:00 — P5 upload smoke_P5-PC-c10-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-09T13:22:01.420113+00:00 — P5 uploaded and remotely verified smoke_P5-PC-c10-plain-vgg-s1_attempt1: 11 files.

- 2026-12-09T13:23:22.510212+00:00 — TRAIN finished P5-PC-c10-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:23:23.247222+00:00 — Launching SMOKE P5-PC-c100-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:23:31.988609+00:00 — P5 upload P5-PC-c10-plain-s1 attempt 1 started.

- 2026-12-09T13:23:56.178116+00:00 — SMOKE finished P5-PC-c100-plain-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-09T13:23:58.540339+00:00 — Launching TRAIN P5-PC-c100-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:24:04.491021+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s1: 54 files.

- 2026-12-09T13:24:34.598685+00:00 — P5 upload smoke_P5-PC-c100-plain-s1_attempt1 attempt 1 started.

- 2026-12-09T13:24:54.457527+00:00 — P5 uploaded and remotely verified smoke_P5-PC-c100-plain-s1_attempt1: 11 files.

- 2026-12-09T13:27:52.067205+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:27:54.311684+00:00 — Launching SMOKE P5-PC-c100-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:27:55.299128+00:00 — P5 upload P5-PC-c10-plain-vgg-s1 attempt 1 started.

- 2026-12-09T13:28:28.413461+00:00 — SMOKE finished P5-PC-c100-plain-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T13:28:29.458807+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s1: 54 files.

- 2026-12-09T13:28:31.008814+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:28:59.562145+00:00 — P5 upload smoke_P5-PC-c100-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-09T13:29:17.870252+00:00 — P5 uploaded and remotely verified smoke_P5-PC-c100-plain-vgg-s1_attempt1: 11 files.

- 2026-12-09T13:31:18.504592+00:00 — P5 upload P5-PC-c100-plain-s1 attempt 1 started.

- 2026-12-09T13:31:26.425985+00:00 — TRAIN finished P5-PC-c100-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:31:28.346511+00:00 — Launching SMOKE P5-PC-gtsrb-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:31:50.046818+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s1: 54 files.

- 2026-12-09T13:32:02.877112+00:00 — SMOKE finished P5-PC-gtsrb-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T13:32:05.113635+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s1 attempt=1 GPU=2.

- 2026-12-09T13:32:20.148561+00:00 — P5 upload smoke_P5-PC-gtsrb-plain-s1_attempt1 attempt 1 started.

- 2026-12-09T13:32:35.651103+00:00 — P5 uploaded and remotely verified smoke_P5-PC-gtsrb-plain-s1_attempt1: 11 files.

- 2026-12-09T13:34:24.927157+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:34:26.406471+00:00 — Launching SMOKE P5-PC-gtsrb-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:34:36.358543+00:00 — P5 upload P5-PC-c100-plain-vgg-s1 attempt 1 started.

- 2026-12-09T13:35:01.317440+00:00 — SMOKE finished P5-PC-gtsrb-plain-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T13:35:02.564856+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s1 attempt=1 GPU=2.

- 2026-12-09T13:35:08.116326+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s1: 54 files.

- 2026-12-09T13:35:38.223020+00:00 — P5 upload smoke_P5-PC-gtsrb-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-09T13:35:52.321594+00:00 — P5 uploaded and remotely verified smoke_P5-PC-gtsrb-plain-vgg-s1_attempt1: 11 files.

- 2026-12-09T13:36:34.351228+00:00 — TRAIN finished P5-PC-gtsrb-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:36:35.528508+00:00 — Launching TRAIN P5-PC-c10-plain-s2 attempt=1 GPU=2.

- 2026-12-09T13:36:52.780774+00:00 — P5 upload P5-PC-gtsrb-plain-s1 attempt 1 started.

- 2026-12-09T13:37:22.056392+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s1: 54 files.

- 2026-12-09T13:38:47.760907+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:38:49.254339+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s2 attempt=1 GPU=2.

- 2026-12-09T13:38:52.727490+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s1 attempt 1 started.

- 2026-12-09T13:39:22.272710+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s1: 54 files.

- 2026-12-09T13:43:58.944209+00:00 — TRAIN finished P5-PC-c10-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:44:02.205058+00:00 — Launching TRAIN P5-PC-c100-plain-s2 attempt=1 GPU=2.

- 2026-12-09T13:44:23.294947+00:00 — P5 upload P5-PC-c10-plain-s2 attempt 1 started.

- 2026-12-09T13:44:53.518043+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s2: 54 files.

- 2026-12-09T13:45:24.077578+00:00 — P5 upload P5-PC-c10-plain-vgg-s2 attempt 1 started.

- 2026-12-09T13:45:25.406606+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:45:27.044448+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s2 attempt=1 GPU=2.

- 2026-12-09T13:45:54.260745+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s2: 54 files.

- 2026-12-09T13:51:51.810241+00:00 — TRAIN finished P5-PC-c100-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:51:51.811690+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:51:54.041304+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s2 attempt=1 GPU=2.

- 2026-12-09T13:51:54.082031+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s2 attempt=1 GPU=2.

- 2026-12-09T13:51:55.747626+00:00 — P5 upload P5-PC-c100-plain-s2 attempt 1 started.

- 2026-12-09T13:52:28.186875+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s2: 54 files.

- 2026-12-09T13:52:28.308215+00:00 — P5 upload P5-PC-c100-plain-vgg-s2 attempt 1 started.

- 2026-12-09T13:52:58.600118+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s2: 54 files.

- 2026-12-09T13:55:46.689561+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:55:48.749636+00:00 — Launching TRAIN P5-PC-c10-plain-s3 attempt=1 GPU=2.

- 2026-12-09T13:55:59.466659+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s2 attempt 1 started.

- 2026-12-09T13:56:23.516514+00:00 — TRAIN finished P5-PC-gtsrb-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:56:26.479000+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s3 attempt=1 GPU=2.

- 2026-12-09T13:56:30.073089+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s2: 54 files.

- 2026-12-09T13:57:00.502012+00:00 — P5 upload P5-PC-gtsrb-plain-s2 attempt 1 started.

- 2026-12-09T13:57:30.854908+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s2: 54 files.

- 2026-12-09T14:02:53.941574+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:02:56.151565+00:00 — Launching TRAIN P5-PC-c100-plain-s3 attempt=1 GPU=2.

- 2026-12-09T14:03:02.019198+00:00 — P5 upload P5-PC-c10-plain-vgg-s3 attempt 1 started.

- 2026-12-09T14:03:19.611767+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s3 attempt=1 GPU=0.

- 2026-12-09T14:03:29.700289+00:00 — TRAIN finished P5-PC-c10-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:03:31.346858+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s3 attempt=1 GPU=2.

- 2026-12-09T14:03:35.411990+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s3: 54 files.

- 2026-12-09T14:04:05.831083+00:00 — P5 upload P5-PC-c10-plain-s3 attempt 1 started.

- 2026-12-09T14:04:42.835980+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s3: 54 files.

- 2026-12-09T14:08:43.742641+00:00 — P5 upload P5-PC-gtsrb-plain-s3 attempt 1 started.

- 2026-12-09T14:08:48.400099+00:00 — TRAIN finished P5-PC-gtsrb-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:08:49.557346+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s3 attempt=1 GPU=2.

- 2026-12-09T14:09:16.446463+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s3: 54 files.

- 2026-12-09T14:10:44.802446+00:00 — TRAIN finished P5-PC-c100-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:10:46.881287+00:00 — Launching TRAIN P5-PC-c10-plain-s4 attempt=1 GPU=2.

- 2026-12-09T14:10:47.044081+00:00 — P5 upload P5-PC-c100-plain-s3 attempt 1 started.

- 2026-12-09T14:11:25.590730+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s3: 54 files.

- 2026-12-09T14:11:43.178085+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:11:44.606856+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s4 attempt=1 GPU=0.

- 2026-12-09T14:11:56.117183+00:00 — P5 upload P5-PC-c100-plain-vgg-s3 attempt 1 started.

- 2026-12-09T14:12:19.635027+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:12:21.412180+00:00 — Launching TRAIN P5-PC-c100-plain-s4 attempt=1 GPU=2.

- 2026-12-09T14:12:28.375571+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s3: 54 files.

- 2026-12-09T14:12:58.885998+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s3 attempt 1 started.

- 2026-12-09T14:13:32.273380+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s3: 54 files.

- 2026-12-09T14:19:12.928866+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:19:12.931090+00:00 — TRAIN finished P5-PC-c10-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:19:16.217506+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s4 attempt=1 GPU=0.

- 2026-12-09T14:19:16.257374+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s4 attempt=1 GPU=2.

- 2026-12-09T14:19:33.849732+00:00 — P5 upload P5-PC-c10-plain-s4 attempt 1 started.

- 2026-12-09T14:20:06.698209+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s4: 54 files.

- 2026-12-09T14:20:06.821232+00:00 — P5 upload P5-PC-c10-plain-vgg-s4 attempt 1 started.

- 2026-12-09T14:20:36.806685+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s4: 54 files.

- 2026-12-09T14:20:52.830334+00:00 — TRAIN finished P5-PC-c100-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:20:53.772426+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s4 attempt=1 GPU=2.

- 2026-12-09T14:21:07.229265+00:00 — P5 upload P5-PC-c100-plain-s4 attempt 1 started.

- 2026-12-09T14:21:38.780539+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s4: 54 files.

- 2026-12-09T14:24:02.480923+00:00 — TRAIN finished P5-PC-gtsrb-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:24:03.663743+00:00 — Launching TRAIN P5-PC-c10-plain-s5 attempt=1 GPU=2.

- 2026-12-09T14:24:09.517739+00:00 — P5 upload P5-PC-gtsrb-plain-s4 attempt 1 started.

- 2026-12-09T14:24:38.590860+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:24:39.771949+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s5 attempt=1 GPU=2.

- 2026-12-09T14:24:41.278278+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s4: 54 files.

- 2026-12-09T14:25:11.780542+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s4 attempt 1 started.

- 2026-12-09T14:25:42.975749+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s4: 54 files.

- 2026-12-09T14:28:02.128282+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:28:04.426638+00:00 — Launching TRAIN P5-PC-c100-plain-s5 attempt=1 GPU=0.

- 2026-12-09T14:28:13.784784+00:00 — P5 upload P5-PC-c100-plain-vgg-s4 attempt 1 started.

- 2026-12-09T14:28:44.978537+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s4: 54 files.

- 2026-12-09T14:31:03.519550+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:31:05.389100+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s5 attempt=1 GPU=2.

- 2026-12-09T14:31:15.777133+00:00 — P5 upload P5-PC-c10-plain-vgg-s5 attempt 1 started.

- 2026-12-09T14:31:47.619768+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s5: 54 files.

- 2026-12-09T14:32:01.959027+00:00 — TRAIN finished P5-PC-c10-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:32:03.815823+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s5 attempt=1 GPU=2.

- 2026-12-09T14:32:18.049951+00:00 — P5 upload P5-PC-c10-plain-s5 attempt 1 started.

- 2026-12-09T14:32:49.187546+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s5: 54 files.

- 2026-12-09T14:37:05.869685+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:37:05.871076+00:00 — TRAIN finished P5-PC-gtsrb-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:37:07.542481+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s5 attempt=1 GPU=2.

- 2026-12-09T14:37:07.579256+00:00 — Launching TRAIN P5-PC-c10-plain-s6 attempt=1 GPU=2.

- 2026-12-09T14:37:20.572153+00:00 — P5 upload P5-PC-c100-plain-vgg-s5 attempt 1 started.

- 2026-12-09T14:37:54.283332+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s5: 54 files.

- 2026-12-09T14:37:54.389868+00:00 — P5 upload P5-PC-gtsrb-plain-s5 attempt 1 started.

- 2026-12-09T14:38:05.319334+00:00 — TRAIN finished P5-PC-c100-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:38:06.459322+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s6 attempt=1 GPU=0.

- 2026-12-09T14:38:25.628790+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s5: 54 files.

- 2026-12-09T14:38:56.278026+00:00 — P5 upload P5-PC-c100-plain-s5 attempt 1 started.

- 2026-12-09T14:39:32.266309+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s5: 54 files.

- 2026-12-09T14:41:02.938836+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s5 attempt 1 started.

- 2026-12-09T14:41:03.153198+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:41:06.244763+00:00 — Launching TRAIN P5-PC-c100-plain-s6 attempt=1 GPU=2.

- 2026-12-09T14:41:35.273294+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s5: 54 files.

- 2026-12-09T14:45:18.302893+00:00 — TRAIN finished P5-PC-c10-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:45:19.468216+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s6 attempt=1 GPU=2.

- 2026-12-09T14:45:36.223317+00:00 — P5 upload P5-PC-c10-plain-s6 attempt 1 started.

- 2026-12-09T14:46:08.880475+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s6: 54 files.

- 2026-12-09T14:46:44.181030+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:46:45.640744+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s6 attempt=1 GPU=0.

- 2026-12-09T14:47:09.497116+00:00 — P5 upload P5-PC-c10-plain-vgg-s6 attempt 1 started.

- 2026-12-09T14:47:40.847588+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s6: 54 files.

- 2026-12-09T14:49:28.802371+00:00 — TRAIN finished P5-PC-c100-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:49:30.068421+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s6 attempt=1 GPU=2.

- 2026-12-09T14:49:41.498559+00:00 — P5 upload P5-PC-c100-plain-s6 attempt 1 started.

- 2026-12-09T14:50:12.946331+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s6: 54 files.

- 2026-12-09T14:51:24.805932+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:51:26.726380+00:00 — Launching TRAIN P5-PC-c10-plain-s7 attempt=1 GPU=2.

- 2026-12-09T14:51:43.656998+00:00 — P5 upload P5-PC-c100-plain-vgg-s6 attempt 1 started.

- 2026-12-09T14:52:15.142667+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s6: 54 files.

- 2026-12-09T14:53:14.686624+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:53:14.690188+00:00 — TRAIN finished P5-PC-gtsrb-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:53:15.986430+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s7 attempt=1 GPU=0.

- 2026-12-09T14:53:16.008876+00:00 — P5 upload P5-PC-gtsrb-plain-s6 attempt 1 started.

- 2026-12-09T14:53:16.024566+00:00 — Launching TRAIN P5-PC-c100-plain-s7 attempt=1 GPU=2.

- 2026-12-09T14:53:47.248796+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s6: 54 files.

- 2026-12-09T14:53:47.376849+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s6 attempt 1 started.

- 2026-12-09T14:54:19.753362+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s6: 54 files.

- 2026-12-09T14:59:49.217877+00:00 — TRAIN finished P5-PC-c10-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T14:59:50.928073+00:00 — P5 upload P5-PC-c10-plain-s7 attempt 1 started.

- 2026-12-09T14:59:52.073424+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s7 attempt=1 GPU=2.

- 2026-12-09T15:00:39.368691+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:00:41.801406+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s7 attempt=1 GPU=0.

- 2026-12-09T15:01:27.853914+00:00 — TRAIN finished P5-PC-c100-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:01:29.427646+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s7 attempt=1 GPU=2.

- 2026-12-09T15:02:01.771987+00:00 — P5 upload failed P5-PC-c10-plain-s7: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T15:02:32.559420+00:00 — P5 upload P5-PC-c10-plain-vgg-s7 attempt 1 started.

- 2026-12-09T15:03:06.503736+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s7: 54 files.

- 2026-12-09T15:03:06.602742+00:00 — P5 upload P5-PC-c100-plain-s7 attempt 1 started.

- 2026-12-09T15:03:38.087005+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s7: 54 files.

- 2026-12-09T15:05:25.169099+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:05:27.447876+00:00 — Launching TRAIN P5-PC-c10-plain-s8 attempt=1 GPU=2.

- 2026-12-09T15:05:37.549904+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:05:39.166007+00:00 — P5 upload P5-PC-c100-plain-vgg-s7 attempt 1 started.

- 2026-12-09T15:05:39.519887+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s8 attempt=1 GPU=2.

- 2026-12-09T15:06:13.570616+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s7: 54 files.

- 2026-12-09T15:06:13.697935+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s7 attempt 1 started.

- 2026-12-09T15:06:45.777099+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s7: 54 files.

- 2026-12-09T15:07:13.352429+00:00 — TRAIN finished P5-PC-gtsrb-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:07:14.811277+00:00 — Launching TRAIN P5-PC-c100-plain-s8 attempt=1 GPU=0.

- 2026-12-09T15:07:16.222277+00:00 — P5 upload P5-PC-gtsrb-plain-s7 attempt 1 started.

- 2026-12-09T15:09:24.308566+00:00 — P5 upload failed P5-PC-gtsrb-plain-s7: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T15:12:40.995582+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:12:43.654199+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s8 attempt=1 GPU=2.

- 2026-12-09T15:12:53.761402+00:00 — TRAIN finished P5-PC-c10-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:12:55.182976+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s8 attempt=1 GPU=2.

- 2026-12-09T15:12:55.531170+00:00 — P5 upload P5-PC-c10-plain-s8 attempt 1 started.

- 2026-12-09T15:13:26.822051+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s8: 54 files.

- 2026-12-09T15:13:26.950480+00:00 — P5 upload P5-PC-c10-plain-vgg-s8 attempt 1 started.

- 2026-12-09T15:13:57.381300+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s8: 54 files.

- 2026-12-09T15:17:11.791086+00:00 — TRAIN finished P5-PC-c100-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:17:13.415512+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s8 attempt=1 GPU=0.

- 2026-12-09T15:17:28.249458+00:00 — P5 upload P5-PC-c100-plain-s8 attempt 1 started.

- 2026-12-09T15:17:47.147400+00:00 — TRAIN finished P5-PC-gtsrb-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:17:48.136676+00:00 — Launching TRAIN P5-PC-c10-plain-s9 attempt=1 GPU=2.

- 2026-12-09T15:17:59.795854+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s8: 54 files.

- 2026-12-09T15:18:30.229351+00:00 — P5 upload P5-PC-gtsrb-plain-s8 attempt 1 started.

- 2026-12-09T15:18:34.065441+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:18:37.350060+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s9 attempt=1 GPU=2.

- 2026-12-09T15:19:01.482946+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s8: 54 files.

- 2026-12-09T15:19:32.042291+00:00 — P5 upload P5-PC-c100-plain-vgg-s8 attempt 1 started.

- 2026-12-09T15:20:02.946192+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s8: 54 files.

- 2026-12-09T15:22:12.867853+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:22:16.104369+00:00 — Launching TRAIN P5-PC-c100-plain-s9 attempt=1 GPU=0.

- 2026-12-09T15:22:33.777622+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s8 attempt 1 started.

- 2026-12-09T15:23:05.921481+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s8: 54 files.

- 2026-12-09T15:25:21.898933+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:25:23.907603+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s9 attempt=1 GPU=2.

- 2026-12-09T15:25:34.001872+00:00 — TRAIN finished P5-PC-c10-plain-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:25:34.901195+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s9 attempt=1 GPU=2.

- 2026-12-09T15:25:37.023356+00:00 — P5 upload P5-PC-c10-plain-s9 attempt 1 started.

- 2026-12-09T15:26:08.826421+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s9: 54 files.

- 2026-12-09T15:26:08.955363+00:00 — P5 upload P5-PC-c10-plain-vgg-s9 attempt 1 started.

- 2026-12-09T15:26:41.265999+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s9: 54 files.

- 2026-12-09T15:30:41.797206+00:00 — TRAIN finished P5-PC-gtsrb-plain-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:30:42.203529+00:00 — P5 upload P5-PC-gtsrb-plain-s9 attempt 1 started.

- 2026-12-09T15:30:44.418704+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s9 attempt=1 GPU=2.

- 2026-12-09T15:31:13.911060+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s9: 54 files.

- 2026-12-09T15:31:17.832094+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:31:18.751605+00:00 — Launching TRAIN P5-PC-c10-plain-s10 attempt=1 GPU=2.

- 2026-12-09T15:31:44.459571+00:00 — P5 upload P5-PC-c100-plain-vgg-s9 attempt 1 started.

- 2026-12-09T15:32:17.319268+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s9: 54 files.

- 2026-12-09T15:32:47.503889+00:00 — P5 upload P5-PC-c10-plain-s7 attempt 2 started.

- 2026-12-09T15:33:05.799351+00:00 — TRAIN finished P5-PC-c100-plain-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:33:07.717615+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s10 attempt=1 GPU=0.

- 2026-12-09T15:33:09.229785+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s7: 54 files.

- 2026-12-09T15:33:39.685045+00:00 — P5 upload P5-PC-c100-plain-s9 attempt 1 started.

- 2026-12-09T15:34:11.192228+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s9: 54 files.

- 2026-12-09T15:34:29.342751+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:34:31.545986+00:00 — Launching TRAIN P5-PC-c100-plain-s10 attempt=1 GPU=2.

- 2026-12-09T15:34:41.767408+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s9 attempt 1 started.

- 2026-12-09T15:35:14.111658+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s9: 54 files.

- 2026-12-09T15:36:17.366040+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s10 attempt=1 GPU=1.

- 2026-12-09T15:39:22.208127+00:00 — TRAIN finished P5-PC-c10-plain-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:39:23.748713+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s10 attempt=1 GPU=2.

- 2026-12-09T15:39:45.162939+00:00 — P5 upload P5-PC-gtsrb-plain-s7 attempt 2 started.

- 2026-12-09T15:40:08.416300+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:40:08.626240+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s7: 54 files.

- 2026-12-09T15:40:08.724520+00:00 — P5 upload P5-PC-c10-plain-s10 attempt 1 started.

- 2026-12-09T15:40:10.076844+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s10 attempt=1 GPU=0.

- 2026-12-09T15:40:40.407020+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s10: 54 files.

- 2026-12-09T15:41:10.957963+00:00 — P5 upload P5-PC-c10-plain-vgg-s10 attempt 1 started.

- 2026-12-09T15:41:45.353121+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s10: 54 files.

- 2026-12-09T15:42:42.730208+00:00 — TRAIN finished P5-PC-c100-plain-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:42:44.318632+00:00 — Launching TRAIN P5-PC-c10-plain-s11 attempt=1 GPU=2.

- 2026-12-09T15:42:45.884251+00:00 — P5 upload P5-PC-c100-plain-s10 attempt 1 started.

- 2026-12-09T15:43:19.840677+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s10: 54 files.

- 2026-12-09T15:44:20.396177+00:00 — P5 upload P5-PC-gtsrb-plain-s10 attempt 1 started.

- 2026-12-09T15:44:29.909377+00:00 — TRAIN finished P5-PC-gtsrb-plain-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:44:31.556364+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s11 attempt=1 GPU=2.

- 2026-12-09T15:44:52.644093+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s10: 54 files.

- 2026-12-09T15:44:53.580197+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:44:56.267072+00:00 — Launching TRAIN P5-PC-c100-plain-s11 attempt=1 GPU=1.

- 2026-12-09T15:45:23.523610+00:00 — P5 upload P5-PC-c100-plain-vgg-s10 attempt 1 started.

- 2026-12-09T15:45:29.724990+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:45:30.954194+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s11 attempt=1 GPU=0.

- 2026-12-09T15:45:58.188269+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s10: 54 files.

- 2026-12-09T15:45:58.307373+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s10 attempt 1 started.

- 2026-12-09T15:46:29.950730+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s10: 54 files.

- 2026-12-09T15:50:41.766681+00:00 — TRAIN finished P5-PC-c10-plain-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:50:43.377507+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s11 attempt=1 GPU=2.

- 2026-12-09T15:50:53.494460+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:50:55.771236+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s11 attempt=1 GPU=2.

- 2026-12-09T15:51:01.391370+00:00 — P5 upload P5-PC-c10-plain-s11 attempt 1 started.

- 2026-12-09T15:51:33.491427+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s11: 54 files.

- 2026-12-09T15:51:33.613343+00:00 — P5 upload P5-PC-c10-plain-vgg-s11 attempt 1 started.

- 2026-12-09T15:52:08.528258+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s11: 54 files.

- 2026-12-09T15:54:03.034863+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:54:05.904156+00:00 — Launching TRAIN P5-PC-c10-plain-s12 attempt=1 GPU=0.

- 2026-12-09T15:54:09.310823+00:00 — P5 upload P5-PC-c100-plain-vgg-s11 attempt 1 started.

- 2026-12-09T15:54:39.716139+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:54:42.790205+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s12 attempt=1 GPU=2.

- 2026-12-09T15:54:43.925677+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s11: 54 files.

- 2026-12-09T15:55:14.747220+00:00 — P5 upload P5-PC-gtsrb-plain-s11 attempt 1 started.

- 2026-12-09T15:55:17.629693+00:00 — TRAIN finished P5-PC-gtsrb-plain-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:55:20.322000+00:00 — Launching TRAIN P5-PC-c100-plain-s12 attempt=1 GPU=2.

- 2026-12-09T15:55:41.485666+00:00 — TRAIN finished P5-PC-c100-plain-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:55:43.287653+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s12 attempt=1 GPU=1.

- 2026-12-09T15:55:45.591865+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s11: 54 files.

- 2026-12-09T15:55:45.713562+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s11 attempt 1 started.

- 2026-12-09T15:56:20.519144+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s11: 54 files.

- 2026-12-09T15:56:51.004371+00:00 — P5 upload P5-PC-c100-plain-s11 attempt 1 started.

- 2026-12-09T15:57:24.395752+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s11: 54 files.

- 2026-12-09T16:01:02.475892+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:01:04.392669+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s12 attempt=1 GPU=2.

- 2026-12-09T16:01:25.509079+00:00 — P5 upload P5-PC-c10-plain-vgg-s12 attempt 1 started.

- 2026-12-09T16:02:00.906630+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s12: 54 files.

- 2026-12-09T16:03:24.754475+00:00 — TRAIN finished P5-PC-c100-plain-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:03:26.448892+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s12 attempt=1 GPU=2.

- 2026-12-09T16:03:31.508496+00:00 — P5 upload P5-PC-c100-plain-s12 attempt 1 started.

- 2026-12-09T16:03:48.591134+00:00 — TRAIN finished P5-PC-c10-plain-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:03:50.263735+00:00 — Launching TRAIN P5-PC-c10-plain-s13 attempt=1 GPU=0.

- 2026-12-09T16:04:05.266866+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s12: 54 files.

- 2026-12-09T16:04:11.643268+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:04:13.961834+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s13 attempt=1 GPU=1.

- 2026-12-09T16:04:36.105770+00:00 — P5 upload P5-PC-c10-plain-s12 attempt 1 started.

- 2026-12-09T16:04:36.795634+00:00 — Launching TRAIN P5-PC-c100-plain-s13 attempt=1 GPU=1.

- 2026-12-09T16:05:07.512432+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s12: 54 files.

- 2026-12-09T16:05:07.648860+00:00 — P5 upload P5-PC-c100-plain-vgg-s12 attempt 1 started.

- 2026-12-09T16:05:38.737787+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s12: 54 files.

- 2026-12-09T16:05:58.235317+00:00 — TRAIN finished P5-PC-gtsrb-plain-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:06:00.832957+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s13 attempt=1 GPU=2.

- 2026-12-09T16:06:09.194684+00:00 — P5 upload P5-PC-gtsrb-plain-s12 attempt 1 started.

- 2026-12-09T16:06:39.783540+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s12: 54 files.

- 2026-12-09T16:06:57.596951+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:06:59.319439+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s13 attempt=1 GPU=2.

- 2026-12-09T16:07:10.338884+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s12 attempt 1 started.

- 2026-12-09T16:07:44.943835+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s12: 54 files.

- 2026-12-09T16:10:40.804328+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:10:43.889374+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s13 attempt=1 GPU=1.

- 2026-12-09T16:10:45.898851+00:00 — P5 upload P5-PC-c10-plain-vgg-s13 attempt 1 started.

- 2026-12-09T16:11:20.749984+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s13: 54 files.

- 2026-12-09T16:11:42.800251+00:00 — TRAIN finished P5-PC-gtsrb-plain-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:11:44.680113+00:00 — Launching TRAIN P5-PC-c10-plain-s14 attempt=1 GPU=2.

- 2026-12-09T16:11:51.179989+00:00 — P5 upload P5-PC-gtsrb-plain-s13 attempt 1 started.

- 2026-12-09T16:12:06.630740+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:12:08.178028+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s14 attempt=1 GPU=2.

- 2026-12-09T16:12:18.300098+00:00 — TRAIN finished P5-PC-c100-plain-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:12:19.501570+00:00 — Launching TRAIN P5-PC-c100-plain-s14 attempt=1 GPU=1.

- 2026-12-09T16:12:22.408966+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s13: 54 files.

- 2026-12-09T16:12:53.291276+00:00 — P5 upload P5-PC-c100-plain-s13 attempt 1 started.

- 2026-12-09T16:13:26.874003+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s13: 54 files.

- 2026-12-09T16:13:27.017531+00:00 — P5 upload P5-PC-c100-plain-vgg-s13 attempt 1 started.

- 2026-12-09T16:13:59.191809+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s13: 54 files.

- 2026-12-09T16:14:28.624923+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:14:29.734202+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s13 attempt 1 started.

- 2026-12-09T16:14:30.491470+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s14 attempt=1 GPU=1.

- 2026-12-09T16:14:53.723593+00:00 — TRAIN finished P5-PC-c10-plain-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:14:56.572749+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s14 attempt=1 GPU=0.

- 2026-12-09T16:15:00.963062+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s13: 54 files.

- 2026-12-09T16:15:31.479661+00:00 — P5 upload P5-PC-c10-plain-s13 attempt 1 started.

- 2026-12-09T16:16:02.360976+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s13: 54 files.

- 2026-12-09T16:18:55.034590+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:18:56.478969+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s14 attempt=1 GPU=2.

- 2026-12-09T16:19:03.439794+00:00 — P5 upload P5-PC-c10-plain-vgg-s14 attempt 1 started.

- 2026-12-09T16:19:19.006182+00:00 — TRAIN finished P5-PC-c10-plain-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:19:20.847040+00:00 — Launching TRAIN P5-PC-c10-plain-s15 attempt=1 GPU=2.

- 2026-12-09T16:19:35.623486+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s14: 54 files.

- 2026-12-09T16:20:06.337379+00:00 — P5 upload P5-PC-c10-plain-s14 attempt 1 started.

- 2026-12-09T16:20:06.753670+00:00 — TRAIN finished P5-PC-c100-plain-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:20:09.127701+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s15 attempt=1 GPU=1.

- 2026-12-09T16:20:31.835856+00:00 — TRAIN finished P5-PC-gtsrb-plain-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:20:33.345679+00:00 — Launching TRAIN P5-PC-c100-plain-s15 attempt=1 GPU=0.

- 2026-12-09T16:20:40.084774+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s14: 54 files.

- 2026-12-09T16:20:40.192859+00:00 — P5 upload P5-PC-c100-plain-s14 attempt 1 started.

- 2026-12-09T16:20:43.465162+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:20:45.853491+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s15 attempt=1 GPU=1.

- 2026-12-09T16:21:14.090391+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s14: 54 files.

- 2026-12-09T16:21:44.985149+00:00 — P5 upload P5-PC-c100-plain-vgg-s14 attempt 1 started.

- 2026-12-09T16:22:16.473606+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s14: 54 files.

- 2026-12-09T16:22:16.616108+00:00 — P5 upload P5-PC-gtsrb-plain-s14 attempt 1 started.

- 2026-12-09T16:22:20.546003+00:00 — Progress at 2026-12-09T16:19:01Z: P5 PC79/600 VALID, all first attempt; 78 remotely verified at snapshot, last pending model verified at16:19:35Z. P5 five + P4 three live workers. P4 has266 new VALID all verified,296/347 terminal,48 waiting. Offline forecast from observed P5 per-cell3.7–8.1 minute medians suggests9–11h remaining (Dec10 10–13 KST); conservatively shifted P4 forecast centers Dec13 evening, broader Dec13–14. P4 budget pause is active from first P5 GPU at2026-12-09T13:13:41Z. No execution settings changed. See STATUS_ETA_20261210.md.

- 2026-12-09T16:22:44.995996+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:22:46.799070+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s15 attempt=1 GPU=2.

- 2026-12-09T16:22:48.758547+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s14: 54 files.

- 2026-12-09T16:23:19.308748+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s14 attempt 1 started.

- 2026-12-09T16:23:52.409785+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s14: 54 files.

- 2026-12-09T16:25:53.192254+00:00 — P5 upload P5-PC-c10-plain-vgg-s15 attempt 1 started.

- 2026-12-09T16:26:00.353941+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:26:01.859373+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s15 attempt=1 GPU=1.

- 2026-12-09T16:26:27.962645+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s15: 54 files.

- 2026-12-09T16:26:35.734650+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:26:37.362634+00:00 — Launching TRAIN P5-PC-c10-plain-s16 attempt=1 GPU=1.

- 2026-12-09T16:26:49.442558+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s16 attempt=1 GPU=3.

- 2026-12-09T16:26:58.479013+00:00 — P5 upload P5-PC-c100-plain-vgg-s15 attempt 1 started.

- 2026-12-09T16:27:12.207923+00:00 — TRAIN finished P5-PC-c10-plain-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:27:14.036834+00:00 — Launching TRAIN P5-PC-c100-plain-s16 attempt=1 GPU=2.

- 2026-12-09T16:27:30.365471+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s15: 54 files.

- 2026-12-09T16:27:47.901697+00:00 — TRAIN finished P5-PC-gtsrb-plain-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:27:49.598882+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s16 attempt=1 GPU=2.

- 2026-12-09T16:28:01.184006+00:00 — P5 upload P5-PC-c10-plain-s15 attempt 1 started.

- 2026-12-09T16:28:31.511701+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s15: 54 files.

- 2026-12-09T16:28:31.641376+00:00 — P5 upload P5-PC-gtsrb-plain-s15 attempt 1 started.

- 2026-12-09T16:29:03.278259+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s15: 54 files.

- 2026-12-09T16:29:33.823516+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s15 attempt 1 started.

- 2026-12-09T16:29:39.762837+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:29:41.900085+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s16 attempt=1 GPU=1.

- 2026-12-09T16:30:05.663966+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s15: 54 files.

- 2026-12-09T16:31:41.299119+00:00 — TRAIN finished P5-PC-c100-plain-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:31:43.269679+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s16 attempt=1 GPU=0.

- 2026-12-09T16:32:06.433195+00:00 — P5 upload P5-PC-c100-plain-s15 attempt 1 started.

- 2026-12-09T16:32:37.760450+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s15: 54 files.

- 2026-12-09T16:34:30.643568+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:34:30.647526+00:00 — TRAIN finished P5-PC-c10-plain-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:34:32.938725+00:00 — Launching TRAIN P5-PC-c10-plain-s17 attempt=1 GPU=1.

- 2026-12-09T16:34:32.975290+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s17 attempt=1 GPU=2.

- 2026-12-09T16:34:38.762099+00:00 — P5 upload P5-PC-c10-plain-s16 attempt 1 started.

- 2026-12-09T16:34:43.093024+00:00 — TRAIN finished P5-PC-gtsrb-plain-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:34:45.341727+00:00 — Launching TRAIN P5-PC-c100-plain-s17 attempt=1 GPU=1.

- 2026-12-09T16:34:55.483086+00:00 — TRAIN finished P5-PC-c100-plain-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:34:57.588205+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s17 attempt=1 GPU=2.

- 2026-12-09T16:35:11.004391+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s16: 54 files.

- 2026-12-09T16:35:11.130081+00:00 — P5 upload P5-PC-c100-plain-vgg-s16 attempt 1 started.

- 2026-12-09T16:35:20.616339+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:35:22.420913+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s17 attempt=1 GPU=3.

- 2026-12-09T16:35:42.122498+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s16: 54 files.

- 2026-12-09T16:36:13.239089+00:00 — P5 upload P5-PC-c10-plain-vgg-s16 attempt 1 started.

- 2026-12-09T16:36:43.636529+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s16: 54 files.

- 2026-12-09T16:36:43.745493+00:00 — P5 upload P5-PC-c100-plain-s16 attempt 1 started.

- 2026-12-09T16:36:44.577310+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:36:47.285918+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s17 attempt=1 GPU=0.

- 2026-12-09T16:37:13.836138+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s16: 54 files.

- 2026-12-09T16:37:13.938768+00:00 — P5 upload P5-PC-gtsrb-plain-s16 attempt 1 started.

- 2026-12-09T16:37:45.469409+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s16: 54 files.

- 2026-12-09T16:38:15.998711+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s16 attempt 1 started.

- 2026-12-09T16:40:23.431371+00:00 — P5 upload failed P5-PC-gtsrb-plain-vgg-s16: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T16:40:48.986800+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:40:50.184090+00:00 — Launching TRAIN P5-PC-c10-plain-s18 attempt=1 GPU=2.

- 2026-12-09T16:40:53.964140+00:00 — P5 upload P5-PC-c10-plain-vgg-s17 attempt 1 started.

- 2026-12-09T16:41:12.209320+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:41:12.216959+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:41:13.509948+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s18 attempt=1 GPU=0.

- 2026-12-09T16:41:13.547422+00:00 — Launching TRAIN P5-PC-c100-plain-s18 attempt=1 GPU=2.

- 2026-12-09T16:41:25.112427+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s17: 54 files.

- 2026-12-09T16:41:34.928470+00:00 — TRAIN finished P5-PC-gtsrb-plain-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:41:37.806322+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s18 attempt=1 GPU=3.

- 2026-12-09T16:41:56.411303+00:00 — P5 upload P5-PC-c100-plain-vgg-s17 attempt 1 started.

- 2026-12-09T16:42:28.203104+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s17: 54 files.

- 2026-12-09T16:42:28.327671+00:00 — P5 upload P5-PC-gtsrb-plain-s17 attempt 1 started.

- 2026-12-09T16:43:15.303589+00:00 — TRAIN finished P5-PC-c10-plain-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:43:17.797720+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s18 attempt=1 GPU=1.

- 2026-12-09T16:43:27.935311+00:00 — TRAIN finished P5-PC-c100-plain-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:43:29.517144+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s18 attempt=1 GPU=1.

- 2026-12-09T16:43:32.188334+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s17: 54 files.

- 2026-12-09T16:43:32.322258+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s17 attempt 1 started.

- 2026-12-09T16:44:05.059733+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s17: 54 files.

- 2026-12-09T16:44:35.943240+00:00 — P5 upload P5-PC-c10-plain-s17 attempt 1 started.

- 2026-12-09T16:45:06.580096+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s17: 54 files.

- 2026-12-09T16:45:06.708052+00:00 — P5 upload P5-PC-c100-plain-s17 attempt 1 started.

- 2026-12-09T16:45:46.948561+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s17: 54 files.

- 2026-12-09T16:47:08.662605+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:47:10.811989+00:00 — Launching TRAIN P5-PC-c10-plain-s19 attempt=1 GPU=1.

- 2026-12-09T16:47:17.724378+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s18 attempt 1 started.

- 2026-12-09T16:47:48.708867+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s18: 54 files.

- 2026-12-09T16:47:58.107896+00:00 — TRAIN finished P5-PC-gtsrb-plain-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:48:00.769809+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s19 attempt=1 GPU=1.

- 2026-12-09T16:48:19.233698+00:00 — P5 upload P5-PC-gtsrb-plain-s18 attempt 1 started.

- 2026-12-09T16:48:48.707116+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s18: 54 files.

- 2026-12-09T16:49:34.525585+00:00 — TRAIN finished P5-PC-c10-plain-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:49:37.192995+00:00 — Launching TRAIN P5-PC-c100-plain-s19 attempt=1 GPU=2.

- 2026-12-09T16:49:47.320596+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:49:47.328774+00:00 — TRAIN finished P5-PC-c100-plain-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:49:49.190732+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s19 attempt=1 GPU=0.

- 2026-12-09T16:49:49.226171+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s19 attempt=1 GPU=2.

- 2026-12-09T16:49:49.911440+00:00 — P5 upload P5-PC-c10-plain-s18 attempt 1 started.

- 2026-12-09T16:50:23.214324+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:50:24.372848+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s19 attempt=1 GPU=3.

- 2026-12-09T16:51:17.469843+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s18: 54 files.

- 2026-12-09T16:51:17.598483+00:00 — P5 upload P5-PC-c10-plain-vgg-s18 attempt 1 started.

- 2026-12-09T16:51:48.177116+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s18: 54 files.

- 2026-12-09T16:51:48.278175+00:00 — P5 upload P5-PC-c100-plain-s18 attempt 1 started.

- 2026-12-09T16:52:18.195839+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s18: 54 files.

- 2026-12-09T16:52:48.842731+00:00 — P5 upload P5-PC-c100-plain-vgg-s18 attempt 1 started.

- 2026-12-09T16:54:49.417733+00:00 — TRAIN finished P5-PC-c10-plain-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:54:49.419828+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:54:51.627574+00:00 — Launching TRAIN P5-PC-c10-plain-s20 attempt=1 GPU=1.

- 2026-12-09T16:54:51.667533+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s20 attempt=1 GPU=1.

- 2026-12-09T16:54:59.972673+00:00 — P5 upload failed P5-PC-c100-plain-vgg-s18: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T16:55:01.813128+00:00 — TRAIN finished P5-PC-gtsrb-plain-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:55:03.210760+00:00 — Launching TRAIN P5-PC-c100-plain-s20 attempt=1 GPU=2.

- 2026-12-09T16:55:31.071596+00:00 — P5 upload P5-PC-c10-plain-s19 attempt 1 started.

- 2026-12-09T16:55:37.419645+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:55:39.736573+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s20 attempt=1 GPU=3.

- 2026-12-09T16:56:01.372269+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s19: 54 files.

- 2026-12-09T16:56:01.496028+00:00 — P5 upload P5-PC-c10-plain-vgg-s19 attempt 1 started.

- 2026-12-09T16:56:31.333026+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s19: 54 files.

- 2026-12-09T16:56:31.437943+00:00 — P5 upload P5-PC-gtsrb-plain-s19 attempt 1 started.

- 2026-12-09T16:57:01.931355+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s19: 54 files.

- 2026-12-09T16:57:32.750008+00:00 — P5 upload P5-PC-c100-plain-s19 attempt 1 started.

- 2026-12-09T16:57:38.881144+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:57:38.886165+00:00 — TRAIN finished P5-PC-c100-plain-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:57:40.714175+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s20 attempt=1 GPU=0.

- 2026-12-09T16:57:40.757654+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s20 attempt=1 GPU=2.

- 2026-12-09T16:58:05.401364+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s19: 54 files.

- 2026-12-09T16:58:05.530160+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s19 attempt 1 started.

- 2026-12-09T16:58:37.225294+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s19: 54 files.

- 2026-12-09T16:59:07.843302+00:00 — P5 upload P5-PC-c100-plain-vgg-s19 attempt 1 started.

- 2026-12-09T16:59:41.443635+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s19: 54 files.

- 2026-12-09T17:01:21.917975+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:01:21.926531+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:01:23.710502+00:00 — Launching TRAIN P5-PC-c10-plain-s21 attempt=1 GPU=1.

- 2026-12-09T17:01:23.751110+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s21 attempt=1 GPU=2.

- 2026-12-09T17:01:42.668100+00:00 — P5 upload P5-PC-c10-plain-vgg-s20 attempt 1 started.

- 2026-12-09T17:02:16.612919+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s20: 54 files.

- 2026-12-09T17:02:16.755555+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s20 attempt 1 started.

- 2026-12-09T17:02:45.036349+00:00 — TRAIN finished P5-PC-c10-plain-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:02:45.049184+00:00 — TRAIN finished P5-PC-c100-plain-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:02:47.241157+00:00 — Launching TRAIN P5-PC-c100-plain-s21 attempt=1 GPU=1.

- 2026-12-09T17:02:47.271612+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s21 attempt=1 GPU=2.

- 2026-12-09T17:02:48.187138+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s20: 54 files.

- 2026-12-09T17:03:18.955521+00:00 — P5 upload P5-PC-c10-plain-s20 attempt 1 started.

- 2026-12-09T17:03:22.739916+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:03:25.439097+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s21 attempt=1 GPU=3.

- 2026-12-09T17:03:50.802534+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s20: 54 files.

- 2026-12-09T17:03:50.905100+00:00 — P5 upload P5-PC-c100-plain-s20 attempt 1 started.

- 2026-12-09T17:04:10.174427+00:00 — TRAIN finished P5-PC-gtsrb-plain-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:04:12.998261+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s21 attempt=1 GPU=0.

- 2026-12-09T17:04:22.294171+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s20: 54 files.

- 2026-12-09T17:04:53.105827+00:00 — P5 upload P5-PC-c100-plain-vgg-s20 attempt 1 started.

- 2026-12-09T17:05:23.901894+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s20: 54 files.

- 2026-12-09T17:05:24.010542+00:00 — P5 upload P5-PC-gtsrb-plain-s20 attempt 1 started.

- 2026-12-09T17:05:54.657984+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s20: 54 files.

- 2026-12-09T17:07:25.312545+00:00 — P5 upload P5-PC-c10-plain-vgg-s21 attempt 1 started.

- 2026-12-09T17:07:28.262765+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:07:30.985402+00:00 — Launching TRAIN P5-PC-c10-plain-s22 attempt=1 GPU=2.

- 2026-12-09T17:07:57.455209+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s21: 54 files.

- 2026-12-09T17:08:55.075908+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:08:57.316239+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s22 attempt=1 GPU=2.

- 2026-12-09T17:08:58.129120+00:00 — P5 upload P5-PC-c100-plain-vgg-s21 attempt 1 started.

- 2026-12-09T17:09:19.188592+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:09:21.902566+00:00 — Launching TRAIN P5-PC-c100-plain-s22 attempt=1 GPU=0.

- 2026-12-09T17:09:30.173427+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s21: 54 files.

- 2026-12-09T17:09:57.952847+00:00 — TRAIN finished P5-PC-c10-plain-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:10:00.807661+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s22 attempt=1 GPU=1.

- 2026-12-09T17:10:00.977288+00:00 — P5 upload P5-PC-c10-plain-s21 attempt 1 started.

- 2026-12-09T17:10:10.946951+00:00 — TRAIN finished P5-PC-gtsrb-plain-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:10:13.827175+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s22 attempt=1 GPU=3.

- 2026-12-09T17:10:33.466783+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s21: 54 files.

- 2026-12-09T17:10:33.600726+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s21 attempt 1 started.

- 2026-12-09T17:11:05.347001+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s21: 54 files.

- 2026-12-09T17:11:15.025048+00:00 — TRAIN finished P5-PC-c100-plain-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:11:17.610390+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s22 attempt=1 GPU=1.

- 2026-12-09T17:11:36.229663+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s16 attempt 2 started.

- 2026-12-09T17:11:54.786626+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s16: 54 files.

- 2026-12-09T17:11:54.918460+00:00 — P5 upload P5-PC-c100-plain-s21 attempt 1 started.

- 2026-12-09T17:12:25.747244+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s21: 54 files.

- 2026-12-09T17:12:25.858507+00:00 — P5 upload P5-PC-gtsrb-plain-s21 attempt 1 started.

- 2026-12-09T17:12:57.149514+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s21: 54 files.

- 2026-12-09T17:15:09.735528+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:15:09.744791+00:00 — TRAIN finished P5-PC-c10-plain-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:15:11.014527+00:00 — Launching TRAIN P5-PC-c10-plain-s23 attempt=1 GPU=1.

- 2026-12-09T17:15:11.054117+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s23 attempt=1 GPU=2.

- 2026-12-09T17:15:21.207278+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:15:23.612568+00:00 — Launching TRAIN P5-PC-c100-plain-s23 attempt=1 GPU=2.

- 2026-12-09T17:15:28.695673+00:00 — P5 upload P5-PC-c10-plain-s22 attempt 1 started.

- 2026-12-09T17:15:46.121387+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:15:47.898024+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s23 attempt=1 GPU=1.

- 2026-12-09T17:16:01.084102+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s22: 54 files.

- 2026-12-09T17:16:01.207314+00:00 — P5 upload P5-PC-c10-plain-vgg-s22 attempt 1 started.

- 2026-12-09T17:16:33.385363+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s22: 54 files.

- 2026-12-09T17:16:33.525114+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s22 attempt 1 started.

- 2026-12-09T17:17:05.055818+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s22: 54 files.

- 2026-12-09T17:17:12.479179+00:00 — TRAIN finished P5-PC-gtsrb-plain-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:17:13.930159+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s23 attempt=1 GPU=3.

- 2026-12-09T17:17:36.017889+00:00 — P5 upload P5-PC-c100-plain-vgg-s22 attempt 1 started.

- 2026-12-09T17:18:14.561422+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s22: 54 files.

- 2026-12-09T17:18:14.677476+00:00 — P5 upload P5-PC-gtsrb-plain-s22 attempt 1 started.

- 2026-12-09T17:18:45.813305+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s22: 54 files.

- 2026-12-09T17:19:13.768375+00:00 — TRAIN finished P5-PC-c100-plain-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:19:16.287292+00:00 — P5 upload P5-PC-c100-plain-s22 attempt 1 started.

- 2026-12-09T17:19:16.439123+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s23 attempt=1 GPU=0.

- 2026-12-09T17:19:54.446748+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s22: 54 files.

- 2026-12-09T17:21:33.075328+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:21:34.940557+00:00 — Launching TRAIN P5-PC-c10-plain-s24 attempt=1 GPU=2.

- 2026-12-09T17:21:55.268546+00:00 — P5 upload P5-PC-c10-plain-vgg-s23 attempt 1 started.

- 2026-12-09T17:22:28.314301+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s23: 54 files.

- 2026-12-09T17:22:36.955199+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:22:39.503401+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s24 attempt=1 GPU=1.

- 2026-12-09T17:22:49.647649+00:00 — TRAIN finished P5-PC-c10-plain-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:22:50.887220+00:00 — Launching TRAIN P5-PC-c100-plain-s24 attempt=1 GPU=1.

- 2026-12-09T17:22:59.400803+00:00 — P5 upload P5-PC-c10-plain-s23 attempt 1 started.

- 2026-12-09T17:23:01.048029+00:00 — TRAIN finished P5-PC-gtsrb-plain-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:23:03.379976+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s24 attempt=1 GPU=3.

- 2026-12-09T17:23:25.959498+00:00 — TRAIN finished P5-PC-c100-plain-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:23:27.885192+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s24 attempt=1 GPU=2.

- 2026-12-09T17:23:45.042866+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s23: 54 files.

- 2026-12-09T17:23:45.173376+00:00 — P5 upload P5-PC-c100-plain-vgg-s23 attempt 1 started.

- 2026-12-09T17:24:16.634562+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s23: 54 files.

- 2026-12-09T17:24:16.746046+00:00 — P5 upload P5-PC-gtsrb-plain-s23 attempt 1 started.

- 2026-12-09T17:24:41.554622+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:24:43.213994+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s24 attempt=1 GPU=0.

- 2026-12-09T17:24:53.793679+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s23: 54 files.

- 2026-12-09T17:25:24.716190+00:00 — P5 upload P5-PC-c100-plain-vgg-s18 attempt 2 started.

- 2026-12-09T17:25:45.078351+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s18: 54 files.

- 2026-12-09T17:25:45.192792+00:00 — P5 upload P5-PC-c100-plain-s23 attempt 1 started.

- 2026-12-09T17:26:15.230699+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s23: 54 files.

- 2026-12-09T17:26:15.362598+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s23 attempt 1 started.

- 2026-12-09T17:26:46.605297+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s23: 54 files.

- 2026-12-09T17:28:39.790581+00:00 — TRAIN finished P5-PC-gtsrb-plain-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:28:42.178643+00:00 — Launching TRAIN P5-PC-c10-plain-s25 attempt=1 GPU=2.

- 2026-12-09T17:28:47.343043+00:00 — P5 upload P5-PC-gtsrb-plain-s24 attempt 1 started.

- 2026-12-09T17:29:04.330563+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:29:06.015223+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s25 attempt=1 GPU=1.

- 2026-12-09T17:29:16.673536+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s24: 54 files.

- 2026-12-09T17:29:27.544525+00:00 — TRAIN finished P5-PC-c10-plain-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:29:29.003742+00:00 — Launching TRAIN P5-PC-c100-plain-s25 attempt=1 GPU=2.

- 2026-12-09T17:29:47.598264+00:00 — P5 upload P5-PC-c10-plain-s24 attempt 1 started.

- 2026-12-09T17:29:51.968619+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:29:54.863447+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s25 attempt=1 GPU=0.

- 2026-12-09T17:30:18.345421+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s24: 54 files.

- 2026-12-09T17:30:18.476128+00:00 — P5 upload P5-PC-c10-plain-vgg-s24 attempt 1 started.

- 2026-12-09T17:30:30.163070+00:00 — TRAIN finished P5-PC-c100-plain-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:30:32.586778+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s25 attempt=1 GPU=1.

- 2026-12-09T17:30:49.119465+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s24: 54 files.

- 2026-12-09T17:31:19.972930+00:00 — P5 upload P5-PC-c100-plain-s24 attempt 1 started.

- 2026-12-09T17:31:43.173434+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:31:46.543589+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s25 attempt=1 GPU=3.

- 2026-12-09T17:31:50.974541+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s24: 54 files.

- 2026-12-09T17:31:51.109209+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s24 attempt 1 started.

- 2026-12-09T17:32:21.507071+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s24: 54 files.

- 2026-12-09T17:32:52.055829+00:00 — P5 upload P5-PC-c100-plain-vgg-s24 attempt 1 started.

- 2026-12-09T17:33:22.294157+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s24: 54 files.

- 2026-12-09T17:35:15.777986+00:00 — TRAIN finished P5-PC-gtsrb-plain-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:35:17.251881+00:00 — Launching TRAIN P5-PC-c10-plain-s26 attempt=1 GPU=1.

- 2026-12-09T17:35:23.501986+00:00 — P5 upload P5-PC-c10-plain-vgg-s25 attempt 1 started.

- 2026-12-09T17:35:27.402098+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:35:30.041177+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s26 attempt=1 GPU=1.

- 2026-12-09T17:36:56.274121+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:36:58.094332+00:00 — Launching TRAIN P5-PC-c100-plain-s26 attempt=1 GPU=3.

- 2026-12-09T17:37:08.249106+00:00 — TRAIN finished P5-PC-c10-plain-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:37:11.197050+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s26 attempt=1 GPU=2.

- 2026-12-09T17:37:21.349033+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:37:23.992725+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s26 attempt=1 GPU=0.

- 2026-12-09T17:37:37.245109+00:00 — P5 upload failed P5-PC-c10-plain-vgg-s25: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T17:37:37.349988+00:00 — P5 upload P5-PC-gtsrb-plain-s25 attempt 1 started.

- 2026-12-09T17:37:47.976661+00:00 — TRAIN finished P5-PC-c100-plain-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:37:49.309101+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s26 attempt=1 GPU=2.

- 2026-12-09T17:38:07.949106+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s25: 54 files.

- 2026-12-09T17:38:39.647486+00:00 — P5 upload P5-PC-c10-plain-s25 attempt 1 started.

- 2026-12-09T17:39:10.194436+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s25: 54 files.

- 2026-12-09T17:39:10.313957+00:00 — P5 upload P5-PC-c100-plain-s25 attempt 1 started.

- 2026-12-09T17:39:40.204341+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s25: 54 files.

- 2026-12-09T17:39:40.344172+00:00 — P5 upload P5-PC-c100-plain-vgg-s25 attempt 1 started.

- 2026-12-09T17:40:10.574676+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s25: 54 files.

- 2026-12-09T17:40:10.719279+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s25 attempt 1 started.

- 2026-12-09T17:40:40.602682+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s25: 54 files.

- 2026-12-09T17:41:38.947301+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:41:41.152034+00:00 — Launching TRAIN P5-PC-c10-plain-s27 attempt=1 GPU=2.

- 2026-12-09T17:41:41.277293+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s26 attempt 1 started.

- 2026-12-09T17:42:12.576984+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s26: 54 files.

- 2026-12-09T17:42:17.009891+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:42:18.887351+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s27 attempt=1 GPU=1.

- 2026-12-09T17:42:43.340754+00:00 — P5 upload P5-PC-c10-plain-vgg-s26 attempt 1 started.

- 2026-12-09T17:43:05.742621+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:43:05.744572+00:00 — TRAIN finished P5-PC-c10-plain-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:43:07.904517+00:00 — Launching TRAIN P5-PC-c100-plain-s27 attempt=1 GPU=1.

- 2026-12-09T17:43:07.949941+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s27 attempt=1 GPU=2.

- 2026-12-09T17:43:13.392663+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s26: 54 files.

- 2026-12-09T17:43:44.186552+00:00 — P5 upload P5-PC-c10-plain-s26 attempt 1 started.

- 2026-12-09T17:44:13.901483+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s26: 54 files.

- 2026-12-09T17:44:14.029956+00:00 — P5 upload P5-PC-c100-plain-vgg-s26 attempt 1 started.

- 2026-12-09T17:44:18.399439+00:00 — TRAIN finished P5-PC-gtsrb-plain-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:44:21.410905+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s27 attempt=1 GPU=0.

- 2026-12-09T17:44:44.027052+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s26: 54 files.

- 2026-12-09T17:45:14.555454+00:00 — P5 upload P5-PC-gtsrb-plain-s26 attempt 1 started.

- 2026-12-09T17:45:44.744500+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s26: 54 files.

- 2026-12-09T17:47:27.839201+00:00 — TRAIN finished P5-PC-c100-plain-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:47:30.849426+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s27 attempt=1 GPU=3.

- 2026-12-09T17:47:45.533006+00:00 — P5 upload P5-PC-c100-plain-s26 attempt 1 started.

- 2026-12-09T17:48:17.772959+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s26: 54 files.

- 2026-12-09T17:48:31.998923+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:48:33.967576+00:00 — Launching TRAIN P5-PC-c10-plain-s28 attempt=1 GPU=1.

- 2026-12-09T17:48:48.352265+00:00 — P5 upload P5-PC-c10-plain-vgg-s27 attempt 1 started.

- 2026-12-09T17:49:19.097642+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s27: 54 files.

- 2026-12-09T17:49:33.543148+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:49:33.544842+00:00 — TRAIN finished P5-PC-c10-plain-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:49:35.565827+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s28 attempt=1 GPU=2.

- 2026-12-09T17:49:35.603001+00:00 — Launching TRAIN P5-PC-c100-plain-s28 attempt=1 GPU=2.

- 2026-12-09T17:49:49.914819+00:00 — P5 upload P5-PC-c10-plain-s27 attempt 1 started.

- 2026-12-09T17:50:19.201312+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s27: 54 files.

- 2026-12-09T17:50:19.330434+00:00 — P5 upload P5-PC-c100-plain-vgg-s27 attempt 1 started.

- 2026-12-09T17:50:58.765909+00:00 — TRAIN finished P5-PC-gtsrb-plain-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:51:01.850661+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s28 attempt=1 GPU=0.

- 2026-12-09T17:51:24.814296+00:00 — TRAIN finished P5-PC-c100-plain-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:51:26.990768+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s28 attempt=1 GPU=1.

- 2026-12-09T17:52:30.000101+00:00 — P5 upload failed P5-PC-c100-plain-vgg-s27: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T17:52:53.474006+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:52:55.291286+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s28 attempt=1 GPU=3.

- 2026-12-09T17:53:01.357184+00:00 — P5 upload P5-PC-c100-plain-s27 attempt 1 started.

- 2026-12-09T17:53:30.691163+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s27: 54 files.

- 2026-12-09T17:53:30.813285+00:00 — P5 upload P5-PC-gtsrb-plain-s27 attempt 1 started.

- 2026-12-09T17:53:59.848779+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s27: 54 files.

- 2026-12-09T17:54:00.015258+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s27 attempt 1 started.

- 2026-12-09T17:54:31.043512+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s27: 54 files.

- 2026-12-09T17:56:00.882147+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:56:01.841947+00:00 — P5 upload P5-PC-c10-plain-vgg-s28 attempt 1 started.

- 2026-12-09T17:56:02.424125+00:00 — Launching TRAIN P5-PC-c10-plain-s29 attempt=1 GPU=2.

- 2026-12-09T17:56:36.331789+00:00 — TRAIN finished P5-PC-gtsrb-plain-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:56:36.338625+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s28: 54 files.

- 2026-12-09T17:56:37.990349+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s29 attempt=1 GPU=1.

- 2026-12-09T17:56:48.160430+00:00 — TRAIN finished P5-PC-c10-plain-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:56:50.354519+00:00 — Launching TRAIN P5-PC-c100-plain-s29 attempt=1 GPU=1.

- 2026-12-09T17:57:07.103306+00:00 — P5 upload P5-PC-c10-plain-s28 attempt 1 started.

- 2026-12-09T17:57:37.438749+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s28: 54 files.

- 2026-12-09T17:57:37.551612+00:00 — P5 upload P5-PC-gtsrb-plain-s28 attempt 1 started.

- 2026-12-09T17:57:37.780789+00:00 — TRAIN finished P5-PC-c100-plain-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:57:39.338140+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s29 attempt=1 GPU=2.

- 2026-12-09T17:58:06.635106+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s28: 54 files.

- 2026-12-09T17:58:14.016771+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:58:16.860159+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s29 attempt=1 GPU=3.

- 2026-12-09T17:58:27.022817+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T17:58:29.273018+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s29 attempt=1 GPU=0.

- 2026-12-09T17:58:37.941403+00:00 — P5 upload P5-PC-c100-plain-s28 attempt 1 started.

- 2026-12-09T17:59:07.479553+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s28: 54 files.

- 2026-12-09T17:59:07.618216+00:00 — P5 upload P5-PC-c100-plain-vgg-s28 attempt 1 started.

- 2026-12-09T17:59:37.852143+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s28: 54 files.

- 2026-12-09T17:59:38.014411+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s28 attempt 1 started.

- 2026-12-09T18:00:08.359427+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s28: 54 files.

- 2026-12-09T18:03:09.417649+00:00 — P5 upload P5-PC-c10-plain-vgg-s29 attempt 1 started.

- 2026-12-09T18:03:13.094359+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:03:15.318598+00:00 — Launching TRAIN P5-PC-c10-plain-s30 attempt=1 GPU=1.

- 2026-12-09T18:03:38.406884+00:00 — TRAIN finished P5-PC-c10-plain-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:03:38.424267+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:03:40.373495+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s29: 54 files.

- 2026-12-09T18:03:41.217521+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s30 attempt=1 GPU=0.

- 2026-12-09T18:03:41.261875+00:00 — Launching TRAIN P5-PC-c100-plain-s30 attempt=1 GPU=2.

- 2026-12-09T18:04:11.764331+00:00 — P5 upload P5-PC-c10-plain-s29 attempt 1 started.

- 2026-12-09T18:04:17.133284+00:00 — TRAIN finished P5-PC-gtsrb-plain-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:04:17.137297+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:04:19.870619+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s30 attempt=1 GPU=2.

- 2026-12-09T18:04:19.910116+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s30 attempt=1 GPU=3.

- 2026-12-09T18:04:42.325671+00:00 — TRAIN finished P5-PC-c100-plain-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:04:42.664914+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s29: 54 files.

- 2026-12-09T18:04:42.793153+00:00 — P5 upload P5-PC-c100-plain-vgg-s29 attempt 1 started.

- 2026-12-09T18:04:45.252758+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s30 attempt=1 GPU=1.

- 2026-12-09T18:05:13.730187+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s29: 54 files.

- 2026-12-09T18:05:13.835916+00:00 — P5 upload P5-PC-gtsrb-plain-s29 attempt 1 started.

- 2026-12-09T18:05:43.669535+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s29: 54 files.

- 2026-12-09T18:05:43.806713+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s29 attempt 1 started.

- 2026-12-09T18:06:14.897938+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s29: 54 files.

- 2026-12-09T18:06:45.450696+00:00 — P5 upload P5-PC-c100-plain-s29 attempt 1 started.

- 2026-12-09T18:07:15.380774+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s29: 54 files.

- 2026-12-09T18:07:45.608773+00:00 — P5 upload P5-PC-c10-plain-vgg-s25 attempt 2 started.

- 2026-12-09T18:08:04.069627+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s25: 54 files.

- 2026-12-09T18:08:34.724608+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s30 attempt 1 started.

- 2026-12-09T18:08:42.077069+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:08:43.973564+00:00 — Launching TRAIN P5-PC-c10-plain-s31 attempt=1 GPU=1.

- 2026-12-09T18:09:05.416639+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s30: 54 files.

- 2026-12-09T18:11:01.037777+00:00 — TRAIN finished P5-PC-c10-plain-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:11:03.533188+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s31 attempt=1 GPU=1.

- 2026-12-09T18:11:06.804311+00:00 — P5 upload P5-PC-c10-plain-s30 attempt 1 started.

- 2026-12-09T18:11:13.692621+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:11:13.707640+00:00 — TRAIN finished P5-PC-gtsrb-plain-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:11:16.582390+00:00 — Launching TRAIN P5-PC-c100-plain-s31 attempt=1 GPU=2.

- 2026-12-09T18:11:16.624146+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s31 attempt=1 GPU=3.

- 2026-12-09T18:11:26.808344+00:00 — TRAIN finished P5-PC-c100-plain-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:11:28.834052+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s31 attempt=1 GPU=2.

- 2026-12-09T18:11:37.456452+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s30: 54 files.

- 2026-12-09T18:11:37.595277+00:00 — P5 upload P5-PC-c100-plain-vgg-s30 attempt 1 started.

- 2026-12-09T18:12:06.533381+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s30: 54 files.

- 2026-12-09T18:12:06.649488+00:00 — P5 upload P5-PC-gtsrb-plain-s30 attempt 1 started.

- 2026-12-09T18:12:14.879231+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:12:16.952113+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s31 attempt=1 GPU=0.

- 2026-12-09T18:12:35.592587+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s30: 54 files.

- 2026-12-09T18:13:06.518238+00:00 — P5 upload P5-PC-c10-plain-vgg-s30 attempt 1 started.

- 2026-12-09T18:15:07.289056+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s30: 54 files.

- 2026-12-09T18:15:07.426106+00:00 — P5 upload P5-PC-c100-plain-s30 attempt 1 started.

- 2026-12-09T18:15:37.563804+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s30: 54 files.

- 2026-12-09T18:16:29.102844+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:16:31.337763+00:00 — Launching TRAIN P5-PC-c10-plain-s32 attempt=1 GPU=0.

- 2026-12-09T18:16:38.815273+00:00 — P5 upload P5-PC-c10-plain-s31 attempt 1 started.

- 2026-12-09T18:16:41.509393+00:00 — TRAIN finished P5-PC-c10-plain-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:16:41.514277+00:00 — TRAIN finished P5-PC-gtsrb-plain-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:16:44.489879+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s32 attempt=1 GPU=1.

- 2026-12-09T18:16:44.529527+00:00 — Launching TRAIN P5-PC-c100-plain-s32 attempt=1 GPU=2.

- 2026-12-09T18:17:09.374516+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s31: 54 files.

- 2026-12-09T18:17:09.492588+00:00 — P5 upload P5-PC-gtsrb-plain-s31 attempt 1 started.

- 2026-12-09T18:17:18.657317+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:17:20.700367+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s32 attempt=1 GPU=1.

- 2026-12-09T18:17:38.836367+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s31: 54 files.

- 2026-12-09T18:17:38.978586+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s31 attempt 1 started.

- 2026-12-09T18:18:09.633726+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s31: 54 files.

- 2026-12-09T18:18:40.190185+00:00 — P5 upload P5-PC-c10-plain-vgg-s31 attempt 1 started.

- 2026-12-09T18:19:11.442513+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s31: 54 files.

- 2026-12-09T18:19:20.957902+00:00 — TRAIN finished P5-PC-c100-plain-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:19:22.475234+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s32 attempt=1 GPU=2.

- 2026-12-09T18:19:41.912516+00:00 — P5 upload P5-PC-c100-plain-s31 attempt 1 started.

- 2026-12-09T18:20:11.118542+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s31: 54 files.

- 2026-12-09T18:20:11.450964+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:20:15.179928+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s32 attempt=1 GPU=3.

- 2026-12-09T18:20:41.801491+00:00 — P5 upload P5-PC-c100-plain-vgg-s31 attempt 1 started.

- 2026-12-09T18:21:12.897976+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s31: 54 files.

- 2026-12-09T18:22:29.074145+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:22:30.946995+00:00 — Launching TRAIN P5-PC-c10-plain-s33 attempt=1 GPU=1.

- 2026-12-09T18:22:43.651620+00:00 — P5 upload P5-PC-c100-plain-vgg-s27 attempt 2 started.

- 2026-12-09T18:23:03.030142+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s27: 54 files.

- 2026-12-09T18:23:03.160943+00:00 — P5 upload P5-PC-c10-plain-vgg-s32 attempt 1 started.

- 2026-12-09T18:23:19.678296+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:23:21.350598+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s33 attempt=1 GPU=1.

- 2026-12-09T18:23:32.166834+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s32: 54 files.

- 2026-12-09T18:24:02.715185+00:00 — P5 upload P5-PC-c100-plain-vgg-s32 attempt 1 started.

- 2026-12-09T18:24:09.575221+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:24:11.736366+00:00 — Launching TRAIN P5-PC-c100-plain-s33 attempt=1 GPU=3.

- 2026-12-09T18:24:33.369472+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s32: 54 files.

- 2026-12-09T18:24:35.102882+00:00 — TRAIN finished P5-PC-c100-plain-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:24:35.118414+00:00 — TRAIN finished P5-PC-gtsrb-plain-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:24:37.741609+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s33 attempt=1 GPU=2.

- 2026-12-09T18:24:37.784200+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s33 attempt=1 GPU=2.

- 2026-12-09T18:25:04.601291+00:00 — P5 upload P5-PC-c100-plain-s32 attempt 1 started.

- 2026-12-09T18:25:35.040540+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s32: 54 files.

- 2026-12-09T18:25:35.180969+00:00 — P5 upload P5-PC-gtsrb-plain-s32 attempt 1 started.

- 2026-12-09T18:26:04.611078+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s32: 54 files.

- 2026-12-09T18:26:04.748177+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s32 attempt 1 started.

- 2026-12-09T18:26:34.275845+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s32: 54 files.

- 2026-12-09T18:27:30.678239+00:00 — TRAIN finished P5-PC-c10-plain-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:27:32.653852+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s33 attempt=1 GPU=0.

- 2026-12-09T18:27:34.939028+00:00 — P5 upload P5-PC-c10-plain-s32 attempt 1 started.

- 2026-12-09T18:28:09.130878+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s32: 54 files.

- 2026-12-09T18:29:33.711934+00:00 — TRAIN finished P5-PC-gtsrb-plain-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:29:35.470345+00:00 — Launching TRAIN P5-PC-c10-plain-s34 attempt=1 GPU=2.

- 2026-12-09T18:29:39.912085+00:00 — P5 upload P5-PC-gtsrb-plain-s33 attempt 1 started.

- 2026-12-09T18:29:57.379597+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:29:59.878656+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s34 attempt=1 GPU=1.

- 2026-12-09T18:30:09.307942+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s33: 54 files.

- 2026-12-09T18:30:10.054736+00:00 — TRAIN finished P5-PC-c10-plain-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:30:12.218925+00:00 — Launching TRAIN P5-PC-c100-plain-s34 attempt=1 GPU=1.

- 2026-12-09T18:30:40.608749+00:00 — P5 upload P5-PC-c10-plain-s33 attempt 1 started.

- 2026-12-09T18:30:45.956506+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:30:47.998652+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s34 attempt=1 GPU=2.

- 2026-12-09T18:31:15.449408+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s33: 54 files.

- 2026-12-09T18:31:15.605851+00:00 — P5 upload P5-PC-c10-plain-vgg-s33 attempt 1 started.

- 2026-12-09T18:32:17.759269+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s33: 54 files.

- 2026-12-09T18:32:17.891861+00:00 — P5 upload P5-PC-c100-plain-vgg-s33 attempt 1 started.

- 2026-12-09T18:32:42.276525+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:32:43.996174+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s34 attempt=1 GPU=0.

- 2026-12-09T18:32:48.430220+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s33: 54 files.

- 2026-12-09T18:33:19.012643+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s33 attempt 1 started.

- 2026-12-09T18:33:50.909937+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s33: 54 files.

- 2026-12-09T18:35:24.674493+00:00 — TRAIN finished P5-PC-c100-plain-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:35:27.883041+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s34 attempt=1 GPU=3.

- 2026-12-09T18:35:51.705005+00:00 — P5 upload P5-PC-c100-plain-s33 attempt 1 started.

- 2026-12-09T18:36:17.382848+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:36:19.932190+00:00 — Launching TRAIN P5-PC-c10-plain-s35 attempt=1 GPU=1.

- 2026-12-09T18:36:21.729001+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s33: 54 files.

- 2026-12-09T18:36:52.303578+00:00 — P5 upload P5-PC-c10-plain-vgg-s34 attempt 1 started.

- 2026-12-09T18:37:20.321931+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:37:20.332024+00:00 — TRAIN finished P5-PC-c10-plain-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:37:22.751661+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s34: 54 files.

- 2026-12-09T18:37:23.230228+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s35 attempt=1 GPU=2.

- 2026-12-09T18:37:23.274202+00:00 — Launching TRAIN P5-PC-c100-plain-s35 attempt=1 GPU=2.

- 2026-12-09T18:37:53.608943+00:00 — P5 upload P5-PC-c10-plain-s34 attempt 1 started.

- 2026-12-09T18:38:10.960729+00:00 — TRAIN finished P5-PC-c100-plain-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:38:10.965832+00:00 — TRAIN finished P5-PC-gtsrb-plain-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:38:12.556730+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s35 attempt=1 GPU=0.

- 2026-12-09T18:38:12.593466+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s35 attempt=1 GPU=1.

- 2026-12-09T18:38:23.258581+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s34: 54 files.

- 2026-12-09T18:38:23.384248+00:00 — P5 upload P5-PC-c100-plain-vgg-s34 attempt 1 started.

- 2026-12-09T18:38:52.936990+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s34: 54 files.

- 2026-12-09T18:39:23.661205+00:00 — P5 upload P5-PC-c100-plain-s34 attempt 1 started.

- 2026-12-09T18:39:53.928925+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s34: 54 files.

- 2026-12-09T18:39:54.042414+00:00 — P5 upload P5-PC-gtsrb-plain-s34 attempt 1 started.

- 2026-12-09T18:40:23.848977+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s34: 54 files.

- 2026-12-09T18:40:52.223036+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:40:54.413914+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s34 attempt 1 started.

- 2026-12-09T18:40:54.974430+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s35 attempt=1 GPU=3.

- 2026-12-09T18:41:26.312664+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s34: 54 files.

- 2026-12-09T18:43:11.470967+00:00 — TRAIN finished P5-PC-gtsrb-plain-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:43:13.177826+00:00 — Launching TRAIN P5-PC-c10-plain-s36 attempt=1 GPU=1.

- 2026-12-09T18:43:27.104086+00:00 — P5 upload P5-PC-gtsrb-plain-s35 attempt 1 started.

- 2026-12-09T18:43:55.660945+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s35: 54 files.

- 2026-12-09T18:44:01.020073+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:44:02.759084+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s36 attempt=1 GPU=2.

- 2026-12-09T18:44:25.509432+00:00 — TRAIN finished P5-PC-c10-plain-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:44:26.513444+00:00 — P5 upload P5-PC-c10-plain-s35 attempt 1 started.

- 2026-12-09T18:44:28.974347+00:00 — Launching TRAIN P5-PC-c100-plain-s36 attempt=1 GPU=1.

- 2026-12-09T18:45:00.321090+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s35: 54 files.

- 2026-12-09T18:45:00.462978+00:00 — P5 upload P5-PC-c10-plain-vgg-s35 attempt 1 started.

- 2026-12-09T18:45:03.029129+00:00 — TRAIN finished P5-PC-c100-plain-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:45:05.878723+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s36 attempt=1 GPU=2.

- 2026-12-09T18:45:16.077146+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:45:18.424663+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s36 attempt=1 GPU=3.

- 2026-12-09T18:46:44.844243+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:46:46.921411+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s36 attempt=1 GPU=0.

- 2026-12-09T18:47:09.867664+00:00 — P5 upload failed P5-PC-c10-plain-vgg-s35: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T18:47:41.027457+00:00 — P5 upload P5-PC-c100-plain-s35 attempt 1 started.

- 2026-12-09T18:48:10.485966+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s35: 54 files.

- 2026-12-09T18:48:10.623272+00:00 — P5 upload P5-PC-c100-plain-vgg-s35 attempt 1 started.

- 2026-12-09T18:48:39.473897+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s35: 54 files.

- 2026-12-09T18:48:39.603596+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s35 attempt 1 started.

- 2026-12-09T18:49:10.064597+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s35: 54 files.

- 2026-12-09T18:50:04.143850+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:50:06.400061+00:00 — Launching TRAIN P5-PC-c10-plain-s37 attempt=1 GPU=2.

- 2026-12-09T18:50:10.767478+00:00 — P5 upload P5-PC-c10-plain-vgg-s36 attempt 1 started.

- 2026-12-09T18:50:40.178280+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s36: 54 files.

- 2026-12-09T18:51:06.869687+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:51:09.211594+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s37 attempt=1 GPU=2.

- 2026-12-09T18:51:10.781170+00:00 — P5 upload P5-PC-c100-plain-vgg-s36 attempt 1 started.

- 2026-12-09T18:51:32.333150+00:00 — TRAIN finished P5-PC-c10-plain-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:51:33.924527+00:00 — Launching TRAIN P5-PC-c100-plain-s37 attempt=1 GPU=1.

- 2026-12-09T18:51:56.568310+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:51:56.581079+00:00 — TRAIN finished P5-PC-gtsrb-plain-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:51:58.714991+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s37 attempt=1 GPU=0.

- 2026-12-09T18:51:58.757915+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s37 attempt=1 GPU=3.

- 2026-12-09T18:52:49.208641+00:00 — TRAIN finished P5-PC-c100-plain-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:52:51.065040+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s37 attempt=1 GPU=1.

- 2026-12-09T18:53:21.098209+00:00 — P5 upload failed P5-PC-c100-plain-vgg-s36: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T18:53:52.563817+00:00 — P5 upload P5-PC-c10-plain-s36 attempt 1 started.

- 2026-12-09T18:54:21.868152+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s36: 54 files.

- 2026-12-09T18:54:21.986868+00:00 — P5 upload P5-PC-c100-plain-s36 attempt 1 started.

- 2026-12-09T18:54:52.454484+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s36: 54 files.

- 2026-12-09T18:54:52.597400+00:00 — P5 upload P5-PC-gtsrb-plain-s36 attempt 1 started.

- 2026-12-09T18:55:22.959157+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s36: 54 files.

- 2026-12-09T18:55:23.115242+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s36 attempt 1 started.

- 2026-12-09T18:55:52.973607+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s36: 54 files.

- 2026-12-09T18:56:35.514408+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:56:38.506591+00:00 — Launching TRAIN P5-PC-c10-plain-s38 attempt=1 GPU=1.

- 2026-12-09T18:56:53.603088+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s37 attempt 1 started.

- 2026-12-09T18:57:23.952072+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s37: 54 files.

- 2026-12-09T18:57:38.928388+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:57:41.464200+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s38 attempt=1 GPU=2.

- 2026-12-09T18:57:51.655388+00:00 — TRAIN finished P5-PC-c10-plain-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:57:54.749094+00:00 — P5 upload P5-PC-c10-plain-s37 attempt 1 started.

- 2026-12-09T18:57:54.771141+00:00 — Launching TRAIN P5-PC-c100-plain-s38 attempt=1 GPU=2.

- 2026-12-09T18:58:25.003359+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s37: 54 files.

- 2026-12-09T18:58:25.135676+00:00 — P5 upload P5-PC-c10-plain-vgg-s37 attempt 1 started.

- 2026-12-09T18:58:41.973915+00:00 — TRAIN finished P5-PC-gtsrb-plain-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:58:44.593433+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s38 attempt=1 GPU=3.

- 2026-12-09T18:58:55.293301+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s37: 54 files.

- 2026-12-09T18:59:07.441655+00:00 — TRAIN finished P5-PC-c100-plain-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:59:07.452714+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T18:59:09.959082+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s38 attempt=1 GPU=0.

- 2026-12-09T18:59:10.002147+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s38 attempt=1 GPU=1.

- 2026-12-09T18:59:26.677051+00:00 — P5 upload P5-PC-c100-plain-s37 attempt 1 started.

- 2026-12-09T18:59:57.514055+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s37: 54 files.

- 2026-12-09T18:59:57.665691+00:00 — P5 upload P5-PC-c100-plain-vgg-s37 attempt 1 started.

- 2026-12-09T19:00:27.243712+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s37: 54 files.

- 2026-12-09T19:00:27.398242+00:00 — P5 upload P5-PC-gtsrb-plain-s37 attempt 1 started.

- 2026-12-09T19:00:57.577202+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s37: 54 files.

- 2026-12-09T19:02:58.576634+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s38 attempt 1 started.

- 2026-12-09T19:03:02.287443+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:03:04.688580+00:00 — Launching TRAIN P5-PC-c10-plain-s39 attempt=1 GPU=1.

- 2026-12-09T19:03:28.970330+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s38: 54 files.

- 2026-12-09T19:04:07.951881+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:04:10.513582+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s39 attempt=1 GPU=2.

- 2026-12-09T19:04:29.961792+00:00 — P5 upload P5-PC-c10-plain-s38 attempt 1 started.

- 2026-12-09T19:04:33.445094+00:00 — TRAIN finished P5-PC-c10-plain-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:04:36.508109+00:00 — Launching TRAIN P5-PC-c100-plain-s39 attempt=1 GPU=1.

- 2026-12-09T19:05:00.259851+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s38: 54 files.

- 2026-12-09T19:05:00.397971+00:00 — P5 upload P5-PC-c10-plain-vgg-s38 attempt 1 started.

- 2026-12-09T19:05:30.508376+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s38: 54 files.

- 2026-12-09T19:05:36.787370+00:00 — TRAIN finished P5-PC-c100-plain-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:05:38.822774+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s39 attempt=1 GPU=2.

- 2026-12-09T19:05:49.027896+00:00 — TRAIN finished P5-PC-gtsrb-plain-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:05:51.497729+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s39 attempt=1 GPU=0.

- 2026-12-09T19:06:01.298918+00:00 — P5 upload P5-PC-c100-plain-s38 attempt 1 started.

- 2026-12-09T19:06:31.614729+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s38: 54 files.

- 2026-12-09T19:06:31.730347+00:00 — P5 upload P5-PC-gtsrb-plain-s38 attempt 1 started.

- 2026-12-09T19:06:52.869095+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:06:54.757344+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s39 attempt=1 GPU=3.

- 2026-12-09T19:07:14.966817+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s38: 54 files.

- 2026-12-09T19:07:45.524991+00:00 — P5 upload P5-PC-c100-plain-vgg-s38 attempt 1 started.

- 2026-12-09T19:08:15.218811+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s38: 54 files.

- 2026-12-09T19:10:13.023240+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:10:14.954156+00:00 — Launching TRAIN P5-PC-c10-plain-s40 attempt=1 GPU=2.

- 2026-12-09T19:10:16.144198+00:00 — P5 upload P5-PC-c10-plain-vgg-s39 attempt 1 started.

- 2026-12-09T19:10:46.911147+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s39: 54 files.

- 2026-12-09T19:11:40.473998+00:00 — TRAIN finished P5-PC-c10-plain-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:11:42.690953+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s40 attempt=1 GPU=1.

- 2026-12-09T19:11:47.872596+00:00 — P5 upload P5-PC-c10-plain-s39 attempt 1 started.

- 2026-12-09T19:11:52.882415+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:11:52.888718+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:11:54.977832+00:00 — Launching TRAIN P5-PC-c100-plain-s40 attempt=1 GPU=2.

- 2026-12-09T19:11:55.018458+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s40 attempt=1 GPU=3.

- 2026-12-09T19:12:31.644748+00:00 — TRAIN finished P5-PC-gtsrb-plain-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:12:31.753102+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s39: 54 files.

- 2026-12-09T19:12:31.894896+00:00 — P5 upload P5-PC-c100-plain-vgg-s39 attempt 1 started.

- 2026-12-09T19:12:33.557405+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s40 attempt=1 GPU=0.

- 2026-12-09T19:13:00.941417+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s39: 54 files.

- 2026-12-09T19:13:11.142170+00:00 — TRAIN finished P5-PC-c100-plain-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:13:14.523771+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s40 attempt=1 GPU=1.

- 2026-12-09T19:13:32.031647+00:00 — P5 upload P5-PC-c100-plain-s39 attempt 1 started.

- 2026-12-09T19:14:02.892220+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s39: 54 files.

- 2026-12-09T19:14:03.007964+00:00 — P5 upload P5-PC-gtsrb-plain-s39 attempt 1 started.

- 2026-12-09T19:14:32.155539+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s39: 54 files.

- 2026-12-09T19:14:32.287717+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s39 attempt 1 started.

- 2026-12-09T19:15:01.886030+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s39: 54 files.

- 2026-12-09T19:16:56.719719+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:16:59.983497+00:00 — Launching TRAIN P5-PC-c10-plain-s41 attempt=1 GPU=1.

- 2026-12-09T19:17:02.772879+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s40 attempt 1 started.

- 2026-12-09T19:17:22.499395+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:17:24.459613+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s41 attempt=1 GPU=1.

- 2026-12-09T19:17:34.479796+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s40: 54 files.

- 2026-12-09T19:17:59.405606+00:00 — TRAIN finished P5-PC-gtsrb-plain-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:18:01.895822+00:00 — Launching TRAIN P5-PC-c100-plain-s41 attempt=1 GPU=0.

- 2026-12-09T19:18:05.406078+00:00 — P5 upload P5-PC-c10-plain-vgg-s35 attempt 2 started.

- 2026-12-09T19:18:23.930638+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s35: 54 files.

- 2026-12-09T19:18:24.100031+00:00 — P5 upload P5-PC-c10-plain-vgg-s40 attempt 1 started.

- 2026-12-09T19:18:37.304833+00:00 — TRAIN finished P5-PC-c10-plain-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:18:39.680158+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s41 attempt=1 GPU=2.

- 2026-12-09T19:18:53.531592+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s40: 54 files.

- 2026-12-09T19:18:53.662530+00:00 — P5 upload P5-PC-gtsrb-plain-s40 attempt 1 started.

- 2026-12-09T19:19:23.095270+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s40: 54 files.

- 2026-12-09T19:19:53.676159+00:00 — P5 upload P5-PC-c10-plain-s40 attempt 1 started.

- 2026-12-09T19:20:06.366755+00:00 — TRAIN finished P5-PC-c100-plain-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:20:08.853228+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s41 attempt=1 GPU=2.

- 2026-12-09T19:20:23.050019+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s40: 54 files.

- 2026-12-09T19:20:44.279874+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:20:46.152524+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s41 attempt=1 GPU=3.

- 2026-12-09T19:20:53.947011+00:00 — P5 upload P5-PC-c100-plain-s40 attempt 1 started.

- 2026-12-09T19:21:22.831231+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s40: 54 files.

- 2026-12-09T19:21:22.960884+00:00 — P5 upload P5-PC-c100-plain-vgg-s40 attempt 1 started.

- 2026-12-09T19:21:52.749070+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s40: 54 files.

- 2026-12-09T19:23:23.213620+00:00 — P5 upload P5-PC-c100-plain-vgg-s36 attempt 2 started.

- 2026-12-09T19:23:42.133295+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s36: 54 files.

- 2026-12-09T19:24:12.706501+00:00 — P5 upload P5-PC-c10-plain-vgg-s41 attempt 1 started.

- 2026-12-09T19:24:14.813290+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:24:16.838340+00:00 — Launching TRAIN P5-PC-c10-plain-s42 attempt=1 GPU=1.

- 2026-12-09T19:24:27.043470+00:00 — TRAIN finished P5-PC-c10-plain-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:24:30.392451+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s42 attempt=1 GPU=1.

- 2026-12-09T19:24:42.009494+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s41: 54 files.

- 2026-12-09T19:24:53.288942+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:24:53.294990+00:00 — TRAIN finished P5-PC-gtsrb-plain-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:24:55.641278+00:00 — Launching TRAIN P5-PC-c100-plain-s42 attempt=1 GPU=2.

- 2026-12-09T19:24:55.686684+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s42 attempt=1 GPU=2.

- 2026-12-09T19:25:13.286927+00:00 — P5 upload P5-PC-c10-plain-s41 attempt 1 started.

- 2026-12-09T19:25:42.116971+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s41: 54 files.

- 2026-12-09T19:25:42.284363+00:00 — P5 upload P5-PC-c100-plain-vgg-s41 attempt 1 started.

- 2026-12-09T19:25:54.769374+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:25:57.285753+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s42 attempt=1 GPU=3.

- 2026-12-09T19:26:10.787415+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s41: 54 files.

- 2026-12-09T19:26:10.933119+00:00 — P5 upload P5-PC-gtsrb-plain-s41 attempt 1 started.

- 2026-12-09T19:26:39.275213+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s41: 54 files.

- 2026-12-09T19:27:10.010872+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s41 attempt 1 started.

- 2026-12-09T19:27:40.403608+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s41: 54 files.

- 2026-12-09T19:29:06.476061+00:00 — TRAIN finished P5-PC-c100-plain-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:29:08.435725+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s42 attempt=1 GPU=0.

- 2026-12-09T19:29:11.107440+00:00 — P5 upload P5-PC-c100-plain-s41 attempt 1 started.

- 2026-12-09T19:30:09.659692+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s41: 54 files.

- 2026-12-09T19:31:10.375358+00:00 — P5 upload P5-PC-c10-plain-vgg-s42 attempt 1 started.

- 2026-12-09T19:31:14.141111+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:31:16.026365+00:00 — Launching TRAIN P5-PC-c10-plain-s43 attempt=1 GPU=1.

- 2026-12-09T19:31:26.230170+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:31:28.747648+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s43 attempt=1 GPU=2.

- 2026-12-09T19:31:42.592512+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s42: 54 files.

- 2026-12-09T19:31:50.862792+00:00 — TRAIN finished P5-PC-c10-plain-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:31:50.875176+00:00 — TRAIN finished P5-PC-gtsrb-plain-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:31:53.989411+00:00 — Launching TRAIN P5-PC-c100-plain-s43 attempt=1 GPU=1.

- 2026-12-09T19:31:54.031521+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s43 attempt=1 GPU=3.

- 2026-12-09T19:32:13.787958+00:00 — P5 upload P5-PC-c10-plain-s42 attempt 1 started.

- 2026-12-09T19:32:42.328477+00:00 — TRAIN finished P5-PC-c100-plain-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:32:45.035438+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s43 attempt=1 GPU=2.

- 2026-12-09T19:32:47.816714+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s42: 54 files.

- 2026-12-09T19:32:47.970363+00:00 — P5 upload P5-PC-c100-plain-vgg-s42 attempt 1 started.

- 2026-12-09T19:33:22.844744+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s42: 54 files.

- 2026-12-09T19:33:22.983782+00:00 — P5 upload P5-PC-gtsrb-plain-s42 attempt 1 started.

- 2026-12-09T19:33:53.623875+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s42: 54 files.

- 2026-12-09T19:34:10.389643+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:34:14.384033+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s43 attempt=1 GPU=0.

- 2026-12-09T19:34:24.527926+00:00 — P5 upload P5-PC-c100-plain-s42 attempt 1 started.

- 2026-12-09T19:34:52.977361+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s42: 54 files.

- 2026-12-09T19:34:53.105826+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s42 attempt 1 started.

- 2026-12-09T19:35:21.743967+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s42: 54 files.

- 2026-12-09T19:37:34.429671+00:00 — TRAIN finished P5-PC-gtsrb-plain-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:37:36.801747+00:00 — Launching TRAIN P5-PC-c10-plain-s44 attempt=1 GPU=2.

- 2026-12-09T19:37:47.001660+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:37:50.021310+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s44 attempt=1 GPU=2.

- 2026-12-09T19:37:53.173027+00:00 — P5 upload P5-PC-c10-plain-vgg-s43 attempt 1 started.

- 2026-12-09T19:38:22.868291+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s43: 54 files.

- 2026-12-09T19:38:23.000653+00:00 — P5 upload P5-PC-gtsrb-plain-s43 attempt 1 started.

- 2026-12-09T19:38:25.794813+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:38:27.798053+00:00 — Launching TRAIN P5-PC-c100-plain-s44 attempt=1 GPU=0.

- 2026-12-09T19:38:51.952000+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s43: 54 files.

- 2026-12-09T19:39:22.539993+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s43 attempt 1 started.

- 2026-12-09T19:39:29.755409+00:00 — TRAIN finished P5-PC-c10-plain-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:39:32.417789+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s44 attempt=1 GPU=1.

- 2026-12-09T19:40:23.108366+00:00 — TRAIN finished P5-PC-c100-plain-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:40:25.003946+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s44 attempt=1 GPU=1.

- 2026-12-09T19:40:35.213950+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:40:37.699794+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s44 attempt=1 GPU=3.

- 2026-12-09T19:41:21.539119+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s43: 54 files.

- 2026-12-09T19:41:52.758912+00:00 — P5 upload P5-PC-c10-plain-s43 attempt 1 started.

- 2026-12-09T19:42:21.609473+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s43: 54 files.

- 2026-12-09T19:42:21.750749+00:00 — P5 upload P5-PC-c100-plain-s43 attempt 1 started.

- 2026-12-09T19:42:55.073878+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s43: 54 files.

- 2026-12-09T19:42:55.216084+00:00 — P5 upload P5-PC-c100-plain-vgg-s43 attempt 1 started.

- 2026-12-09T19:43:24.319803+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s43: 54 files.

- 2026-12-09T19:44:25.099714+00:00 — P5 upload P5-PC-c10-plain-vgg-s44 attempt 1 started.

- 2026-12-09T19:44:34.190677+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:44:38.177319+00:00 — Launching TRAIN P5-PC-c10-plain-s45 attempt=1 GPU=2.

- 2026-12-09T19:44:54.766652+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s44: 54 files.

- 2026-12-09T19:45:00.980698+00:00 — TRAIN finished P5-PC-c10-plain-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:45:04.246771+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s45 attempt=1 GPU=2.

- 2026-12-09T19:45:14.444840+00:00 — TRAIN finished P5-PC-gtsrb-plain-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:45:17.070737+00:00 — Launching TRAIN P5-PC-c100-plain-s45 attempt=1 GPU=1.

- 2026-12-09T19:45:25.489280+00:00 — P5 upload P5-PC-c10-plain-s44 attempt 1 started.

- 2026-12-09T19:45:40.686280+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:45:44.034844+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s45 attempt=1 GPU=1.

- 2026-12-09T19:45:54.254613+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:45:56.679214+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s45 attempt=1 GPU=3.

- 2026-12-09T19:45:57.888386+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s44: 54 files.

- 2026-12-09T19:45:57.999563+00:00 — P5 upload P5-PC-gtsrb-plain-s44 attempt 1 started.

- 2026-12-09T19:46:32.194595+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s44: 54 files.

- 2026-12-09T19:47:03.318420+00:00 — P5 upload P5-PC-c100-plain-vgg-s44 attempt 1 started.

- 2026-12-09T19:47:34.515883+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s44: 54 files.

- 2026-12-09T19:47:34.657122+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s44 attempt 1 started.

- 2026-12-09T19:48:03.040320+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s44: 54 files.

- 2026-12-09T19:49:33.811743+00:00 — P5 upload P5-PC-c100-plain-s44 attempt 1 started.

- 2026-12-09T19:49:45.266435+00:00 — TRAIN finished P5-PC-c100-plain-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:49:48.172855+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s45 attempt=1 GPU=0.

- 2026-12-09T19:50:08.020362+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s44: 54 files.

- 2026-12-09T19:51:39.107702+00:00 — P5 upload P5-PC-c10-plain-vgg-s45 attempt 1 started.

- 2026-12-09T19:51:39.148602+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:51:39.151870+00:00 — TRAIN finished P5-PC-gtsrb-plain-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:51:41.575057+00:00 — Launching TRAIN P5-PC-c10-plain-s46 attempt=1 GPU=2.

- 2026-12-09T19:51:41.614332+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s46 attempt=1 GPU=3.

- 2026-12-09T19:52:10.356665+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s45: 54 files.

- 2026-12-09T19:52:10.476469+00:00 — P5 upload P5-PC-gtsrb-plain-s45 attempt 1 started.

- 2026-12-09T19:52:18.155295+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:52:18.177207+00:00 — TRAIN finished P5-PC-c10-plain-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:52:20.679608+00:00 — Launching TRAIN P5-PC-c100-plain-s46 attempt=1 GPU=1.

- 2026-12-09T19:52:20.723868+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s46 attempt=1 GPU=2.

- 2026-12-09T19:52:43.141534+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s45: 54 files.

- 2026-12-09T19:52:57.438682+00:00 — TRAIN finished P5-PC-c100-plain-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:53:00.136043+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s46 attempt=1 GPU=1.

- 2026-12-09T19:53:14.477853+00:00 — P5 upload P5-PC-c10-plain-s45 attempt 1 started.

- 2026-12-09T19:53:47.822657+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s45: 54 files.

- 2026-12-09T19:53:47.957695+00:00 — P5 upload P5-PC-c100-plain-s45 attempt 1 started.

- 2026-12-09T19:54:19.446147+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s45: 54 files.

- 2026-12-09T19:54:19.597445+00:00 — P5 upload P5-PC-c100-plain-vgg-s45 attempt 1 started.

- 2026-12-09T19:54:36.487182+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:54:39.315725+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s46 attempt=1 GPU=0.

- 2026-12-09T19:54:48.986757+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s45: 54 files.

- 2026-12-09T19:55:19.687470+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s45 attempt 1 started.

- 2026-12-09T19:55:57.132442+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s45: 54 files.

- 2026-12-09T19:58:01.165024+00:00 — TRAIN finished P5-PC-gtsrb-plain-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:58:05.000931+00:00 — Launching TRAIN P5-PC-c10-plain-s47 attempt=1 GPU=1.

- 2026-12-09T19:58:28.150936+00:00 — P5 upload P5-PC-gtsrb-plain-s46 attempt 1 started.

- 2026-12-09T19:58:55.978720+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:58:58.693859+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s47 attempt=1 GPU=2.

- 2026-12-09T19:59:01.603089+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s46: 54 files.

- 2026-12-09T19:59:08.920522+00:00 — TRAIN finished P5-PC-c10-plain-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:59:08.923222+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T19:59:12.270687+00:00 — Launching TRAIN P5-PC-c100-plain-s47 attempt=1 GPU=0.

- 2026-12-09T19:59:12.315784+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s47 attempt=1 GPU=2.

- 2026-12-09T19:59:32.856058+00:00 — P5 upload P5-PC-c10-plain-s46 attempt 1 started.

- 2026-12-09T20:00:02.523871+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s46: 54 files.

- 2026-12-09T20:00:02.660556+00:00 — P5 upload P5-PC-c100-plain-vgg-s46 attempt 1 started.

- 2026-12-09T20:00:14.072040+00:00 — TRAIN finished P5-PC-c100-plain-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:00:16.513076+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s47 attempt=1 GPU=1.

- 2026-12-09T20:00:26.734316+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:00:28.638960+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s47 attempt=1 GPU=3.

- 2026-12-09T20:00:32.911868+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s46: 54 files.

- 2026-12-09T20:00:33.053694+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s46 attempt 1 started.

- 2026-12-09T20:01:02.407287+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s46: 54 files.

- 2026-12-09T20:01:33.256426+00:00 — P5 upload P5-PC-c10-plain-vgg-s46 attempt 1 started.

- 2026-12-09T20:02:03.257947+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s46: 54 files.

- 2026-12-09T20:02:03.373404+00:00 — P5 upload P5-PC-c100-plain-s46 attempt 1 started.

- 2026-12-09T20:02:32.209958+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s46: 54 files.

- 2026-12-09T20:05:03.285408+00:00 — P5 upload P5-PC-c10-plain-vgg-s47 attempt 1 started.

- 2026-12-09T20:05:08.628520+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:05:11.199320+00:00 — Launching TRAIN P5-PC-c10-plain-s48 attempt=1 GPU=2.

- 2026-12-09T20:05:21.428016+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:05:23.486677+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s48 attempt=1 GPU=2.

- 2026-12-09T20:05:33.593018+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s47: 54 files.

- 2026-12-09T20:05:33.713112+00:00 — TRAIN finished P5-PC-gtsrb-plain-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:05:36.653426+00:00 — Launching TRAIN P5-PC-c100-plain-s48 attempt=1 GPU=1.

- 2026-12-09T20:05:46.867199+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:05:49.304993+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s48 attempt=1 GPU=3.

- 2026-12-09T20:05:59.542051+00:00 — TRAIN finished P5-PC-c10-plain-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:06:01.855896+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s48 attempt=1 GPU=1.

- 2026-12-09T20:06:05.310530+00:00 — P5 upload P5-PC-c10-plain-s47 attempt 1 started.

- 2026-12-09T20:06:33.696575+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s47: 54 files.

- 2026-12-09T20:06:33.865022+00:00 — P5 upload P5-PC-c100-plain-vgg-s47 attempt 1 started.

- 2026-12-09T20:07:03.855794+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s47: 54 files.

- 2026-12-09T20:07:03.980616+00:00 — P5 upload P5-PC-gtsrb-plain-s47 attempt 1 started.

- 2026-12-09T20:07:32.665892+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s47: 54 files.

- 2026-12-09T20:07:32.815445+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s47 attempt 1 started.

- 2026-12-09T20:08:01.757707+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s47: 54 files.

- 2026-12-09T20:10:15.186073+00:00 — TRAIN finished P5-PC-c100-plain-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:10:18.048663+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s48 attempt=1 GPU=0.

- 2026-12-09T20:10:32.739396+00:00 — P5 upload P5-PC-c100-plain-s47 attempt 1 started.

- 2026-12-09T20:11:02.283025+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s47: 54 files.

- 2026-12-09T20:11:19.238571+00:00 — TRAIN finished P5-PC-gtsrb-plain-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:11:21.896352+00:00 — Launching TRAIN P5-PC-c10-plain-s49 attempt=1 GPU=1.

- 2026-12-09T20:11:32.846635+00:00 — P5 upload P5-PC-gtsrb-plain-s48 attempt 1 started.

- 2026-12-09T20:11:58.960924+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:12:01.464440+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s49 attempt=1 GPU=2.

- 2026-12-09T20:12:01.731006+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s48: 54 files.

- 2026-12-09T20:12:32.382331+00:00 — P5 upload P5-PC-c10-plain-vgg-s48 attempt 1 started.

- 2026-12-09T20:12:50.799671+00:00 — TRAIN finished P5-PC-c10-plain-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:12:52.914782+00:00 — Launching TRAIN P5-PC-c100-plain-s49 attempt=1 GPU=2.

- 2026-12-09T20:13:03.481585+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s48: 54 files.

- 2026-12-09T20:13:34.257511+00:00 — P5 upload P5-PC-c10-plain-s48 attempt 1 started.

- 2026-12-09T20:13:40.230649+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:13:40.248454+00:00 — TRAIN finished P5-PC-c100-plain-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:13:43.869455+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s49 attempt=1 GPU=1.

- 2026-12-09T20:13:43.915778+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s49 attempt=1 GPU=3.

- 2026-12-09T20:14:03.621204+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s48: 54 files.

- 2026-12-09T20:14:03.743465+00:00 — P5 upload P5-PC-c100-plain-s48 attempt 1 started.

- 2026-12-09T20:14:32.276565+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s48: 54 files.

- 2026-12-09T20:15:03.002891+00:00 — P5 upload P5-PC-c100-plain-vgg-s48 attempt 1 started.

- 2026-12-09T20:15:12.163872+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:15:14.701256+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s49 attempt=1 GPU=0.

- 2026-12-09T20:15:32.431202+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s48: 54 files.

- 2026-12-09T20:16:03.118342+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s48 attempt 1 started.

- 2026-12-09T20:16:32.761114+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s48: 54 files.

- 2026-12-09T20:18:13.511974+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:18:15.478444+00:00 — Launching TRAIN P5-PC-c10-plain-s50 attempt=1 GPU=2.

- 2026-12-09T20:18:33.737620+00:00 — P5 upload P5-PC-c10-plain-vgg-s49 attempt 1 started.

- 2026-12-09T20:19:16.605935+00:00 — TRAIN finished P5-PC-c10-plain-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:19:19.235466+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s50 attempt=1 GPU=1.

- 2026-12-09T20:19:23.726494+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s49: 54 files.

- 2026-12-09T20:19:54.601340+00:00 — P5 upload P5-PC-c10-plain-s49 attempt 1 started.

- 2026-12-09T20:19:55.119453+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:19:57.110335+00:00 — Launching TRAIN P5-PC-c100-plain-s50 attempt=1 GPU=0.

- 2026-12-09T20:20:07.324078+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:20:09.638502+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s50 attempt=1 GPU=1.

- 2026-12-09T20:20:19.884673+00:00 — TRAIN finished P5-PC-gtsrb-plain-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:20:23.129521+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s50 attempt=1 GPU=3.

- 2026-12-09T20:20:24.166999+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s49: 54 files.

- 2026-12-09T20:20:24.302726+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s49 attempt 1 started.

- 2026-12-09T20:20:46.449153+00:00 — TRAIN finished P5-PC-c100-plain-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:20:49.828120+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s50 attempt=1 GPU=2.

- 2026-12-09T20:20:52.650370+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s49: 54 files.

- 2026-12-09T20:21:23.731364+00:00 — P5 upload P5-PC-c100-plain-s49 attempt 1 started.

- 2026-12-09T20:21:52.080304+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s49: 54 files.

- 2026-12-09T20:21:52.217352+00:00 — P5 upload P5-PC-c100-plain-vgg-s49 attempt 1 started.

- 2026-12-09T20:22:21.211807+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s49: 54 files.

- 2026-12-09T20:22:21.325602+00:00 — P5 upload P5-PC-gtsrb-plain-s49 attempt 1 started.

- 2026-12-09T20:22:49.107867+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s49: 54 files.

- 2026-12-09T20:24:42.901561+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:24:45.337197+00:00 — Launching TRAIN P5-PC-c10-plain-s51 attempt=1 GPU=2.

- 2026-12-09T20:24:50.074128+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s50 attempt 1 started.

- 2026-12-09T20:25:08.359072+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:25:10.713932+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s51 attempt=1 GPU=1.

- 2026-12-09T20:25:22.044493+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s50: 54 files.

- 2026-12-09T20:25:52.987623+00:00 — P5 upload P5-PC-c10-plain-vgg-s50 attempt 1 started.

- 2026-12-09T20:25:59.463674+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:26:01.492693+00:00 — Launching TRAIN P5-PC-c100-plain-s51 attempt=1 GPU=1.

- 2026-12-09T20:26:11.745297+00:00 — TRAIN finished P5-PC-c10-plain-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:26:15.036612+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s51 attempt=1 GPU=2.

- 2026-12-09T20:26:21.690631+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s50: 54 files.

- 2026-12-09T20:26:21.828860+00:00 — P5 upload P5-PC-c100-plain-vgg-s50 attempt 1 started.

- 2026-12-09T20:26:49.755953+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s50: 54 files.

- 2026-12-09T20:27:03.309534+00:00 — TRAIN finished P5-PC-gtsrb-plain-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:27:05.487155+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s51 attempt=1 GPU=3.

- 2026-12-09T20:27:20.548578+00:00 — P5 upload P5-PC-c10-plain-s50 attempt 1 started.

- 2026-12-09T20:27:48.839482+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s50: 54 files.

- 2026-12-09T20:27:48.957090+00:00 — P5 upload P5-PC-gtsrb-plain-s50 attempt 1 started.

- 2026-12-09T20:28:17.891261+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s50: 54 files.

- 2026-12-09T20:30:58.501071+00:00 — TRAIN finished P5-PC-c100-plain-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:31:00.538112+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s51 attempt=1 GPU=0.

- 2026-12-09T20:31:19.020553+00:00 — P5 upload P5-PC-c100-plain-s50 attempt 1 started.

- 2026-12-09T20:31:36.188044+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:31:39.034172+00:00 — Launching TRAIN P5-PC-c10-plain-s52 attempt=1 GPU=1.

- 2026-12-09T20:31:47.915891+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s50: 54 files.

- 2026-12-09T20:32:18.507878+00:00 — P5 upload P5-PC-c10-plain-vgg-s51 attempt 1 started.

- 2026-12-09T20:32:41.926950+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:32:41.933600+00:00 — TRAIN finished P5-PC-c10-plain-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:32:44.380340+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s52 attempt=1 GPU=2.

- 2026-12-09T20:32:44.417682+00:00 — Launching TRAIN P5-PC-c100-plain-s52 attempt=1 GPU=2.

- 2026-12-09T20:32:48.071522+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s51: 54 files.

- 2026-12-09T20:33:06.768223+00:00 — TRAIN finished P5-PC-gtsrb-plain-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:33:10.120257+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s52 attempt=1 GPU=3.

- 2026-12-09T20:33:19.150380+00:00 — P5 upload P5-PC-c10-plain-s51 attempt 1 started.

- 2026-12-09T20:33:51.750644+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s51: 54 files.

- 2026-12-09T20:33:51.887154+00:00 — P5 upload P5-PC-c100-plain-vgg-s51 attempt 1 started.

- 2026-12-09T20:33:58.478344+00:00 — TRAIN finished P5-PC-c100-plain-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:34:01.777970+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s52 attempt=1 GPU=1.

- 2026-12-09T20:35:21.620748+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:35:25.496847+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s52 attempt=1 GPU=0.

- 2026-12-09T20:36:00.310655+00:00 — P5 upload failed P5-PC-c100-plain-vgg-s51: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T20:36:00.426529+00:00 — P5 upload P5-PC-gtsrb-plain-s51 attempt 1 started.

- 2026-12-09T20:36:30.024153+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s51: 54 files.

- 2026-12-09T20:37:00.945749+00:00 — P5 upload P5-PC-c100-plain-s51 attempt 1 started.

- 2026-12-09T20:37:31.207161+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s51: 54 files.

- 2026-12-09T20:37:31.375132+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s51 attempt 1 started.

- 2026-12-09T20:38:05.081724+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s51: 54 files.

- 2026-12-09T20:39:05.840200+00:00 — P5 upload P5-PC-c10-plain-vgg-s52 attempt 1 started.

- 2026-12-09T20:39:19.182819+00:00 — TRAIN finished P5-PC-gtsrb-plain-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:39:19.198758+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:39:21.503755+00:00 — Launching TRAIN P5-PC-c10-plain-s53 attempt=1 GPU=1.

- 2026-12-09T20:39:21.546970+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s53 attempt=1 GPU=2.

- 2026-12-09T20:39:31.770265+00:00 — TRAIN finished P5-PC-c10-plain-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:39:34.012587+00:00 — Launching TRAIN P5-PC-c100-plain-s53 attempt=1 GPU=1.

- 2026-12-09T20:39:34.540897+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s52: 54 files.

- 2026-12-09T20:39:44.252625+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:39:47.468998+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s53 attempt=1 GPU=3.

- 2026-12-09T20:39:59.970600+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s53 attempt=1 GPU=3.

- 2026-12-09T20:40:06.029138+00:00 — P5 upload P5-PC-c10-plain-s52 attempt 1 started.

- 2026-12-09T20:40:10.201522+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:40:13.716311+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s53 attempt=1 GPU=0.

- 2026-12-09T20:40:23.946194+00:00 — TRAIN finished P5-PC-c100-plain-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:40:25.933969+00:00 — Launching TRAIN P5-PC-c10-plain-s54 attempt=1 GPU=2.

- 2026-12-09T20:40:36.078748+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s52: 54 files.

- 2026-12-09T20:40:36.223766+00:00 — P5 upload P5-PC-c100-plain-vgg-s52 attempt 1 started.

- 2026-12-09T20:41:04.316783+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s52: 54 files.

- 2026-12-09T20:41:04.439536+00:00 — P5 upload P5-PC-gtsrb-plain-s52 attempt 1 started.

- 2026-12-09T20:41:32.783476+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s52: 54 files.

- 2026-12-09T20:41:32.927677+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s52 attempt 1 started.

- 2026-12-09T20:42:02.126525+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s52: 54 files.

- 2026-12-09T20:42:32.654900+00:00 — P5 upload P5-PC-c100-plain-s52 attempt 1 started.

- 2026-12-09T20:43:01.151245+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s52: 54 files.

- 2026-12-09T20:44:43.242382+00:00 — TRAIN finished P5-PC-gtsrb-plain-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:44:45.286328+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s54 attempt=1 GPU=3.

- 2026-12-09T20:45:02.072404+00:00 — P5 upload P5-PC-gtsrb-plain-s53 attempt 1 started.

- 2026-12-09T20:45:08.822971+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:45:11.874048+00:00 — Launching TRAIN P5-PC-c100-plain-s54 attempt=1 GPU=0.

- 2026-12-09T20:45:31.065168+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s53: 54 files.

- 2026-12-09T20:45:36.650110+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:45:36.667918+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:45:39.523665+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s54 attempt=1 GPU=2.

- 2026-12-09T20:45:39.565150+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s54 attempt=1 GPU=3.

- 2026-12-09T20:46:02.402182+00:00 — P5 upload P5-PC-c10-plain-vgg-s53 attempt 1 started.

- 2026-12-09T20:46:31.251373+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s53: 54 files.

- 2026-12-09T20:46:31.386320+00:00 — P5 upload P5-PC-c100-plain-vgg-s53 attempt 1 started.

- 2026-12-09T20:47:00.179643+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s53: 54 files.

- 2026-12-09T20:47:00.314057+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s53 attempt 1 started.

- 2026-12-09T20:47:29.458264+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s53: 54 files.

- 2026-12-09T20:47:57.174268+00:00 — TRAIN finished P5-PC-c10-plain-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:47:59.330056+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s54 attempt=1 GPU=1.

- 2026-12-09T20:47:59.964127+00:00 — P5 upload P5-PC-c10-plain-s53 attempt 1 started.

- 2026-12-09T20:48:09.572656+00:00 — TRAIN finished P5-PC-c100-plain-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:48:09.601396+00:00 — TRAIN finished P5-PC-c10-plain-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:48:11.991057+00:00 — Launching TRAIN P5-PC-c10-plain-s55 attempt=1 GPU=1.

- 2026-12-09T20:48:12.029322+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s55 attempt=1 GPU=2.

- 2026-12-09T20:48:28.155092+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s53: 54 files.

- 2026-12-09T20:48:59.040009+00:00 — P5 upload P5-PC-c100-plain-s53 attempt 1 started.

- 2026-12-09T20:49:27.130550+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s53: 54 files.

- 2026-12-09T20:49:27.248645+00:00 — P5 upload P5-PC-c10-plain-s54 attempt 1 started.

- 2026-12-09T20:49:55.437172+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s54: 54 files.

- 2026-12-09T20:50:20.597356+00:00 — TRAIN finished P5-PC-gtsrb-plain-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:50:23.487509+00:00 — Launching TRAIN P5-PC-c100-plain-s55 attempt=1 GPU=3.

- 2026-12-09T20:50:25.972431+00:00 — P5 upload P5-PC-gtsrb-plain-s54 attempt 1 started.

- 2026-12-09T20:50:33.728270+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:50:36.889855+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s55 attempt=1 GPU=3.

- 2026-12-09T20:50:54.617273+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s54: 54 files.

- 2026-12-09T20:51:25.234983+00:00 — P5 upload P5-PC-c10-plain-vgg-s54 attempt 1 started.

- 2026-12-09T20:51:40.012868+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:51:40.025125+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:51:42.946749+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s55 attempt=1 GPU=1.

- 2026-12-09T20:51:42.990172+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s55 attempt=1 GPU=2.

- 2026-12-09T20:51:54.786306+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s54: 54 files.

- 2026-12-09T20:52:25.794556+00:00 — P5 upload P5-PC-c100-plain-vgg-s54 attempt 1 started.

- 2026-12-09T20:52:54.694421+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s54: 54 files.

- 2026-12-09T20:52:54.826420+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s54 attempt 1 started.

- 2026-12-09T20:53:24.217996+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s54: 54 files.

- 2026-12-09T20:53:49.651589+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:53:53.733971+00:00 — Launching TRAIN P5-PC-c10-plain-s56 attempt=1 GPU=2.

- 2026-12-09T20:53:54.834335+00:00 — P5 upload P5-PC-c10-plain-vgg-s55 attempt 1 started.

- 2026-12-09T20:54:23.328616+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s55: 54 files.

- 2026-12-09T20:55:10.524535+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:55:12.998708+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s56 attempt=1 GPU=2.

- 2026-12-09T20:55:24.079810+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s55 attempt 1 started.

- 2026-12-09T20:55:35.936712+00:00 — TRAIN finished P5-PC-c100-plain-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:55:39.357073+00:00 — Launching TRAIN P5-PC-c100-plain-s56 attempt=1 GPU=0.

- 2026-12-09T20:55:53.525017+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s55: 54 files.

- 2026-12-09T20:56:02.379833+00:00 — TRAIN finished P5-PC-c10-plain-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:56:04.563380+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s56 attempt=1 GPU=1.

- 2026-12-09T20:56:24.366376+00:00 — P5 upload P5-PC-c100-plain-s54 attempt 1 started.

- 2026-12-09T20:56:28.221064+00:00 — TRAIN finished P5-PC-gtsrb-plain-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:56:31.123535+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s56 attempt=1 GPU=1.

- 2026-12-09T20:56:52.412511+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s54: 54 files.

- 2026-12-09T20:56:52.529171+00:00 — P5 upload P5-PC-c10-plain-s55 attempt 1 started.

- 2026-12-09T20:57:08.526644+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:57:10.822958+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s56 attempt=1 GPU=3.

- 2026-12-09T20:57:20.570476+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s55: 54 files.

- 2026-12-09T20:57:51.780860+00:00 — P5 upload P5-PC-c100-plain-s55 attempt 1 started.

- 2026-12-09T20:57:59.688241+00:00 — TRAIN finished P5-PC-c100-plain-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:58:01.738381+00:00 — Launching TRAIN P5-PC-c10-plain-s57 attempt=1 GPU=3.

- 2026-12-09T20:58:19.924269+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s55: 54 files.

- 2026-12-09T20:58:20.065146+00:00 — P5 upload P5-PC-c100-plain-vgg-s55 attempt 1 started.

- 2026-12-09T20:58:48.559925+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s55: 54 files.

- 2026-12-09T20:58:48.667319+00:00 — P5 upload P5-PC-gtsrb-plain-s55 attempt 1 started.

- 2026-12-09T20:59:18.015348+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s55: 54 files.

- 2026-12-09T21:00:33.423479+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:00:36.584700+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s57 attempt=1 GPU=3.

- 2026-12-09T21:00:48.910326+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s56 attempt 1 started.

- 2026-12-09T21:01:11.967027+00:00 — TRAIN finished P5-PC-gtsrb-plain-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:01:14.304301+00:00 — Launching TRAIN P5-PC-c100-plain-s57 attempt=1 GPU=1.

- 2026-12-09T21:01:28.434144+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s56: 54 files.

- 2026-12-09T21:01:37.081248+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:01:39.235403+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s57 attempt=1 GPU=2.

- 2026-12-09T21:01:49.477700+00:00 — TRAIN finished P5-PC-c10-plain-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:01:49.485870+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:01:51.741572+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s57 attempt=1 GPU=1.

- 2026-12-09T21:01:51.789397+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s57 attempt=1 GPU=2.

- 2026-12-09T21:02:00.200570+00:00 — P5 upload P5-PC-c10-plain-s56 attempt 1 started.

- 2026-12-09T21:02:31.410873+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s56: 54 files.

- 2026-12-09T21:02:31.561006+00:00 — P5 upload P5-PC-c10-plain-vgg-s56 attempt 1 started.

- 2026-12-09T21:03:00.455954+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s56: 54 files.

- 2026-12-09T21:03:00.598094+00:00 — P5 upload P5-PC-c100-plain-vgg-s56 attempt 1 started.

- 2026-12-09T21:03:29.737237+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s56: 54 files.

- 2026-12-09T21:03:29.865529+00:00 — P5 upload P5-PC-gtsrb-plain-s56 attempt 1 started.

- 2026-12-09T21:03:58.606486+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s56: 54 files.

- 2026-12-09T21:05:27.339550+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:05:29.560134+00:00 — Launching TRAIN P5-PC-c10-plain-s58 attempt=1 GPU=2.

- 2026-12-09T21:05:29.589755+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s57 attempt 1 started.

- 2026-12-09T21:05:52.148277+00:00 — TRAIN finished P5-PC-c10-plain-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:05:55.134994+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s58 attempt=1 GPU=3.

- 2026-12-09T21:05:59.047734+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s57: 54 files.

- 2026-12-09T21:06:29.992072+00:00 — P5 upload P5-PC-c100-plain-vgg-s51 attempt 2 started.

- 2026-12-09T21:06:30.351105+00:00 — TRAIN finished P5-PC-c100-plain-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:06:32.924806+00:00 — Launching TRAIN P5-PC-c100-plain-s58 attempt=1 GPU=0.

- 2026-12-09T21:06:43.176607+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:06:46.367316+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s58 attempt=1 GPU=3.

- 2026-12-09T21:06:51.016298+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s51: 54 files.

- 2026-12-09T21:06:51.147020+00:00 — P5 upload P5-PC-c100-plain-s56 attempt 1 started.

- 2026-12-09T21:06:56.618038+00:00 — TRAIN finished P5-PC-gtsrb-plain-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:06:59.348163+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s58 attempt=1 GPU=1.

- 2026-12-09T21:07:09.633726+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:07:13.140448+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s58 attempt=1 GPU=2.

- 2026-12-09T21:07:19.298451+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s56: 54 files.

- 2026-12-09T21:07:19.442154+00:00 — P5 upload P5-PC-c10-plain-s57 attempt 1 started.

- 2026-12-09T21:07:47.347915+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s57: 54 files.

- 2026-12-09T21:08:18.631066+00:00 — P5 upload P5-PC-c10-plain-vgg-s57 attempt 1 started.

- 2026-12-09T21:08:48.046950+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s57: 54 files.

- 2026-12-09T21:08:48.180358+00:00 — P5 upload P5-PC-c100-plain-vgg-s57 attempt 1 started.

- 2026-12-09T21:09:16.792423+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s57: 54 files.

- 2026-12-09T21:09:16.907966+00:00 — P5 upload P5-PC-gtsrb-plain-s57 attempt 1 started.

- 2026-12-09T21:09:18.235316+00:00 — TRAIN finished P5-PC-c100-plain-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:09:21.343782+00:00 — Launching TRAIN P5-PC-c10-plain-s59 attempt=1 GPU=1.

- 2026-12-09T21:09:44.460035+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s57: 54 files.

- 2026-12-09T21:10:15.076173+00:00 — P5 upload P5-PC-c100-plain-s57 attempt 1 started.

- 2026-12-09T21:10:43.320133+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s57: 54 files.

- 2026-12-09T21:11:01.546436+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:11:03.866411+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s59 attempt=1 GPU=2.

- 2026-12-09T21:11:14.122678+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s58 attempt 1 started.

- 2026-12-09T21:11:39.791085+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:11:42.114656+00:00 — Launching TRAIN P5-PC-c100-plain-s59 attempt=1 GPU=3.

- 2026-12-09T21:11:43.410426+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s58: 54 files.

- 2026-12-09T21:11:52.369497+00:00 — TRAIN finished P5-PC-gtsrb-plain-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:11:54.957326+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s59 attempt=1 GPU=1.

- 2026-12-09T21:12:14.404153+00:00 — P5 upload P5-PC-c10-plain-vgg-s58 attempt 1 started.

- 2026-12-09T21:12:31.302231+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:12:34.115582+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s59 attempt=1 GPU=3.

- 2026-12-09T21:12:43.086508+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s58: 54 files.

- 2026-12-09T21:12:43.218270+00:00 — P5 upload P5-PC-gtsrb-plain-s58 attempt 1 started.

- 2026-12-09T21:12:56.811114+00:00 — TRAIN finished P5-PC-c10-plain-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:12:59.756012+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s59 attempt=1 GPU=2.

- 2026-12-09T21:13:10.803308+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s58: 54 files.

- 2026-12-09T21:13:41.820116+00:00 — P5 upload P5-PC-c10-plain-s58 attempt 1 started.

- 2026-12-09T21:14:09.753235+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s58: 54 files.

- 2026-12-09T21:14:09.927533+00:00 — P5 upload P5-PC-c100-plain-vgg-s58 attempt 1 started.

- 2026-12-09T21:14:37.663082+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s58: 54 files.

- 2026-12-09T21:16:33.912100+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:16:37.160137+00:00 — Launching TRAIN P5-PC-c10-plain-s60 attempt=1 GPU=2.

- 2026-12-09T21:16:38.680797+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s59 attempt 1 started.

- 2026-12-09T21:16:47.416580+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:16:50.436883+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s60 attempt=1 GPU=2.

- 2026-12-09T21:17:00.708186+00:00 — TRAIN finished P5-PC-c100-plain-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:17:00.719564+00:00 — TRAIN finished P5-PC-c10-plain-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:17:03.850021+00:00 — Launching TRAIN P5-PC-c100-plain-s60 attempt=1 GPU=0.

- 2026-12-09T21:17:03.898317+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s60 attempt=1 GPU=1.

- 2026-12-09T21:17:07.819871+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s59: 54 files.

- 2026-12-09T21:17:26.596507+00:00 — TRAIN finished P5-PC-gtsrb-plain-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:17:30.249161+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s60 attempt=1 GPU=3.

- 2026-12-09T21:17:39.681189+00:00 — P5 upload P5-PC-c100-plain-s58 attempt 1 started.

- 2026-12-09T21:18:06.221578+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:18:07.752933+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s58: 54 files.

- 2026-12-09T21:18:07.872908+00:00 — P5 upload P5-PC-c10-plain-s59 attempt 1 started.

- 2026-12-09T21:18:08.772855+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s60 attempt=1 GPU=1.

- 2026-12-09T21:18:35.864044+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s59: 54 files.

- 2026-12-09T21:18:36.057073+00:00 — P5 upload P5-PC-c10-plain-vgg-s59 attempt 1 started.

- 2026-12-09T21:19:04.481086+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s59: 54 files.

- 2026-12-09T21:19:04.620138+00:00 — P5 upload P5-PC-gtsrb-plain-s59 attempt 1 started.

- 2026-12-09T21:19:24.467667+00:00 — TRAIN finished P5-PC-c100-plain-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:19:26.876139+00:00 — Launching TRAIN P5-PC-c10-plain-s61 attempt=1 GPU=3.

- 2026-12-09T21:19:32.810670+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s59: 54 files.

- 2026-12-09T21:20:03.662070+00:00 — P5 upload P5-PC-c100-plain-s59 attempt 1 started.

- 2026-12-09T21:20:32.659036+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s59: 54 files.

- 2026-12-09T21:20:32.797588+00:00 — P5 upload P5-PC-c100-plain-vgg-s59 attempt 1 started.

- 2026-12-09T21:21:00.590930+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s59: 54 files.

- 2026-12-09T21:21:51.490930+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:21:53.890263+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s61 attempt=1 GPU=1.

- 2026-12-09T21:22:01.287873+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s60 attempt 1 started.

- 2026-12-09T21:22:30.749321+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s60: 54 files.

- 2026-12-09T21:22:30.935360+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:22:30.954659+00:00 — TRAIN finished P5-PC-gtsrb-plain-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:22:33.743803+00:00 — Launching TRAIN P5-PC-c100-plain-s61 attempt=1 GPU=1.

- 2026-12-09T21:22:33.789352+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s61 attempt=1 GPU=3.

- 2026-12-09T21:23:01.818978+00:00 — P5 upload P5-PC-c100-plain-vgg-s60 attempt 1 started.

- 2026-12-09T21:23:24.259571+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:23:27.271764+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s61 attempt=1 GPU=2.

- 2026-12-09T21:23:30.369440+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s60: 54 files.

- 2026-12-09T21:23:30.520392+00:00 — P5 upload P5-PC-gtsrb-plain-s60 attempt 1 started.

- 2026-12-09T21:23:59.153507+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s60: 54 files.

- 2026-12-09T21:24:15.219276+00:00 — TRAIN finished P5-PC-c10-plain-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:24:17.525825+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s61 attempt=1 GPU=2.

- 2026-12-09T21:24:30.228164+00:00 — P5 upload P5-PC-c10-plain-s60 attempt 1 started.

- 2026-12-09T21:25:00.223790+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s60: 54 files.

- 2026-12-09T21:25:00.386098+00:00 — P5 upload P5-PC-c10-plain-vgg-s60 attempt 1 started.

- 2026-12-09T21:25:28.574933+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s60: 54 files.

- 2026-12-09T21:27:19.951889+00:00 — TRAIN finished P5-PC-c10-plain-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:27:22.992418+00:00 — Launching TRAIN P5-PC-c10-plain-s62 attempt=1 GPU=3.

- 2026-12-09T21:27:29.558650+00:00 — P5 upload P5-PC-c10-plain-s61 attempt 1 started.

- 2026-12-09T21:27:33.273528+00:00 — TRAIN finished P5-PC-c100-plain-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:27:35.695581+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s62 attempt=1 GPU=0.

- 2026-12-09T21:27:59.305059+00:00 — TRAIN finished P5-PC-gtsrb-plain-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:28:01.972352+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s61: 54 files.

- 2026-12-09T21:28:02.342168+00:00 — Launching TRAIN P5-PC-c100-plain-s62 attempt=1 GPU=2.

- 2026-12-09T21:28:12.613020+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:28:12.617030+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:28:15.367212+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s62 attempt=1 GPU=1.

- 2026-12-09T21:28:15.415654+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s62 attempt=1 GPU=2.

- 2026-12-09T21:28:33.932855+00:00 — P5 upload P5-PC-c100-plain-s60 attempt 1 started.

- 2026-12-09T21:28:38.781267+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:28:41.148006+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s62 attempt=1 GPU=3.

- 2026-12-09T21:29:02.474518+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s60: 54 files.

- 2026-12-09T21:29:02.624966+00:00 — P5 upload P5-PC-c10-plain-vgg-s61 attempt 1 started.

- 2026-12-09T21:29:32.116574+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s61: 54 files.

- 2026-12-09T21:29:32.258744+00:00 — P5 upload P5-PC-gtsrb-plain-s61 attempt 1 started.

- 2026-12-09T21:30:00.386312+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s61: 54 files.

- 2026-12-09T21:30:00.560050+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s61 attempt 1 started.

- 2026-12-09T21:30:09.254625+00:00 — TRAIN finished P5-PC-c100-plain-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:30:12.394663+00:00 — Launching TRAIN P5-PC-c10-plain-s63 attempt=1 GPU=1.

- 2026-12-09T21:30:29.959116+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s61: 54 files.

- 2026-12-09T21:31:00.781617+00:00 — P5 upload P5-PC-c100-plain-s61 attempt 1 started.

- 2026-12-09T21:31:29.322682+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s61: 54 files.

- 2026-12-09T21:31:29.461728+00:00 — P5 upload P5-PC-c100-plain-vgg-s61 attempt 1 started.

- 2026-12-09T21:32:47.850479+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:32:50.210834+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s63 attempt=1 GPU=3.

- 2026-12-09T21:33:25.685236+00:00 — TRAIN finished P5-PC-gtsrb-plain-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:33:27.956123+00:00 — Launching TRAIN P5-PC-c100-plain-s63 attempt=1 GPU=2.

- 2026-12-09T21:33:38.326591+00:00 — P5 upload failed P5-PC-c100-plain-vgg-s61: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T21:34:09.184417+00:00 — P5 upload P5-PC-gtsrb-plain-s62 attempt 1 started.

- 2026-12-09T21:34:30.621915+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:34:32.830627+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s63 attempt=1 GPU=1.

- 2026-12-09T21:34:37.089506+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s62: 54 files.

- 2026-12-09T21:34:37.234711+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s62 attempt 1 started.

- 2026-12-09T21:34:56.386545+00:00 — TRAIN finished P5-PC-c10-plain-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:34:59.634231+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s63 attempt=1 GPU=3.

- 2026-12-09T21:35:05.993095+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s62: 54 files.

- 2026-12-09T21:35:37.017312+00:00 — P5 upload P5-PC-c10-plain-s62 attempt 1 started.

- 2026-12-09T21:35:49.145293+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:35:52.647531+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s63 attempt=1 GPU=0.

- 2026-12-09T21:36:02.933866+00:00 — TRAIN finished P5-PC-c100-plain-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:36:05.122569+00:00 — Launching TRAIN P5-PC-c10-plain-s64 attempt=1 GPU=2.

- 2026-12-09T21:36:05.934523+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s62: 54 files.

- 2026-12-09T21:36:06.096216+00:00 — P5 upload P5-PC-c100-plain-vgg-s62 attempt 1 started.

- 2026-12-09T21:36:34.441444+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s62: 54 files.

- 2026-12-09T21:37:05.519340+00:00 — P5 upload P5-PC-c10-plain-vgg-s62 attempt 1 started.

- 2026-12-09T21:37:33.215158+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s62: 54 files.

- 2026-12-09T21:37:33.369970+00:00 — P5 upload P5-PC-c100-plain-s62 attempt 1 started.

- 2026-12-09T21:38:00.818001+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s62: 54 files.

- 2026-12-09T21:38:01.149090+00:00 — TRAIN finished P5-PC-c10-plain-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:38:03.383950+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s64 attempt=1 GPU=1.

- 2026-12-09T21:38:31.416750+00:00 — P5 upload P5-PC-c10-plain-s63 attempt 1 started.

- 2026-12-09T21:38:51.765366+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:38:54.812533+00:00 — Launching TRAIN P5-PC-c100-plain-s64 attempt=1 GPU=3.

- 2026-12-09T21:38:59.063614+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s63: 54 files.

- 2026-12-09T21:39:30.030072+00:00 — P5 upload P5-PC-c10-plain-vgg-s63 attempt 1 started.

- 2026-12-09T21:39:30.175809+00:00 — TRAIN finished P5-PC-gtsrb-plain-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:39:33.427860+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s64 attempt=1 GPU=3.

- 2026-12-09T21:39:58.930111+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s63: 54 files.

- 2026-12-09T21:39:59.054661+00:00 — P5 upload P5-PC-gtsrb-plain-s63 attempt 1 started.

- 2026-12-09T21:40:10.499647+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:40:13.019519+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s64 attempt=1 GPU=0.

- 2026-12-09T21:40:37.039398+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:40:40.156995+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s64 attempt=1 GPU=1.

- 2026-12-09T21:41:53.643996+00:00 — TRAIN finished P5-PC-c100-plain-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:41:57.575407+00:00 — Launching TRAIN P5-PC-c10-plain-s65 attempt=1 GPU=2.

- 2026-12-09T21:42:08.973511+00:00 — P5 upload failed P5-PC-gtsrb-plain-s63: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T21:42:40.624601+00:00 — P5 upload P5-PC-c100-plain-s63 attempt 1 started.

- 2026-12-09T21:43:09.166714+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s63: 54 files.

- 2026-12-09T21:43:09.324521+00:00 — P5 upload P5-PC-c100-plain-vgg-s63 attempt 1 started.

- 2026-12-09T21:43:37.161406+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s63: 54 files.

- 2026-12-09T21:43:37.346420+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s63 attempt 1 started.

- 2026-12-09T21:43:38.664045+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:43:41.593675+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s65 attempt=1 GPU=1.

- 2026-12-09T21:44:05.994575+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:44:06.561463+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s63: 54 files.

- 2026-12-09T21:44:09.917098+00:00 — Launching TRAIN P5-PC-c100-plain-s65 attempt=1 GPU=1.

- 2026-12-09T21:44:20.210918+00:00 — TRAIN finished P5-PC-c10-plain-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:44:22.463699+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s65 attempt=1 GPU=2.

- 2026-12-09T21:44:37.729902+00:00 — P5 upload P5-PC-c10-plain-s64 attempt 1 started.

- 2026-12-09T21:45:06.875067+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s64: 54 files.

- 2026-12-09T21:45:07.006716+00:00 — P5 upload P5-PC-c10-plain-vgg-s64 attempt 1 started.

- 2026-12-09T21:45:36.214888+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s64: 54 files.

- 2026-12-09T21:45:36.348877+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s64 attempt 1 started.

- 2026-12-09T21:45:50.871778+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:45:54.093255+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s65 attempt=1 GPU=3.

- 2026-12-09T21:46:05.059245+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s64: 54 files.

- 2026-12-09T21:46:36.207051+00:00 — P5 upload P5-PC-c100-plain-s64 attempt 1 started.

- 2026-12-09T21:46:42.305053+00:00 — TRAIN finished P5-PC-gtsrb-plain-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:46:42.320953+00:00 — TRAIN finished P5-PC-c100-plain-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:46:45.408232+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s65 attempt=1 GPU=0.

- 2026-12-09T21:46:45.457745+00:00 — Launching TRAIN P5-PC-c10-plain-s66 attempt=1 GPU=3.

- 2026-12-09T21:47:05.011995+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s64: 54 files.

- 2026-12-09T21:47:05.152763+00:00 — P5 upload P5-PC-c100-plain-vgg-s64 attempt 1 started.

- 2026-12-09T21:47:33.685935+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s64: 54 files.

- 2026-12-09T21:47:33.815275+00:00 — P5 upload P5-PC-gtsrb-plain-s64 attempt 1 started.

- 2026-12-09T21:48:02.152739+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s64: 54 files.

- 2026-12-09T21:49:45.654050+00:00 — TRAIN finished P5-PC-c10-plain-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:49:48.740312+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s66 attempt=1 GPU=2.

- 2026-12-09T21:50:03.258201+00:00 — P5 upload P5-PC-c10-plain-s65 attempt 1 started.

- 2026-12-09T21:50:12.374379+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:50:15.509343+00:00 — Launching TRAIN P5-PC-c100-plain-s66 attempt=1 GPU=1.

- 2026-12-09T21:50:32.348542+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s65: 54 files.

- 2026-12-09T21:50:39.997526+00:00 — TRAIN finished P5-PC-gtsrb-plain-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:50:43.854693+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s66 attempt=1 GPU=3.

- 2026-12-09T21:50:54.140214+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:50:57.194230+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s66 attempt=1 GPU=2.

- 2026-12-09T21:51:03.613345+00:00 — P5 upload P5-PC-c10-plain-vgg-s65 attempt 1 started.

- 2026-12-09T21:51:32.254158+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s65: 54 files.

- 2026-12-09T21:51:32.397194+00:00 — P5 upload P5-PC-c100-plain-vgg-s65 attempt 1 started.

- 2026-12-09T21:51:46.757006+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:51:46.781068+00:00 — TRAIN finished P5-PC-c100-plain-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:51:49.972647+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s66 attempt=1 GPU=0.

- 2026-12-09T21:51:50.017889+00:00 — Launching TRAIN P5-PC-c10-plain-s67 attempt=1 GPU=1.

- 2026-12-09T21:52:00.293164+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s65: 54 files.

- 2026-12-09T21:52:00.409623+00:00 — P5 upload P5-PC-gtsrb-plain-s65 attempt 1 started.

- 2026-12-09T21:52:30.553809+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s65: 54 files.

- 2026-12-09T21:53:01.674357+00:00 — P5 upload P5-PC-c100-plain-s65 attempt 1 started.

- 2026-12-09T21:53:30.113383+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s65: 54 files.

- 2026-12-09T21:53:30.286604+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s65 attempt 1 started.

- 2026-12-09T21:53:59.573633+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s65: 54 files.

- 2026-12-09T21:54:47.648780+00:00 — TRAIN finished P5-PC-c10-plain-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:54:50.732733+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s67 attempt=1 GPU=3.

- 2026-12-09T21:55:00.325971+00:00 — P5 upload P5-PC-c10-plain-s66 attempt 1 started.

- 2026-12-09T21:55:28.805224+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s66: 54 files.

- 2026-12-09T21:55:41.651194+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:55:41.663880+00:00 — TRAIN finished P5-PC-gtsrb-plain-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:55:44.307837+00:00 — Launching TRAIN P5-PC-c100-plain-s67 attempt=1 GPU=2.

- 2026-12-09T21:55:44.361169+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s67 attempt=1 GPU=2.

- 2026-12-09T21:55:59.834460+00:00 — P5 upload P5-PC-c10-plain-vgg-s66 attempt 1 started.

- 2026-12-09T21:56:21.239593+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:56:24.193816+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s67 attempt=1 GPU=0.

- 2026-12-09T21:56:29.692923+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s66: 54 files.

- 2026-12-09T21:56:29.842327+00:00 — P5 upload P5-PC-gtsrb-plain-s66 attempt 1 started.

- 2026-12-09T21:56:47.191998+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:56:50.053401+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s67 attempt=1 GPU=3.

- 2026-12-09T21:56:57.890740+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s66: 54 files.

- 2026-12-09T21:57:28.984299+00:00 — P5 upload P5-PC-c100-plain-vgg-s66 attempt 1 started.

- 2026-12-09T21:57:58.632130+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s66: 54 files.

- 2026-12-09T21:57:58.796338+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s66 attempt 1 started.

- 2026-12-09T21:58:18.585512+00:00 — TRAIN finished P5-PC-c100-plain-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T21:58:21.000212+00:00 — Launching TRAIN P5-PC-c10-plain-s68 attempt=1 GPU=1.

- 2026-12-09T21:58:27.435148+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s66: 54 files.

- 2026-12-09T21:58:58.112938+00:00 — P5 upload P5-PC-c100-plain-s66 attempt 1 started.

- 2026-12-09T21:59:27.258910+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s66: 54 files.

- 2026-12-09T22:00:20.004957+00:00 — TRAIN finished P5-PC-c10-plain-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:00:23.492871+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s68 attempt=1 GPU=1.

- 2026-12-09T22:00:28.662207+00:00 — P5 upload P5-PC-c10-plain-s67 attempt 1 started.

- 2026-12-09T22:00:33.796152+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:00:33.810784+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:00:36.125077+00:00 — Launching TRAIN P5-PC-c100-plain-s68 attempt=1 GPU=3.

- 2026-12-09T22:00:36.178893+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s68 attempt=1 GPU=3.

- 2026-12-09T22:00:58.058250+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s67: 54 files.

- 2026-12-09T22:00:58.200652+00:00 — P5 upload P5-PC-c10-plain-vgg-s67 attempt 1 started.

- 2026-12-09T22:01:27.436926+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s67: 54 files.

- 2026-12-09T22:01:27.575114+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s67 attempt 1 started.

- 2026-12-09T22:01:56.877209+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s67: 54 files.

- 2026-12-09T22:02:07.559275+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:02:09.987047+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s68 attempt=1 GPU=2.

- 2026-12-09T22:02:27.538530+00:00 — P5 upload P5-PC-c100-plain-vgg-s67 attempt 1 started.

- 2026-12-09T22:02:33.693691+00:00 — TRAIN finished P5-PC-gtsrb-plain-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:02:37.142736+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s68 attempt=1 GPU=0.

- 2026-12-09T22:02:56.291128+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s67: 54 files.

- 2026-12-09T22:03:27.070987+00:00 — P5 upload P5-PC-c100-plain-s67 attempt 1 started.

- 2026-12-09T22:03:28.719604+00:00 — TRAIN finished P5-PC-c100-plain-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:03:31.746889+00:00 — Launching TRAIN P5-PC-c10-plain-s69 attempt=1 GPU=2.

- 2026-12-09T22:03:56.138654+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s67: 54 files.

- 2026-12-09T22:03:56.261397+00:00 — P5 upload P5-PC-gtsrb-plain-s67 attempt 1 started.

- 2026-12-09T22:04:24.962475+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s67: 54 files.

- 2026-12-09T22:04:55.221373+00:00 — P5 upload P5-PC-c100-plain-vgg-s61 attempt 2 started.

- 2026-12-09T22:05:14.939737+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s61: 54 files.

- 2026-12-09T22:06:11.332792+00:00 — TRAIN finished P5-PC-c10-plain-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:06:15.172050+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s69 attempt=1 GPU=1.

- 2026-12-09T22:06:15.623166+00:00 — P5 upload P5-PC-c10-plain-s68 attempt 1 started.

- 2026-12-09T22:06:38.998591+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:06:41.911019+00:00 — Launching TRAIN P5-PC-c100-plain-s69 attempt=1 GPU=1.

- 2026-12-09T22:06:45.573244+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s68: 54 files.

- 2026-12-09T22:07:05.727181+00:00 — TRAIN finished P5-PC-gtsrb-plain-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:07:05.754394+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:07:09.178458+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s69 attempt=1 GPU=2.

- 2026-12-09T22:07:09.228167+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s69 attempt=1 GPU=3.

- 2026-12-09T22:07:16.894628+00:00 — P5 upload P5-PC-c10-plain-vgg-s68 attempt 1 started.

- 2026-12-09T22:07:45.660232+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s68: 54 files.

- 2026-12-09T22:07:45.807200+00:00 — P5 upload P5-PC-c100-plain-vgg-s68 attempt 1 started.

- 2026-12-09T22:07:46.454484+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:07:49.230855+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s69 attempt=1 GPU=0.

- 2026-12-09T22:08:14.064662+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s68: 54 files.

- 2026-12-09T22:08:14.183929+00:00 — P5 upload P5-PC-gtsrb-plain-s68 attempt 1 started.

- 2026-12-09T22:08:25.000128+00:00 — TRAIN finished P5-PC-c100-plain-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:08:27.953626+00:00 — Launching TRAIN P5-PC-c10-plain-s70 attempt=1 GPU=3.

- 2026-12-09T22:08:41.997917+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s68: 54 files.

- 2026-12-09T22:09:12.898442+00:00 — P5 upload P5-PC-c100-plain-s68 attempt 1 started.

- 2026-12-09T22:09:42.251779+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s68: 54 files.

- 2026-12-09T22:09:42.396095+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s68 attempt 1 started.

- 2026-12-09T22:10:12.062658+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s68: 54 files.

- 2026-12-09T22:11:28.031233+00:00 — TRAIN finished P5-PC-c10-plain-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:11:31.251012+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s70 attempt=1 GPU=2.

- 2026-12-09T22:11:42.841665+00:00 — P5 upload P5-PC-c10-plain-s69 attempt 1 started.

- 2026-12-09T22:12:08.509291+00:00 — TRAIN finished P5-PC-gtsrb-plain-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:12:11.552506+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s69: 54 files.

- 2026-12-09T22:12:12.145292+00:00 — Launching TRAIN P5-PC-c100-plain-s70 attempt=1 GPU=3.

- 2026-12-09T22:12:34.956124+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:12:37.930663+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s70 attempt=1 GPU=1.

- 2026-12-09T22:12:42.824325+00:00 — P5 upload P5-PC-gtsrb-plain-s63 attempt 2 started.

- 2026-12-09T22:12:48.225057+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:12:52.307135+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s70 attempt=1 GPU=0.

- 2026-12-09T22:13:02.164488+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s63: 54 files.

- 2026-12-09T22:13:02.305561+00:00 — P5 upload P5-PC-c10-plain-vgg-s69 attempt 1 started.

- 2026-12-09T22:13:16.446281+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:13:19.219715+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s70 attempt=1 GPU=2.

- 2026-12-09T22:13:32.010002+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s69: 54 files.

- 2026-12-09T22:13:32.140096+00:00 — P5 upload P5-PC-gtsrb-plain-s69 attempt 1 started.

- 2026-12-09T22:14:00.388814+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s69: 54 files.

- 2026-12-09T22:14:00.532734+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s69 attempt 1 started.

- 2026-12-09T22:14:29.475018+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s69: 54 files.

- 2026-12-09T22:14:36.117264+00:00 — TRAIN finished P5-PC-c100-plain-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:14:39.423824+00:00 — Launching TRAIN P5-PC-c10-plain-s71 attempt=1 GPU=1.

- 2026-12-09T22:15:00.701973+00:00 — P5 upload P5-PC-c100-plain-s69 attempt 1 started.

- 2026-12-09T22:15:29.198633+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s69: 54 files.

- 2026-12-09T22:15:29.371929+00:00 — P5 upload P5-PC-c100-plain-vgg-s69 attempt 1 started.

- 2026-12-09T22:15:58.105792+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s69: 54 files.

- 2026-12-09T22:16:36.076905+00:00 — TRAIN finished P5-PC-c10-plain-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:16:38.548378+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s71 attempt=1 GPU=3.

- 2026-12-09T22:16:48.862894+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:16:52.446091+00:00 — Launching TRAIN P5-PC-c100-plain-s71 attempt=1 GPU=2.

- 2026-12-09T22:16:59.516336+00:00 — P5 upload P5-PC-c10-plain-s70 attempt 1 started.

- 2026-12-09T22:17:02.746649+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:17:06.174467+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s71 attempt=1 GPU=2.

- 2026-12-09T22:17:29.535785+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s70: 54 files.

- 2026-12-09T22:17:29.685268+00:00 — P5 upload P5-PC-c10-plain-vgg-s70 attempt 1 started.

- 2026-12-09T22:17:57.398339+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s70: 54 files.

- 2026-12-09T22:17:57.543124+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s70 attempt 1 started.

- 2026-12-09T22:18:21.693903+00:00 — TRAIN finished P5-PC-gtsrb-plain-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:18:25.030837+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s71 attempt=1 GPU=0.

- 2026-12-09T22:18:27.009069+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s70: 54 files.

- 2026-12-09T22:18:49.009061+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:18:51.496959+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s71 attempt=1 GPU=1.

- 2026-12-09T22:18:57.919216+00:00 — P5 upload P5-PC-c100-plain-vgg-s70 attempt 1 started.

- 2026-12-09T22:19:26.327898+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s70: 54 files.

- 2026-12-09T22:19:26.452069+00:00 — P5 upload P5-PC-gtsrb-plain-s70 attempt 1 started.

- 2026-12-09T22:19:54.349210+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s70: 54 files.

- 2026-12-09T22:20:22.143157+00:00 — TRAIN finished P5-PC-c100-plain-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:20:24.877496+00:00 — P5 upload P5-PC-c100-plain-s70 attempt 1 started.

- 2026-12-09T22:20:25.339637+00:00 — Launching TRAIN P5-PC-c10-plain-s72 attempt=1 GPU=3.

- 2026-12-09T22:20:53.229731+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s70: 54 files.

- 2026-12-09T22:22:24.030274+00:00 — P5 upload P5-PC-c10-plain-s71 attempt 1 started.

- 2026-12-09T22:22:26.280689+00:00 — TRAIN finished P5-PC-c10-plain-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:22:30.158385+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s72 attempt=1 GPU=1.

- 2026-12-09T22:22:40.453934+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:22:40.471247+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:22:44.215556+00:00 — Launching TRAIN P5-PC-c100-plain-s72 attempt=1 GPU=1.

- 2026-12-09T22:22:44.267903+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s72 attempt=1 GPU=3.

- 2026-12-09T22:22:53.241023+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s71: 54 files.

- 2026-12-09T22:23:24.448685+00:00 — P5 upload P5-PC-c10-plain-vgg-s71 attempt 1 started.

- 2026-12-09T22:23:48.343176+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:23:50.801176+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s72 attempt=1 GPU=2.

- 2026-12-09T22:23:52.736737+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s71: 54 files.

- 2026-12-09T22:23:52.892772+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s71 attempt 1 started.

- 2026-12-09T22:24:22.276016+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s71: 54 files.

- 2026-12-09T22:24:28.724409+00:00 — TRAIN finished P5-PC-c100-plain-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:24:32.869819+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s72 attempt=1 GPU=2.

- 2026-12-09T22:24:53.798139+00:00 — P5 upload P5-PC-c100-plain-s71 attempt 1 started.

- 2026-12-09T22:24:56.530441+00:00 — TRAIN finished P5-PC-gtsrb-plain-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:25:00.738493+00:00 — Launching TRAIN P5-PC-c10-plain-s73 attempt=1 GPU=0.

- 2026-12-09T22:25:23.587643+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s71: 54 files.

- 2026-12-09T22:25:23.750011+00:00 — P5 upload P5-PC-c100-plain-vgg-s71 attempt 1 started.

- 2026-12-09T22:25:52.928015+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s71: 54 files.

- 2026-12-09T22:25:53.058731+00:00 — P5 upload P5-PC-gtsrb-plain-s71 attempt 1 started.

- 2026-12-09T22:26:22.640990+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s71: 54 files.

- 2026-12-09T22:28:06.060724+00:00 — TRAIN finished P5-PC-c10-plain-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:28:10.033705+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s73 attempt=1 GPU=3.

- 2026-12-09T22:28:20.326237+00:00 — TRAIN finished P5-PC-gtsrb-plain-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:28:20.358332+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:28:23.521193+00:00 — Launching TRAIN P5-PC-c100-plain-s73 attempt=1 GPU=2.

- 2026-12-09T22:28:23.576726+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s73 attempt=1 GPU=2.

- 2026-12-09T22:28:24.259248+00:00 — P5 upload P5-PC-c10-plain-s72 attempt 1 started.

- 2026-12-09T22:28:33.880883+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:28:36.992892+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s73 attempt=1 GPU=1.

- 2026-12-09T22:28:53.523004+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s72: 54 files.

- 2026-12-09T22:28:53.646999+00:00 — P5 upload P5-PC-gtsrb-plain-s72 attempt 1 started.

- 2026-12-09T22:29:00.888493+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:29:03.386894+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s73 attempt=1 GPU=3.

- 2026-12-09T22:29:21.841639+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s72: 54 files.

- 2026-12-09T22:29:21.985472+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s72 attempt 1 started.

- 2026-12-09T22:29:49.792253+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s72: 54 files.

- 2026-12-09T22:30:20.711719+00:00 — P5 upload P5-PC-c10-plain-vgg-s72 attempt 1 started.

- 2026-12-09T22:30:48.746646+00:00 — TRAIN finished P5-PC-c100-plain-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:30:50.676206+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s72: 54 files.

- 2026-12-09T22:30:50.816319+00:00 — P5 upload P5-PC-c100-plain-vgg-s72 attempt 1 started.

- 2026-12-09T22:30:51.352085+00:00 — Launching TRAIN P5-PC-c10-plain-s74 attempt=1 GPU=1.

- 2026-12-09T22:31:19.724173+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s72: 54 files.

- 2026-12-09T22:31:50.235579+00:00 — P5 upload P5-PC-c100-plain-s72 attempt 1 started.

- 2026-12-09T22:32:20.960623+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s72: 54 files.

- 2026-12-09T22:32:35.227217+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:32:38.575375+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s74 attempt=1 GPU=3.

- 2026-12-09T22:32:51.638698+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s73 attempt 1 started.

- 2026-12-09T22:33:22.303362+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s73: 54 files.

- 2026-12-09T22:33:29.338954+00:00 — TRAIN finished P5-PC-gtsrb-plain-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:33:33.313605+00:00 — Launching TRAIN P5-PC-c100-plain-s74 attempt=1 GPU=1.

- 2026-12-09T22:33:43.625236+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:33:47.193381+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s74 attempt=1 GPU=3.

- 2026-12-09T22:33:53.163430+00:00 — P5 upload P5-PC-c10-plain-vgg-s73 attempt 1 started.

- 2026-12-09T22:34:23.317821+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s73: 54 files.

- 2026-12-09T22:34:23.438309+00:00 — P5 upload P5-PC-gtsrb-plain-s73 attempt 1 started.

- 2026-12-09T22:34:52.597010+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:34:52.997869+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s73: 54 files.

- 2026-12-09T22:34:55.773696+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s74 attempt=1 GPU=2.

- 2026-12-09T22:35:23.651590+00:00 — P5 upload P5-PC-c100-plain-vgg-s73 attempt 1 started.

- 2026-12-09T22:35:49.306283+00:00 — TRAIN finished P5-PC-c10-plain-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:35:52.961295+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s74 attempt=1 GPU=0.

- 2026-12-09T22:35:53.154827+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s73: 54 files.

- 2026-12-09T22:36:03.293510+00:00 — TRAIN finished P5-PC-c100-plain-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:36:05.773919+00:00 — Launching TRAIN P5-PC-c10-plain-s75 attempt=1 GPU=2.

- 2026-12-09T22:36:23.954221+00:00 — P5 upload P5-PC-c10-plain-s73 attempt 1 started.

- 2026-12-09T22:36:52.165301+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s73: 54 files.

- 2026-12-09T22:36:52.290272+00:00 — P5 upload P5-PC-c100-plain-s73 attempt 1 started.

- 2026-12-09T22:37:20.600060+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s73: 54 files.

- 2026-12-09T22:38:33.217973+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:38:36.292558+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s75 attempt=1 GPU=3.

- 2026-12-09T22:38:51.600770+00:00 — P5 upload P5-PC-c10-plain-vgg-s74 attempt 1 started.

- 2026-12-09T22:39:14.617874+00:00 — TRAIN finished P5-PC-c10-plain-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:39:18.742487+00:00 — Launching TRAIN P5-PC-c100-plain-s75 attempt=1 GPU=1.

- 2026-12-09T22:39:19.864524+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s74: 54 files.

- 2026-12-09T22:39:42.595939+00:00 — TRAIN finished P5-PC-gtsrb-plain-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:39:42.619003+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:39:45.581837+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s75 attempt=1 GPU=2.

- 2026-12-09T22:39:45.628192+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s75 attempt=1 GPU=3.

- 2026-12-09T22:39:51.047794+00:00 — P5 upload P5-PC-c10-plain-s74 attempt 1 started.

- 2026-12-09T22:40:19.193761+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s74: 54 files.

- 2026-12-09T22:40:19.331416+00:00 — P5 upload P5-PC-c100-plain-vgg-s74 attempt 1 started.

- 2026-12-09T22:40:36.256453+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:40:39.713323+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s75 attempt=1 GPU=0.

- 2026-12-09T22:40:47.581857+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s74: 54 files.

- 2026-12-09T22:40:47.705390+00:00 — P5 upload P5-PC-gtsrb-plain-s74 attempt 1 started.

- 2026-12-09T22:41:15.764130+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s74: 54 files.

- 2026-12-09T22:41:46.542000+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s74 attempt 1 started.

- 2026-12-09T22:42:12.841470+00:00 — TRAIN finished P5-PC-c100-plain-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:42:15.205233+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s74: 54 files.

- 2026-12-09T22:42:15.887598+00:00 — Launching TRAIN P5-PC-c10-plain-s76 attempt=1 GPU=1.

- 2026-12-09T22:42:45.804182+00:00 — P5 upload P5-PC-c100-plain-s74 attempt 1 started.

- 2026-12-09T22:44:16.001411+00:00 — TRAIN finished P5-PC-c10-plain-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:44:19.018261+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s76 attempt=1 GPU=2.

- 2026-12-09T22:44:29.325189+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:44:29.327088+00:00 — TRAIN finished P5-PC-gtsrb-plain-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:44:32.606124+00:00 — Launching TRAIN P5-PC-c100-plain-s76 attempt=1 GPU=3.

- 2026-12-09T22:44:32.659072+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s76 attempt=1 GPU=3.

- 2026-12-09T22:44:54.677062+00:00 — P5 upload failed P5-PC-c100-plain-s74: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-09T22:45:26.115086+00:00 — P5 upload P5-PC-c10-plain-s75 attempt 1 started.

- 2026-12-09T22:45:39.538176+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:45:42.952637+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s76 attempt=1 GPU=0.

- 2026-12-09T22:45:53.259571+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:45:54.982353+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s75: 54 files.

- 2026-12-09T22:45:55.168577+00:00 — P5 upload P5-PC-c10-plain-vgg-s75 attempt 1 started.

- 2026-12-09T22:45:57.331721+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s76 attempt=1 GPU=2.

- 2026-12-09T22:46:24.061394+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s75: 54 files.

- 2026-12-09T22:46:24.192439+00:00 — P5 upload P5-PC-gtsrb-plain-s75 attempt 1 started.

- 2026-12-09T22:46:58.138567+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s75: 54 files.

- 2026-12-09T22:47:29.326104+00:00 — P5 upload P5-PC-c100-plain-vgg-s75 attempt 1 started.

- 2026-12-09T22:47:43.197347+00:00 — TRAIN finished P5-PC-c100-plain-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:47:45.995455+00:00 — Launching TRAIN P5-PC-c10-plain-s77 attempt=1 GPU=1.

- 2026-12-09T22:47:57.674551+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s75: 54 files.

- 2026-12-09T22:47:57.827309+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s75 attempt 1 started.

- 2026-12-09T22:48:27.367020+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s75: 54 files.

- 2026-12-09T22:48:57.947306+00:00 — P5 upload P5-PC-c100-plain-s75 attempt 1 started.

- 2026-12-09T22:49:26.583794+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s75: 54 files.

- 2026-12-09T22:49:31.977175+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:49:35.315046+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s77 attempt=1 GPU=2.

- 2026-12-09T22:49:57.639629+00:00 — P5 upload P5-PC-c10-plain-vgg-s76 attempt 1 started.

- 2026-12-09T22:49:59.115959+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:50:02.759407+00:00 — Launching TRAIN P5-PC-c100-plain-s77 attempt=1 GPU=2.

- 2026-12-09T22:50:27.128518+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s76: 54 files.

- 2026-12-09T22:50:27.270004+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s76 attempt 1 started.

- 2026-12-09T22:50:40.501812+00:00 — TRAIN finished P5-PC-c10-plain-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:50:43.642198+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s77 attempt=1 GPU=1.

- 2026-12-09T22:50:53.982163+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:50:56.807196+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s77 attempt=1 GPU=3.

- 2026-12-09T22:50:56.823573+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s76: 54 files.

- 2026-12-09T22:51:27.749977+00:00 — P5 upload P5-PC-c10-plain-s76 attempt 1 started.

- 2026-12-09T22:51:55.953234+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s76: 54 files.

- 2026-12-09T22:51:56.093137+00:00 — P5 upload P5-PC-c100-plain-vgg-s76 attempt 1 started.

- 2026-12-09T22:52:02.524798+00:00 — TRAIN finished P5-PC-gtsrb-plain-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:52:06.005291+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s77 attempt=1 GPU=0.

- 2026-12-09T22:52:16.293686+00:00 — TRAIN finished P5-PC-c100-plain-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:52:19.464433+00:00 — Launching TRAIN P5-PC-c10-plain-s78 attempt=1 GPU=3.

- 2026-12-09T22:52:25.235223+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s76: 54 files.

- 2026-12-09T22:52:56.001291+00:00 — P5 upload P5-PC-c100-plain-s76 attempt 1 started.

- 2026-12-09T22:53:25.068603+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s76: 54 files.

- 2026-12-09T22:53:25.187500+00:00 — P5 upload P5-PC-gtsrb-plain-s76 attempt 1 started.

- 2026-12-09T22:53:53.794102+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s76: 54 files.

- 2026-12-09T22:55:42.920411+00:00 — TRAIN finished P5-PC-c10-plain-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:55:46.040215+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s78 attempt=1 GPU=1.

- 2026-12-09T22:55:55.513469+00:00 — P5 upload P5-PC-c10-plain-s77 attempt 1 started.

- 2026-12-09T22:55:56.351451+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:55:56.358649+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:55:56.384148+00:00 — TRAIN finished P5-PC-gtsrb-plain-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:56:00.184151+00:00 — Launching TRAIN P5-PC-c100-plain-s78 attempt=1 GPU=0.

- 2026-12-09T22:56:00.235807+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s78 attempt=1 GPU=2.

- 2026-12-09T22:56:00.281571+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s78 attempt=1 GPU=3.

- 2026-12-09T22:56:25.265066+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s77: 54 files.

- 2026-12-09T22:56:25.406280+00:00 — P5 upload P5-PC-c10-plain-vgg-s77 attempt 1 started.

- 2026-12-09T22:56:51.118480+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:56:53.981479+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s77: 54 files.

- 2026-12-09T22:56:54.096770+00:00 — P5 upload P5-PC-gtsrb-plain-s77 attempt 1 started.

- 2026-12-09T22:56:54.310927+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s78 attempt=1 GPU=1.

- 2026-12-09T22:57:22.678434+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s77: 54 files.

- 2026-12-09T22:57:45.181276+00:00 — TRAIN finished P5-PC-c100-plain-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T22:57:47.997316+00:00 — Launching TRAIN P5-PC-c10-plain-s79 attempt=1 GPU=2.

- 2026-12-09T22:57:54.282258+00:00 — P5 upload P5-PC-c100-plain-s77 attempt 1 started.

- 2026-12-09T22:58:23.517387+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s77: 54 files.

- 2026-12-09T22:58:23.661028+00:00 — P5 upload P5-PC-c100-plain-vgg-s77 attempt 1 started.

- 2026-12-09T22:58:51.740394+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s77: 54 files.

- 2026-12-09T22:58:51.910061+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s77 attempt 1 started.

- 2026-12-09T22:59:20.650084+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s77: 54 files.

- 2026-12-09T23:00:16.602061+00:00 — TRAIN finished P5-PC-c10-plain-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:00:20.339882+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s79 attempt=1 GPU=3.

- 2026-12-09T23:00:21.354204+00:00 — P5 upload P5-PC-c10-plain-s78 attempt 1 started.

- 2026-12-09T23:00:30.680895+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:00:33.507415+00:00 — Launching TRAIN P5-PC-c100-plain-s79 attempt=1 GPU=1.

- 2026-12-09T23:00:51.044084+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s78: 54 files.

- 2026-12-09T23:00:57.837986+00:00 — TRAIN finished P5-PC-gtsrb-plain-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:01:00.522095+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s79 attempt=1 GPU=3.

- 2026-12-09T23:01:10.845634+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:01:13.753919+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s79 attempt=1 GPU=1.

- 2026-12-09T23:01:22.340268+00:00 — P5 upload P5-PC-c10-plain-vgg-s78 attempt 1 started.

- 2026-12-09T23:01:52.155266+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s78: 54 files.

- 2026-12-09T23:01:52.281936+00:00 — P5 upload P5-PC-gtsrb-plain-s78 attempt 1 started.

- 2026-12-09T23:02:19.354690+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:02:20.871730+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s78: 54 files.

- 2026-12-09T23:02:21.015348+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s78 attempt 1 started.

- 2026-12-09T23:02:22.684999+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s79 attempt=1 GPU=2.

- 2026-12-09T23:02:50.529854+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s78: 54 files.

- 2026-12-09T23:03:21.163869+00:00 — P5 upload P5-PC-c100-plain-vgg-s78 attempt 1 started.

- 2026-12-09T23:03:52.132370+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s78: 54 files.

- 2026-12-09T23:05:22.981827+00:00 — P5 upload P5-PC-c10-plain-s79 attempt 1 started.

- 2026-12-09T23:05:30.381338+00:00 — TRAIN finished P5-PC-c10-plain-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:05:33.727899+00:00 — Launching TRAIN P5-PC-c10-plain-s80 attempt=1 GPU=2.

- 2026-12-09T23:05:51.889497+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s79: 54 files.

- 2026-12-09T23:06:10.516314+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:06:10.537185+00:00 — TRAIN finished P5-PC-gtsrb-plain-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:06:10.551642+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:06:13.228678+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s80 attempt=1 GPU=1.

- 2026-12-09T23:06:13.278303+00:00 — Launching TRAIN P5-PC-c100-plain-s80 attempt=1 GPU=2.

- 2026-12-09T23:06:13.325371+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s80 attempt=1 GPU=3.

- 2026-12-09T23:06:23.249450+00:00 — P5 upload P5-PC-c10-plain-vgg-s79 attempt 1 started.

- 2026-12-09T23:06:50.803906+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:06:52.152399+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s79: 54 files.

- 2026-12-09T23:06:52.281862+00:00 — P5 upload P5-PC-gtsrb-plain-s79 attempt 1 started.

- 2026-12-09T23:06:54.164054+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s80 attempt=1 GPU=3.

- 2026-12-09T23:07:04.475195+00:00 — TRAIN finished P5-PC-c100-plain-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:07:08.451711+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s80 attempt=1 GPU=0.

- 2026-12-09T23:07:20.232051+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s79: 54 files.

- 2026-12-09T23:07:20.377674+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s79 attempt 1 started.

- 2026-12-09T23:07:49.167852+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s79: 54 files.

- 2026-12-09T23:08:14.068825+00:00 — TRAIN finished P5-PC-c100-plain-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:08:17.280653+00:00 — Launching TRAIN P5-PC-c10-plain-s81 attempt=1 GPU=1.

- 2026-12-09T23:08:20.558356+00:00 — P5 upload P5-PC-c100-plain-s78 attempt 1 started.

- 2026-12-09T23:08:49.149312+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s78: 54 files.

- 2026-12-09T23:08:49.306723+00:00 — P5 upload P5-PC-c100-plain-s79 attempt 1 started.

- 2026-12-09T23:09:17.637273+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s79: 54 files.

- 2026-12-09T23:09:17.835002+00:00 — P5 upload P5-PC-c100-plain-vgg-s79 attempt 1 started.

- 2026-12-09T23:09:46.172378+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s79: 54 files.

- 2026-12-09T23:11:40.072849+00:00 — TRAIN finished P5-PC-gtsrb-plain-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:11:43.966977+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s81 attempt=1 GPU=3.

- 2026-12-09T23:11:47.216538+00:00 — P5 upload P5-PC-gtsrb-plain-s80 attempt 1 started.

- 2026-12-09T23:11:54.300511+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:11:57.130036+00:00 — Launching TRAIN P5-PC-c100-plain-s81 attempt=1 GPU=3.

- 2026-12-09T23:12:16.020821+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s80: 54 files.

- 2026-12-09T23:12:21.677157+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:12:25.053075+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s81 attempt=1 GPU=0.

- 2026-12-09T23:12:35.398193+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:12:39.397832+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s81 attempt=1 GPU=1.

- 2026-12-09T23:12:47.365771+00:00 — P5 upload P5-PC-c10-plain-vgg-s80 attempt 1 started.

- 2026-12-09T23:13:15.760034+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s80: 54 files.

- 2026-12-09T23:13:15.901113+00:00 — P5 upload P5-PC-c100-plain-vgg-s80 attempt 1 started.

- 2026-12-09T23:13:45.093068+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s80: 54 files.

- 2026-12-09T23:13:45.243298+00:00 — TRAIN finished P5-PC-c10-plain-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:13:45.254096+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s80 attempt 1 started.

- 2026-12-09T23:13:48.504442+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s81 attempt=1 GPU=2.

- 2026-12-09T23:14:14.001852+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s80: 54 files.

- 2026-12-09T23:14:28.016383+00:00 — TRAIN finished P5-PC-c100-plain-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:14:31.291601+00:00 — Launching TRAIN P5-PC-c10-plain-s82 attempt=1 GPU=2.

- 2026-12-09T23:14:44.863902+00:00 — P5 upload P5-PC-c10-plain-s80 attempt 1 started.

- 2026-12-09T23:15:14.252460+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s80: 54 files.

- 2026-12-09T23:15:14.376320+00:00 — P5 upload P5-PC-c100-plain-s80 attempt 1 started.

- 2026-12-09T23:15:44.114430+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s80: 54 files.

- 2026-12-09T23:16:05.303075+00:00 — TRAIN finished P5-PC-c10-plain-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:16:09.451480+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s82 attempt=1 GPU=1.

- 2026-12-09T23:16:14.682869+00:00 — P5 upload P5-PC-c100-plain-s74 attempt 2 started.

- 2026-12-09T23:16:35.770993+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s74: 54 files.

- 2026-12-09T23:16:35.901923+00:00 — P5 upload P5-PC-c10-plain-s81 attempt 1 started.

- 2026-12-09T23:17:04.475848+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s81: 54 files.

- 2026-12-09T23:17:28.919582+00:00 — TRAIN finished P5-PC-gtsrb-plain-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:17:28.950522+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:17:32.152090+00:00 — Launching TRAIN P5-PC-c100-plain-s82 attempt=1 GPU=1.

- 2026-12-09T23:17:32.201075+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s82 attempt=1 GPU=2.

- 2026-12-09T23:17:35.368137+00:00 — P5 upload P5-PC-gtsrb-plain-s81 attempt 1 started.

- 2026-12-09T23:18:05.281267+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s81: 54 files.

- 2026-12-09T23:18:05.425410+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s81 attempt 1 started.

- 2026-12-09T23:18:09.276438+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:18:13.243236+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s82 attempt=1 GPU=3.

- 2026-12-09T23:18:34.184408+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s81: 54 files.

- 2026-12-09T23:19:04.793589+00:00 — P5 upload P5-PC-c10-plain-vgg-s81 attempt 1 started.

- 2026-12-09T23:19:33.798165+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s81: 54 files.

- 2026-12-09T23:19:47.036489+00:00 — TRAIN finished P5-PC-c100-plain-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:19:47.069541+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:19:50.800655+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s82 attempt=1 GPU=0.

- 2026-12-09T23:19:50.847971+00:00 — Launching TRAIN P5-PC-c10-plain-s83 attempt=1 GPU=3.

- 2026-12-09T23:20:04.703276+00:00 — P5 upload P5-PC-c100-plain-s81 attempt 1 started.

- 2026-12-09T23:20:38.416651+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s81: 54 files.

- 2026-12-09T23:20:38.568053+00:00 — P5 upload P5-PC-c100-plain-vgg-s81 attempt 1 started.

- 2026-12-09T23:21:08.326045+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s81: 54 files.

- 2026-12-09T23:22:09.114451+00:00 — P5 upload P5-PC-c10-plain-vgg-s82 attempt 1 started.

- 2026-12-09T23:22:20.266862+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:22:20.289417+00:00 — TRAIN finished P5-PC-c10-plain-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:22:23.274973+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s83 attempt=1 GPU=1.

- 2026-12-09T23:22:23.322879+00:00 — Launching TRAIN P5-PC-c100-plain-s83 attempt=1 GPU=2.

- 2026-12-09T23:22:38.368686+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s82: 54 files.

- 2026-12-09T23:23:00.420212+00:00 — TRAIN finished P5-PC-gtsrb-plain-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:23:03.347301+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s83 attempt=1 GPU=3.

- 2026-12-09T23:23:09.341989+00:00 — P5 upload P5-PC-c10-plain-s82 attempt 1 started.

- 2026-12-09T23:23:37.841757+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s82: 54 files.

- 2026-12-09T23:23:37.981839+00:00 — P5 upload P5-PC-gtsrb-plain-s82 attempt 1 started.

- 2026-12-09T23:23:40.213438+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:23:43.778193+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s83 attempt=1 GPU=2.

- 2026-12-09T23:24:07.330924+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s82: 54 files.

- 2026-12-09T23:24:38.062998+00:00 — P5 upload P5-PC-c100-plain-vgg-s82 attempt 1 started.

- 2026-12-09T23:24:49.224344+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:24:53.052446+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s83 attempt=1 GPU=0.

- 2026-12-09T23:25:08.610540+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s82: 54 files.

- 2026-12-09T23:25:32.508806+00:00 — TRAIN finished P5-PC-c100-plain-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:25:35.428601+00:00 — Launching TRAIN P5-PC-c10-plain-s84 attempt=1 GPU=1.

- 2026-12-09T23:25:39.554898+00:00 — P5 upload P5-PC-c100-plain-s82 attempt 1 started.

- 2026-12-09T23:26:08.849067+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s82: 54 files.

- 2026-12-09T23:26:08.992902+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s82 attempt 1 started.

- 2026-12-09T23:26:39.485628+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s82: 54 files.

- 2026-12-09T23:27:50.513484+00:00 — TRAIN finished P5-PC-c10-plain-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:27:53.579755+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s84 attempt=1 GPU=3.

- 2026-12-09T23:28:10.773444+00:00 — P5 upload P5-PC-c10-plain-s83 attempt 1 started.

- 2026-12-09T23:28:17.529837+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:28:20.306204+00:00 — Launching TRAIN P5-PC-c100-plain-s84 attempt=1 GPU=1.

- 2026-12-09T23:28:39.736330+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s83: 54 files.

- 2026-12-09T23:28:39.915407+00:00 — P5 upload P5-PC-c10-plain-vgg-s83 attempt 1 started.

- 2026-12-09T23:28:45.028520+00:00 — TRAIN finished P5-PC-gtsrb-plain-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:28:48.444601+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s84 attempt=1 GPU=2.

- 2026-12-09T23:29:08.229085+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s83: 54 files.

- 2026-12-09T23:29:12.138518+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:29:15.115177+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s84 attempt=1 GPU=3.

- 2026-12-09T23:29:39.314386+00:00 — P5 upload P5-PC-c100-plain-vgg-s83 attempt 1 started.

- 2026-12-09T23:29:52.586740+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:29:56.075064+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s84 attempt=1 GPU=0.

- 2026-12-09T23:30:06.418952+00:00 — TRAIN finished P5-PC-c100-plain-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:30:10.618235+00:00 — Launching TRAIN P5-PC-c10-plain-s85 attempt=1 GPU=2.

- 2026-12-09T23:30:11.719609+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s83: 54 files.

- 2026-12-09T23:30:11.879885+00:00 — P5 upload P5-PC-gtsrb-plain-s83 attempt 1 started.

- 2026-12-09T23:30:41.323081+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s83: 54 files.

- 2026-12-09T23:31:12.334074+00:00 — P5 upload P5-PC-c100-plain-s83 attempt 1 started.

- 2026-12-09T23:32:37.244921+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s83: 54 files.

- 2026-12-09T23:32:37.405751+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s83 attempt 1 started.

- 2026-12-09T23:33:07.492462+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s83: 54 files.

- 2026-12-09T23:33:53.379650+00:00 — TRAIN finished P5-PC-c10-plain-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:33:53.393031+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:33:53.396322+00:00 — TRAIN finished P5-PC-gtsrb-plain-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:33:56.049596+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s85 attempt=1 GPU=1.

- 2026-12-09T23:33:56.106078+00:00 — Launching TRAIN P5-PC-c100-plain-s85 attempt=1 GPU=3.

- 2026-12-09T23:33:56.157292+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s85 attempt=1 GPU=3.

- 2026-12-09T23:34:09.286783+00:00 — P5 upload P5-PC-c10-plain-s84 attempt 1 started.

- 2026-12-09T23:34:20.235668+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:34:24.335681+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s85 attempt=1 GPU=0.

- 2026-12-09T23:34:38.132658+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s84: 54 files.

- 2026-12-09T23:34:38.284648+00:00 — P5 upload P5-PC-c10-plain-vgg-s84 attempt 1 started.

- 2026-12-09T23:35:03.652589+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:35:06.717232+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s85 attempt=1 GPU=2.

- 2026-12-09T23:35:19.667116+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s84: 54 files.

- 2026-12-09T23:35:19.795083+00:00 — P5 upload P5-PC-gtsrb-plain-s84 attempt 1 started.

- 2026-12-09T23:35:49.145317+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s84: 54 files.

- 2026-12-09T23:35:49.292055+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s84 attempt 1 started.

- 2026-12-09T23:36:18.683746+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s84: 54 files.

- 2026-12-09T23:36:41.017944+00:00 — TRAIN finished P5-PC-c100-plain-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:36:44.496931+00:00 — Launching TRAIN P5-PC-c10-plain-s86 attempt=1 GPU=1.

- 2026-12-09T23:36:49.578806+00:00 — P5 upload P5-PC-c100-plain-s84 attempt 1 started.

- 2026-12-09T23:37:18.978338+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s84: 54 files.

- 2026-12-09T23:37:19.114319+00:00 — P5 upload P5-PC-c100-plain-vgg-s84 attempt 1 started.

- 2026-12-09T23:37:48.204653+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s84: 54 files.

- 2026-12-09T23:38:03.833018+00:00 — TRAIN finished P5-PC-c10-plain-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:38:06.907430+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s86 attempt=1 GPU=2.

- 2026-12-09T23:38:18.750473+00:00 — P5 upload P5-PC-c10-plain-s85 attempt 1 started.

- 2026-12-09T23:38:31.320580+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:38:35.494981+00:00 — Launching TRAIN P5-PC-c100-plain-s86 attempt=1 GPU=2.

- 2026-12-09T23:38:48.465047+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s85: 54 files.

- 2026-12-09T23:39:13.052122+00:00 — TRAIN finished P5-PC-gtsrb-plain-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:39:17.271225+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s86 attempt=1 GPU=0.

- 2026-12-09T23:39:19.379874+00:00 — P5 upload P5-PC-gtsrb-plain-s85 attempt 1 started.

- 2026-12-09T23:39:47.675220+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s85: 54 files.

- 2026-12-09T23:39:47.812892+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s85 attempt 1 started.

- 2026-12-09T23:40:08.631682+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:40:11.849904+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s86 attempt=1 GPU=1.

- 2026-12-09T23:40:18.758434+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s85: 54 files.

- 2026-12-09T23:40:22.168111+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:40:26.092133+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s86 attempt=1 GPU=3.

- 2026-12-09T23:40:50.009896+00:00 — P5 upload P5-PC-c10-plain-vgg-s85 attempt 1 started.

- 2026-12-09T23:41:20.100824+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s85: 54 files.

- 2026-12-09T23:41:20.292685+00:00 — P5 upload P5-PC-c100-plain-vgg-s85 attempt 1 started.

- 2026-12-09T23:41:21.782220+00:00 — Launching TRAIN P5-PC-c10-plain-s87 attempt=1 GPU=0.

- 2026-12-09T23:41:45.995215+00:00 — TRAIN finished P5-PC-c100-plain-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:41:48.223568+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s85: 54 files.

- 2026-12-09T23:41:48.999452+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s87 attempt=1 GPU=3.

- 2026-12-09T23:42:18.816635+00:00 — P5 upload P5-PC-c100-plain-s85 attempt 1 started.

- 2026-12-09T23:42:50.552822+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s85: 54 files.

- 2026-12-09T23:43:51.406236+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s86 attempt 1 started.

- 2026-12-09T23:43:58.662276+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:44:02.109210+00:00 — Launching TRAIN P5-PC-c100-plain-s87 attempt=1 GPU=3.

- 2026-12-09T23:44:12.436174+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:44:16.078251+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s87 attempt=1 GPU=2.

- 2026-12-09T23:44:21.842072+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s86: 54 files.

- 2026-12-09T23:44:26.457937+00:00 — TRAIN finished P5-PC-c10-plain-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:44:30.036872+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s87 attempt=1 GPU=1.

- 2026-12-09T23:44:52.835744+00:00 — P5 upload P5-PC-c10-plain-s86 attempt 1 started.

- 2026-12-09T23:45:08.126683+00:00 — TRAIN finished P5-PC-gtsrb-plain-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:45:08.136589+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:45:11.832011+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s87 attempt=1 GPU=0.

- 2026-12-09T23:45:11.885414+00:00 — Launching TRAIN P5-PC-c10-plain-s88 attempt=1 GPU=1.

- 2026-12-09T23:45:23.944395+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s86: 54 files.

- 2026-12-09T23:45:24.089712+00:00 — P5 upload P5-PC-c10-plain-vgg-s86 attempt 1 started.

- 2026-12-09T23:45:54.857382+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s86: 54 files.

- 2026-12-09T23:46:16.560076+00:00 — TRAIN finished P5-PC-c100-plain-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:46:20.313033+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s88 attempt=1 GPU=2.

- 2026-12-09T23:46:25.968953+00:00 — P5 upload P5-PC-c100-plain-s86 attempt 1 started.

- 2026-12-09T23:47:02.854216+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s86: 54 files.

- 2026-12-09T23:47:03.000097+00:00 — P5 upload P5-PC-c100-plain-vgg-s86 attempt 1 started.

- 2026-12-09T23:47:33.206490+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s86: 54 files.

- 2026-12-09T23:47:33.327321+00:00 — P5 upload P5-PC-gtsrb-plain-s86 attempt 1 started.

- 2026-12-09T23:47:37.142690+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:47:40.939084+00:00 — Launching TRAIN P5-PC-c100-plain-s88 attempt=1 GPU=3.

- 2026-12-09T23:48:02.072532+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s86: 54 files.

- 2026-12-09T23:48:31.897127+00:00 — TRAIN finished P5-PC-c10-plain-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:48:33.061845+00:00 — P5 upload P5-PC-c10-plain-s87 attempt 1 started.

- 2026-12-09T23:48:35.545099+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s88 attempt=1 GPU=0.

- 2026-12-09T23:48:59.663631+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:49:02.253668+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s87: 54 files.

- 2026-12-09T23:49:02.403836+00:00 — P5 upload P5-PC-c10-plain-vgg-s87 attempt 1 started.

- 2026-12-09T23:49:03.250869+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s88 attempt=1 GPU=0.

- 2026-12-09T23:49:13.625132+00:00 — TRAIN finished P5-PC-gtsrb-plain-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:49:16.887982+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s88 attempt=1 GPU=1.

- 2026-12-09T23:49:32.459773+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s87: 54 files.

- 2026-12-09T23:50:03.842623+00:00 — P5 upload P5-PC-c100-plain-vgg-s87 attempt 1 started.

- 2026-12-09T23:50:10.125398+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:50:13.750075+00:00 — Launching TRAIN P5-PC-c10-plain-s89 attempt=1 GPU=2.

- 2026-12-09T23:50:33.586170+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s87: 54 files.

- 2026-12-09T23:50:33.710135+00:00 — P5 upload P5-PC-gtsrb-plain-s87 attempt 1 started.

- 2026-12-09T23:51:02.805728+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s87: 54 files.

- 2026-12-09T23:51:02.953253+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s87 attempt 1 started.

- 2026-12-09T23:51:32.999014+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s87: 54 files.

- 2026-12-09T23:51:59.964659+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:51:59.969633+00:00 — TRAIN finished P5-PC-c100-plain-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:52:03.129091+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s89 attempt=1 GPU=2.

- 2026-12-09T23:52:03.181068+00:00 — Launching TRAIN P5-PC-c100-plain-s89 attempt=1 GPU=3.

- 2026-12-09T23:52:03.948316+00:00 — P5 upload P5-PC-c100-plain-s87 attempt 1 started.

- 2026-12-09T23:52:33.020732+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s87: 54 files.

- 2026-12-09T23:52:33.168630+00:00 — P5 upload P5-PC-c10-plain-vgg-s88 attempt 1 started.

- 2026-12-09T23:52:54.910589+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:52:57.851563+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s89 attempt=1 GPU=1.

- 2026-12-09T23:53:01.905768+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s88: 54 files.

- 2026-12-09T23:53:08.187407+00:00 — TRAIN finished P5-PC-c10-plain-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:53:12.426325+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s89 attempt=1 GPU=1.

- 2026-12-09T23:53:22.792367+00:00 — TRAIN finished P5-PC-gtsrb-plain-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:53:27.279040+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s89 attempt=1 GPU=0.

- 2026-12-09T23:53:33.145779+00:00 — P5 upload P5-PC-c10-plain-s88 attempt 1 started.

- 2026-12-09T23:54:02.350991+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s88: 54 files.

- 2026-12-09T23:54:02.478175+00:00 — P5 upload P5-PC-gtsrb-plain-s88 attempt 1 started.

- 2026-12-09T23:54:17.894654+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:54:21.592427+00:00 — Launching TRAIN P5-PC-c10-plain-s90 attempt=1 GPU=0.

- 2026-12-09T23:54:31.791518+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s88: 54 files.

- 2026-12-09T23:54:31.935685+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s88 attempt 1 started.

- 2026-12-09T23:55:02.392827+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s88: 54 files.

- 2026-12-09T23:55:33.014728+00:00 — P5 upload P5-PC-c100-plain-vgg-s88 attempt 1 started.

- 2026-12-09T23:55:56.130694+00:00 — TRAIN finished P5-PC-c100-plain-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:55:59.475703+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s90 attempt=1 GPU=3.

- 2026-12-09T23:56:03.316700+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s88: 54 files.

- 2026-12-09T23:56:33.844925+00:00 — P5 upload P5-PC-c100-plain-s88 attempt 1 started.

- 2026-12-09T23:57:03.704652+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s88: 54 files.

- 2026-12-09T23:57:05.060564+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:57:08.751270+00:00 — Launching TRAIN P5-PC-c100-plain-s90 attempt=1 GPU=0.

- 2026-12-09T23:57:34.367037+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s89 attempt 1 started.

- 2026-12-09T23:58:00.646564+00:00 — TRAIN finished P5-PC-c10-plain-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:58:00.670430+00:00 — TRAIN finished P5-PC-gtsrb-plain-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:58:03.286058+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s89: 54 files.

- 2026-12-09T23:58:03.884530+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s90 attempt=1 GPU=1.

- 2026-12-09T23:58:03.928182+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s90 attempt=1 GPU=2.

- 2026-12-09T23:58:14.290018+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:58:17.974855+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s90 attempt=1 GPU=2.

- 2026-12-09T23:58:34.573756+00:00 — P5 upload P5-PC-c10-plain-s89 attempt 1 started.

- 2026-12-09T23:58:43.119354+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:58:46.841789+00:00 — Launching TRAIN P5-PC-c10-plain-s91 attempt=1 GPU=1.

- 2026-12-09T23:59:03.494569+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s89: 54 files.

- 2026-12-09T23:59:03.647146+00:00 — P5 upload P5-PC-c10-plain-vgg-s89 attempt 1 started.

- 2026-12-09T23:59:32.705815+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s89: 54 files.

- 2026-12-09T23:59:32.837364+00:00 — P5 upload P5-PC-gtsrb-plain-s89 attempt 1 started.

- 2026-12-10T00:00:01.202643+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s89: 54 files.

- 2026-12-10T00:00:06.878821+00:00 — TRAIN finished P5-PC-c100-plain-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:00:10.691775+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s91 attempt=1 GPU=3.

- 2026-12-10T00:00:32.230370+00:00 — P5 upload P5-PC-c100-plain-s89 attempt 1 started.

- 2026-12-10T00:01:03.200886+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s89: 54 files.

- 2026-12-10T00:01:03.341193+00:00 — P5 upload P5-PC-c100-plain-vgg-s89 attempt 1 started.

- 2026-12-10T00:01:36.331325+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s89: 54 files.

- 2026-12-10T00:01:55.916777+00:00 — TRAIN finished P5-PC-c10-plain-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:01:55.924973+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:01:55.979686+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:01:59.167022+00:00 — Launching TRAIN P5-PC-c100-plain-s91 attempt=1 GPU=0.

- 2026-12-10T00:01:59.225173+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s91 attempt=1 GPU=2.

- 2026-12-10T00:01:59.277351+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s91 attempt=1 GPU=3.

- 2026-12-10T00:02:07.599891+00:00 — P5 upload P5-PC-c10-plain-s90 attempt 1 started.

- 2026-12-10T00:02:23.340411+00:00 — TRAIN finished P5-PC-gtsrb-plain-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:02:26.798798+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s91 attempt=1 GPU=2.

- 2026-12-10T00:02:37.919269+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s90: 54 files.

- 2026-12-10T00:02:38.067054+00:00 — P5 upload P5-PC-c10-plain-vgg-s90 attempt 1 started.

- 2026-12-10T00:03:08.274471+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s90: 54 files.

- 2026-12-10T00:03:08.418461+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s90 attempt 1 started.

- 2026-12-10T00:03:39.077273+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s90: 54 files.

- 2026-12-10T00:04:01.445841+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:04:05.001005+00:00 — Launching TRAIN P5-PC-c10-plain-s92 attempt=1 GPU=1.

- 2026-12-10T00:04:09.988857+00:00 — P5 upload P5-PC-c100-plain-vgg-s90 attempt 1 started.

- 2026-12-10T00:04:41.938483+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s90: 54 files.

- 2026-12-10T00:04:42.059937+00:00 — P5 upload P5-PC-gtsrb-plain-s90 attempt 1 started.

- 2026-12-10T00:04:57.368960+00:00 — TRAIN finished P5-PC-c100-plain-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:05:01.912072+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s92 attempt=1 GPU=0.

- 2026-12-10T00:05:17.356063+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s90: 54 files.

- 2026-12-10T00:05:47.960746+00:00 — P5 upload P5-PC-c100-plain-s90 attempt 1 started.

- 2026-12-10T00:06:06.966785+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:06:10.551930+00:00 — Launching TRAIN P5-PC-c100-plain-s92 attempt=1 GPU=2.

- 2026-12-10T00:06:18.802467+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s90: 54 files.

- 2026-12-10T00:06:20.904404+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:06:20.923923+00:00 — TRAIN finished P5-PC-gtsrb-plain-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:06:24.623512+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s92 attempt=1 GPU=3.

- 2026-12-10T00:06:24.680081+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s92 attempt=1 GPU=3.

- 2026-12-10T00:06:48.732667+00:00 — TRAIN finished P5-PC-c10-plain-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:06:50.826159+00:00 — P5 upload P5-PC-c10-plain-s91 attempt 1 started.

- 2026-12-10T00:06:52.343463+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s92 attempt=1 GPU=1.

- 2026-12-10T00:07:16.724755+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:07:19.835515+00:00 — Launching TRAIN P5-PC-c10-plain-s93 attempt=1 GPU=2.

- 2026-12-10T00:07:20.517458+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s91: 54 files.

- 2026-12-10T00:07:20.698843+00:00 — P5 upload P5-PC-c10-plain-vgg-s91 attempt 1 started.

- 2026-12-10T00:07:52.254783+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s91: 54 files.

- 2026-12-10T00:07:52.415707+00:00 — P5 upload P5-PC-gtsrb-plain-s91 attempt 1 started.

- 2026-12-10T00:08:22.816449+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s91: 54 files.

- 2026-12-10T00:08:23.011148+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s91 attempt 1 started.

- 2026-12-10T00:08:52.612615+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s91: 54 files.

- 2026-12-10T00:09:21.305613+00:00 — TRAIN finished P5-PC-c100-plain-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:09:23.520835+00:00 — P5 upload P5-PC-c100-plain-s91 attempt 1 started.

- 2026-12-10T00:09:25.198517+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s93 attempt=1 GPU=0.

- 2026-12-10T00:09:54.542848+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s91: 54 files.

- 2026-12-10T00:09:54.693523+00:00 — P5 upload P5-PC-c100-plain-vgg-s91 attempt 1 started.

- 2026-12-10T00:10:29.623966+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:10:32.160012+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s91: 54 files.

- 2026-12-10T00:10:33.382554+00:00 — Launching TRAIN P5-PC-c100-plain-s93 attempt=1 GPU=1.

- 2026-12-10T00:10:57.026738+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:11:00.586403+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s93 attempt=1 GPU=0.

- 2026-12-10T00:11:03.558391+00:00 — P5 upload P5-PC-c10-plain-vgg-s92 attempt 1 started.

- 2026-12-10T00:11:10.948236+00:00 — TRAIN finished P5-PC-gtsrb-plain-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:11:15.253013+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s93 attempt=1 GPU=3.

- 2026-12-10T00:11:34.350494+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s92: 54 files.

- 2026-12-10T00:11:34.469257+00:00 — P5 upload P5-PC-gtsrb-plain-s92 attempt 1 started.

- 2026-12-10T00:11:40.546585+00:00 — TRAIN finished P5-PC-c10-plain-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:11:44.371296+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s93 attempt=1 GPU=1.

- 2026-12-10T00:12:06.762105+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s92: 54 files.

- 2026-12-10T00:12:06.928824+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s92 attempt 1 started.

- 2026-12-10T00:12:09.556844+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:12:13.138163+00:00 — Launching TRAIN P5-PC-c10-plain-s94 attempt=1 GPU=3.

- 2026-12-10T00:12:38.266051+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s92: 54 files.

- 2026-12-10T00:13:09.236757+00:00 — P5 upload P5-PC-c10-plain-s92 attempt 1 started.

- 2026-12-10T00:13:38.429592+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s92: 54 files.

- 2026-12-10T00:13:38.572300+00:00 — P5 upload P5-PC-c100-plain-vgg-s92 attempt 1 started.

- 2026-12-10T00:14:08.657003+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s92: 54 files.

- 2026-12-10T00:14:16.081419+00:00 — TRAIN finished P5-PC-c100-plain-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:14:19.214475+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s94 attempt=1 GPU=2.

- 2026-12-10T00:14:39.196438+00:00 — P5 upload P5-PC-c100-plain-s92 attempt 1 started.

- 2026-12-10T00:14:57.624135+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:15:01.469720+00:00 — Launching TRAIN P5-PC-c100-plain-s94 attempt=1 GPU=0.

- 2026-12-10T00:15:09.228165+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s92: 54 files.

- 2026-12-10T00:15:25.982296+00:00 — TRAIN finished P5-PC-c10-plain-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:15:29.772997+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s94 attempt=1 GPU=2.

- 2026-12-10T00:15:40.107534+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:15:40.540266+00:00 — P5 upload P5-PC-c10-plain-s93 attempt 1 started.

- 2026-12-10T00:15:43.671223+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s94 attempt=1 GPU=1.

- 2026-12-10T00:16:07.969878+00:00 — TRAIN finished P5-PC-gtsrb-plain-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:16:10.072693+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s93: 54 files.

- 2026-12-10T00:16:10.211162+00:00 — P5 upload P5-PC-c10-plain-vgg-s93 attempt 1 started.

- 2026-12-10T00:16:12.454273+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s94 attempt=1 GPU=3.

- 2026-12-10T00:16:36.801887+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:16:39.447601+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s93: 54 files.

- 2026-12-10T00:16:39.587572+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s93 attempt 1 started.

- 2026-12-10T00:16:41.157896+00:00 — Launching TRAIN P5-PC-c10-plain-s95 attempt=1 GPU=0.

- 2026-12-10T00:17:08.782953+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s93: 54 files.

- 2026-12-10T00:17:39.685182+00:00 — P5 upload P5-PC-c100-plain-vgg-s93 attempt 1 started.

- 2026-12-10T00:18:09.933149+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s93: 54 files.

- 2026-12-10T00:18:10.054389+00:00 — P5 upload P5-PC-gtsrb-plain-s93 attempt 1 started.

- 2026-12-10T00:18:29.676757+00:00 — TRAIN finished P5-PC-c100-plain-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:18:33.077726+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s95 attempt=1 GPU=1.

- 2026-12-10T00:18:39.949427+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s93: 54 files.

- 2026-12-10T00:19:10.579205+00:00 — P5 upload P5-PC-c100-plain-s93 attempt 1 started.

- 2026-12-10T00:19:39.376119+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s93: 54 files.

- 2026-12-10T00:19:53.659441+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:19:57.503913+00:00 — Launching TRAIN P5-PC-c100-plain-s95 attempt=1 GPU=3.

- 2026-12-10T00:20:07.827772+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:20:07.882116+00:00 — TRAIN finished P5-PC-c10-plain-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:20:10.715734+00:00 — P5 upload P5-PC-c10-plain-s94 attempt 1 started.

- 2026-12-10T00:20:11.283379+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s95 attempt=1 GPU=2.

- 2026-12-10T00:20:11.339086+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s95 attempt=1 GPU=3.

- 2026-12-10T00:20:21.700714+00:00 — TRAIN finished P5-PC-gtsrb-plain-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:20:25.541420+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s95 attempt=1 GPU=1.

- 2026-12-10T00:20:41.518905+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s94: 54 files.

- 2026-12-10T00:20:41.663236+00:00 — P5 upload P5-PC-c10-plain-vgg-s94 attempt 1 started.

- 2026-12-10T00:21:13.461922+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s94: 54 files.

- 2026-12-10T00:21:13.604819+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s94 attempt 1 started.

- 2026-12-10T00:21:17.987964+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:21:21.573102+00:00 — Launching TRAIN P5-PC-c10-plain-s96 attempt=1 GPU=2.

- 2026-12-10T00:21:43.472476+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s94: 54 files.

- 2026-12-10T00:22:14.446532+00:00 — P5 upload P5-PC-c100-plain-vgg-s94 attempt 1 started.

- 2026-12-10T00:22:42.913466+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s94: 54 files.

- 2026-12-10T00:22:43.041216+00:00 — P5 upload P5-PC-gtsrb-plain-s94 attempt 1 started.

- 2026-12-10T00:22:55.270547+00:00 — TRAIN finished P5-PC-c100-plain-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:22:59.255756+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s96 attempt=1 GPU=0.

- 2026-12-10T00:23:13.708242+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s94: 54 files.

- 2026-12-10T00:23:44.313090+00:00 — P5 upload P5-PC-c100-plain-s94 attempt 1 started.

- 2026-12-10T00:24:05.031762+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:24:05.034425+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:24:09.017929+00:00 — Launching TRAIN P5-PC-c100-plain-s96 attempt=1 GPU=1.

- 2026-12-10T00:24:09.070965+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s96 attempt=1 GPU=1.

- 2026-12-10T00:24:13.878429+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s94: 54 files.

- 2026-12-10T00:24:19.429627+00:00 — TRAIN finished P5-PC-c10-plain-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:24:23.389894+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s96 attempt=1 GPU=0.

- 2026-12-10T00:24:45.123768+00:00 — P5 upload P5-PC-c10-plain-s95 attempt 1 started.

- 2026-12-10T00:25:16.375082+00:00 — TRAIN finished P5-PC-gtsrb-plain-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:25:16.706375+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s95: 54 files.

- 2026-12-10T00:25:16.852154+00:00 — P5 upload P5-PC-c10-plain-vgg-s95 attempt 1 started.

- 2026-12-10T00:25:19.891774+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s96 attempt=1 GPU=3.

- 2026-12-10T00:25:47.985141+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s95: 54 files.

- 2026-12-10T00:25:48.134033+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s95 attempt 1 started.

- 2026-12-10T00:26:12.074700+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:26:15.736167+00:00 — Launching TRAIN P5-PC-c10-plain-s97 attempt=1 GPU=2.

- 2026-12-10T00:27:36.946325+00:00 — TRAIN finished P5-PC-c100-plain-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:27:40.370656+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s97 attempt=1 GPU=3.

- 2026-12-10T00:27:57.860020+00:00 — P5 upload failed P5-PC-gtsrb-plain-vgg-s95: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-10T00:28:29.094621+00:00 — P5 upload P5-PC-c100-plain-s95 attempt 1 started.

- 2026-12-10T00:28:47.435891+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:28:47.452019+00:00 — TRAIN finished P5-PC-gtsrb-plain-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:28:51.399678+00:00 — Launching TRAIN P5-PC-c100-plain-s97 attempt=1 GPU=0.

- 2026-12-10T00:28:51.458024+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s97 attempt=1 GPU=3.

- 2026-12-10T00:28:58.454631+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s95: 54 files.

- 2026-12-10T00:28:58.601744+00:00 — P5 upload P5-PC-c100-plain-vgg-s95 attempt 1 started.

- 2026-12-10T00:29:01.873571+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:29:05.524234+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s97 attempt=1 GPU=0.

- 2026-12-10T00:29:15.895710+00:00 — TRAIN finished P5-PC-c10-plain-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:29:19.253291+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s97 attempt=1 GPU=2.

- 2026-12-10T00:29:28.057209+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s95: 54 files.

- 2026-12-10T00:29:28.183708+00:00 — P5 upload P5-PC-gtsrb-plain-s95 attempt 1 started.

- 2026-12-10T00:29:57.494703+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s95: 54 files.

- 2026-12-10T00:30:28.560944+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:30:29.574819+00:00 — P5 upload P5-PC-c10-plain-s96 attempt 1 started.

- 2026-12-10T00:30:32.160747+00:00 — Launching TRAIN P5-PC-c10-plain-s98 attempt=1 GPU=1.

- 2026-12-10T00:30:59.743908+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s96: 54 files.

- 2026-12-10T00:30:59.888521+00:00 — P5 upload P5-PC-c10-plain-vgg-s96 attempt 1 started.

- 2026-12-10T00:31:31.521205+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s96: 54 files.

- 2026-12-10T00:31:31.673215+00:00 — P5 upload P5-PC-c100-plain-vgg-s96 attempt 1 started.

- 2026-12-10T00:31:55.403611+00:00 — TRAIN finished P5-PC-c100-plain-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:31:59.043774+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s98 attempt=1 GPU=1.

- 2026-12-10T00:32:05.403029+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s96: 54 files.

- 2026-12-10T00:32:05.537566+00:00 — P5 upload P5-PC-gtsrb-plain-s96 attempt 1 started.

- 2026-12-10T00:32:36.352834+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s96: 54 files.

- 2026-12-10T00:32:36.496888+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s96 attempt 1 started.

- 2026-12-10T00:33:05.672448+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:33:08.598071+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s96: 54 files.

- 2026-12-10T00:33:09.575513+00:00 — Launching TRAIN P5-PC-c100-plain-s98 attempt=1 GPU=2.

- 2026-12-10T00:33:19.976230+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:33:23.462186+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s98 attempt=1 GPU=3.

- 2026-12-10T00:33:40.164483+00:00 — P5 upload P5-PC-c100-plain-s96 attempt 1 started.

- 2026-12-10T00:33:47.751997+00:00 — TRAIN finished P5-PC-gtsrb-plain-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:33:52.167806+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s98 attempt=1 GPU=0.

- 2026-12-10T00:34:02.540392+00:00 — TRAIN finished P5-PC-c10-plain-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:34:06.077737+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s98 attempt=1 GPU=2.

- 2026-12-10T00:34:10.470155+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s96: 54 files.

- 2026-12-10T00:34:10.637283+00:00 — P5 upload P5-PC-c10-plain-vgg-s97 attempt 1 started.

- 2026-12-10T00:34:40.382272+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s97: 54 files.

- 2026-12-10T00:34:40.557416+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s97 attempt 1 started.

- 2026-12-10T00:34:43.764040+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:34:47.119475+00:00 — Launching TRAIN P5-PC-c10-plain-s99 attempt=1 GPU=3.

- 2026-12-10T00:35:10.848317+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s97: 54 files.

- 2026-12-10T00:35:42.331337+00:00 — P5 upload P5-PC-c10-plain-s97 attempt 1 started.

- 2026-12-10T00:36:13.382044+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s97: 54 files.

- 2026-12-10T00:36:13.566595+00:00 — P5 upload P5-PC-c100-plain-vgg-s97 attempt 1 started.

- 2026-12-10T00:36:33.304461+00:00 — TRAIN finished P5-PC-c100-plain-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:36:37.454256+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s99 attempt=1 GPU=0.

- 2026-12-10T00:36:44.911341+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s97: 54 files.

- 2026-12-10T00:36:45.045762+00:00 — P5 upload P5-PC-gtsrb-plain-s97 attempt 1 started.

- 2026-12-10T00:37:15.731272+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s97: 54 files.

- 2026-12-10T00:37:46.383504+00:00 — P5 upload P5-PC-c100-plain-s97 attempt 1 started.

- 2026-12-10T00:37:56.784520+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:38:00.527590+00:00 — Launching TRAIN P5-PC-c100-plain-s99 attempt=1 GPU=2.

- 2026-12-10T00:38:10.901064+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:38:15.519535+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s99 attempt=1 GPU=1.

- 2026-12-10T00:38:16.378201+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s97: 54 files.

- 2026-12-10T00:38:25.869580+00:00 — TRAIN finished P5-PC-gtsrb-plain-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:38:25.921510+00:00 — TRAIN finished P5-PC-c10-plain-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:38:29.846776+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s99 attempt=1 GPU=0.

- 2026-12-10T00:38:29.887597+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s99 attempt=1 GPU=1.

- 2026-12-10T00:38:48.187072+00:00 — P5 upload P5-PC-c10-plain-s98 attempt 1 started.

- 2026-12-10T00:39:09.069798+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:39:13.938756+00:00 — Launching TRAIN P5-PC-c10-plain-s100 attempt=1 GPU=3.

- 2026-12-10T00:39:18.833233+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s98: 54 files.

- 2026-12-10T00:39:19.015549+00:00 — P5 upload P5-PC-c10-plain-vgg-s98 attempt 1 started.

- 2026-12-10T00:39:47.749127+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s98: 54 files.

- 2026-12-10T00:39:47.915037+00:00 — P5 upload P5-PC-gtsrb-plain-s98 attempt 1 started.

- 2026-12-10T00:40:17.449194+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s98: 54 files.

- 2026-12-10T00:40:17.624640+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s98 attempt 1 started.

- 2026-12-10T00:40:47.758185+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s98: 54 files.

- 2026-12-10T00:40:49.752008+00:00 — TRAIN finished P5-PC-c100-plain-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:40:54.104364+00:00 — Launching TRAIN P5-PC-c10-plain-vgg-s100 attempt=1 GPU=2.

- 2026-12-10T00:41:18.702114+00:00 — P5 upload P5-PC-c100-plain-s98 attempt 1 started.

- 2026-12-10T00:41:48.986782+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s98: 54 files.

- 2026-12-10T00:41:49.119326+00:00 — P5 upload P5-PC-c100-plain-vgg-s98 attempt 1 started.

- 2026-12-10T00:42:01.551024+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:42:05.355645+00:00 — Launching TRAIN P5-PC-c100-plain-s100 attempt=1 GPU=1.

- 2026-12-10T00:42:18.554992+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s98: 54 files.

- 2026-12-10T00:42:30.566574+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:42:34.375256+00:00 — Launching TRAIN P5-PC-c100-plain-vgg-s100 attempt=1 GPU=0.

- 2026-12-10T00:42:44.729731+00:00 — TRAIN finished P5-PC-gtsrb-plain-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:42:48.239804+00:00 — Launching TRAIN P5-PC-gtsrb-plain-s100 attempt=1 GPU=0.

- 2026-12-10T00:42:49.842242+00:00 — P5 upload P5-PC-c10-plain-vgg-s99 attempt 1 started.

- 2026-12-10T00:42:58.620190+00:00 — TRAIN finished P5-PC-c10-plain-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:43:02.017743+00:00 — Launching TRAIN P5-PC-gtsrb-plain-vgg-s100 attempt=1 GPU=3.

- 2026-12-10T00:43:18.921328+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s99: 54 files.

- 2026-12-10T00:43:19.051959+00:00 — P5 upload P5-PC-gtsrb-plain-s99 attempt 1 started.

- 2026-12-10T00:43:40.218391+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:43:48.114674+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s99: 54 files.

- 2026-12-10T00:43:48.270779+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s99 attempt 1 started.

- 2026-12-10T00:44:17.628717+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s99: 54 files.

- 2026-12-10T00:44:48.525164+00:00 — P5 upload P5-PC-c10-plain-s99 attempt 1 started.

- 2026-12-10T00:45:18.635435+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s99: 54 files.

- 2026-12-10T00:45:18.780419+00:00 — P5 upload P5-PC-c100-plain-vgg-s99 attempt 1 started.

- 2026-12-10T00:45:46.302691+00:00 — TRAIN finished P5-PC-c100-plain-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:45:49.132106+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s99: 54 files.

- 2026-12-10T00:46:19.762589+00:00 — P5 upload P5-PC-c100-plain-s99 attempt 1 started.

- 2026-12-10T00:46:43.242734+00:00 — TRAIN finished P5-PC-gtsrb-plain-vgg-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:46:53.984341+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s99: 54 files.

- 2026-12-10T00:46:56.993117+00:00 — TRAIN finished P5-PC-c10-plain-vgg-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:47:10.886624+00:00 — TRAIN finished P5-PC-c10-plain-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:47:10.922291+00:00 — TRAIN finished P5-PC-gtsrb-plain-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:47:25.707221+00:00 — P5 upload P5-PC-c10-plain-s100 attempt 1 started.

- 2026-12-10T00:47:56.567545+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-s100: 54 files.

- 2026-12-10T00:47:56.718308+00:00 — P5 upload P5-PC-c10-plain-vgg-s100 attempt 1 started.

- 2026-12-10T00:48:05.287952+00:00 — TRAIN finished P5-PC-c100-plain-vgg-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:48:05.320341+00:00 — TRAIN finished P5-PC-c100-plain-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T00:48:05.805601+00:00 — P5-PCX-c10-plain-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:05.971062+00:00 — P5-PCX-c10-plain-vgg-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.128195+00:00 — P5-PCX-c100-plain-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.284332+00:00 — P5-PCX-c100-plain-vgg-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.440717+00:00 — P5-PCX-gtsrb-plain-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.600985+00:00 — P5-PCX-gtsrb-plain-vgg-s101 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.764266+00:00 — P5-PCX-c10-plain-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:06.933041+00:00 — P5-PCX-c10-plain-vgg-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.103639+00:00 — P5-PCX-c100-plain-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.269755+00:00 — P5-PCX-c100-plain-vgg-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.436248+00:00 — P5-PCX-gtsrb-plain-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.597140+00:00 — P5-PCX-gtsrb-plain-vgg-s102 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.754690+00:00 — P5-PCX-c10-plain-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:07.913851+00:00 — P5-PCX-c10-plain-vgg-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.081786+00:00 — P5-PCX-c100-plain-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.249239+00:00 — P5-PCX-c100-plain-vgg-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.423354+00:00 — P5-PCX-gtsrb-plain-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.589383+00:00 — P5-PCX-gtsrb-plain-vgg-s103 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.747851+00:00 — P5-PCX-c10-plain-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:08.908692+00:00 — P5-PCX-c10-plain-vgg-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.079938+00:00 — P5-PCX-c100-plain-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.248957+00:00 — P5-PCX-c100-plain-vgg-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.414794+00:00 — P5-PCX-gtsrb-plain-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.583056+00:00 — P5-PCX-gtsrb-plain-vgg-s104 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.750787+00:00 — P5-PCX-c10-plain-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:09.914108+00:00 — P5-PCX-c10-plain-vgg-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:10.073080+00:00 — P5-PCX-c100-plain-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:10.234405+00:00 — P5-PCX-c100-plain-vgg-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:10.396582+00:00 — P5-PCX-gtsrb-plain-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:10.558438+00:00 — P5-PCX-gtsrb-plain-vgg-s105 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T00:48:21.698898+00:00 — P5 generation finished; closed P4 budget pause and released owned P4 launch hold. P5 uploader continues.

- 2026-12-10T00:48:21.878630+00:00 — P5 generation terminal for all registered slots; uploader continues until remote verification.

- 2026-12-10T00:48:26.125071+00:00 — P5 uploaded and remotely verified P5-PC-c10-plain-vgg-s100: 54 files.

- 2026-12-10T00:48:26.258717+00:00 — P5 upload P5-PC-gtsrb-plain-s100 attempt 1 started.

- 2026-12-10T00:48:55.110756+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-s100: 54 files.

- 2026-12-10T00:48:55.258985+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s100 attempt 1 started.

- 2026-12-10T00:49:30.824505+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s100: 54 files.

- 2026-12-10T00:50:02.070611+00:00 — P5 upload P5-PC-c100-plain-s100 attempt 1 started.

- 2026-12-10T00:50:31.970564+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-s100: 54 files.

- 2026-12-10T00:50:32.119557+00:00 — P5 upload P5-PC-c100-plain-vgg-s100 attempt 1 started.

- 2026-12-10T00:51:01.369481+00:00 — P5 uploaded and remotely verified P5-PC-c100-plain-vgg-s100: 54 files.

- 2026-12-10T00:51:01.425283+00:00 — P5 upload P5-PCX-c10-plain-s101 attempt 1 started.

- 2026-12-10T00:51:10.582887+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-s101: 5 files.

- 2026-12-10T00:51:10.646633+00:00 — P5 upload P5-PCX-c10-plain-vgg-s101 attempt 1 started.

- 2026-12-10T00:51:19.494837+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-vgg-s101: 5 files.

- 2026-12-10T00:51:19.563107+00:00 — P5 upload P5-PCX-c100-plain-s101 attempt 1 started.

- 2026-12-10T00:51:27.408873+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-s101: 5 files.

- 2026-12-10T00:51:27.464191+00:00 — P5 upload P5-PCX-c100-plain-vgg-s101 attempt 1 started.

- 2026-12-10T00:51:35.566414+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-vgg-s101: 5 files.

- 2026-12-10T00:52:05.800678+00:00 — P5 upload P5-PCX-gtsrb-plain-s101 attempt 1 started.

- 2026-12-10T00:52:14.202314+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-s101: 5 files.

- 2026-12-10T00:52:14.261573+00:00 — P5 upload P5-PCX-gtsrb-plain-vgg-s101 attempt 1 started.

- 2026-12-10T00:52:22.365405+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-vgg-s101: 5 files.

- 2026-12-10T00:52:22.428070+00:00 — P5 upload P5-PCX-c10-plain-s102 attempt 1 started.

- 2026-12-10T00:52:30.630554+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-s102: 5 files.

- 2026-12-10T00:52:30.691549+00:00 — P5 upload P5-PCX-c10-plain-vgg-s102 attempt 1 started.

- 2026-12-10T00:52:39.749109+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-vgg-s102: 5 files.

- 2026-12-10T00:52:39.810351+00:00 — P5 upload P5-PCX-c100-plain-s102 attempt 1 started.

- 2026-12-10T00:52:48.212247+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-s102: 5 files.

- 2026-12-10T00:52:48.277238+00:00 — P5 upload P5-PCX-c100-plain-vgg-s102 attempt 1 started.

- 2026-12-10T00:52:56.230496+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-vgg-s102: 5 files.

- 2026-12-10T00:53:26.468757+00:00 — P5 upload P5-PCX-gtsrb-plain-s102 attempt 1 started.

- 2026-12-10T00:53:34.771687+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-s102: 5 files.

- 2026-12-10T00:53:34.832123+00:00 — P5 upload P5-PCX-gtsrb-plain-vgg-s102 attempt 1 started.

- 2026-12-10T00:53:43.135316+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-vgg-s102: 5 files.

- 2026-12-10T00:53:43.197519+00:00 — P5 upload P5-PCX-c10-plain-s103 attempt 1 started.

- 2026-12-10T00:53:51.602530+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-s103: 5 files.

- 2026-12-10T00:53:51.658245+00:00 — P5 upload P5-PCX-c10-plain-vgg-s103 attempt 1 started.

- 2026-12-10T00:53:59.806374+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-vgg-s103: 5 files.

- 2026-12-10T00:53:59.868455+00:00 — P5 upload P5-PCX-c100-plain-s103 attempt 1 started.

- 2026-12-10T00:54:09.474524+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-s103: 5 files.

- 2026-12-10T00:54:09.534623+00:00 — P5 upload P5-PCX-c100-plain-vgg-s103 attempt 1 started.

- 2026-12-10T00:54:18.437370+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-vgg-s103: 5 files.

- 2026-12-10T00:54:48.675248+00:00 — P5 upload P5-PCX-gtsrb-plain-s103 attempt 1 started.

- 2026-12-10T00:54:57.329401+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-s103: 5 files.

- 2026-12-10T00:54:57.389290+00:00 — P5 upload P5-PCX-gtsrb-plain-vgg-s103 attempt 1 started.

- 2026-12-10T00:55:06.796502+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-vgg-s103: 5 files.

- 2026-12-10T00:55:06.860621+00:00 — P5 upload P5-PCX-c10-plain-s104 attempt 1 started.

- 2026-12-10T00:55:15.112578+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-s104: 5 files.

- 2026-12-10T00:55:15.174325+00:00 — P5 upload P5-PCX-c10-plain-vgg-s104 attempt 1 started.

- 2026-12-10T00:55:23.677744+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-vgg-s104: 5 files.

- 2026-12-10T00:55:23.739965+00:00 — P5 upload P5-PCX-c100-plain-s104 attempt 1 started.

- 2026-12-10T00:55:32.897075+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-s104: 5 files.

- 2026-12-10T00:55:32.961232+00:00 — P5 upload P5-PCX-c100-plain-vgg-s104 attempt 1 started.

- 2026-12-10T00:55:41.265217+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-vgg-s104: 5 files.

- 2026-12-10T00:56:11.496644+00:00 — P5 upload P5-PCX-gtsrb-plain-s104 attempt 1 started.

- 2026-12-10T00:56:20.252498+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-s104: 5 files.

- 2026-12-10T00:56:20.312334+00:00 — P5 upload P5-PCX-gtsrb-plain-vgg-s104 attempt 1 started.

- 2026-12-10T00:56:29.064165+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-vgg-s104: 5 files.

- 2026-12-10T00:56:29.127823+00:00 — P5 upload P5-PCX-c10-plain-s105 attempt 1 started.

- 2026-12-10T00:56:37.629297+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-s105: 5 files.

- 2026-12-10T00:56:37.691463+00:00 — P5 upload P5-PCX-c10-plain-vgg-s105 attempt 1 started.

- 2026-12-10T00:56:46.647250+00:00 — P5 uploaded and remotely verified P5-PCX-c10-plain-vgg-s105: 5 files.

- 2026-12-10T00:56:46.712255+00:00 — P5 upload P5-PCX-c100-plain-s105 attempt 1 started.

- 2026-12-10T00:56:55.111104+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-s105: 5 files.

- 2026-12-10T00:56:55.172454+00:00 — P5 upload P5-PCX-c100-plain-vgg-s105 attempt 1 started.

- 2026-12-10T00:57:04.022999+00:00 — P5 uploaded and remotely verified P5-PCX-c100-plain-vgg-s105: 5 files.

- 2026-12-10T00:57:34.266991+00:00 — P5 upload P5-PCX-gtsrb-plain-s105 attempt 1 started.

- 2026-12-10T00:57:42.774726+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-s105: 5 files.

- 2026-12-10T00:57:42.838784+00:00 — P5 upload P5-PCX-gtsrb-plain-vgg-s105 attempt 1 started.

- 2026-12-10T00:57:51.038589+00:00 — P5 uploaded and remotely verified P5-PCX-gtsrb-plain-vgg-s105: 5 files.

- 2026-12-10T00:58:21.354299+00:00 — P5 upload P5-PC-gtsrb-plain-vgg-s95 attempt 2 started.

- 2026-12-10T00:58:41.739980+00:00 — P5 uploaded and remotely verified P5-PC-gtsrb-plain-vgg-s95: 54 files.

- 2026-12-10T00:58:41.799687+00:00 — P5 upload PCX attempt 1 started.

- 2026-12-10T00:58:46.897630+00:00 — P5 uploaded and remotely verified PCX: 1 files.

- 2026-12-10T00:59:17.526996+00:00 — P5 upload PC attempt 1 started.

- 2026-12-10T00:59:24.177368+00:00 — P5 uploaded and remotely verified PC: 1 files.

- 2026-12-10T00:59:24.238858+00:00 — P5 upload campaign_complete attempt 1 started.

- 2026-12-10T00:59:33.895875+00:00 — P5 uploaded and remotely verified campaign_complete: 1 files.

- 2026-12-10T00:59:33.957480+00:00 — P5 all slot artifacts, group manifests and final campaign summary remotely verified.

- 2026-12-10T02:29:13.151089+00:00 — Final P5 observation at2026-12-10T02:27:14Z: PC600/600 VALID, all first attempt; PCX30 unused SKIPPED_CONDITION. All600 models, all slot artifacts, both group manifests and campaign summary remotely verified at00:59:33Z. Generation completed00:48:21Z (11h34m40s,63.54 worker-hours); P4 queue automatically resumed then. Audited600 production metadata records:40 epochs and registered SGD settings, hold flags and no detector/reserved-role evaluation. Prediction1/2/4 met; prediction3 within±.02 for the two published CIFAR100 historical medians, other four receiver comparisons pending. P4 now269 new VALID all verified,5 active and43 waiting; forecast centers Dec13 afternoon with broader tail to Dec14. See analysis.md.

- 2026-12-10T02:33Z Receiver: Drive _status/P5_A5000_20261209_001/complete.json (2026-12-10T00:48Z, 63.5 worker-hours) reports 600 VALID, 30 spares SKIPPED_CONDITION. User: "P5 600개 다 완료된것 같은데 이거 data폴더에 잘 정리해두자 다운받아서". Ingest started with scripts/ingest_p5.py (the code of ingest_p3p4.py). Kept on Drive only: attempts/*/model.pt (copy of model.pt) and epochs/**. All models get hold_unopened = True (real lock, REQUEST.md 7).
- 2026-12-10T05:17Z Receiver: ingest complete (scripts/ingest_p5.py).
  - SHA256 ok against the PC/PCX group MANIFESTs (7,200 files).
  - 600 seeds placed in Data/models/<arch>/<dataset>/Normal__SGD_PlainCE/P5-PC-*/ (model.pt, source_meta/, info.json).
  - verify_models 600/600 without errors; graphs s_resnet18_v1 / s_vgg16bn_v1. FP32 accuracy (min / median): R18 CIFAR-10 .919 / .928, CIFAR-100 .710 / .722, GTSRB .940 / .954; VGG .910 / .918, .675 / .688, .932 / .947. All above the floors.
  - MODEL_MANIFEST.csv +600 rows (backup MODEL_MANIFEST.before_P5_20261210.csv), all hold_unopened = True with the lock note. Data/README.md section 7.7 added. Delivery records in Data/catalogue_raw/late_deliveries_20261210_P5/.
  - The staging copy is deleted; receipt logs are in runs/P5_ingest_20261210/.
  - The 30 spare slots (SKIPPED_CONDITION) are not received.
