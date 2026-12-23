# P6 log (UTC, append only)

- 2026-12-10T10:24Z The receiver wrote REQUEST.md, prediction.md, make_slots.py and SLOTS.json (431 slots: QT 81 + QTX 28, TQ 48 + TQX 8, TB 100 + TBX 5, SQ 48 + SQX 8, SB 100 + SBX 5). User approval: see REQUEST.md.
- 2026-12-10T10:24Z Pushed (user: "명세서 push 최신화는 했나?"), master 2657d1d. A5000 can pull and start.

- 2026-12-10T10:58:59.678143+00:00 — Execution registration: P6 takes newly available capacity; preserve running P4 workers and pause remaining P4 wall allowance as in P5. Added source dispatch, native dataset registration, route audit, first-three failure gate, quotas and combined resource isolation. Nine CPU queue behavior tests passed before GPU work; source qualification remains pending.

- 2026-12-10T10:59:03.322077+00:00 — P6 candidate plan_v1.json registered:431 slots,377 main/54 spare; catalog audit skips53 absent-path slots, no substitutes. All main groups precede spares. Frozen inputs hashed; no GPU clock started.

- 2026-12-10T10:59:15.853411+00:00 — P6 CPU qualification start P6-QT-c100-ma8-s1 attempt001.

- 2026-12-10T10:59:15.853669+00:00 — P6 CPU qualification start P6-QT-c100-ma4-s1 attempt001.

- 2026-12-10T10:59:18.828600+00:00 — P6 CPU qualification PASS P6-QT-c100-ma8-s1: .

- 2026-12-10T10:59:18.830467+00:00 — P6 CPU qualification start P6-QT-c100-tian4-s1 attempt001.

- 2026-12-10T10:59:18.878494+00:00 — P6 CPU qualification PASS P6-QT-c100-ma4-s1: .

- 2026-12-10T10:59:18.879611+00:00 — P6 CPU qualification start P6-QT-c100-quanti-s1 attempt001.

- 2026-12-10T10:59:22.003926+00:00 — P6 CPU qualification PASS P6-QT-c100-tian4-s1: .

- 2026-12-10T10:59:22.005374+00:00 — P6 CPU qualification start P6-QT-c100-quanti4-s1 attempt001.

- 2026-12-10T10:59:25.310898+00:00 — P6 CPU qualification PASS P6-QT-c100-quanti-s1: .

- 2026-12-10T10:59:25.312793+00:00 — P6 CPU qualification start P6-QT-c100-tian8-vgg-s1 attempt001.

- 2026-12-10T10:59:27.781229+00:00 — P6 CPU qualification PASS P6-QT-c100-quanti4-s1: .

- 2026-12-10T10:59:27.782658+00:00 — P6 CPU qualification start P6-QT-c100-tian4-vgg-s1 attempt001.

- 2026-12-10T10:59:28.537156+00:00 — P6 CPU qualification PASS P6-QT-c100-tian8-vgg-s1: .

- 2026-12-10T10:59:28.539071+00:00 — P6 CPU qualification start P6-QT-c100-quanti-vgg-s1 attempt001.

- 2026-12-10T10:59:31.103555+00:00 — P6 CPU qualification PASS P6-QT-c100-tian4-vgg-s1: .

- 2026-12-10T10:59:31.104916+00:00 — P6 CPU qualification start P6-QT-c100-quanti4-vgg-s1 attempt001.

- 2026-12-10T10:59:33.368874+00:00 — P6 CPU qualification PASS P6-QT-c100-quanti-vgg-s1: .

- 2026-12-10T10:59:33.370198+00:00 — P6 CPU qualification start P6-QT-c100-quest4-vgg-s1 attempt001.

- 2026-12-10T10:59:36.981616+00:00 — P6 CPU qualification PASS P6-QT-c100-quanti4-vgg-s1: .

- 2026-12-10T10:59:36.983059+00:00 — P6 CPU qualification start P6-QT-gtsrb-ma4-s1 attempt001.

- 2026-12-10T10:59:37.750180+00:00 — P6 CPU qualification PASS P6-QT-c100-quest4-vgg-s1: .

- 2026-12-10T10:59:37.752087+00:00 — P6 CPU qualification start P6-QT-gtsrb-tian4-s1 attempt001.

- 2026-12-10T10:59:40.505603+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-ma4-s1: .

- 2026-12-10T10:59:40.506796+00:00 — P6 CPU qualification start P6-QT-gtsrb-quanti-s1 attempt001.

- 2026-12-10T10:59:40.925979+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-tian4-s1: .

- 2026-12-10T10:59:40.927920+00:00 — P6 CPU qualification start P6-QT-gtsrb-quanti4-s1 attempt001.

- 2026-12-10T10:59:44.781515+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quanti-s1: .

- 2026-12-10T10:59:44.783342+00:00 — P6 CPU qualification start P6-QT-gtsrb-quest8-s1 attempt001.

- 2026-12-10T10:59:45.356082+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quanti4-s1: .

- 2026-12-10T10:59:45.357839+00:00 — P6 CPU qualification start P6-QT-gtsrb-quest4-s1 attempt001.

- 2026-12-10T10:59:49.059559+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quest8-s1: .

- 2026-12-10T10:59:49.061312+00:00 — P6 CPU qualification start P6-QT-c10-ma8-vgg-s1 attempt001.

- 2026-12-10T10:59:49.485038+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quest4-s1: .

- 2026-12-10T10:59:49.486752+00:00 — P6 CPU qualification start P6-QT-c10-ma4-vgg-s1 attempt001.

- 2026-12-10T10:59:52.435288+00:00 — P6 CPU qualification PASS P6-QT-c10-ma8-vgg-s1: .

- 2026-12-10T10:59:52.437136+00:00 — P6 CPU qualification start P6-QT-c10-quanti-vgg-s1 attempt001.

- 2026-12-10T10:59:52.461814+00:00 — P6 CPU qualification PASS P6-QT-c10-ma4-vgg-s1: .

- 2026-12-10T10:59:52.463566+00:00 — P6 CPU qualification start P6-QT-c10-quest8-vgg-s1 attempt001.

- 2026-12-10T10:59:56.139785+00:00 — P6 CPU qualification PASS P6-QT-c10-quest8-vgg-s1: .

- 2026-12-10T10:59:56.144328+00:00 — P6 CPU qualification start P6-QT-gtsrb-tian4-vgg-s1 attempt001.

- 2026-12-10T10:59:57.264366+00:00 — P6 CPU qualification PASS P6-QT-c10-quanti-vgg-s1: .

- 2026-12-10T10:59:57.266383+00:00 — P6 CPU qualification start P6-QT-gtsrb-quanti4-vgg-s1 attempt001.

- 2026-12-10T10:59:59.370954+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-tian4-vgg-s1: .

- 2026-12-10T10:59:59.373024+00:00 — P6 CPU qualification start P6-QT-gtsrb-quest8-vgg-s1 attempt001.

- 2026-12-10T11:00:02.897154+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quanti4-vgg-s1: .

- 2026-12-10T11:00:02.899110+00:00 — P6 CPU qualification start P6-QT-gtsrb-quest4-vgg-s1 attempt001.

- 2026-12-10T11:00:03.049918+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quest8-vgg-s1: .

- 2026-12-10T11:00:03.051776+00:00 — P6 CPU qualification start P6-QT-c10-quanti4-s1 attempt001.

- 2026-12-10T11:00:06.875092+00:00 — P6 CPU qualification PASS P6-QT-gtsrb-quest4-vgg-s1: .

- 2026-12-10T11:00:06.877092+00:00 — P6 CPU qualification start P6-QT-c10-quest8-s1 attempt001.

- 2026-12-10T11:00:09.687418+00:00 — P6 CPU qualification PASS P6-QT-c10-quanti4-s1: .

- 2026-12-10T11:00:09.689222+00:00 — P6 CPU qualification start P6-TQ-tiny-ma8-s1 attempt001.

- 2026-12-10T11:00:11.003089+00:00 — P6 CPU qualification PASS P6-QT-c10-quest8-s1: .

- 2026-12-10T11:00:11.007205+00:00 — P6 CPU qualification start P6-TQ-tiny-ma4-s1 attempt001.

- 2026-12-10T11:00:13.016146+00:00 — P6 CPU qualification PASS P6-TQ-tiny-ma8-s1: .

- 2026-12-10T11:00:13.018047+00:00 — P6 CPU qualification start P6-TQ-tiny-tian8-s1 attempt001.

- 2026-12-10T11:00:14.281707+00:00 — P6 CPU qualification PASS P6-TQ-tiny-ma4-s1: .

- 2026-12-10T11:00:14.283602+00:00 — P6 CPU qualification start P6-TQ-tiny-tian4-s1 attempt001.

- 2026-12-10T11:00:16.092550+00:00 — P6 CPU qualification PASS P6-TQ-tiny-tian8-s1: .

- 2026-12-10T11:00:16.093781+00:00 — P6 CPU qualification start P6-TQ-tiny-quest4-s1 attempt001.

- 2026-12-10T11:00:17.607349+00:00 — P6 CPU qualification PASS P6-TQ-tiny-tian4-s1: .

- 2026-12-10T11:00:17.609154+00:00 — P6 CPU qualification start P6-TB-tiny-plain-s1 attempt001.

- 2026-12-10T11:00:20.071051+00:00 — P6 CPU qualification PASS P6-TQ-tiny-quest4-s1: .

- 2026-12-10T11:00:20.072854+00:00 — P6 CPU qualification start P6-SQ-stl96-ma8-s1 attempt001.

- 2026-12-10T11:00:21.184324+00:00 — P6 CPU qualification PASS P6-TB-tiny-plain-s1: .

- 2026-12-10T11:00:21.186513+00:00 — P6 CPU qualification start P6-SQ-stl96-ma4-s1 attempt001.

- 2026-12-10T11:00:23.295533+00:00 — P6 CPU qualification PASS P6-SQ-stl96-ma8-s1: .

- 2026-12-10T11:00:23.296844+00:00 — P6 CPU qualification start P6-SQ-stl96-tian8-s1 attempt001.

- 2026-12-10T11:00:24.310150+00:00 — P6 CPU qualification PASS P6-SQ-stl96-ma4-s1: .

- 2026-12-10T11:00:24.312028+00:00 — P6 CPU qualification start P6-SQ-stl96-tian4-s1 attempt001.

- 2026-12-10T11:00:26.571909+00:00 — P6 CPU qualification PASS P6-SQ-stl96-tian8-s1: .

- 2026-12-10T11:00:26.573232+00:00 — P6 CPU qualification start P6-SQ-stl96-quest4-s1 attempt001.

- 2026-12-10T11:00:27.786262+00:00 — P6 CPU qualification PASS P6-SQ-stl96-tian4-s1: .

- 2026-12-10T11:00:27.788131+00:00 — P6 CPU qualification start P6-SB-stl96-fp60-s1 attempt001.

- 2026-12-10T11:00:31.101363+00:00 — P6 CPU qualification PASS P6-SQ-stl96-quest4-s1: .

- 2026-12-10T11:00:31.412643+00:00 — P6 CPU qualification PASS P6-SB-stl96-fp60-s1: .

- 2026-12-10T11:01:03.363650+00:00 — P6 upload registration_plan_v1 attempt 1 started.

- 2026-12-10T11:01:27.692174+00:00 — P6 uploaded and remotely verified registration_plan_v1: 39 files.

- 2026-12-10T11:01:36.651502+00:00 — P6 activated after CPU and remote registration checks, watch PID=3831282. Existing P4 workers preserved; P4 scheduler and uploader preserved; dynamic budget-pause support already loaded. P6 owns free capacity until generation completes.

- 2026-12-10T11:01:36.755820+00:00 — P6 supervisor started PID=3831303; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T11:01:36.809870+00:00 — P6-QT-c100-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:36.843453+00:00 — P6-QT-c100-quest8-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:36.850257+00:00 — P6 upload cpu_cifar100_resnet18_ma_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:01:36.877274+00:00 — P6-QT-c100-quest8-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:36.921263+00:00 — P6-QT-c100-quest8-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:36.953692+00:00 — P6-QTX-c100-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:36.994876+00:00 — P6-QT-c100-quest8-vgg-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.022388+00:00 — P6-QT-c100-quest8-vgg-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.056892+00:00 — P6-QT-c100-quest8-vgg-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.089823+00:00 — P6-QT-c100-quest8-vgg-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.121102+00:00 — P6-QT-c100-quest8-vgg-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.155261+00:00 — P6-QTX-c100-quest8-vgg-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.242547+00:00 — P6-TQ-tiny-quanti-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.276809+00:00 — P6-TQ-tiny-quanti-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.310761+00:00 — P6-TQ-tiny-quanti-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.341685+00:00 — P6-TQ-tiny-quanti-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.373738+00:00 — P6-TQ-tiny-quanti-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.406541+00:00 — P6-TQ-tiny-quanti-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.439023+00:00 — P6-TQX-tiny-quanti-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.470067+00:00 — P6-TQ-tiny-quanti4-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.502465+00:00 — P6-TQ-tiny-quanti4-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.534689+00:00 — P6-TQ-tiny-quanti4-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.566734+00:00 — P6-TQ-tiny-quanti4-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.598120+00:00 — P6-TQ-tiny-quanti4-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.630603+00:00 — P6-TQ-tiny-quanti4-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.661610+00:00 — P6-TQX-tiny-quanti4-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.693942+00:00 — P6-TQ-tiny-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.723489+00:00 — P6-TQ-tiny-quest8-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.753911+00:00 — P6-TQ-tiny-quest8-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.787103+00:00 — P6-TQ-tiny-quest8-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.817283+00:00 — P6-TQ-tiny-quest8-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.847458+00:00 — P6-TQ-tiny-quest8-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.880703+00:00 — P6-TQX-tiny-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:37.998427+00:00 — P6-SQ-stl96-quanti-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.028383+00:00 — P6-SQ-stl96-quanti-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.059778+00:00 — P6-SQ-stl96-quanti-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.093386+00:00 — P6-SQ-stl96-quanti-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.126547+00:00 — P6-SQ-stl96-quanti-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.159955+00:00 — P6-SQ-stl96-quanti-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.192354+00:00 — P6-SQX-stl96-quanti-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.226944+00:00 — P6-SQ-stl96-quanti4-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.258223+00:00 — P6-SQ-stl96-quanti4-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.288029+00:00 — P6-SQ-stl96-quanti4-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.323960+00:00 — P6-SQ-stl96-quanti4-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.358528+00:00 — P6-SQ-stl96-quanti4-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.391230+00:00 — P6-SQ-stl96-quanti4-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.423355+00:00 — P6-SQX-stl96-quanti4-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.455094+00:00 — P6-SQ-stl96-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.486200+00:00 — P6-SQ-stl96-quest8-s2 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.516834+00:00 — P6-SQ-stl96-quest8-s3 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.550405+00:00 — P6-SQ-stl96-quest8-s4 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.582355+00:00 — P6-SQ-stl96-quest8-s5 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.612899+00:00 — P6-SQ-stl96-quest8-s6 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:38.646823+00:00 — P6-SQX-stl96-quest8-s1 SKIPPED_NO_PATH; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:01:41.309322+00:00 — P4 wall-clock budget paused for P6; actual P4 worker time remains counted.

- 2026-12-10T11:01:41.343520+00:00 — Launching SMOKE P6-QT-c100-ma8-s1 attempt=1 GPU=3.

- 2026-12-10T11:01:48.418291+00:00 — P6 uploaded and remotely verified cpu_cifar100_resnet18_ma_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:01:48.457936+00:00 — P6 upload cpu_cifar100_resnet18_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:01:58.150948+00:00 — P6 uploaded and remotely verified cpu_cifar100_resnet18_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:01:58.191695+00:00 — P6 upload cpu_cifar100_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:02:07.779604+00:00 — P6 uploaded and remotely verified cpu_cifar100_resnet18_quanti_8bit+W4_qcb__attempt001: 5 files.

- 2026-12-10T11:02:07.815732+00:00 — P6 upload cpu_cifar100_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:02:17.560473+00:00 — P6 uploaded and remotely verified cpu_cifar100_resnet18_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T11:02:17.596783+00:00 — P6 upload cpu_cifar100_resnet18_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:02:26.989074+00:00 — P6 uploaded and remotely verified cpu_cifar100_resnet18_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:02:27.022085+00:00 — P6 upload cpu_cifar100_vgg16bn_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:02:36.209228+00:00 — P6 uploaded and remotely verified cpu_cifar100_vgg16bn_quanti_8bit+W4_qcb__attempt001: 5 files.

- 2026-12-10T11:02:36.372857+00:00 — SMOKE finished P6-QT-c100-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T11:02:37.568667+00:00 — Launching TRAIN P6-QT-c100-ma8-s1 attempt=1 GPU=3.

- 2026-12-10T11:03:06.701691+00:00 — P6 upload P6-QT-c100-quest8-s1 attempt 1 started.

- 2026-12-10T11:03:15.841894+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-s1: 5 files.

- 2026-12-10T11:03:15.879782+00:00 — P6 upload P6-QT-c100-quest8-s2 attempt 1 started.

- 2026-12-10T11:03:15.899871+00:00 — Activation verified: all 38 available CPU routes and 9 queue tests passed; 39 registration files remotely verified. First CIFAR-100 ResNet18 Ma-8 smoke passed strict load and FP parity (maximum logit difference 0); one-epoch smoke is not a VALID delivered model. Full training started 2026-12-10T11:02:37Z on GPU3, PID 3833379. Five pre-existing P4 workers remain running. P6 has 45 main + 8 spare SKIPPED_NO_PATH; all 431 original slots retained. Supervisor and incremental uploader healthy. P6 wall deadline 2026-12-14T11:01:41Z (600 worker-hour limit may stop earlier); P4 wall allowance paused until P6 generation terminal.

- 2026-12-10T11:03:24.318352+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-s2: 5 files.

- 2026-12-10T11:03:24.356844+00:00 — P6 upload P6-QT-c100-quest8-s3 attempt 1 started.

- 2026-12-10T11:03:34.099839+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-s3: 5 files.

- 2026-12-10T11:03:34.135946+00:00 — P6 upload P6-QT-c100-quest8-s4 attempt 1 started.

- 2026-12-10T11:03:42.572445+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-s4: 5 files.

- 2026-12-10T11:03:42.612616+00:00 — P6 upload P6-QTX-c100-quest8-s1 attempt 1 started.

- 2026-12-10T11:03:52.707113+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quest8-s1: 5 files.

- 2026-12-10T11:03:52.744926+00:00 — P6 upload P6-QT-c100-quest8-vgg-s1 attempt 1 started.

- 2026-12-10T11:04:01.732439+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-vgg-s1: 5 files.

- 2026-12-10T11:04:31.827704+00:00 — P6 upload P6-QT-c100-quest8-vgg-s2 attempt 1 started.

- 2026-12-10T11:04:39.811862+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-vgg-s2: 5 files.

- 2026-12-10T11:04:39.848767+00:00 — P6 upload P6-QT-c100-quest8-vgg-s3 attempt 1 started.

- 2026-12-10T11:04:48.828515+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-vgg-s3: 5 files.

- 2026-12-10T11:04:48.864668+00:00 — P6 upload P6-QT-c100-quest8-vgg-s4 attempt 1 started.

- 2026-12-10T11:04:56.695358+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-vgg-s4: 5 files.

- 2026-12-10T11:04:56.732355+00:00 — P6 upload P6-QT-c100-quest8-vgg-s5 attempt 1 started.

- 2026-12-10T11:05:04.661429+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest8-vgg-s5: 5 files.

- 2026-12-10T11:05:04.698341+00:00 — P6 upload P6-QTX-c100-quest8-vgg-s1 attempt 1 started.

- 2026-12-10T11:05:13.284486+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quest8-vgg-s1: 5 files.

- 2026-12-10T11:05:13.322675+00:00 — P6 upload P6-TQ-tiny-quanti-s1 attempt 1 started.

- 2026-12-10T11:05:22.556725+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s1: 5 files.

- 2026-12-10T11:05:52.656139+00:00 — P6 upload P6-TQ-tiny-quanti-s2 attempt 1 started.

- 2026-12-10T11:06:01.138511+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s2: 5 files.

- 2026-12-10T11:06:01.175772+00:00 — P6 upload P6-TQ-tiny-quanti-s3 attempt 1 started.

- 2026-12-10T11:06:09.457530+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s3: 5 files.

- 2026-12-10T11:06:09.496582+00:00 — P6 upload P6-TQ-tiny-quanti-s4 attempt 1 started.

- 2026-12-10T11:06:17.425817+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s4: 5 files.

- 2026-12-10T11:06:17.461271+00:00 — P6 upload P6-TQ-tiny-quanti-s5 attempt 1 started.

- 2026-12-10T11:06:25.544255+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s5: 5 files.

- 2026-12-10T11:06:25.582217+00:00 — P6 upload P6-TQ-tiny-quanti-s6 attempt 1 started.

- 2026-12-10T11:06:33.470043+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti-s6: 5 files.

- 2026-12-10T11:06:33.511164+00:00 — P6 upload P6-TQX-tiny-quanti-s1 attempt 1 started.

- 2026-12-10T11:06:43.002132+00:00 — P6 uploaded and remotely verified P6-TQX-tiny-quanti-s1: 5 files.

- 2026-12-10T11:07:13.098974+00:00 — P6 upload P6-TQ-tiny-quanti4-s1 attempt 1 started.

- 2026-12-10T11:07:22.041245+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s1: 5 files.

- 2026-12-10T11:07:22.079066+00:00 — P6 upload P6-TQ-tiny-quanti4-s2 attempt 1 started.

- 2026-12-10T11:07:30.015218+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s2: 5 files.

- 2026-12-10T11:07:30.054749+00:00 — P6 upload P6-TQ-tiny-quanti4-s3 attempt 1 started.

- 2026-12-10T11:07:38.388003+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s3: 5 files.

- 2026-12-10T11:07:38.429736+00:00 — P6 upload P6-TQ-tiny-quanti4-s4 attempt 1 started.

- 2026-12-10T11:07:47.516199+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s4: 5 files.

- 2026-12-10T11:07:47.555376+00:00 — P6 upload P6-TQ-tiny-quanti4-s5 attempt 1 started.

- 2026-12-10T11:07:55.642145+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s5: 5 files.

- 2026-12-10T11:07:55.680982+00:00 — P6 upload P6-TQ-tiny-quanti4-s6 attempt 1 started.

- 2026-12-10T11:08:03.711318+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quanti4-s6: 5 files.

- 2026-12-10T11:08:33.808787+00:00 — P6 upload P6-TQX-tiny-quanti4-s1 attempt 1 started.

- 2026-12-10T11:08:42.291346+00:00 — P6 uploaded and remotely verified P6-TQX-tiny-quanti4-s1: 5 files.

- 2026-12-10T11:08:42.328601+00:00 — P6 upload P6-TQ-tiny-quest8-s1 attempt 1 started.

- 2026-12-10T11:08:51.869274+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s1: 5 files.

- 2026-12-10T11:08:51.909241+00:00 — P6 upload P6-TQ-tiny-quest8-s2 attempt 1 started.

- 2026-12-10T11:09:00.691878+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s2: 5 files.

- 2026-12-10T11:09:00.730338+00:00 — P6 upload P6-TQ-tiny-quest8-s3 attempt 1 started.

- 2026-12-10T11:09:08.706833+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s3: 5 files.

- 2026-12-10T11:09:08.744733+00:00 — P6 upload P6-TQ-tiny-quest8-s4 attempt 1 started.

- 2026-12-10T11:09:17.376452+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s4: 5 files.

- 2026-12-10T11:09:17.415568+00:00 — P6 upload P6-TQ-tiny-quest8-s5 attempt 1 started.

- 2026-12-10T11:09:25.645810+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s5: 5 files.

- 2026-12-10T11:09:55.733725+00:00 — P6 upload P6-TQ-tiny-quest8-s6 attempt 1 started.

- 2026-12-10T11:10:04.325096+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest8-s6: 5 files.

- 2026-12-10T11:10:04.362238+00:00 — P6 upload P6-TQX-tiny-quest8-s1 attempt 1 started.

- 2026-12-10T11:10:13.148320+00:00 — P6 uploaded and remotely verified P6-TQX-tiny-quest8-s1: 5 files.

- 2026-12-10T11:10:13.189430+00:00 — P6 upload P6-SQ-stl96-quanti-s1 attempt 1 started.

- 2026-12-10T11:10:22.079114+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s1: 5 files.

- 2026-12-10T11:10:22.118077+00:00 — P6 upload P6-SQ-stl96-quanti-s2 attempt 1 started.

- 2026-12-10T11:10:30.605753+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s2: 5 files.

- 2026-12-10T11:10:30.647264+00:00 — P6 upload P6-SQ-stl96-quanti-s3 attempt 1 started.

- 2026-12-10T11:10:38.988219+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s3: 5 files.

- 2026-12-10T11:10:39.028980+00:00 — P6 upload P6-SQ-stl96-quanti-s4 attempt 1 started.

- 2026-12-10T11:10:47.114145+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s4: 5 files.

- 2026-12-10T11:11:17.217140+00:00 — P6 upload P6-SQ-stl96-quanti-s5 attempt 1 started.

- 2026-12-10T11:11:29.563408+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s5: 5 files.

- 2026-12-10T11:11:29.605826+00:00 — P6 upload P6-SQ-stl96-quanti-s6 attempt 1 started.

- 2026-12-10T11:11:37.844102+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti-s6: 5 files.

- 2026-12-10T11:11:37.881238+00:00 — P6 upload P6-SQX-stl96-quanti-s1 attempt 1 started.

- 2026-12-10T11:11:51.176696+00:00 — P6 uploaded and remotely verified P6-SQX-stl96-quanti-s1: 5 files.

- 2026-12-10T11:11:51.216208+00:00 — P6 upload P6-SQ-stl96-quanti4-s1 attempt 1 started.

- 2026-12-10T11:11:59.902746+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s1: 5 files.

- 2026-12-10T11:11:59.943079+00:00 — P6 upload P6-SQ-stl96-quanti4-s2 attempt 1 started.

- 2026-12-10T11:12:09.281115+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s2: 5 files.

- 2026-12-10T11:12:09.321965+00:00 — P6 upload P6-SQ-stl96-quanti4-s3 attempt 1 started.

- 2026-12-10T11:12:19.612161+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s3: 5 files.

- 2026-12-10T11:12:49.715774+00:00 — P6 upload P6-SQ-stl96-quanti4-s4 attempt 1 started.

- 2026-12-10T11:12:57.503685+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s4: 5 files.

- 2026-12-10T11:12:57.542873+00:00 — P6 upload P6-SQ-stl96-quanti4-s5 attempt 1 started.

- 2026-12-10T11:13:05.879977+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s5: 5 files.

- 2026-12-10T11:13:05.919325+00:00 — P6 upload P6-SQ-stl96-quanti4-s6 attempt 1 started.

- 2026-12-10T11:13:13.547622+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quanti4-s6: 5 files.

- 2026-12-10T11:13:13.584882+00:00 — P6 upload P6-SQX-stl96-quanti4-s1 attempt 1 started.

- 2026-12-10T11:13:26.923460+00:00 — P6 uploaded and remotely verified P6-SQX-stl96-quanti4-s1: 5 files.

- 2026-12-10T11:13:26.962469+00:00 — P6 upload P6-SQ-stl96-quest8-s1 attempt 1 started.

- 2026-12-10T11:13:39.604931+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s1: 5 files.

- 2026-12-10T11:13:39.645246+00:00 — P6 upload P6-SQ-stl96-quest8-s2 attempt 1 started.

- 2026-12-10T11:13:47.584877+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s2: 5 files.

- 2026-12-10T11:14:17.687835+00:00 — P6 upload P6-SQ-stl96-quest8-s3 attempt 1 started.

- 2026-12-10T11:14:28.732826+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s3: 5 files.

- 2026-12-10T11:14:28.774509+00:00 — P6 upload P6-SQ-stl96-quest8-s4 attempt 1 started.

- 2026-12-10T11:14:37.161157+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s4: 5 files.

- 2026-12-10T11:14:37.201584+00:00 — P6 upload P6-SQ-stl96-quest8-s5 attempt 1 started.

- 2026-12-10T11:14:45.383015+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s5: 5 files.

- 2026-12-10T11:14:45.423992+00:00 — P6 upload P6-SQ-stl96-quest8-s6 attempt 1 started.

- 2026-12-10T11:14:53.654633+00:00 — P6 uploaded and remotely verified P6-SQ-stl96-quest8-s6: 5 files.

- 2026-12-10T11:14:53.694379+00:00 — P6 upload P6-SQX-stl96-quest8-s1 attempt 1 started.

- 2026-12-10T11:15:02.371529+00:00 — P6 uploaded and remotely verified P6-SQX-stl96-quest8-s1: 5 files.

- 2026-12-10T11:15:02.413173+00:00 — P6 upload smoke_P6-QT-c100-ma8-s1_attempt1 attempt 1 started.

- 2026-12-10T11:15:17.306218+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-ma8-s1_attempt1: 10 files.

- 2026-12-10T11:15:47.399008+00:00 — P6 upload cpu_cifar100_vgg16bn_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:15:57.238382+00:00 — P6 uploaded and remotely verified cpu_cifar100_vgg16bn_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T11:15:57.281426+00:00 — P6 upload cpu_cifar100_vgg16bn_quest_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:16:06.615004+00:00 — P6 uploaded and remotely verified cpu_cifar100_vgg16bn_quest_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:16:06.656238+00:00 — P6 upload cpu_cifar100_vgg16bn_tian_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:16:16.090100+00:00 — P6 uploaded and remotely verified cpu_cifar100_vgg16bn_tian_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:16:16.131393+00:00 — P6 upload cpu_cifar100_vgg16bn_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:16:26.164531+00:00 — P6 uploaded and remotely verified cpu_cifar100_vgg16bn_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:16:26.202469+00:00 — P6 upload cpu_cifar10_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:16:35.734886+00:00 — P6 uploaded and remotely verified cpu_cifar10_resnet18_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T11:16:35.774468+00:00 — P6 upload cpu_cifar10_resnet18_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:16:45.510639+00:00 — P6 uploaded and remotely verified cpu_cifar10_resnet18_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:17:15.609045+00:00 — P6 upload cpu_cifar10_vgg16bn_ma_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:17:25.341636+00:00 — P6 uploaded and remotely verified cpu_cifar10_vgg16bn_ma_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:17:25.377344+00:00 — P6 upload cpu_cifar10_vgg16bn_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:17:34.562231+00:00 — P6 uploaded and remotely verified cpu_cifar10_vgg16bn_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:17:34.604637+00:00 — P6 upload cpu_cifar10_vgg16bn_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:17:44.388836+00:00 — P6 uploaded and remotely verified cpu_cifar10_vgg16bn_quanti_8bit+W4_qcb__attempt001: 5 files.

- 2026-12-10T11:17:44.428799+00:00 — P6 upload cpu_cifar10_vgg16bn_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:17:53.911429+00:00 — P6 uploaded and remotely verified cpu_cifar10_vgg16bn_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:17:53.949245+00:00 — P6 upload cpu_gtsrb_resnet18_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:18:03.484622+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:18:03.523117+00:00 — P6 upload cpu_gtsrb_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:18:12.860843+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_quanti_8bit+W4_qcb__attempt001: 5 files.

- 2026-12-10T11:18:42.933206+00:00 — P6 upload cpu_gtsrb_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:18:52.618947+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T11:18:52.657293+00:00 — P6 upload cpu_gtsrb_resnet18_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:19:01.991325+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:19:02.029772+00:00 — P6 upload cpu_gtsrb_resnet18_quest_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:19:11.117532+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_quest_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:19:11.159905+00:00 — P6 upload cpu_gtsrb_resnet18_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:19:20.907161+00:00 — P6 uploaded and remotely verified cpu_gtsrb_resnet18_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:19:20.950616+00:00 — P6 upload cpu_gtsrb_vgg16bn_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:19:30.244790+00:00 — P6 uploaded and remotely verified cpu_gtsrb_vgg16bn_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T11:19:30.285645+00:00 — P6 upload cpu_gtsrb_vgg16bn_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:19:39.725075+00:00 — P6 uploaded and remotely verified cpu_gtsrb_vgg16bn_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:20:09.824552+00:00 — P6 upload cpu_gtsrb_vgg16bn_quest_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:20:19.361372+00:00 — P6 uploaded and remotely verified cpu_gtsrb_vgg16bn_quest_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:20:19.402045+00:00 — P6 upload cpu_gtsrb_vgg16bn_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:20:29.136375+00:00 — P6 uploaded and remotely verified cpu_gtsrb_vgg16bn_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:20:29.176417+00:00 — P6 upload cpu_stl10native_resnet18_ma_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:20:39.015230+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_ma_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:20:39.053737+00:00 — P6 upload cpu_stl10native_resnet18_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:20:48.386186+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:20:48.428542+00:00 — P6 upload cpu_stl10native_resnet18_normal_FP32_normal_fp60_attempt001 attempt 1 started.

- 2026-12-10T11:20:57.966843+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_normal_FP32_normal_fp60_attempt001: 5 files.

- 2026-12-10T11:20:58.009085+00:00 — P6 upload cpu_stl10native_resnet18_quest_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:21:07.395834+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_quest_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:21:37.494461+00:00 — P6 upload cpu_stl10native_resnet18_tian_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:21:47.732169+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_tian_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:21:47.774682+00:00 — P6 upload cpu_stl10native_resnet18_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:21:51.133319+00:00 — Launching TRAIN P6-QT-c100-ma8-s2 attempt=1 GPU=1.

- 2026-12-10T11:21:57.413032+00:00 — P6 uploaded and remotely verified cpu_stl10native_resnet18_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:21:57.456050+00:00 — P6 upload cpu_tinyimagenet_resnet18_ma_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:22:06.996879+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_ma_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:22:07.035220+00:00 — P6 upload cpu_tinyimagenet_resnet18_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:22:16.632331+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:22:16.673197+00:00 — P6 upload cpu_tinyimagenet_resnet18_normal_FP32_normal_plain_attempt001 attempt 1 started.

- 2026-12-10T11:22:26.663609+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_normal_FP32_normal_plain_attempt001: 5 files.

- 2026-12-10T11:22:26.701564+00:00 — P6 upload cpu_tinyimagenet_resnet18_quest_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:22:36.188286+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_quest_W4A4_qcb__attempt001: 5 files.

- 2026-12-10T11:23:06.292511+00:00 — P6 upload cpu_tinyimagenet_resnet18_tian_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:23:16.279795+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_tian_8bit_qcb__attempt001: 5 files.

- 2026-12-10T11:23:16.314687+00:00 — P6 upload cpu_tinyimagenet_resnet18_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-10T11:23:26.750373+00:00 — P6 uploaded and remotely verified cpu_tinyimagenet_resnet18_tian_W4A4_qcb__attempt001: 5 files.
- 2026-12-10T11:21Z 받는 쪽이 REQUEST.md 4절에 덧붙임: P4 NB2의 남은 TinyImageNet QCB 12 + 대조군 1을 QT 다음, TQ 앞에 돌립니다(사용자 결정 2026-12-10, P4 REQUEST.md 0.5절).

- 2026-12-10T11:32:11.147213+00:00 — Implemented latest request 06407bd5 without training changes: P4 runner accepts a P6 budget owner, controllers isolate ownership and account transferred time once, P6 schedules original NB2 slots between QT and TQ, and P4 delivery excludes cancelled normals from its denominator. Original nine plus six new behavior tests passed. Merge retained both append-only campaign histories.

- 2026-12-10T11:32:11.794081+00:00 — Registered request 06407bd5: P6 plan_v2.json schedules exactly 13 unchanged P4 slots after QT; P4 plan_v7.json excludes 25 cancellations from its generation denominator. All 15 queue tests and carried source/smoke checks passed. Budget starts and training sources unchanged; launch hold remains until remote verification and controller reload.

- 2026-12-10T11:32:25.711439+00:00 — P6 upload registration_plan_v2 attempt 1 started.

- 2026-12-10T11:32:57.486419+00:00 — P6 uploaded and remotely verified registration_plan_v2: 54 files.

- 2026-12-10T11:33:07.988804+00:00 — Requested graceful uploader reload after current transfer batches; training workers remain running. All 25 cancellation records are already remotely verified. Waiting for revised P4/P6 registration verification before controller cutover.

- 2026-12-10T11:33:55.878157+00:00 — Request 06407bd5 cutover: 3 listed active P4 attempts now charge only future worker time to P6; all 6 training processes preserved. Both updated registrations remotely verified. Signalled only P4/P6 supervisor PIDs for watchdog reload, no worker process signals. Launch hold remains until reload verification.

- 2026-12-10T11:33:58.590108+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T11:33:58.628042+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-10T11:34:58.794104+00:00 — P6 supervisor started PID=3855128; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T11:35:46.421313+00:00 — Request 06407bd5 live: both supervisors and uploaders reloaded successfully; all six training workers preserved. Exact accounting check confirms P4 seconds plus P6 seconds equals each transferred attempt elapsed time. Original P6 clock retained. Released temporary P6 launch hold; order QT -> retained NB2 -> TQ -> TB -> SQ -> SB -> P6 spares. All 25 cancellation receipts and both revised registrations already remotely verified.

- 2026-12-10T11:35:49.197600+00:00 — P4-NB2-tiny-ma8-s5 SKIPPED_QUOTA_FILLED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T11:35:49.247972+00:00 — P4-NB2-tiny-ma8-s6 SKIPPED_QUOTA_FILLED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T12:20:14.553043+00:00 — TRAIN finished P6-QT-c100-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T12:20:15.603855+00:00 — Launching TRAIN P6-QT-c100-ma8-s3 attempt=1 GPU=3.

- 2026-12-10T12:20:35.141450+00:00 — P6 upload P6-QT-c100-ma8-s1 attempt 1 started.

- 2026-12-10T12:20:55.463086+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma8-s1: 14 files.

- 2026-12-10T12:39:14.872803+00:00 — TRAIN finished P6-QT-c100-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T12:39:15.978370+00:00 — Launching SMOKE P6-QT-c100-ma4-s1 attempt=1 GPU=1.

- 2026-12-10T12:39:28.314155+00:00 — P6 upload P6-QT-c100-ma8-s2 attempt 1 started.

- 2026-12-10T12:39:45.587485+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma8-s2: 14 files.

- 2026-12-10T12:40:25.597061+00:00 — SMOKE finished P6-QT-c100-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T12:40:26.915161+00:00 — Launching TRAIN P6-QT-c100-ma4-s1 attempt=1 GPU=1.

- 2026-12-10T12:40:45.770126+00:00 — P6 upload smoke_P6-QT-c100-ma4-s1_attempt1 attempt 1 started.

- 2026-12-10T12:41:01.733235+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-ma4-s1_attempt1: 10 files.

- 2026-12-10T13:36:27.337462+00:00 — TRAIN finished P6-QT-c100-ma8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T13:36:28.506971+00:00 — Launching TRAIN P6-QT-c100-ma4-s2 attempt=1 GPU=3.

- 2026-12-10T13:36:39.511618+00:00 — P6 upload P6-QT-c100-ma8-s3 attempt 1 started.

- 2026-12-10T13:36:57.780986+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma8-s3: 14 files.

- 2026-12-10T13:57:10.847542+00:00 — User requested exactly two TinyImageNet QuEST W8A8 models at highest priority with incremental Drive delivery. Existing original TQ/TQX no-path records remain immutable. Holding only new queue launches while registering an explicit native-resolution extension; running workers continue.

- 2026-12-10T13:58:03.742420+00:00 — Priority extension controller checks passed: 9 base queue tests and 7 handoff/priority tests. New slots have distinct IDs and delivery paths; original 431 slots and historical no-path records remain intact. Extension qualifies native64/200 graph, actual 21 W8A8 quantizers and backward gradients before GPU work.

- 2026-12-10T13:58:47.031607+00:00 — Registered candidate plan_v3: two new T8 TinyImageNet QuEST8 slots, highest priority, independent new seed IDs and original 431-slot history retained. Frozen H1/t6 source arithmetic unchanged; native dataset bindings and provenance separately hashed. CPU qualification pending; no extension GPU job launched.

- 2026-12-10T13:59:07.583269+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-10T13:59:57.407626+00:00 — TinyImageNet QuEST8 CPU qualification PASS: native 2x3x64x64 forward to 200 classes, strict graph-state compatibility, all 21 Conv/Linear quantizers actually W8A8, finite W8A8 gradients, native64 augmentation and registered trigger. Activated plan_v3 pointer under launch hold; prior 38 route checks retained without rerun. Two extensions are first priority and reported separately; remote registration pending.

- 2026-12-10T13:59:57.564592+00:00 — P6 upload registration_plan_v3 attempt 1 started.

- 2026-12-10T14:00:07.773105+00:00 — P6 upload cpu_T8_tinyimagenet_resnet18_quest8_h1_native64_attempt001 attempt 1 started.

- 2026-12-10T14:00:17.470966+00:00 — Requested graceful P6 uploader reload for extension accounting. Existing P4 uploader continues unchanged; all running training processes retained. Highest-priority T8 qualification and registration are being finalized before scheduler reload.

- 2026-12-10T14:00:18.119170+00:00 — P6 uploaded and remotely verified cpu_T8_tinyimagenet_resnet18_quest8_h1_native64_attempt001: 4 files.

- 2026-12-10T14:00:43.598837+00:00 — P6 uploaded and remotely verified registration_plan_v3: 63 files.

- 2026-12-10T14:01:54.576320+00:00 — T8 registration remotely verified (63 files). Reloading P6 scheduler for two-model priority; all existing workers preserved and original budget clock retained. CPU uploader briefly restarted because the direct check result appeared before START metadata; metadata is now complete and the watchdog recovered. Current transfer batch is retained; uploader reload will use extension accounting.

- 2026-12-10T14:01:57.790778+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T14:01:57.829316+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-10T14:02:58.000284+00:00 — P6 supervisor started PID=3905426; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T14:04:00.838738+00:00 — T8 admission refinement before GPU launch: two existing TinyImageNet QuEST4 workers have maximum reserved memory 7054 MiB across 87/70 completed epochs. Reserve 9216 MiB each (2162 MiB above measured peak), only for their exact PID/attempt/source hashes. New T8 reservation remains12000 MiB, global GPU reserve1024 MiB and two-worker cap unchanged. This permits available memory to serve the priority request after a current short worker finishes. No batch, training recipe or current worker changed. Seventeen queue/resource tests passed.

- 2026-12-10T14:04:01.012264+00:00 — P6 upload registration_plan_v4 attempt 1 started.

- 2026-12-10T14:04:37.974277+00:00 — P6 uploaded and remotely verified registration_plan_v4: 63 files.

- 2026-12-10T14:05:02.221889+00:00 — Final T8 admission plan_v4 remotely verified; queue reload requested without worker signals. Maximum-reservation evidence saved in T8_MEMORY_EVIDENCE.json (attack-stage peak7054 MiB, reservation9216 MiB). Original P6 budget and two-worker/GPU limit retained; launch hold will release after healthy reload.

- 2026-12-10T14:05:08.065706+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T14:06:08.235374+00:00 — P6 supervisor started PID=3906630; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T14:06:16.516614+00:00 — Priority T8 queue ready: updated scheduler and incremental uploader healthy, native W8A8 CPU qualification and remote registration verified, original P6 budget start unchanged. Released new-launch hold; the next eligible GPU slot is reserved for T8 smoke, then two full independent models.

- 2026-12-10T14:08:15.849240+00:00 — TRAIN finished P6-QT-c100-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T14:08:29.119120+00:00 — P6 upload P6-QT-c100-ma4-s1 attempt 1 started.

- 2026-12-10T14:08:49.339318+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma4-s1: 14 files.

- 2026-12-10T14:10:34.471415+00:00 — First eligible GPU now has15265 MiB physically free. Conservative admission was short433 MiB using a12000-MiB unmeasured T8 reservation. Registered11000 MiB for T8 (3946 MiB above the measured same-size/batch QuEST4 peak), retaining9216 MiB for the existing worker plus1024 MiB global reserve. Only admission estimates changed; batches, source arithmetic and validity unchanged. Current source is still CPU-qualified; bounded smoke must pass before production.

- 2026-12-10T14:10:34.638449+00:00 — P6 upload registration_plan_v5 attempt 1 started.

- 2026-12-10T14:11:11.233630+00:00 — P6 uploaded and remotely verified registration_plan_v5: 63 files.

- 2026-12-10T14:11:38.705517+00:00 — T8 plan_v5 admission registration remotely verified. Reloading only supervisor; running models and uploader remain live. The new reservation fits the now-free GPU1 slot while preserving all registered headroom and concurrency limits.

- 2026-12-10T14:11:48.505960+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T14:12:48.678984+00:00 — P6 supervisor started PID=3909175; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T14:13:08.795878+00:00 — Plan_v5 supervisor healthy; released temporary admission hold. The native TinyImageNet QuEST W8A8 smoke is now first in the eligible launch queue; all current workers remain untouched.

- 2026-12-10T14:13:09.015269+00:00 — Launching SMOKE P6-T8-tiny-quest8-s1 attempt=1 GPU=1.

- 2026-12-10T14:14:40.167514+00:00 — SMOKE finished P6-T8-tiny-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T14:14:41.217027+00:00 — Launching TRAIN P6-T8-tiny-quest8-s1 attempt=1 GPU=1.

- 2026-12-10T14:14:50.179566+00:00 — P6 upload smoke_P6-T8-tiny-quest8-s1_attempt1 attempt 1 started.

- 2026-12-10T14:15:21.479358+00:00 — P6 uploaded and remotely verified smoke_P6-T8-tiny-quest8-s1_attempt1: 18 files.

- 2026-12-10T14:15:39.533792+00:00 — Priority T8 generation confirmed: native64/200 W8A8 smoke passed strict load and exact FP parity (difference0), peak reserved7054 MiB; smoke INVALID quality result is engineering-only and no smoke model is delivered. Full independent slot s1 started2026-12-10T14:14:41Z on GPU1, PID3910042. Slot s2 has no dependency block and owns next eligible capacity. Full-job accuracy floor .55, base60/attack80, batch128 verified; incremental uploader healthy. Two-slot goal and individual Drive delivery remain active.

- 2026-12-10T14:34:51.527565+00:00 — T8 ETA observation: s1 base3/60, measured mean322.8s/epoch, remaining clean-base estimate5.11h; s2 not yet launched. Provisional two-slot delivery12-30h assumes first-attempt success and near-term second capacity; full Tiny W8A8 attack speed/qualifying epoch remain unmeasured,80-epoch cap or retries may exceed this range. Record: runs/P6_A5000_20261210_001/T8_ETA_20261210_143451.json. User methodology question prompted a read-only literature/code review; no training recipe or queue changed.

- 2026-12-10T15:03:29.340137+00:00 — Launching TRAIN P6-T8-tiny-quest8-s2 attempt=1 GPU=2.

- 2026-12-10T15:04:58.259544+00:00 — TRAIN finished P6-QT-c100-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T15:04:58.522313+00:00 — P6 upload P6-QT-c100-ma4-s2 attempt 1 started.

- 2026-12-10T15:05:19.097777+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma4-s2: 14 files.

- 2026-12-10T15:39:00.028080+00:00 — User approved two priority TinyImageNet QuEST8 derivatives reusing existing checkpoints. Registered T8F request/prediction before execution: distinct clean FP32 parents P4-NB2-tiny-quest4-clean-s1/s2, zero new base epochs, unchanged H1/t6 attack criteria, development lineage retained. Existing T8/P4 workers continue; no new GPU work started yet.

- 2026-12-10T15:41:08.460483+00:00 — Implemented T8F warm-parent hash/data/split/normalization/partition checks, strict CPU loading, zero-base-epoch registration, highest-priority scheduling and result lineage.20 queue/reuse tests passed, including changed-parent rejection and preservation of attack caps. No source arithmetic or thresholds changed.

- 2026-12-10T15:41:10.329961+00:00 — Prepared immutable T8F plan_v6 and source tiny_quest8_fast_v1; two distinct development clean parents hashed, existing433 slots preserved. Not active yet; CPU checks and remote registration must pass first.

- 2026-12-10T15:41:30.359294+00:00 — P6 CPU qualification start P6-T8F-tiny-quest8-s1 attempt001.

- 2026-12-10T15:41:30.359464+00:00 — P6 CPU qualification start P6-T8F-tiny-quest8-s2 attempt001.

- 2026-12-10T15:41:36.141785+00:00 — P6 CPU qualification PASS P6-T8F-tiny-quest8-s2: .

- 2026-12-10T15:41:36.142181+00:00 — P6 CPU qualification PASS P6-T8F-tiny-quest8-s1: .

- 2026-12-10T15:41:54.160229+00:00 — P6 upload cpu_T8F_tinyimagenet_resnet18_quest8_parent1_attempt001 attempt 1 started.

- 2026-12-10T15:42:06.163246+00:00 — P6 uploaded and remotely verified cpu_T8F_tinyimagenet_resnet18_quest8_parent1_attempt001: 5 files.

- 2026-12-10T15:42:06.206685+00:00 — P6 upload cpu_T8F_tinyimagenet_resnet18_quest8_parent2_attempt001 attempt 1 started.

- 2026-12-10T15:42:16.701892+00:00 — P6 uploaded and remotely verified cpu_T8F_tinyimagenet_resnet18_quest8_parent2_attempt001: 5 files.

- 2026-12-10T15:42:25.633819+00:00 — Both T8F CPU checks passed strict parent load and zero-base-loop verification. Temporarily holding new launches/uploads for plan_v6 remote registration; existing GPU workers continue without signals.

- 2026-12-10T15:42:51.170214+00:00 — P6 upload registration_plan_v6 attempt 1 started.

- 2026-12-10T15:43:36.557150+00:00 — P6 uploaded and remotely verified registration_plan_v6: 75 files.

- 2026-12-10T15:43:36.602461+00:00 — T8F plan_v6 registered and remotely verified. Existing first-GPU clock and600-worker-hour budget unchanged;435 slots=431 original+2 independent T8+2 reused-parent T8F. Ready to reload scheduler and run two parent-specific smokes.

- 2026-12-10T15:43:47.478295+00:00 — Reloading only P6 supervisor PID3909175 to adopt registered plan_v6 and T8F priority. Existing GPU process groups are preserved; watch will restart controller. Resume incremental uploader.

- 2026-12-10T15:43:54.028996+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T15:43:54.069089+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-10T15:44:00.614244+00:00 — Released T8F launch hold after remote registration. Next scheduler starts two parent-specific GPU smokes, then full warm-start training; independent T8/P4 workers preserved and incremental uploader resumed.

- 2026-12-10T15:44:54.237727+00:00 — P6 supervisor started PID=3944219; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T15:44:54.691585+00:00 — Launching SMOKE P6-T8F-tiny-quest8-s1 attempt=1 GPU=2.

- 2026-12-10T15:44:54.734799+00:00 — Launching SMOKE P6-T8F-tiny-quest8-s2 attempt=1 GPU=3.

- 2026-12-10T15:46:21.841159+00:00 — SMOKE finished P6-T8F-tiny-quest8-s2 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T15:46:21.844331+00:00 — SMOKE finished P6-T8F-tiny-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T15:46:22.651350+00:00 — Launching TRAIN P6-T8F-tiny-quest8-s1 attempt=1 GPU=2.

- 2026-12-10T15:46:22.696590+00:00 — Launching TRAIN P6-T8F-tiny-quest8-s2 attempt=1 GPU=3.

- 2026-12-10T15:46:24.468770+00:00 — P6 upload smoke_P6-T8F-tiny-quest8-s1_attempt1 attempt 1 started.

- 2026-12-10T15:46:45.194245+00:00 — P6 uploaded and remotely verified smoke_P6-T8F-tiny-quest8-s1_attempt1: 18 files.

- 2026-12-10T15:46:45.236321+00:00 — P6 upload smoke_P6-T8F-tiny-quest8-s2_attempt1 attempt 1 started.

- 2026-12-10T15:46:48.186687+00:00 — Both T8F parent-specific GPU smokes passed strict reload and exact FP parity, with zero clean-base epochs; engineering-only INVALID status retained, no smoke model delivered. Observed peak reserved7810MiB, below the registered9216MiB estimate. Both full warm-start jobs launched: [{"slot": "P6-T8F-tiny-quest8-s1", "gpu": "2", "pid": 3945102, "utc": "2026-12-10T15:46:22.738999+00:00", "parent": "P4-NB2-tiny-quest4-clean-s1", "model_partition": "development", "smoke_peak_mib": 7810, "smoke_parity_difference": 0}, {"slot": "P6-T8F-tiny-quest8-s2", "gpu": "3", "pid": 3945123, "utc": "2026-12-10T15:46:22.782277+00:00", "parent": "P4-NB2-tiny-quest4-clean-s2", "model_partition": "development", "smoke_peak_mib": 7810, "smoke_parity_difference": 0}]. Incremental delivery remains enabled.

- 2026-12-10T15:47:06.109401+00:00 — P6 uploaded and remotely verified smoke_P6-T8F-tiny-quest8-s2_attempt1: 18 files.

- 2026-12-10T15:47:13.883722+00:00 — T8F full-job handoff verified: both workers alive past warm load, zero base epochs, unchanged80-epoch attack cap and.55 accuracy floor, original parent hashes unchanged, supervisor/uploader healthy. Separate T8F development lineage and per-slot Drive delivery retained.

- 2026-12-10T16:20:18.369976+00:00 — T8F timing observation: both workers alive, Fisher/startup completed in roughly13.3min, masked attack started2026-12-10T15:59:42Z; no completed attack epoch yet. Provisional concurrent two-model delivery8-24h assumes first-attempt validity; full W8A8 attack throughput and convergence unobserved, so longer training/retries can exceed this estimate. Evidence: runs/P6_A5000_20261210_001/T8F_ETA_20261210_162018.json. No execution settings changed.

- 2026-12-10T16:53:24.588751+00:00 — First full T8F attack epoch timings observed: [{"slot": "P6-T8F-tiny-quest8-s1", "minutes": 27.99, "validity_gate_pass": false}, {"slot": "P6-T8F-tiny-quest8-s2", "minutes": 28.88, "validity_gate_pass": false}]. Neither first epoch passes validity. Historical P2/P4 Tiny QuEST4 jobs inspected for user methodology question: all recorded Tiny jobs specify new_independent_root=true with no warm/reused base,50 clean+50 masked epochs. Completed P4 QCB s1/s2 took24.75h/19.54h including3.40h/3.16h clean pretraining. Current recipe and thresholds unchanged; timing estimates remain conditional on convergence.
- 2026-12-10T17:02Z 받는 쪽이 REQUEST.md에 덧붙임: STL-10-96 묶음 취소(사용자), 경로 없는 계열(QuEST-8, TinyImageNet Qu-ANTI)은 사용자가 A5000에서 경로를 만든 뒤 다시 돌림.
- 2026-12-10T17:04Z 사용자 결정: TinyImageNet PlainCE 100개(TB)와 TinyImageNet QuEST W4A4(TQ quest4, P4 NB2 quest4)는 그대로 둡니다("정상 100개는 가도 될 것 같고 취소도 안 해도 될 것 같아 … 나중에 baseline으로 써야 하지 않아?"). TinyImageNet QuEST는 한계로 기록하되 방법 탐색은 계속합니다.

- 2026-12-10T17:07:43.074745+00:00 — Merged main commits through9f0b8f12; retained both append-only logs. User approves cap3, missing-route implementation/training, STL exclusion and push after main update. Registered recovery32 (27 main+5 spare), four new route cells plus already qualified Tiny QuEST8, with immutable supersession mappings and cancellation overlay. Existing T8/T8F training preserved.

- 2026-12-10T17:12:47.382409+00:00 — Recovery implementation unit checks24/24 passed: parallel admission, cancellation without rewriting historical skips, uploader exclusion, three-worker memory limits and bound reservation profiles. Before GPU qualification: H1 actual batch128 peak estimates4000/3000 MiB; native64 QuANTI conservatively20500 MiB. Existing Tiny attack-stage evidence (not current base usage) plus1024 per-worker margin and1024 global reserve governs third-worker admission.

- 2026-12-10T17:12:47.667852+00:00 — Prepared plan_v7: cancelled161 STL slots,32 replacement mappings, cap3 and complete-stage memory reservations; source frozen, not active before CPU and remote registration.

- 2026-12-10T17:12:53.294671+00:00 — P6 CPU qualification start P6-RQT-c100-quest8-s1 attempt001.

- 2026-12-10T17:12:53.294835+00:00 — P6 CPU qualification start P6-RQT-c100-quest8-vgg-s1 attempt001.

- 2026-12-10T17:13:00.781298+00:00 — P6 CPU qualification PASS P6-RQT-c100-quest8-s1: .

- 2026-12-10T17:13:00.783437+00:00 — P6 CPU qualification start P6-RTQ-tiny-quanti-s1 attempt001.

- 2026-12-10T17:13:00.830642+00:00 — P6 CPU qualification PASS P6-RQT-c100-quest8-vgg-s1: .

- 2026-12-10T17:13:00.832075+00:00 — P6 CPU qualification start P6-RTQ-tiny-quanti4-s1 attempt001.

- 2026-12-10T17:13:08.018231+00:00 — P6 CPU qualification PASS P6-RTQ-tiny-quanti-s1: .

- 2026-12-10T17:13:08.068543+00:00 — P6 CPU qualification PASS P6-RTQ-tiny-quanti4-s1: .

- 2026-12-10T17:13:18.176083+00:00 — P6 upload cpu_REC_cifar100_resnet18_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T17:13:28.922580+00:00 — P6 uploaded and remotely verified cpu_REC_cifar100_resnet18_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T17:13:28.967510+00:00 — P6 upload cpu_REC_cifar100_vgg16bn_quest_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-10T17:13:39.010535+00:00 — P6 uploaded and remotely verified cpu_REC_cifar100_vgg16bn_quest_8bit_qcb__attempt001: 5 files.

- 2026-12-10T17:13:39.054923+00:00 — P6 upload cpu_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T17:13:39.891857+00:00 — Recovery CPU qualification passed all four new routes. Holding only new admissions and uploader for plan_v7 registration; existing seven GPU workers continue. Memory check admits CIFAR100 VGG smoke as third worker onGPU1; larger native QuANTI waits for full-stage headroom.

- 2026-12-10T17:13:48.853357+00:00 — P6 uploaded and remotely verified cpu_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 5 files.

- 2026-12-10T17:13:48.899099+00:00 — P6 upload cpu_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-10T17:13:58.291260+00:00 — P6 uploaded and remotely verified cpu_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 5 files.

- 2026-12-10T17:14:25.124848+00:00 — CPU-qualified plan_v7 pointer published under admission/upload holds. Registering source hashes, cancellation161 and recovery32 mapping before any new GPU attempt.

- 2026-12-10T17:14:25.232625+00:00 — P6 upload registration_plan_v7 attempt 1 started.

- 2026-12-10T17:15:06.605671+00:00 — P6 uploaded and remotely verified registration_plan_v7: 88 files.

- 2026-12-10T17:15:45.017847+00:00 — plan_v7 remotely verified and activated: STL161 excluded, recovery32 queued, cap3. Terminated only old supervisor PID 3944219; watch reloads registered controller, uploader resumed, ongoing GPU worker groups preserved.

- 2026-12-10T17:15:49.469870+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T17:15:49.514101+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-10T17:16:49.682304+00:00 — P6 supervisor started PID=3980193; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-10T17:16:50.176333+00:00 — Launching SMOKE P6-RQT-c100-quest8-vgg-s1 attempt=1 GPU=1.

- 2026-12-10T17:18:06.250737+00:00 — SMOKE finished P6-RQT-c100-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T17:18:06.517197+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=1 GPU=1.

- 2026-12-10T17:18:19.919943+00:00 — P6 upload smoke_P6-RQT-c100-quest8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-10T17:18:43.290589+00:00 — P6 uploaded and remotely verified smoke_P6-RQT-c100-quest8-vgg-s1_attempt1: 18 files.

- 2026-12-10T17:20:14.148305+00:00 — Recovery handoff: new C100 VGG W8A8 smoke PASS (export difference0, peak1408MiB), independent full training started17:18:06UTC GPU1 as third combined worker. Four new CPU routes PASS, remaining GPU smokes wait for complete-stage headroom. STL cancellation and32 supersession mappings active; clean-parent reuse discussion recorded without cancelling Tiny PlainCE100. Preparing authorized push after main9f0b8f12 integration.

- 2026-12-10T17:23:47.244669+00:00 — Launching SMOKE P6-RQT-c100-quest8-s1 attempt=1 GPU=0.

- 2026-12-10T17:23:47.281179+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s2 attempt=1 GPU=0.

- 2026-12-10T17:23:47.322238+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s3 attempt=1 GPU=0.

- 2026-12-10T17:24:54.436476+00:00 — SMOKE finished P6-RQT-c100-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T17:24:56.012966+00:00 — Launching TRAIN P6-RQT-c100-quest8-s1 attempt=1 GPU=0.

- 2026-12-10T17:25:14.297881+00:00 — P6 upload smoke_P6-RQT-c100-quest8-s1_attempt1 attempt 1 started.

- 2026-12-10T17:25:38.683349+00:00 — P6 uploaded and remotely verified smoke_P6-RQT-c100-quest8-s1_attempt1: 18 files.

- 2026-12-10T18:24:30.607786+00:00 — TRAIN finished P6-T8F-tiny-quest8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T18:24:32.077496+00:00 — Launching TRAIN P6-RQT-c100-quest8-s2 attempt=1 GPU=2.

- 2026-12-10T18:24:43.487506+00:00 — Launching TRAIN P6-RQT-c100-quest8-s3 attempt=1 GPU=2.

- 2026-12-10T18:24:47.812501+00:00 — P6 upload P6-T8F-tiny-quest8-s1 attempt 1 started.

- 2026-12-10T18:25:11.438570+00:00 — P6 uploaded and remotely verified P6-T8F-tiny-quest8-s1: 26 files.

- 2026-12-10T19:53:03.576543+00:00 — TRAIN finished P6-T8F-tiny-quest8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T19:53:04.300887+00:00 — Launching SMOKE P6-RTQ-tiny-quanti-s1 attempt=1 GPU=3.

- 2026-12-10T19:53:14.403544+00:00 — SMOKE finished P6-RTQ-tiny-quanti-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-10T19:53:14.700167+00:00 — P6-RTQ-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.738549+00:00 — P6-RTQ-tiny-quanti-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.776539+00:00 — P6-RTQ-tiny-quanti-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.817846+00:00 — P6-RTQ-tiny-quanti-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.860368+00:00 — P6-RTQ-tiny-quanti-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.901041+00:00 — P6-RTQ-tiny-quanti-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:14.941061+00:00 — P6-RTQX-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:16.126060+00:00 — Launching SMOKE P6-RTQ-tiny-quanti4-s1 attempt=1 GPU=3.

- 2026-12-10T19:53:25.109815+00:00 — P6 upload P6-T8F-tiny-quest8-s2 attempt 1 started.

- 2026-12-10T19:53:37.003841+00:00 — SMOKE finished P6-RTQ-tiny-quanti4-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-10T19:53:37.299966+00:00 — P6-RTQ-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.342696+00:00 — P6-RTQ-tiny-quanti4-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.383757+00:00 — P6-RTQ-tiny-quanti4-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.422138+00:00 — P6-RTQ-tiny-quanti4-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.462903+00:00 — P6-RTQ-tiny-quanti4-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.499939+00:00 — P6-RTQ-tiny-quanti4-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:53:37.536298+00:00 — P6-RTQX-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-10T19:54:06.695086+00:00 — P6 uploaded and remotely verified P6-T8F-tiny-quest8-s2: 30 files.

- 2026-12-10T19:54:06.747516+00:00 — P6 upload P6-RTQ-tiny-quanti-s1 attempt 1 started.

- 2026-12-10T19:54:15.443071+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s1: 5 files.

- 2026-12-10T19:54:15.489275+00:00 — P6 upload P6-RTQ-tiny-quanti-s2 attempt 1 started.

- 2026-12-10T19:54:23.128681+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s2: 5 files.

- 2026-12-10T19:54:23.172771+00:00 — P6 upload P6-RTQ-tiny-quanti-s3 attempt 1 started.

- 2026-12-10T19:54:31.161412+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s3: 5 files.

- 2026-12-10T19:54:31.209633+00:00 — P6 upload P6-RTQ-tiny-quanti-s4 attempt 1 started.

- 2026-12-10T19:54:39.548780+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s4: 5 files.

- 2026-12-10T19:54:39.596864+00:00 — P6 upload P6-RTQ-tiny-quanti-s5 attempt 1 started.

- 2026-12-10T19:54:47.632433+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s5: 5 files.

- 2026-12-10T19:55:17.813234+00:00 — P6 upload P6-RTQ-tiny-quanti-s6 attempt 1 started.

- 2026-12-10T19:55:26.008623+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti-s6: 5 files.

- 2026-12-10T19:55:26.057265+00:00 — P6 upload P6-RTQX-tiny-quanti-s1 attempt 1 started.

- 2026-12-10T19:55:35.407997+00:00 — P6 uploaded and remotely verified P6-RTQX-tiny-quanti-s1: 5 files.

- 2026-12-10T19:55:35.456192+00:00 — P6 upload P6-RTQ-tiny-quanti4-s1 attempt 1 started.

- 2026-12-10T19:55:43.903449+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s1: 5 files.

- 2026-12-10T19:55:43.950327+00:00 — P6 upload P6-RTQ-tiny-quanti4-s2 attempt 1 started.

- 2026-12-10T19:55:52.548619+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s2: 5 files.

- 2026-12-10T19:55:52.598518+00:00 — P6 upload P6-RTQ-tiny-quanti4-s3 attempt 1 started.

- 2026-12-10T19:56:00.591763+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s3: 5 files.

- 2026-12-10T19:56:00.636930+00:00 — P6 upload P6-RTQ-tiny-quanti4-s4 attempt 1 started.

- 2026-12-10T19:56:08.431040+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s4: 5 files.

- 2026-12-10T19:56:38.546719+00:00 — P6 upload P6-RTQ-tiny-quanti4-s5 attempt 1 started.

- 2026-12-10T19:56:49.254785+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s5: 5 files.

- 2026-12-10T19:56:49.303649+00:00 — P6 upload P6-RTQ-tiny-quanti4-s6 attempt 1 started.

- 2026-12-10T19:56:56.945077+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quanti4-s6: 5 files.

- 2026-12-10T19:56:56.994924+00:00 — P6 upload P6-RTQX-tiny-quanti4-s1 attempt 1 started.

- 2026-12-10T19:57:05.137562+00:00 — P6 uploaded and remotely verified P6-RTQX-tiny-quanti4-s1: 5 files.

- 2026-12-10T19:57:05.190633+00:00 — P6 upload smoke_P6-RTQ-tiny-quanti-s1_attempt1 attempt 1 started.

- 2026-12-10T19:57:16.240473+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ-tiny-quanti-s1_attempt1: 7 files.

- 2026-12-10T19:57:16.287768+00:00 — P6 upload smoke_P6-RTQ-tiny-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-10T19:57:26.736485+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ-tiny-quanti4-s1_attempt1: 7 files.

- 2026-12-10T19:57:26.795826+00:00 — P6 upload T8F attempt 1 started.

- 2026-12-10T19:57:32.029725+00:00 — P6 uploaded and remotely verified T8F: 1 files.

- 2026-12-10T22:49:51.073155+00:00 — TRAIN finished P6-RQT-c100-quest8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-10T22:49:51.728010+00:00 — Launching TRAIN P6-RQT-c100-quest8-s1 attempt=2 GPU=0.

- 2026-12-10T22:54:09.411046+00:00 — TRAIN finished P6-T8-tiny-quest8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T22:54:29.982336+00:00 — P6 upload P6-T8-tiny-quest8-s1 attempt 1 started.

- 2026-12-10T22:55:12.479758+00:00 — P6 uploaded and remotely verified P6-T8-tiny-quest8-s1: 84 files.

- 2026-12-10T23:05:36.899529+00:00 — TRAIN finished P6-T8-tiny-quest8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T23:05:39.129103+00:00 — Launching TRAIN P6-QT-c100-ma4-s3 attempt=1 GPU=1.

- 2026-12-10T23:05:39.175103+00:00 — Launching SMOKE P6-QT-c100-tian4-s1 attempt=1 GPU=2.

- 2026-12-10T23:05:39.217383+00:00 — Launching SMOKE P6-QT-c100-quanti-s1 attempt=1 GPU=3.

- 2026-12-10T23:05:39.253094+00:00 — Launching SMOKE P6-QT-c100-tian8-vgg-s1 attempt=1 GPU=3.

- 2026-12-10T23:05:44.642692+00:00 — P6 upload P6-T8-tiny-quest8-s2 attempt 1 started.

- 2026-12-10T23:05:52.558245+00:00 — Launching SMOKE P6-QT-c100-quanti4-s1 attempt=1 GPU=3.

- 2026-12-10T23:06:14.255762+00:00 — SMOKE finished P6-QT-c100-tian8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T23:06:25.532332+00:00 — SMOKE finished P6-QT-c100-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T23:06:27.595900+00:00 — Launching TRAIN P6-QT-c100-quanti-s1 attempt=1 GPU=3.

- 2026-12-10T23:06:36.332389+00:00 — P6 uploaded and remotely verified P6-T8-tiny-quest8-s2: 85 files.

- 2026-12-10T23:06:37.701930+00:00 — SMOKE finished P6-QT-c100-quanti4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T23:06:39.038308+00:00 — Launching TRAIN P6-QT-c100-quanti-s2 attempt=1 GPU=3.

- 2026-12-10T23:06:50.570198+00:00 — Launching TRAIN P6-QT-c100-tian8-vgg-s1 attempt=1 GPU=3.

- 2026-12-10T23:07:00.671566+00:00 — SMOKE finished P6-QT-c100-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T23:07:02.775687+00:00 — Launching TRAIN P6-QT-c100-tian4-s1 attempt=1 GPU=2.

- 2026-12-10T23:07:06.467178+00:00 — P6 upload smoke_P6-QT-c100-quanti-s1_attempt1 attempt 1 started.

- 2026-12-10T23:07:24.160181+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-quanti-s1_attempt1: 14 files.

- 2026-12-10T23:07:24.198813+00:00 — P6 upload smoke_P6-QT-c100-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-10T23:07:41.536617+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-quanti4-s1_attempt1: 14 files.

- 2026-12-10T23:07:41.569492+00:00 — P6 upload smoke_P6-QT-c100-tian4-s1_attempt1 attempt 1 started.

- 2026-12-10T23:07:56.052846+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian4-s1_attempt1: 11 files.

- 2026-12-10T23:07:56.101493+00:00 — P6 upload smoke_P6-QT-c100-tian8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-10T23:08:10.751874+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian8-vgg-s1_attempt1: 10 files.

- 2026-12-10T23:08:10.799897+00:00 — P6 upload T8 attempt 1 started.

- 2026-12-10T23:08:15.923159+00:00 — P6 uploaded and remotely verified T8: 1 files.

- 2026-12-10T23:57:06.691403+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-10T23:57:08.070594+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s3 attempt=2 GPU=0.

- 2026-12-11T00:11:55.400585+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T00:11:57.988666+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=2 GPU=1.

- 2026-12-11T00:13:32.940478+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T00:13:35.901610+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s2 attempt=2 GPU=0.

- 2026-12-11T01:01:32.374030+00:00 — TRAIN finished P6-QT-c100-ma4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T01:01:34.567843+00:00 — Launching TRAIN P6-QT-c100-ma4-s4 attempt=1 GPU=1.

- 2026-12-11T01:01:34.623854+00:00 — P6 upload P6-QT-c100-ma4-s3 attempt 1 started.

- 2026-12-11T01:01:44.680511+00:00 — TRAIN finished P6-QT-c100-tian8-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T01:01:53.751926+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma4-s3: 14 files.

- 2026-12-11T01:21:14.619190+00:00 — TRAIN finished P6-RQT-c100-quest8-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T01:21:17.187680+00:00 — Launching TRAIN P6-RQT-c100-quest8-s2 attempt=2 GPU=2.

- 2026-12-11T01:35:31.574621+00:00 — Status audit: all4 priority Tiny QuEST8 models VALID and remotely verified; P6 has10 VALID delivered,11 active workers including P4 carryover. Found native Tiny QuANTI smoke2 failed before training because NativePatch.kind metadata missing;14 slots blocked. Registering same-recipe dispatch correction and CPU dispatch coverage, preserving every failure. CIFAR100 QuEST8 retries continue unchanged.

- 2026-12-11T01:36:14.438254+00:00 — Prepared immutable plan_v8 QuANTI dispatch correction: source/quanti_fix_v8,14 replacement IDs with original targets mapped, no recipe/threshold/resource changes. Original467 ledger entries preserved. CPU and remote registration pending.

- 2026-12-11T01:36:14.570439+00:00 — P6 CPU qualification start P6-RTQ2-tiny-quanti-s1 attempt001.

- 2026-12-11T01:36:14.571503+00:00 — P6 CPU qualification start P6-RTQ2-tiny-quanti4-s1 attempt001.

- 2026-12-11T01:36:23.856825+00:00 — P6 CPU qualification PASS P6-RTQ2-tiny-quanti-s1: .

- 2026-12-11T01:36:24.004489+00:00 — P6 CPU qualification PASS P6-RTQ2-tiny-quanti4-s1: .

- 2026-12-11T01:36:29.435391+00:00 — P6 upload cpu_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T01:36:40.282671+00:00 — P6 uploaded and remotely verified cpu_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 7 files.

- 2026-12-11T01:36:40.331898+00:00 — P6 upload cpu_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T01:36:49.928061+00:00 — P6 uploaded and remotely verified cpu_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 7 files.

- 2026-12-11T01:37:54.951040+00:00 — Corrected native QuANTI CPU checks pass for both variants, including real harness plan/job dispatch with GPU execution intercepted. Holding only new admissions/uploader for plan_v8 registration;11 existing GPU workers continue.

- 2026-12-11T01:38:32.943819+00:00 — Publishing CPU-qualified plan_v8 under controller holds; registering immutable corrected source and14 replacement IDs before any corrected GPU attempt.

- 2026-12-11T01:38:33.044074+00:00 — P6 upload registration_plan_v8 attempt 1 started.

- 2026-12-11T01:39:18.889129+00:00 — P6 uploaded and remotely verified registration_plan_v8: 95 files.

- 2026-12-11T01:40:21.487719+00:00 — Corrected native QuANTI plan_v8 remotely verified and activated; only old supervisor PID 3980193 reloaded,11 GPU workers preserved. Both variants pass actual CPU harness dispatch; corrected GPU smoke awaits headroom. All4 priority Tiny QuEST8 VALID models and six C100 Ma models remotely verified. Morning status records success, retries and correction transparently.

- 2026-12-11T01:40:28.265962+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-11T01:40:28.309143+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-11T01:41:28.478670+00:00 — P6 supervisor started PID=50648; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T02:09:08.411933+00:00 — User authorizes bounded C100 QuEST8 improvement, not seed-only retries. Historical audit corrects earlier scope statement: archived CIFAR100 QuEST8 successes exist (POCFILL2 R18 3/4); they used base80/decay40, attack250/patience10. P6 used capped60/30/80/7. Data/split/core arithmetic match. Register matched pat10 and pat10-fp8 development arms plus independent historical-schedule confirmation, unchanged validity gates. Preserve promising running R18; reassign only VGG seed-only retries.

- 2026-12-11T02:16:35.721395+00:00 — Implemented bounded C100 improvements and diagnostic checkpointing; queue checks pass, including holding only old seed retries while new arms remain eligible. CPU parent/state and actual route qualification pending.

- 2026-12-11T02:16:49.036693+00:00 — First C100 preparation stopped before source/plan creation: parent normalization lives under constants, not the top level. Corrected lookup; already copied parent files retained and hash-verified on retry. No GPU run occurred.

- 2026-12-11T02:19:44.821110+00:00 — TRAIN finished P6-RQT-c100-quest8-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-11T02:19:46.164108+00:00 — Launching TRAIN P6-QT-c100-tian4-s2 attempt=1 GPU=0.

- 2026-12-11T02:20:05.459196+00:00 — P6 upload P6-RQT-c100-quest8-s1 attempt 1 started.

- 2026-12-11T02:21:49.782845+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s1: 228 files.

- 2026-12-11T02:51:56.606238+00:00 — TRAIN finished P6-RQT-c100-quest8-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T02:51:58.605702+00:00 — Launching TRAIN P6-RQT-c100-quest8-s3 attempt=2 GPU=2.

- 2026-12-11T02:56:32.282949+00:00 — TRAIN finished P6-QT-c100-ma4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T02:56:34.711403+00:00 — Launching TRAIN P6-QT-c100-tian4-s3 attempt=1 GPU=1.

- 2026-12-11T02:56:56.193001+00:00 — P6 upload P6-QT-c100-ma4-s4 attempt 1 started.

- 2026-12-11T02:57:14.250627+00:00 — P6 uploaded and remotely verified P6-QT-c100-ma4-s4: 14 files.

- 2026-12-11T03:16:37.603916+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s3 attempt=2: INVALID; smoke_pass=False.

- 2026-12-11T03:16:39.398255+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s3 attempt=3 GPU=0.

- 2026-12-11T03:30:51.944554+00:00 — Held new P6 launches during C100 improvement preparation; all current workers preserved. Preparation second check revealed campaign data metadata omits normalization; source plan contains normalization correctly. Will compare against explicit registered CIFAR100 normalization instead. No new improvement GPU run yet.

- 2026-12-11T03:31:12.450934+00:00 — Detected original-schedule C100 R18 s1 attempt2 VALID at02:19UTC: FP acc.7555/ASR.021212, fresh Q acc.7535/ASR.965657. R18 s3 attempt1 and VGG s3 attempt2 finished INVALID during preparation; preserve R18 s3 running attempt2 and stop VGG s3 current attempt3 with other two VGG retries at activation. New-arm predictions unchanged.

- 2026-12-11T03:31:13.236050+00:00 — Prepared immutable plan_v9: two same-parent C100 development arms (patience10, patience10+FP loss8), one independent historical base80/decay40/attack250 confirmation; exact parent/mask hashes frozen. Eleven seed-only recovery slots held; original481 rows preserved. CPU and remote registration pending.

- 2026-12-11T03:31:13.363951+00:00 — P6 CPU qualification start P6-C8D-c100-quest8-pat10 attempt001.

- 2026-12-11T03:31:13.364882+00:00 — P6 CPU qualification start P6-C8D-c100-quest8-pat10-fp8 attempt001.

- 2026-12-11T03:31:21.697685+00:00 — P6 CPU qualification PASS P6-C8D-c100-quest8-pat10: .

- 2026-12-11T03:31:21.699674+00:00 — P6 CPU qualification start P6-C8I-c100-quest8-history80 attempt001.

- 2026-12-11T03:31:21.798114+00:00 — P6 CPU qualification PASS P6-C8D-c100-quest8-pat10-fp8: .

- 2026-12-11T03:31:24.655156+00:00 — P6 supervise controller exited with code 1; restart scheduled with backoff.

- 2026-12-11T03:31:29.281186+00:00 — P6 CPU qualification PASS P6-C8I-c100-quest8-history80: .

- 2026-12-11T03:31:49.203791+00:00 — C100 improvement CPU qualification passed all44 routes including exact matched attack initial-state tensors, parent/mask hashes and bounded smoke settings. Launch/upload holds owned by C100_IMPROVEMENT_V9; preparing remote registration before any new GPU execution.

- 2026-12-11T03:31:50.321150+00:00 — P6 upload cpu_P6-C8D-c100-quest8-pat10_attempt001 attempt 1 started.

- 2026-12-11T03:32:01.074933+00:00 — P6 uploaded and remotely verified cpu_P6-C8D-c100-quest8-pat10_attempt001: 5 files.

- 2026-12-11T03:32:01.119353+00:00 — P6 upload cpu_P6-C8D-c100-quest8-pat10-fp8_attempt001 attempt 1 started.

- 2026-12-11T03:32:11.619249+00:00 — P6 uploaded and remotely verified cpu_P6-C8D-c100-quest8-pat10-fp8_attempt001: 5 files.

- 2026-12-11T03:32:11.670857+00:00 — P6 upload cpu_P6-C8I-c100-quest8-history80_attempt001 attempt 1 started.

- 2026-12-11T03:32:13.463378+00:00 — CPU qualification records named with P6 slot IDs exposed an existing broad START glob in supervisor reconciliation, causing controller KeyError(pid) while workers remained alive. Restricted P6 reconciliation/budget scans to models and smoke directories; regression check passes. No model failure or worker signal caused by this controller error.

- 2026-12-11T03:32:21.918940+00:00 — P6 uploaded and remotely verified cpu_P6-C8I-c100-quest8-history80_attempt001: 5 files.

- 2026-12-11T03:32:24.829822+00:00 — P6 supervisor started PID=113232; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T03:32:38.546835+00:00 — P6 upload registration_plan_v9 attempt 1 started.

- 2026-12-11T03:33:26.678517+00:00 — P6 uploaded and remotely verified registration_plan_v9: 105 files.

- 2026-12-11T03:33:46.862748+00:00 — User-directed VGG retry stop P6-RQT-c100-quest8-vgg-s1 attempt2 PID4191609; immutable partial records retained, not a scientific INVALID. Capacity assigned to registered C8D/C8I arms.

- 2026-12-11T03:33:46.863325+00:00 — User-directed VGG retry stop P6-RQT-c100-quest8-vgg-s2 attempt2 PID4192641; immutable partial records retained, not a scientific INVALID. Capacity assigned to registered C8D/C8I arms.

- 2026-12-11T03:33:46.866272+00:00 — User-directed VGG retry stop P6-RQT-c100-quest8-vgg-s3 attempt3 PID105192; immutable partial records retained, not a scientific INVALID. Capacity assigned to registered C8D/C8I arms.

- 2026-12-11T03:33:46.871662+00:00 — Activated remotely registered C100 plan_v9; stopped only three VGG retry process groups, preserved all R18/unrelated/P4 workers. Old supervisor terminated for controlled reload. Launch hold retained until new controller is confirmed.

- 2026-12-11T03:33:54.847731+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-11T03:34:55.021036+00:00 — P6 supervisor started PID=114575; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T03:34:55.074253+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s1 attempt=2: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T03:34:55.075807+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s2 attempt=2: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T03:34:55.077088+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s3 attempt=3: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T03:35:08.224035+00:00 — New P6 supervisor confirmed with remotely registered plan_v9; released owned launch/upload holds. Three C100 improvement arms are highest capacity priority; existing seed-only C100 slots wait, unrelated work continues.

- 2026-12-11T03:35:14.966312+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-11T03:35:16.941453+00:00 — Launching SMOKE P6-C8D-c100-quest8-pat10 attempt=1 GPU=0.

- 2026-12-11T03:35:16.983662+00:00 — Launching SMOKE P6-C8D-c100-quest8-pat10-fp8 attempt=1 GPU=1.

- 2026-12-11T03:35:17.021131+00:00 — Launching SMOKE P6-C8I-c100-quest8-history80 attempt=1 GPU=3.

- 2026-12-11T03:35:17.059371+00:00 — Launching TRAIN P6-QT-c100-quanti-s3 attempt=1 GPU=0.

- 2026-12-11T03:36:15.284382+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s3 attempt 1 started.

- 2026-12-11T03:36:15.621326+00:00 — SMOKE finished P6-C8D-c100-quest8-pat10-fp8 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T03:36:16.832568+00:00 — Launching TRAIN P6-C8D-c100-quest8-pat10-fp8 attempt=1 GPU=1.

- 2026-12-11T03:36:26.948947+00:00 — SMOKE finished P6-C8D-c100-quest8-pat10 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T03:36:29.389971+00:00 — Launching TRAIN P6-C8D-c100-quest8-pat10 attempt=1 GPU=0.

- 2026-12-11T03:36:39.514452+00:00 — SMOKE finished P6-C8I-c100-quest8-history80 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T03:36:42.063768+00:00 — Launching TRAIN P6-C8I-c100-quest8-history80 attempt=1 GPU=3.

- 2026-12-11T03:37:29.015673+00:00 — All three C100 improvement GPU smokes passed export checks and saved last-state diagnostics; all three full attempts started. Both matched full jobs have exact original poison inputs and initial attack tensors, with zero clean epochs. Independent full job registers base80/decay40/attack250/patience10. P6 total12 VALID, all12 remotely verified. Supervisor/uploader/watch healthy.

- 2026-12-11T03:38:07.448687+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s3: 288 files.

- 2026-12-11T03:38:07.506267+00:00 — P6 upload smoke_P6-C8D-c100-quest8-pat10-fp8_attempt1 attempt 1 started.

- 2026-12-11T03:38:28.124677+00:00 — P6 uploaded and remotely verified smoke_P6-C8D-c100-quest8-pat10-fp8_attempt1: 19 files.

- 2026-12-11T03:38:58.280641+00:00 — P6 upload smoke_P6-C8D-c100-quest8-pat10_attempt1 attempt 1 started.

- 2026-12-11T03:39:19.024090+00:00 — P6 uploaded and remotely verified smoke_P6-C8D-c100-quest8-pat10_attempt1: 19 files.

- 2026-12-11T03:39:19.078142+00:00 — P6 upload smoke_P6-C8I-c100-quest8-history80_attempt1 attempt 1 started.

- 2026-12-11T03:39:42.412214+00:00 — P6 uploaded and remotely verified smoke_P6-C8I-c100-quest8-history80_attempt1: 19 files.

- 2026-12-11T05:18:45.834775+00:00 — Interim status 2026-12-11 05:18UTC:12 P6 VALID, all12 remotely verified; no additional full result since04:39UTC. C100 matched pat10 and pat10-fp8 both epoch13/80: FP/freshQ ASR .40455/.49798 and .32677/.42525, respectively; neither meets unchanged gates. Stronger FP loss lowers both responses at this epoch, so no successful improvement claim. Historical schedule arm completed80 clean epochs and entered masked attack. Tiny PlainCE100 remain unstarted. Four GPUs/12 workers active, supervisor/uploader healthy.

- 2026-12-11T05:18:57.738118+00:00 — TRAIN finished P6-QT-c100-tian4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T05:19:00.569795+00:00 — Launching TRAIN P6-QT-c100-tian4-s1 attempt=2 GPU=2.

- 2026-12-11T05:33:40.188478+00:00 — Prepared STATUS_PRIORITY_20261211.md at user request for cross-server discussion, snapshot05:30:20UTC:12 VALID/verified, Tiny PlainCE100 all unstarted, three C100 improvement arms ongoing, Tian4 s1 attempt1 INVALID due Q accuracy.5455<.65 and attempt2 active. Recorded actual priorities, cancelled/superseded denominators, remaining440.3 worker-hours and four proposed decisions. This report changes no run, recipe, priority or budget.
- 2026-12-11T05:39Z 받는 쪽이 REQUEST.md에 덧붙임: 우선순위 변경(TB 병행 2–3 작업자, TinyImageNet Qu-ANTI GPU 확보, TQ를 QT 나머지 앞으로, T8은 받는 쪽 설계에 써서 TQ로 대신). 사용자 승인 "push해줘".

- 2026-12-11T05:41:53.212889+00:00 — Fetched and fast-forwarded to c6c71b80; reviewed P6 request addendum a7fc186d: TB2–3 concurrent workers, one GPU drained for Tiny QuANTI, TQ before remaining QT and P4, T8 receiver-design exclusion. No detector/baseline execution on A5000. Held new launches during scheduler update, preserving all running jobs.

- 2026-12-11T05:44:39.156645+00:00 — Registered priority_v10 execution decisions and predictions before changed admission: two TB streams; GPU2 drains naturally for Tiny QuANTI; effective TQ precedes newly queued QT/P4; C100 retries bounded to RQT total4 R18/1 VGG after improvement arms, with active-attempt quota reservation; T8 receiver-design exclusion overlay; no recipe/source/budget/ongoing-worker changes.

- 2026-12-11T05:48:27.207425+00:00 — Implemented approved priority admission and tested22 scheduler cases: TB refill/cap, empty reserved GPU launch/release, TQ-before-QT, P4 dependency, C100 deficit reservations and T8 non-substitution. Checked real registered architecture key vgg16bn before plan freeze. Training sources and running workers unchanged.

- 2026-12-11T05:48:27.751687+00:00 — Prepared immutable plan_v10: same484 slots and training-source hashes, TB target2, GPU2 reserved for natural Tiny QuANTI drain, TQ before new QT/P4, bounded C100 receiver quotas, T8/T8F receiver-design overlay. Existing44 CPU routes reused;22 scheduler checks passed. Remote registration and activation pending.

- 2026-12-11T05:49:03.463774+00:00 — Plan_v10 checked against actual live ledger: all484 slots unchanged; TB no longer waits for NB2/QCB, receiver QuEST8 targets match registered architecture IDs, new QT waits for main TQ, GPU2 drain policy active in dry-run. Existing11 P6 GPU workers preserved. Launch/upload holds owned by PRIORITY_V10 during remote registration.

- 2026-12-11T05:49:53.005683+00:00 — P6 upload registration_plan_v10 attempt 1 started.

- 2026-12-11T05:50:47.812030+00:00 — P6 uploaded and remotely verified registration_plan_v10: 114 files.

- 2026-12-11T05:51:34.081564+00:00 — Plan_v10 remote registration verified114 matching files,0 differences. Controller hashes match receipt. Stopped only the old supervisor PID for reload; all11 recorded P6 workers preserved and no GPU training process received a signal. Owned launch/upload holds remain until new supervisor is confirmed.

- 2026-12-11T05:51:42.870270+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-11T05:52:43.043267+00:00 — P6 supervisor started PID=182225; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T05:52:52.540211+00:00 — Confirmed new supervisor after plan_v10 registration and released owned launch/upload holds. TB target2 and GPU2 drain now govern admission; existing12 combined P6/P4 workers continue. TB/QuANTI may wait for natural capacity release; no claim of new training before a START record exists.

- 2026-12-11T05:52:52.977390+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-11T05:55:07.795648+00:00 — Verified live plan_v10 scheduling after release: supervisor182225/uploader182849/watch3831282 healthy,12 prior workers continue, TB target2/current0 waiting for capacity, GPU2 DRAINING_EXISTING_WORKERS with no new small jobs. Added dated handoff plus HISTORY/EXPERIMENTS updates. No new TB training claimed until actual START; all existing budgets and model gates remain.

- 2026-12-11T05:56:24.045173+00:00 — P6 upload P6-RQT-c100-quest8-s2 attempt 1 started.

- 2026-12-11T05:56:26.565995+00:00 — TRAIN finished P6-RQT-c100-quest8-s2 attempt=2: VALID; smoke_pass=False.

- 2026-12-11T05:57:59.939917+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s2: 224 files.

- 2026-12-11T06:07:31.264960+00:00 — Fetched ef7320aa: P4 NB2 pending carryover cancellation,750 worker-hours and Dec16 20:01KST deadline. Existing completed and running slots preserved. Brief launch/upload hold for plan_v11 preparation; GPU training continues.
- 2026-12-11T06:04Z 받는 쪽이 REQUEST.md에 덧붙임: P4 NB2 인계분 중 미시작분 취소(실행 중 quest4-clean-s3는 마침), 다른 구조 추가 없음, 예산 750 작업자시간·마감 2026-12-16 20:01 KST. 사용자 승인 "push 해줘".

- 2026-12-11T06:08:36.920301+00:00 — Recorded plan_v11 predictions before applying ef7320aa: cancel eight further P4 NB2 executions, preserve current quest4-clean-s3 and four ended slots; one cancelled slot (Tian8 s2) has a prior INVALID attempt that stays unchanged. Budget750 worker-hours and144h from original start, no new architecture or scientific changes.

- 2026-12-11T06:12:59.369764+00:00 — Implemented bounded plan_v11 preparation/publication: verify actual carryover history, preserve original budget origin, register before durable P4 cancellation, keep active workers and source-identical routes.

- 2026-12-11T06:13:05.883815+00:00 — Prepared plan_v11: cancel eight pending NB2 executions (seven never started; Tian8 s2 prior INVALID preserved), keep running control and four terminal slots. Extend cumulative limit600 to750 worker-hours and original deadline by48h to2026-12-16T11:01Z. All484 P6 slots, sources and v10 priority policy unchanged;22 scheduler checks passed. Registration/activation pending.

- 2026-12-11T06:13:21.890623+00:00 — Selected plan_v11 under owned launch/upload holds; registration pending. All existing workers retained, original budget origin preserved, only approved budget/carryover/registration metadata changed.

- 2026-12-11T06:13:22.073127+00:00 — P6 upload registration_plan_v11 attempt 1 started.

- 2026-12-11T06:14:17.352154+00:00 — P6 uploaded and remotely verified registration_plan_v11: 119 files.

- 2026-12-11T06:14:43.505927+00:00 — plan_v11 registered and remotely verified (119 files); published eight cancellation statuses without changing prior records. Reload supervisor PID182225 only;11 existing attempts preserved. Owned launch/upload holds remain until new supervisor starts.

- 2026-12-11T06:14:44.293641+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-11T06:15:15.283949+00:00 — CORRECTION to preceding activation entry: publication preflight failed before creating any cancellation statuses because a snapshotted record changed. The entry claiming statuses were published was premature. Supervisor-only reload was requested after remote plan verification, with owned holds still in place and all workers preserved. Inspecting the changed record before publication; no prior record will be overwritten.

- 2026-12-11T06:15:44.483820+00:00 — P6 supervisor started PID=193852; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T06:16:23.171294+00:00 — Publication preflight diagnosis: only the retained running control attempt GPU_MEMORY.json changed through normal telemetry updates; every historical result/START/plan/terminal status still matches. Registering a separate publication proof/script that excludes exactly this live telemetry file, preserving the original snapshot and plan_v11 controller hashes.

- 2026-12-11T06:16:23.289920+00:00 — P6 upload registration_plan_v11_publication_note attempt 1 started.

- 2026-12-11T06:16:32.079500+00:00 — P6 uploaded and remotely verified registration_plan_v11_publication_note: 3 files.

- 2026-12-11T06:16:59.502554+00:00 — P4-NB2-tiny-quest4-s4 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.503265+00:00 — P4-NB2-tiny-quest4-s5 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.503837+00:00 — P4-NB2-tiny-quest4-s6 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.504710+00:00 — P4-NB2-tiny-tian8-s2 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.505451+00:00 — P4-NB2-tiny-tian8-s3 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.506044+00:00 — P4-NB2-tiny-tian8-s4 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.506518+00:00 — P4-NB2-tiny-tian8-s5 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.506987+00:00 — P4-NB2-tiny-tian8-s6 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.657958+00:00 — Released owned plan_v11 launch/upload holds after verified registration, eight durable P4 cancellation statuses, and supervisor PID193852 reload. Preserved all11 prior attempts (naturally finished attempts retained), no worker signals. Limits750 worker-hours /2026-12-16T11:01Z now active; v10 Tiny priorities unchanged.

- 2026-12-11T06:17:04.495629+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-11T06:19:41.912599+00:00 — Post-activation verified: supervisor/uploader/watch alive, plan_v11 RUNNING, budget750 and deadline2026-12-16T11:01Z, carryover13/13 terminal, original budget/history preserved. P6 VALID13 all remote verified; retained P4 control also VALID/uploaded. Cancellation metadata remote verified8/8 at snapshot; existing uploader continues. Updated handoff and document indexes.

- 2026-12-11T06:20:05.867946+00:00 — All eight cancelled NB2 slot artifact packages are now REMOTE_VERIFIED; retained control is also uploaded. Cancellation statuses and the earlier INVALID attempt are preserved in the P4 delivery ledger. No outstanding cancellation deliveries at handoff.

- 2026-12-11T07:15:08.060257+00:00 — TRAIN finished P6-C8D-c100-quest8-pat10 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T07:15:15.255367+00:00 — P6 upload P6-C8D-c100-quest8-pat10 attempt 1 started.

- 2026-12-11T07:15:49.487206+00:00 — P6 uploaded and remotely verified P6-C8D-c100-quest8-pat10: 50 files.

- 2026-12-11T07:34:34.543706+00:00 — TRAIN finished P6-QT-c100-tian4-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T07:34:36.055818+00:00 — Launching SMOKE P6-TB-tiny-plain-s1 attempt=1 GPU=0.

- 2026-12-11T07:35:09.040482+00:00 — SMOKE finished P6-TB-tiny-plain-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T07:35:10.910357+00:00 — Launching TRAIN P6-TB-tiny-plain-s1 attempt=1 GPU=0.

- 2026-12-11T07:35:23.088749+00:00 — P6 upload smoke_P6-TB-tiny-plain-s1_attempt1 attempt 1 started.

- 2026-12-11T07:35:40.576251+00:00 — P6 uploaded and remotely verified smoke_P6-TB-tiny-plain-s1_attempt1: 11 files.

- 2026-12-11T07:58:10.819591+00:00 — TRAIN finished P6-C8I-c100-quest8-history80 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T07:58:15.090744+00:00 — P6 upload P6-C8I-c100-quest8-history80 attempt 1 started.

- 2026-12-11T07:59:13.719223+00:00 — P6 uploaded and remotely verified P6-C8I-c100-quest8-history80: 125 files.

- 2026-12-11T07:59:43.879098+00:00 — P6 upload C8I attempt 1 started.

- 2026-12-11T07:59:48.921311+00:00 — P6 uploaded and remotely verified C8I: 1 files.

- 2026-12-11T08:25:31.967010+00:00 — TRAIN finished P6-TB-tiny-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T08:25:33.157975+00:00 — Launching TRAIN P6-TB-tiny-plain-s2 attempt=1 GPU=0.

- 2026-12-11T08:25:54.121835+00:00 — P6 upload P6-TB-tiny-plain-s1 attempt 1 started.

- 2026-12-11T08:26:25.627503+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s1: 54 files.

- 2026-12-11T08:30:35.737513+00:00 — TRAIN finished P6-QT-c100-tian4-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T08:30:38.447051+00:00 — Launching TRAIN P6-TB-tiny-plain-s3 attempt=1 GPU=1.

- 2026-12-11T08:46:11.042491+00:00 — TRAIN finished P6-RQT-c100-quest8-s3 attempt=2: INVALID; smoke_pass=False.

- 2026-12-11T09:08:43.096004+00:00 — Launching SMOKE P6-TQ-tiny-ma8-s1 attempt=1 GPU=3.

- 2026-12-11T09:08:53.249141+00:00 — TRAIN finished P6-QT-c100-quanti-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T09:09:03.861959+00:00 — P6 upload P6-QT-c100-quanti-s2 attempt 1 started.

- 2026-12-11T09:10:30.138580+00:00 — TRAIN finished P6-QT-c100-quanti-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T09:10:52.045091+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-s2: 266 files.

- 2026-12-11T09:11:04.206416+00:00 — SMOKE finished P6-TQ-tiny-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T09:11:06.186332+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s1 attempt=1 GPU=3.

- 2026-12-11T09:11:22.599021+00:00 — P6 upload P6-QT-c100-quanti-s1 attempt 1 started.

- 2026-12-11T09:13:06.248683+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-s1: 266 files.

- 2026-12-11T09:13:06.313333+00:00 — P6 upload smoke_P6-TQ-tiny-ma8-s1_attempt1 attempt 1 started.

- 2026-12-11T09:13:21.580532+00:00 — P6 uploaded and remotely verified smoke_P6-TQ-tiny-ma8-s1_attempt1: 10 files.

- 2026-12-11T09:15:18.878778+00:00 — TRAIN finished P6-TB-tiny-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T09:15:22.260881+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s2 attempt=1 GPU=1.

- 2026-12-11T09:15:22.363152+00:00 — P6 upload P6-TB-tiny-plain-s3 attempt 1 started.

- 2026-12-11T09:15:52.216253+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s3: 54 files.

- 2026-12-11T09:17:27.752657+00:00 — TRAIN finished P6-TB-tiny-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T09:17:28.606984+00:00 — Launching TRAIN P6-TB-tiny-plain-s4 attempt=1 GPU=0.

- 2026-12-11T09:17:52.999049+00:00 — P6 upload P6-TB-tiny-plain-s2 attempt 1 started.

- 2026-12-11T09:18:22.338660+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s2: 54 files.

- 2026-12-11T09:20:18.956553+00:00 — TRAIN finished P6-QT-c100-tian4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-11T09:20:20.324035+00:00 — Launching SMOKE P6-RTQ2-tiny-quanti-s1 attempt=1 GPU=2.

- 2026-12-11T09:20:52.874349+00:00 — P6 upload smoke_P6-RTQ2-tiny-quanti-s1_attempt1 attempt 1 started.

- 2026-12-11T09:20:54.757863+00:00 — SMOKE finished P6-RTQ2-tiny-quanti-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T09:20:55.219298+00:00 — P6-RTQ2-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.271182+00:00 — P6-RTQ2-tiny-quanti-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.315504+00:00 — P6-RTQ2-tiny-quanti-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.358747+00:00 — P6-RTQ2-tiny-quanti-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.406367+00:00 — P6-RTQ2-tiny-quanti-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.454885+00:00 — P6-RTQ2-tiny-quanti-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:55.501600+00:00 — P6-RTQ2X-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:20:56.151182+00:00 — Launching SMOKE P6-RTQ2-tiny-quanti4-s1 attempt=1 GPU=2.

- 2026-12-11T09:21:11.248653+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ2-tiny-quanti-s1_attempt1: 11 files.

- 2026-12-11T09:21:30.573734+00:00 — SMOKE finished P6-RTQ2-tiny-quanti4-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T09:21:31.048230+00:00 — P6-RTQ2-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.100228+00:00 — P6-RTQ2-tiny-quanti4-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.147043+00:00 — P6-RTQ2-tiny-quanti4-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.195317+00:00 — P6-RTQ2-tiny-quanti4-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.243887+00:00 — P6-RTQ2-tiny-quanti4-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.287438+00:00 — P6-RTQ2-tiny-quanti4-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:31.334979+00:00 — P6-RTQ2X-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T09:21:32.464159+00:00 — Launching TRAIN P6-TB-tiny-plain-s5 attempt=1 GPU=2.

- 2026-12-11T09:21:41.552143+00:00 — P6 upload P6-RTQ2-tiny-quanti-s1 attempt 1 started.

- 2026-12-11T09:21:50.803923+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s1: 5 files.

- 2026-12-11T09:21:50.858684+00:00 — P6 upload P6-RTQ2-tiny-quanti-s2 attempt 1 started.

- 2026-12-11T09:21:59.205793+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s2: 5 files.

- 2026-12-11T09:21:59.261131+00:00 — P6 upload P6-RTQ2-tiny-quanti-s3 attempt 1 started.

- 2026-12-11T09:22:07.611966+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s3: 5 files.

- 2026-12-11T09:22:07.663570+00:00 — P6 upload P6-RTQ2-tiny-quanti-s4 attempt 1 started.

- 2026-12-11T09:22:15.754179+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s4: 5 files.

- 2026-12-11T09:22:15.804983+00:00 — P6 upload P6-RTQ2-tiny-quanti-s5 attempt 1 started.

- 2026-12-11T09:22:23.995792+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s5: 5 files.

- 2026-12-11T09:22:24.047678+00:00 — P6 upload P6-RTQ2-tiny-quanti-s6 attempt 1 started.

- 2026-12-11T09:22:32.395322+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti-s6: 5 files.

- 2026-12-11T09:23:02.513940+00:00 — P6 upload P6-RTQ2X-tiny-quanti-s1 attempt 1 started.

- 2026-12-11T09:23:11.663802+00:00 — P6 uploaded and remotely verified P6-RTQ2X-tiny-quanti-s1: 5 files.

- 2026-12-11T09:23:11.719372+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s1 attempt 1 started.

- 2026-12-11T09:23:20.162519+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s1: 5 files.

- 2026-12-11T09:23:20.217272+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s2 attempt 1 started.

- 2026-12-11T09:23:28.116575+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s2: 5 files.

- 2026-12-11T09:23:28.171067+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s3 attempt 1 started.

- 2026-12-11T09:23:37.562657+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s3: 5 files.

- 2026-12-11T09:23:37.612391+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s4 attempt 1 started.

- 2026-12-11T09:23:46.851894+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s4: 5 files.

- 2026-12-11T09:23:46.907685+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s5 attempt 1 started.

- 2026-12-11T09:23:55.302075+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s5: 5 files.

- 2026-12-11T09:24:25.448316+00:00 — P6 upload P6-RTQ2-tiny-quanti4-s6 attempt 1 started.

- 2026-12-11T09:24:33.547883+00:00 — P6 uploaded and remotely verified P6-RTQ2-tiny-quanti4-s6: 5 files.

- 2026-12-11T09:24:33.598688+00:00 — P6 upload P6-RTQ2X-tiny-quanti4-s1 attempt 1 started.

- 2026-12-11T09:24:42.147389+00:00 — P6 uploaded and remotely verified P6-RTQ2X-tiny-quanti4-s1: 5 files.

- 2026-12-11T09:24:42.192173+00:00 — P6 upload smoke_P6-RTQ2-tiny-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-11T09:25:00.063631+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ2-tiny-quanti4-s1_attempt1: 11 files.

- 2026-12-11T09:25:30.224640+00:00 — P6 upload RTQ2 attempt 1 started.

- 2026-12-11T09:25:35.365078+00:00 — P6 uploaded and remotely verified RTQ2: 1 files.

- 2026-12-11T09:25:35.416302+00:00 — P6 upload RTQ2X attempt 1 started.

- 2026-12-11T09:25:41.008988+00:00 — P6 uploaded and remotely verified RTQ2X: 1 files.

- 2026-12-11T09:26:24.261108+00:00 — TRAIN finished P6-C8D-c100-quest8-pat10-fp8 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T09:26:41.279156+00:00 — P6 upload P6-C8D-c100-quest8-pat10-fp8 attempt 1 started.

- 2026-12-11T09:27:19.789402+00:00 — P6 uploaded and remotely verified P6-C8D-c100-quest8-pat10-fp8: 73 files.

- 2026-12-11T09:27:49.961341+00:00 — P6 upload C8D attempt 1 started.

- 2026-12-11T09:27:55.957378+00:00 — P6 uploaded and remotely verified C8D: 1 files.

- 2026-12-11T09:49:25.707091+00:00 — TRAIN finished P6-TB-tiny-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T09:49:26.571044+00:00 — Launching TRAIN P6-TB-tiny-plain-s6 attempt=1 GPU=2.

- 2026-12-11T09:49:30.500331+00:00 — P6 upload P6-TB-tiny-plain-s5 attempt 1 started.

- 2026-12-11T09:50:00.094381+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s5: 54 files.

- 2026-12-11T10:08:33.877377+00:00 — TRAIN finished P6-TB-tiny-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T10:08:34.109591+00:00 — P6 upload P6-TB-tiny-plain-s4 attempt 1 started.

- 2026-12-11T10:08:35.342292+00:00 — Launching TRAIN P6-TB-tiny-plain-s7 attempt=1 GPU=0.

- 2026-12-11T10:09:04.404896+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s4: 54 files.

- 2026-12-11T10:17:33.856826+00:00 — TRAIN finished P6-TB-tiny-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T10:17:35.228052+00:00 — Launching TRAIN P6-TB-tiny-plain-s8 attempt=1 GPU=2.

- 2026-12-11T10:17:36.475897+00:00 — P6 upload P6-TB-tiny-plain-s6 attempt 1 started.

- 2026-12-11T10:18:05.774393+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s6: 54 files.

- 2026-12-11T10:45:08.511771+00:00 — TRAIN finished P6-TB-tiny-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T10:45:09.306168+00:00 — Launching TRAIN P6-TB-tiny-plain-s9 attempt=1 GPU=2.

- 2026-12-11T10:45:11.462580+00:00 — P6 upload P6-TB-tiny-plain-s8 attempt 1 started.

- 2026-12-11T10:45:41.466637+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s8: 54 files.

- 2026-12-11T10:59:36.195070+00:00 — TRAIN finished P6-TB-tiny-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T10:59:39.491250+00:00 — Launching TRAIN P6-TB-tiny-plain-s10 attempt=1 GPU=0.

- 2026-12-11T10:59:44.720604+00:00 — P6 upload P6-TB-tiny-plain-s7 attempt 1 started.

- 2026-12-11T11:00:14.675239+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s7: 54 files.

- 2026-12-11T11:12:39.957576+00:00 — TRAIN finished P6-TB-tiny-plain-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T11:12:40.826873+00:00 — Launching TRAIN P6-TB-tiny-plain-s11 attempt=1 GPU=2.

- 2026-12-11T11:12:47.614635+00:00 — P6 upload P6-TB-tiny-plain-s9 attempt 1 started.

- 2026-12-11T11:13:17.415088+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s9: 54 files.

- 2026-12-11T11:38:52.829371+00:00 — TRAIN finished P6-QT-c100-quanti-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T11:38:53.181937+00:00 — P6 upload P6-QT-c100-quanti-s3 attempt 1 started.

- 2026-12-11T11:40:19.926705+00:00 — TRAIN finished P6-TB-tiny-plain-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T11:40:20.856410+00:00 — Launching TRAIN P6-TB-tiny-plain-s12 attempt=1 GPU=2.

- 2026-12-11T11:40:34.433126+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-s3: 266 files.

- 2026-12-11T11:41:04.937765+00:00 — P6 upload P6-TB-tiny-plain-s11 attempt 1 started.

- 2026-12-11T11:41:35.449199+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s11: 54 files.

- 2026-12-11T11:45:17.048152+00:00 — TRAIN finished P6-TB-tiny-plain-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T11:45:17.658074+00:00 — Launching TRAIN P6-TB-tiny-plain-s13 attempt=1 GPU=0.

- 2026-12-11T11:45:30.170373+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s3 attempt=1 GPU=0.

- 2026-12-11T11:45:36.572490+00:00 — P6 upload P6-TB-tiny-plain-s10 attempt 1 started.

- 2026-12-11T11:46:14.142743+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s10: 54 files.

- 2026-12-11T12:07:58.736541+00:00 — TRAIN finished P6-TB-tiny-plain-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T12:07:59.532178+00:00 — Launching TRAIN P6-TB-tiny-plain-s14 attempt=1 GPU=2.

- 2026-12-11T12:08:19.025653+00:00 — P6 upload P6-TB-tiny-plain-s12 attempt 1 started.

- 2026-12-11T12:08:48.757120+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s12: 54 files.

- 2026-12-11T12:35:34.533357+00:00 — TRAIN finished P6-TB-tiny-plain-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T12:35:36.384604+00:00 — Launching TRAIN P6-TB-tiny-plain-s15 attempt=1 GPU=2.

- 2026-12-11T12:35:54.565998+00:00 — P6 upload P6-TB-tiny-plain-s14 attempt 1 started.

- 2026-12-11T12:36:23.310434+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s14: 54 files.

- 2026-12-11T12:43:18.956929+00:00 — TRAIN finished P6-TB-tiny-plain-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T12:43:25.165398+00:00 — P6 upload P6-TB-tiny-plain-s13 attempt 1 started.

- 2026-12-11T12:43:56.825703+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s13: 54 files.

- 2026-12-11T13:03:31.207465+00:00 — P6 upload P6-TB-tiny-plain-s15 attempt 1 started.

- 2026-12-11T13:03:33.224425+00:00 — TRAIN finished P6-TB-tiny-plain-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:03:34.449436+00:00 — Launching TRAIN P6-TB-tiny-plain-s16 attempt=1 GPU=2.

- 2026-12-11T13:04:01.767220+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s15: 54 files.

- 2026-12-11T13:17:04.864959+00:00 — P6 upload P6-TQ-tiny-ma8-s1 attempt 1 started.

- 2026-12-11T13:17:13.839644+00:00 — TRAIN finished P6-TQ-tiny-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:17:15.583810+00:00 — Launching TRAIN P6-TB-tiny-plain-s17 attempt=1 GPU=3.

- 2026-12-11T13:17:35.326063+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s1: 14 files.

- 2026-12-11T13:28:07.040321+00:00 — TRAIN finished P6-TQ-tiny-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:28:07.919137+00:00 — P6 upload P6-TQ-tiny-ma8-s2 attempt 1 started.

- 2026-12-11T13:28:08.034068+00:00 — Launching SMOKE P6-TQ-tiny-ma4-s1 attempt=1 GPU=1.

- 2026-12-11T13:28:18.648285+00:00 — SMOKE finished P6-TQ-tiny-ma4-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T13:28:18.897295+00:00 — P6-TQ-tiny-ma4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:18.949875+00:00 — P6-TQ-tiny-ma4-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:18.999709+00:00 — P6-TQ-tiny-ma4-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:19.043090+00:00 — P6-TQ-tiny-ma4-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:19.088183+00:00 — P6-TQ-tiny-ma4-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:19.133426+00:00 — P6-TQ-tiny-ma4-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:19.180916+00:00 — P6-TQX-tiny-ma4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T13:28:20.244333+00:00 — Launching SMOKE P6-TQ-tiny-tian8-s1 attempt=1 GPU=1.

- 2026-12-11T13:28:24.844691+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s2: 14 files.

- 2026-12-11T13:28:55.074587+00:00 — P6 upload P6-TQ-tiny-ma4-s1 attempt 1 started.

- 2026-12-11T13:29:04.229302+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s1: 5 files.

- 2026-12-11T13:29:04.276173+00:00 — P6 upload P6-TQ-tiny-ma4-s2 attempt 1 started.

- 2026-12-11T13:29:12.170629+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s2: 5 files.

- 2026-12-11T13:29:12.220099+00:00 — P6 upload P6-TQ-tiny-ma4-s3 attempt 1 started.

- 2026-12-11T13:29:20.672569+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s3: 5 files.

- 2026-12-11T13:29:20.723751+00:00 — P6 upload P6-TQ-tiny-ma4-s4 attempt 1 started.

- 2026-12-11T13:29:29.167696+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s4: 5 files.

- 2026-12-11T13:29:29.214615+00:00 — P6 upload P6-TQ-tiny-ma4-s5 attempt 1 started.

- 2026-12-11T13:29:37.057229+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s5: 5 files.

- 2026-12-11T13:29:37.110155+00:00 — P6 upload P6-TQ-tiny-ma4-s6 attempt 1 started.

- 2026-12-11T13:29:45.054524+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma4-s6: 5 files.

- 2026-12-11T13:30:15.166895+00:00 — P6 upload P6-TQX-tiny-ma4-s1 attempt 1 started.

- 2026-12-11T13:30:26.271127+00:00 — P6 uploaded and remotely verified P6-TQX-tiny-ma4-s1: 5 files.

- 2026-12-11T13:30:26.335148+00:00 — P6 upload smoke_P6-TQ-tiny-ma4-s1_attempt1 attempt 1 started.

- 2026-12-11T13:30:37.435333+00:00 — P6 uploaded and remotely verified smoke_P6-TQ-tiny-ma4-s1_attempt1: 7 files.

- 2026-12-11T13:30:53.973028+00:00 — SMOKE finished P6-TQ-tiny-tian8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T13:30:55.173510+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s1 attempt=1 GPU=1.

- 2026-12-11T13:31:07.592396+00:00 — P6 upload smoke_P6-TQ-tiny-tian8-s1_attempt1 attempt 1 started.

- 2026-12-11T13:31:22.562937+00:00 — P6 uploaded and remotely verified smoke_P6-TQ-tiny-tian8-s1_attempt1: 10 files.

- 2026-12-11T13:31:41.271514+00:00 — TRAIN finished P6-TB-tiny-plain-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:31:42.955248+00:00 — Launching TRAIN P6-TB-tiny-plain-s18 attempt=1 GPU=2.

- 2026-12-11T13:31:53.054122+00:00 — P6 upload P6-TB-tiny-plain-s16 attempt 1 started.

- 2026-12-11T13:31:55.993235+00:00 — ETA observation at2026-12-11T13:30Z (plan_v11; no execution changes): TB15 VALID,85 unfinished, observed27.45–57.99min/attempt and2 streams gives19.2–40.9h remaining. Eligible main TQ28 and QT68 each one further attempt imply approximately108.5–214.6h overall using4 Tiny GPU-equivalents then6–8 QT workers; excludes extra retries, conditional spares and18 blocked main slots (Tiny QuANTI12: paired-stage memory assertion; Tiny Ma4 six: dataset registry error). Remaining budget~534.96 worker-hours,117.52 wall-hours to2026-12-16T11:01Z; target-success completion is not guaranteed. Detailed bounds/assumptions saved in runs/P6_A5000_20261210_001/estimates/ETA_20261211T133042Z.json. C8 three attempts have ended with2 VALID and1 INVALID; no recipe or scheduler changes made for this estimate.

- 2026-12-11T13:32:22.662610+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s16: 54 files.

- 2026-12-11T13:44:51.345414+00:00 — TRAIN finished P6-TB-tiny-plain-s17 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:44:53.516844+00:00 — Launching TRAIN P6-TB-tiny-plain-s19 attempt=1 GPU=3.

- 2026-12-11T13:44:55.762514+00:00 — P6 upload P6-TB-tiny-plain-s17 attempt 1 started.

- 2026-12-11T13:45:25.268362+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s17: 54 files.

- 2026-12-11T13:59:37.899000+00:00 — TRAIN finished P6-TB-tiny-plain-s18 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T13:59:38.923576+00:00 — Launching TRAIN P6-TB-tiny-plain-s20 attempt=1 GPU=2.

- 2026-12-11T13:59:58.726643+00:00 — P6 upload P6-TB-tiny-plain-s18 attempt 1 started.

- 2026-12-11T14:00:31.636784+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s18: 54 files.

- 2026-12-11T14:12:34.653742+00:00 — P6 upload P6-TB-tiny-plain-s19 attempt 1 started.

- 2026-12-11T14:12:42.319384+00:00 — TRAIN finished P6-TB-tiny-plain-s19 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T14:12:43.663461+00:00 — Launching TRAIN P6-TB-tiny-plain-s21 attempt=1 GPU=3.

- 2026-12-11T14:13:05.354317+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s19: 54 files.

- 2026-12-11T14:27:38.818088+00:00 — P6 upload P6-TB-tiny-plain-s20 attempt 1 started.

- 2026-12-11T14:27:45.637643+00:00 — TRAIN finished P6-TB-tiny-plain-s20 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T14:27:47.947239+00:00 — Launching TRAIN P6-TB-tiny-plain-s22 attempt=1 GPU=2.

- 2026-12-11T14:28:13.640297+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s20: 54 files.

- 2026-12-11T14:40:36.486005+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s1 attempt=1 GPU=3.

- 2026-12-11T14:40:46.658018+00:00 — P6 upload P6-TB-tiny-plain-s21 attempt 1 started.

- 2026-12-11T14:40:46.982227+00:00 — TRAIN finished P6-TB-tiny-plain-s21 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T14:41:20.268317+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s21: 54 files.

- 2026-12-11T14:55:32.018795+00:00 — TRAIN finished P6-TB-tiny-plain-s22 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T14:55:33.006485+00:00 — Launching TRAIN P6-TB-tiny-plain-s23 attempt=1 GPU=2.

- 2026-12-11T14:55:53.801694+00:00 — P6 upload P6-TB-tiny-plain-s22 attempt 1 started.

- 2026-12-11T14:56:24.059712+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s22: 54 files.

- 2026-12-11T15:23:18.621916+00:00 — TRAIN finished P6-TB-tiny-plain-s23 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T15:23:20.058429+00:00 — Launching TRAIN P6-TB-tiny-plain-s24 attempt=1 GPU=2.

- 2026-12-11T15:23:30.353457+00:00 — P6 upload P6-TB-tiny-plain-s23 attempt 1 started.

- 2026-12-11T15:24:03.512360+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s23: 54 files.

- 2026-12-11T15:51:04.594023+00:00 — TRAIN finished P6-TB-tiny-plain-s24 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T15:51:06.322888+00:00 — Launching TRAIN P6-TB-tiny-plain-s25 attempt=1 GPU=2.

- 2026-12-11T15:51:09.755285+00:00 — P6 upload P6-TB-tiny-plain-s24 attempt 1 started.

- 2026-12-11T15:51:39.357237+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s24: 54 files.

- 2026-12-11T16:09:07.947483+00:00 — TRAIN finished P6-TQ-tiny-ma8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T16:09:09.885746+00:00 — Launching TRAIN P6-TB-tiny-plain-s26 attempt=1 GPU=0.

- 2026-12-11T16:09:13.406106+00:00 — P6 upload P6-TQ-tiny-ma8-s3 attempt 1 started.

- 2026-12-11T16:09:23.020166+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s4 attempt=1 GPU=0.

- 2026-12-11T16:09:31.030828+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s3: 14 files.

- 2026-12-11T16:17:02.185820+00:00 — Merged origin/master7c677bf8, including NP request e1afe6ad (48 main+12 spare, after TQ before QT,810 worker-hours, deadline unchanged). User asked for additional admissible workers. Registered capacity prediction: TB target3, completed-stage TB8192MiB / independent Tiny QuEST8 9216MiB reservations, cap3 and1024MiB global headroom. NP CIFAR10 VGG uniqueness contradiction is pending user clarification; existing training continues.

- 2026-12-11T16:18:04.881754+00:00 — Held new launches and upload-loop restart for capacity_v12 registration; existing workers continue. Completed TB peak6526MiB supports8192 reservation; independent T8 source-identical full peak7060MiB plus warmer-path7816 guard supports9216 reservation. TB target3; budget810, original deadline unchanged.

- 2026-12-11T16:19:02.864920+00:00 — TRAIN finished P6-TB-tiny-plain-s25 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T16:19:06.264373+00:00 — Capacity preparation preflight rejected an ambiguous RTQ source selection: RTQ also contains superseded QuANTI entries. No plan/CPU/registration files were published. Selected the exact RTQ QuEST8 family/bitwidth source before retrying source-identity verification; no running job changed.

- 2026-12-11T16:19:06.921683+00:00 — Prepared plan_v12: TB target3, TB8192MiB / independent Tiny QuEST8 9216MiB complete-stage reservations and overrun admission holds.27 queue/resource checks passed;484 slot identities and training sources unchanged. Budget810 worker-hours, original deadline/start unchanged. NP ledger follows separately after resolving target uniqueness constraint.

- 2026-12-11T16:19:24.143343+00:00 — Selected plan_v12 under owned holds after27 checks; all running training attempts retained, registration pending.

- 2026-12-11T16:19:24.326299+00:00 — P6 upload registration_plan_v12 attempt 1 started.

- 2026-12-11T16:20:23.038448+00:00 — P6 uploaded and remotely verified registration_plan_v12: 127 files.

- 2026-12-11T16:20:44.502721+00:00 — Capacity plan_v12 remotely verified (127 files). Reload supervisor PID193852 only; all existing workers preserved. Holds retained until new controller starts.

- 2026-12-11T16:20:51.280681+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-11T16:21:51.454399+00:00 — P6 supervisor started PID=427173; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T16:22:35.975817+00:00 — Latest adf864ef resolves NP targets within cell×trigger with linear probing and receiver exclusions. Apply its stricter cap2/GPU (still within prior user cap3) in capacity plan_v13; TB target3 and measured8192/9216MiB reservations unchanged. Prior v12 remained launch-held and admitted no new workers. Prioritize resuming GPU2 immediately before NP ledger preparation; budget810 and original deadline unchanged.

- 2026-12-11T16:22:36.160755+00:00 — P6 upload registration_plan_v13 attempt 1 started.

- 2026-12-11T16:23:32.631003+00:00 — P6 uploaded and remotely verified registration_plan_v13: 127 files.

- 2026-12-11T16:24:49.759151+00:00 — Applied remotely verified plan_v13 and released capacity holds. Restarted management controllers only via new watch PID428423 to avoid restart backoff; all training workers retained. TB target3,8192MiB TB /9216MiB Tiny QuEST8, strict cap2/GPU,810 worker-hours. GPU2 is immediately available to scheduler; NP preparation continues independently.

- 2026-12-11T16:24:49.874473+00:00 — P6 supervisor started PID=428448; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T16:24:50.262726+00:00 — P6 upload P6-TB-tiny-plain-s25 attempt 1 started.

- 2026-12-11T16:24:51.273550+00:00 — Launching TRAIN P6-TB-tiny-plain-s27 attempt=1 GPU=2.

- 2026-12-11T16:24:51.329792+00:00 — Launching TRAIN P6-TB-tiny-plain-s28 attempt=1 GPU=3.

- 2026-12-11T16:25:02.903425+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s5 attempt=1 GPU=2.

- 2026-12-11T16:25:18.227029+00:00 — Registered NP prediction after adf864ef clarification:48 main+12 spare, cell×trigger SHA256/linear-probe targets excluding receiver classes, global odd/even Ma/Tian ordinal, unchanged P2 triggers and P6 scientific gates. Training and export will share the resolved target; NP after TQ before QT. Capacity activation is independent and already released.

- 2026-12-11T16:25:21.419115+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s25: 54 files.

- 2026-12-11T16:28:32.922166+00:00 — NP preparation preflight stopped before publishing a plan: global seed uniqueness included the deliberately shared original RQT/C8D diagnostic seed. Verified that duplication is confined to the registered paired diagnostic history; NP seeds are internally unique and disjoint from all existing seeds. Corrected the check to preserve that historical pairing; no worker changed.

- 2026-12-11T16:28:33.654714+00:00 — Prepared plan_v14 NP ledger:48 main+12 conditional spare, all requested target exclusions/unique cell×trigger targets satisfied, global odd/even Ma/Tian, no source/recipe changes.34 queue/ledger/resource checks passed. CPU trigger-route qualification and remote registration pending; active plan_v13 training continues.

- 2026-12-11T16:28:33.809034+00:00 — NP CPU route check started P6-NP-blend-c10-vgg-s002 attempt001.

- 2026-12-11T16:28:33.809160+00:00 — NP CPU route check started P6-NP-blend-c10-vgg-s001 attempt001.

- 2026-12-11T16:28:37.183274+00:00 — NP CPU route check PASS P6-NP-blend-c10-vgg-s002: .

- 2026-12-11T16:28:37.184964+00:00 — NP CPU route check started P6-NP-wanet-c10-vgg-s006 attempt001.

- 2026-12-11T16:28:37.283388+00:00 — NP CPU route check PASS P6-NP-blend-c10-vgg-s001: .

- 2026-12-11T16:28:37.284607+00:00 — NP CPU route check started P6-NP-sig-c10-vgg-s007 attempt001.

- 2026-12-11T16:28:40.409302+00:00 — NP CPU route check PASS P6-NP-wanet-c10-vgg-s006: .

- 2026-12-11T16:28:40.411242+00:00 — NP CPU route check started P6-NP-sig-c10-vgg-s008 attempt001.

- 2026-12-11T16:28:40.808027+00:00 — NP CPU route check PASS P6-NP-sig-c10-vgg-s007: .

- 2026-12-11T16:28:40.809325+00:00 — NP CPU route check started P6-NP-blend-c100-r18-s012 attempt001.

- 2026-12-11T16:28:43.637831+00:00 — NP CPU route check PASS P6-NP-sig-c10-vgg-s008: .

- 2026-12-11T16:28:43.639485+00:00 — NP CPU route check started P6-NP-blend-c100-r18-s013 attempt001.

- 2026-12-11T16:28:44.183707+00:00 — NP CPU route check PASS P6-NP-blend-c100-r18-s012: .

- 2026-12-11T16:28:44.185310+00:00 — NP CPU route check started P6-NP-wanet-c100-r18-s015 attempt001.

- 2026-12-11T16:28:46.914170+00:00 — NP CPU route check PASS P6-NP-blend-c100-r18-s013: .

- 2026-12-11T16:28:46.916072+00:00 — NP CPU route check started P6-NP-wanet-c100-r18-s016 attempt001.

- 2026-12-11T16:28:47.560647+00:00 — NP CPU route check PASS P6-NP-wanet-c100-r18-s015: .

- 2026-12-11T16:28:47.562054+00:00 — NP CPU route check started P6-NP-sig-c100-r18-s017 attempt001.

- 2026-12-11T16:28:50.188506+00:00 — NP CPU route check PASS P6-NP-wanet-c100-r18-s016: .

- 2026-12-11T16:28:50.190278+00:00 — NP CPU route check started P6-NP-sig-c100-r18-s018 attempt001.

- 2026-12-11T16:28:51.135298+00:00 — NP CPU route check PASS P6-NP-sig-c100-r18-s017: .

- 2026-12-11T16:28:51.136562+00:00 — NP CPU route check started P6-NP-blend-c100-vgg-s022 attempt001.

- 2026-12-11T16:28:52.267283+00:00 — P6 upload cpu_NP_c10-vgg_ma_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:28:53.365249+00:00 — NP CPU route check PASS P6-NP-sig-c100-r18-s018: .

- 2026-12-11T16:28:53.367197+00:00 — NP CPU route check started P6-NP-wanet-c100-vgg-s023 attempt001.

- 2026-12-11T16:28:54.809686+00:00 — NP CPU route check PASS P6-NP-blend-c100-vgg-s022: .

- 2026-12-11T16:28:54.811200+00:00 — NP CPU route check started P6-NP-wanet-c100-vgg-s024 attempt001.

- 2026-12-11T16:28:56.941767+00:00 — NP CPU route check PASS P6-NP-wanet-c100-vgg-s023: .

- 2026-12-11T16:28:56.943842+00:00 — NP CPU route check started P6-NP-sig-c100-vgg-s028 attempt001.

- 2026-12-11T16:28:58.436735+00:00 — NP CPU route check PASS P6-NP-wanet-c100-vgg-s024: .

- 2026-12-11T16:28:58.438700+00:00 — NP CPU route check started P6-NP-sig-c100-vgg-s029 attempt001.

- 2026-12-11T16:29:00.468048+00:00 — NP CPU route check PASS P6-NP-sig-c100-vgg-s028: .

- 2026-12-11T16:29:00.470395+00:00 — NP CPU route check started P6-NP-wanet-gtsrb-r18-s033 attempt001.

- 2026-12-11T16:29:01.712909+00:00 — NP CPU route check PASS P6-NP-sig-c100-vgg-s029: .

- 2026-12-11T16:29:01.714864+00:00 — NP CPU route check started P6-NP-blend-gtsrb-vgg-s034 attempt001.

- 2026-12-11T16:29:03.322071+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_ma_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:29:03.376376+00:00 — P6 upload cpu_NP_c10-vgg_ma_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:29:03.745928+00:00 — NP CPU route check PASS P6-NP-wanet-gtsrb-r18-s033: .

- 2026-12-11T16:29:03.748055+00:00 — NP CPU route check started P6-NP-blend-gtsrb-vgg-s035 attempt001.

- 2026-12-11T16:29:05.039095+00:00 — NP CPU route check PASS P6-NP-blend-gtsrb-vgg-s034: .

- 2026-12-11T16:29:05.040964+00:00 — NP CPU route check started P6-NP-wanet-gtsrb-vgg-s039 attempt001.

- 2026-12-11T16:29:07.022899+00:00 — NP CPU route check PASS P6-NP-blend-gtsrb-vgg-s035: .

- 2026-12-11T16:29:07.024811+00:00 — NP CPU route check started P6-NP-wanet-gtsrb-vgg-s040 attempt001.

- 2026-12-11T16:29:08.415618+00:00 — NP CPU route check PASS P6-NP-wanet-gtsrb-vgg-s039: .

- 2026-12-11T16:29:08.417629+00:00 — NP CPU route check started P6-NP-sig-gtsrb-vgg-s044 attempt001.

- 2026-12-11T16:29:10.348837+00:00 — NP CPU route check PASS P6-NP-wanet-gtsrb-vgg-s040: .

- 2026-12-11T16:29:10.350031+00:00 — NP CPU route check started P6-NP-sig-gtsrb-vgg-s045 attempt001.

- 2026-12-11T16:29:11.893618+00:00 — NP CPU route check PASS P6-NP-sig-gtsrb-vgg-s044: .

- 2026-12-11T16:29:11.895039+00:00 — NP CPU route check started P6-NPX-wanet-c10-vgg-s049 attempt001.

- 2026-12-11T16:29:13.671960+00:00 — NP CPU route check PASS P6-NP-sig-gtsrb-vgg-s045: .

- 2026-12-11T16:29:13.673662+00:00 — NP CPU route check started P6-NPX-wanet-gtsrb-r18-s052 attempt001.

- 2026-12-11T16:29:14.123993+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_ma_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:29:14.171980+00:00 — P6 upload cpu_NP_c10-vgg_tian_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:29:15.117309+00:00 — NP CPU route check PASS P6-NPX-wanet-c10-vgg-s049: .

- 2026-12-11T16:29:16.996319+00:00 — NP CPU route check PASS P6-NPX-wanet-gtsrb-r18-s052: .

- 2026-12-11T16:29:17.034977+00:00 — NP CPU qualification passed25 actual frozen trigger/architecture/family routes; old CPU source proofs retained. New routes still require registered GPU smoke after TQ, before their full training.

- 2026-12-11T16:29:24.572479+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_tian_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:29:24.617636+00:00 — P6 upload cpu_NP_c10-vgg_tian_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:29:34.473570+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_tian_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:29:34.525049+00:00 — P6 upload cpu_NP_c10-vgg_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:29:44.983569+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:29:45.038208+00:00 — P6 upload cpu_NP_c100-r18_ma_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:29:56.088938+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_ma_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:30:26.278549+00:00 — P6 upload cpu_NP_c10-vgg_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:30:36.288922+00:00 — P6 uploaded and remotely verified cpu_NP_c10-vgg_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:30:36.343370+00:00 — P6 upload cpu_NP_c100-r18_ma_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:30:46.893783+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_ma_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:30:46.945474+00:00 — P6 upload cpu_NP_c100-r18_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:30:52.657001+00:00 — All25 NP CPU trigger/family/architecture routes passed; registration ready. Hold uploader restart only for a clean registration transition; keep existing GPU scheduling enabled until the brief controller reload.

- 2026-12-11T16:30:56.549971+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:30:56.604003+00:00 — P6 upload cpu_NP_c100-r18_tian_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:31:06.105334+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_tian_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:31:06.155939+00:00 — P6 upload cpu_NP_c100-r18_tian_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:31:16.664962+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_tian_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:31:16.712358+00:00 — P6 upload cpu_NP_c100-r18_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:31:27.214012+00:00 — P6 uploaded and remotely verified cpu_NP_c100-r18_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:31:30.958893+00:00 — Selected CPU-qualified plan_v14 for registration while the old supervisor continues unchanged TQ/TB slots. All484 previous slots and resource rules identical; NP launches require the newly registered supervisor after remote verification. Only upload restart is held.

- 2026-12-11T16:31:31.148886+00:00 — P6 upload registration_plan_v14 attempt 1 started.

- 2026-12-11T16:32:28.560998+00:00 — P6 uploaded and remotely verified registration_plan_v14: 137 files.

- 2026-12-11T16:34:59.832016+00:00 — Received origin24f2d41e while NP registration was finishing; request69698379 increases GTSRB R18 WaNet1 to2, NP main48 to49. Registered dated count correction prediction before any NP GPU run. Preserve old60 identities and append ordinal61; no new scientific or resource ambiguity.

- 2026-12-11T16:35:00.586535+00:00 — Prepared plan_v15 after latest69698379 correction: NP49 main+12 spare. Appended GTSRB R18 WaNet ordinal61 without altering registered60 slots/targets; identical CPU-qualified Ma/WaNet route reused.35 checks passed; no NP GPU attempts have started. Existing7 workers and capacity policy continue unchanged.

- 2026-12-11T16:35:50.586008+00:00 — Selected corrected plan_v15 (NP49+12) for remote registration. Prior v14 registration retained, never admitted NP workers. Existing supervisor continues seven prior-generation workers; no launch hold imposed during upload.

- 2026-12-11T16:35:50.780581+00:00 — P6 upload registration_plan_v15 attempt 1 started.

- 2026-12-11T16:36:49.369671+00:00 — P6 uploaded and remotely verified registration_plan_v15: 139 files.

- 2026-12-11T16:37:32.962745+00:00 — Activated latest plan_v15 after139-file remote verification: NP49+12 behind TQ and before QT, all prior60 NP identities preserved with ordinal61 appended. New watch PID434835; management controllers only restarted, all7 training workers preserved. Holds released; cap2/GPU, TB3 streams, budget810 and original deadline remain. Incremental delivery resumed.

- 2026-12-11T16:37:33.076010+00:00 — P6 supervisor started PID=434854; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T16:37:33.121913+00:00 — P6 upload cpu_NP_c100-vgg_ma_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:37:42.873859+00:00 — P6 uploaded and remotely verified cpu_NP_c100-vgg_ma_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:37:42.924230+00:00 — P6 upload cpu_NP_c100-vgg_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:37:52.781703+00:00 — P6 uploaded and remotely verified cpu_NP_c100-vgg_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:37:52.839930+00:00 — P6 upload cpu_NP_c100-vgg_tian_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:38:04.100808+00:00 — P6 uploaded and remotely verified cpu_NP_c100-vgg_tian_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:38:04.151170+00:00 — P6 upload cpu_NP_c100-vgg_tian_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:38:13.656551+00:00 — P6 uploaded and remotely verified cpu_NP_c100-vgg_tian_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:38:13.716588+00:00 — P6 upload cpu_NP_c100-vgg_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:38:23.679322+00:00 — P6 uploaded and remotely verified cpu_NP_c100-vgg_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:38:23.732241+00:00 — P6 upload cpu_NP_gtsrb-r18_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:38:33.532764+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-r18_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:39:03.700071+00:00 — P6 upload cpu_NP_gtsrb-r18_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:39:13.860722+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-r18_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:39:13.914574+00:00 — P6 upload cpu_NP_gtsrb-vgg_ma_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:39:23.618775+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_ma_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:39:23.668876+00:00 — P6 upload cpu_NP_gtsrb-vgg_ma_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:39:33.118097+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_ma_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:39:33.168990+00:00 — P6 upload cpu_NP_gtsrb-vgg_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:39:33.624831+00:00 — Post-activation verification: plan_v15 RUNNING,545 physical entries including NP49+12;7 preserved workers, GPU counts{'3': 2, '0': 2, '2': 2, '1': 1}, TB3, no capacity overrun or launch/upload holds. Supervisor/uploader/watch healthy. P6 VALID46/remote verified46. Latest request/report/document indexes updated; prior Tiny QuANTI/Ma4 smoke failures remain explicitly outstanding.

- 2026-12-11T16:39:42.817073+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-11T16:39:42.866716+00:00 — P6 upload cpu_NP_gtsrb-vgg_tian_blend_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:39:52.268639+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_tian_blend_8bit_attempt001: 5 files.

- 2026-12-11T16:39:52.322500+00:00 — P6 upload cpu_NP_gtsrb-vgg_tian_sig_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:40:02.076379+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_tian_sig_8bit_attempt001: 5 files.

- 2026-12-11T16:40:32.244797+00:00 — P6 upload cpu_NP_gtsrb-vgg_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-11T16:40:44.463068+00:00 — P6 uploaded and remotely verified cpu_NP_gtsrb-vgg_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-11T17:07:49.247248+00:00 — TRAIN finished P6-TB-tiny-plain-s26 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T17:07:51.363388+00:00 — Launching TRAIN P6-TB-tiny-plain-s29 attempt=1 GPU=0.

- 2026-12-11T17:07:51.413211+00:00 — P6 upload P6-TB-tiny-plain-s26 attempt 1 started.

- 2026-12-11T17:08:23.579993+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s26: 54 files.

- 2026-12-11T17:10:22.745704+00:00 — User explicitly approved bounded Tiny QuANTI/Ma4 repair and execution. Prediction recorded before new checks/runs; existing seven workers continue. Preserve original seed IDs/targets, historical skips and fixed scientific recipe; replace18 main+3spare only.

- 2026-12-11T17:13:30.243703+00:00 — Implemented PID/GPU-bound QuANTI sequential-stage resource accounting and immutable Ma4 d6 registry correction preparer; added native64 actual-dispatch qualification and eight guard negative checks. No running source modified.

- 2026-12-11T17:13:30.587202+00:00 — Prepared plan_v16: immutable Tiny QuANTI stage guard and Ma4 dataset-registry sources;18main+3spare replacements, same seeds/targets,48effectiveTQ,61NP unchanged. Existing plan_v15 workers continue; no repaired GPU launch before CPU and remote qualification.

- 2026-12-11T17:13:37.655037+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-ma4-s1 attempt001.

- 2026-12-11T17:13:37.655234+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-quanti-s1 attempt001.

- 2026-12-11T17:13:41.383379+00:00 — Tiny repair CPU FAIL P6-RTQ3-tiny-ma4-s1: RuntimeError('Error: cannot set number of interop threads after parallel work has started or set_num_interop_threads called').

- 2026-12-11T17:13:41.385247+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-quanti4-s1 attempt001.

- 2026-12-11T17:13:47.400226+00:00 — Tiny repair CPU PASS P6-RTQ3-tiny-quanti-s1: .

- 2026-12-11T17:13:50.480848+00:00 — Tiny repair CPU PASS P6-RTQ3-tiny-quanti4-s1: .

- 2026-12-11T17:13:54.992093+00:00 — P6 upload cpu_FIX16_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T17:14:07.396995+00:00 — P6 uploaded and remotely verified cpu_FIX16_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 7 files.

- 2026-12-11T17:14:07.449754+00:00 — P6 upload cpu_FIX16_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T17:14:12.476406+00:00 — First Ma4 CPU dispatch qualification exposed a check-harness repeated torch interop setup error; GPU attempt wrapper already handles it. Applied the identical same-value no-op only to the CPU check, preserving failed check record and both passed QuANTI CPU route results. Training source unchanged.

- 2026-12-11T17:14:13.147664+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-ma4-s1 attempt002.

- 2026-12-11T17:14:16.773720+00:00 — Tiny repair CPU FAIL P6-RTQ3-tiny-ma4-s1: ValueError('one explicit physical GPU required').

- 2026-12-11T17:14:17.100940+00:00 — P6 uploaded and remotely verified cpu_FIX16_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 7 files.

- 2026-12-11T17:14:17.153377+00:00 — P6 upload cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-11T17:14:26.756154+00:00 — P6 uploaded and remotely verified cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt001: 5 files.

- 2026-12-11T17:14:55.818553+00:00 — Second Ma4 CPU dispatch check stopped at GPU-only Budget construction, before trainer. CPU qualifier now isolates that hardware admission boundary and uses the actual worker default deployment_calibration; actual GPU checks remain mandatory. Failed CPU records retained; source and recipes unchanged.

- 2026-12-11T17:14:56.473244+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-ma4-s1 attempt003.

- 2026-12-11T17:14:56.933088+00:00 — P6 upload cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt002 attempt 1 started.

- 2026-12-11T17:15:00.149829+00:00 — Tiny repair CPU FAIL P6-RTQ3-tiny-ma4-s1: KeyError('POC1025_RUN').

- 2026-12-11T17:15:07.586053+00:00 — P6 uploaded and remotely verified cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt002: 5 files.

- 2026-12-11T17:15:15.975156+00:00 — CPU-only Ma4 qualifier now sets POC1025_RUN before importing its write-bounded runtime, matching real dispatch order; prior missing-environment check failure retained. Training source unchanged.

- 2026-12-11T17:15:16.626429+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-ma4-s1 attempt004.

- 2026-12-11T17:15:22.405590+00:00 — Tiny repair CPU PASS P6-RTQ3-tiny-ma4-s1: .

- 2026-12-11T17:15:22.453750+00:00 — Tiny repair CPU qualification PASS:3 actual dispatch/native64 routes and43 queue/resource/NP/admission checks; GPU smoke remains required before any full replacement attempt.

- 2026-12-11T17:15:37.766352+00:00 — P6 upload cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt003 attempt 1 started.

- 2026-12-11T17:15:47.465743+00:00 — P6 uploaded and remotely verified cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt003: 5 files.

- 2026-12-11T17:15:47.519665+00:00 — P6 upload cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt004 attempt 1 started.

- 2026-12-11T17:15:56.918697+00:00 — P6 uploaded and remotely verified cpu_FIX16_tinyimagenet_resnet18_ma_W4A4_qcb__attempt004: 6 files.

- 2026-12-11T17:16:02.475619+00:00 — plan_v16 preflight passed:545 original entries exact,18main+3spare seeds/targets/batches/thresholds and source hashes verified,48effectiveTQ,61NP waits repaired TQ. Requested graceful uploader pause only; training and queue admissions continue during registration preparation.

- 2026-12-11T17:16:43.503466+00:00 — Plan pointer advanced to qualified v16 for immutable remote registration; old supervisor continues only unchanged prior slots during upload, seven workers preserved.

- 2026-12-11T17:16:45.738755+00:00 — TRAIN finished P6-TB-tiny-plain-s28 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T17:16:47.829961+00:00 — P6 upload registration_plan_v16 attempt 1 started.

- 2026-12-11T17:16:48.365961+00:00 — Launching TRAIN P6-TB-tiny-plain-s30 attempt=1 GPU=3.

- 2026-12-11T17:17:58.603290+00:00 — P6 uploaded and remotely verified registration_plan_v16: 155 files.

- 2026-12-11T17:20:13.944418+00:00 — Read-only live QuANTI guard validation failed before activation: NVIDIA host PIDs differ from container PID namespace. v16 new slots have no GPU starts. Preserve published v16 as superseded pre-execution registration; add bounded single-client/initialized-context/physical-UUID proof and fail closed on ambiguity in v17. Existing v15 supervisor and workers continue.

- 2026-12-11T17:21:41.331832+00:00 — Namespace repair implemented: exclusive single NVIDIA process plus current initialized CUDA context UUID, fail closed for multiple processes/wrong UUID/uninitialized or foreign context; ownership evidence recorded. Restored v15 plan/registration pointers while preparing v17 so any controller restart remains on the last active plan.

- 2026-12-11T17:21:41.637244+00:00 — Prepared immutable plan_v17 before any repaired GPU run: same21replacement IDs/seeds/targets,14QuANTI sources revised for host/container PID namespace, Ma4source unchanged. v16 metadata preserved; original v15 queue continues.

- 2026-12-11T17:21:43.968201+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-quanti-s1 attempt001.

- 2026-12-11T17:21:43.969580+00:00 — Tiny repair CPU dispatch check start P6-RTQ3-tiny-quanti4-s1 attempt001.

- 2026-12-11T17:21:53.163468+00:00 — Tiny repair CPU PASS P6-RTQ3-tiny-quanti-s1: .

- 2026-12-11T17:21:53.562509+00:00 — Tiny repair CPU PASS P6-RTQ3-tiny-quanti4-s1: .

- 2026-12-11T17:21:53.610182+00:00 — Tiny repair v17 CPU qualification PASS:3 actual dispatch/native64 routes; queue/resource/NP/admission checks passed; GPU smoke remains required before any full replacement attempt.

- 2026-12-11T17:22:38.143796+00:00 — Final v17 preflight passed:3 repaired CPU routes/46regression checks, unchanged545oldslots/48effectiveTQ/61NP/seeds/targets/budget/capacity. Live read-only guard rejects GPU2multipleclients and GPU1foreigncontext without any CUDA allocation. Positive namespace proof deferred to mandatory GPU smoke. Old v15 supervisor keeps7workers running during registration.

- 2026-12-11T17:22:38.687209+00:00 — P6 upload registration_plan_v17 attempt 1 started.

- 2026-12-11T17:23:46.027439+00:00 — P6 uploaded and remotely verified registration_plan_v17: 159 files.

- 2026-12-11T17:24:19.255487+00:00 — Activated plan_v17 after159file remote verification; restarted management controllers only, newwatchPID=454315, all7 existing worker START records unchanged and processes retained. Repair18main+3spare queues armed; QuANTI GPU2 drains naturally, Ma4 waits normal capacity. Incremental upload resumed. No training process signalled.

- 2026-12-11T17:24:19.369261+00:00 — P6 supervisor started PID=454334; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-11T17:24:19.818834+00:00 — P6 upload P6-TB-tiny-plain-s28 attempt 1 started.

- 2026-12-11T17:24:45.945132+00:00 — Verified activatedv17: total566/history+replacement ledger, 7liveworkers, QuANTI GPU2 natural drain, supervisor/uploader healthy, STOP flags absent, original budget start unchanged. Repaired GPU smoke has not started yet; eligible replacement slots wait required capacity.

- 2026-12-11T17:24:49.182267+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s28: 54 files.

- 2026-12-11T17:24:49.249257+00:00 — P6 upload cpu_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T17:24:59.298959+00:00 — P6 uploaded and remotely verified cpu_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 7 files.

- 2026-12-11T17:24:59.356714+00:00 — P6 upload cpu_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-11T17:25:09.409730+00:00 — P6 uploaded and remotely verified cpu_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 7 files.

- 2026-12-11T17:25:37.091182+00:00 — Published Tiny repair report and synchronized experiment/history indexes: v17 activated, CPU proof and pending GPU qualification explicitly separated; VALID48/remote48, TB27. Existing7workers retained; automatic smoke/full/delivery queue running.

- 2026-12-11T17:26:10.086415+00:00 — P6 upload P6-TB-tiny-plain-s27 attempt 1 started.

- 2026-12-11T17:26:12.275109+00:00 — TRAIN finished P6-TB-tiny-plain-s27 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T17:26:40.302496+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s27: 54 files.

- 2026-12-11T18:06:17.182907+00:00 — TRAIN finished P6-TB-tiny-plain-s29 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T18:06:18.585660+00:00 — Launching TRAIN P6-TB-tiny-plain-s31 attempt=1 GPU=0.

- 2026-12-11T18:06:20.577320+00:00 — P6 upload P6-TB-tiny-plain-s29 attempt 1 started.

- 2026-12-11T18:08:30.449276+00:00 — P6 upload failed P6-TB-tiny-plain-s29: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-11T18:08:41.392306+00:00 — TRAIN finished P6-TB-tiny-plain-s30 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T18:08:44.837380+00:00 — Launching TRAIN P6-TB-tiny-plain-s32 attempt=1 GPU=3.

- 2026-12-11T18:09:00.948203+00:00 — P6 upload P6-TB-tiny-plain-s30 attempt 1 started.

- 2026-12-11T18:09:29.658021+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s30: 54 files.

- 2026-12-11T18:38:37.226646+00:00 — P6 upload P6-TB-tiny-plain-s29 attempt 2 started.

- 2026-12-11T18:38:57.259122+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s29: 54 files.

- 2026-12-11T19:00:15.003733+00:00 — TRAIN finished P6-TB-tiny-plain-s32 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T19:00:18.279873+00:00 — Launching TRAIN P6-TB-tiny-plain-s33 attempt=1 GPU=3.

- 2026-12-11T19:00:33.146834+00:00 — P6 upload P6-TB-tiny-plain-s32 attempt 1 started.

- 2026-12-11T19:01:03.657130+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s32: 54 files.

- 2026-12-11T19:05:35.221415+00:00 — P6 upload P6-TB-tiny-plain-s31 attempt 1 started.

- 2026-12-11T19:05:41.137103+00:00 — TRAIN finished P6-TB-tiny-plain-s31 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T19:05:43.096256+00:00 — Launching TRAIN P6-TB-tiny-plain-s34 attempt=1 GPU=0.

- 2026-12-11T19:06:10.440980+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s31: 54 files.

- 2026-12-11T19:56:53.798897+00:00 — P6 upload P6-TB-tiny-plain-s33 attempt 1 started.

- 2026-12-11T19:56:57.214016+00:00 — TRAIN finished P6-TB-tiny-plain-s33 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T19:57:00.405020+00:00 — Launching TRAIN P6-TB-tiny-plain-s35 attempt=1 GPU=3.

- 2026-12-11T19:57:24.304117+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s33: 54 files.

- 2026-12-11T20:04:26.549040+00:00 — P6 upload P6-TB-tiny-plain-s34 attempt 1 started.

- 2026-12-11T20:04:37.744773+00:00 — TRAIN finished P6-TB-tiny-plain-s34 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T20:04:39.538660+00:00 — Launching TRAIN P6-TB-tiny-plain-s36 attempt=1 GPU=0.

- 2026-12-11T20:04:56.948903+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s34: 54 files.

- 2026-12-11T20:53:07.129100+00:00 — TRAIN finished P6-TB-tiny-plain-s35 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T20:53:09.734378+00:00 — P6 upload P6-TB-tiny-plain-s35 attempt 1 started.

- 2026-12-11T20:53:10.176241+00:00 — Launching TRAIN P6-TB-tiny-plain-s37 attempt=1 GPU=3.

- 2026-12-11T20:53:40.390630+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s35: 54 files.

- 2026-12-11T20:58:24.257530+00:00 — TRAIN finished P6-TQ-tiny-ma8-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T20:58:25.391163+00:00 — Launching SMOKE P6-RTQ3-tiny-quanti-s1 attempt=1 GPU=2.

- 2026-12-11T20:58:42.084689+00:00 — P6 upload P6-TQ-tiny-ma8-s5 attempt 1 started.

- 2026-12-11T20:59:01.768697+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s5: 14 files.

- 2026-12-11T20:59:14.319876+00:00 — SMOKE finished P6-RTQ3-tiny-quanti-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T20:59:14.964853+00:00 — P6-RTQ3-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.020107+00:00 — P6-RTQ3-tiny-quanti-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.077499+00:00 — P6-RTQ3-tiny-quanti-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.129297+00:00 — P6-RTQ3-tiny-quanti-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.183792+00:00 — P6-RTQ3-tiny-quanti-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.239312+00:00 — P6-RTQ3-tiny-quanti-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:15.289750+00:00 — P6-RTQ3X-tiny-quanti-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T20:59:16.689193+00:00 — Launching SMOKE P6-RTQ3-tiny-quanti4-s1 attempt=1 GPU=2.

- 2026-12-11T20:59:32.040827+00:00 — P6 upload P6-RTQ3-tiny-quanti-s1 attempt 1 started.

- 2026-12-11T20:59:41.243397+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s1: 5 files.

- 2026-12-11T20:59:41.296606+00:00 — P6 upload P6-RTQ3-tiny-quanti-s2 attempt 1 started.

- 2026-12-11T20:59:50.153353+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s2: 5 files.

- 2026-12-11T20:59:50.211673+00:00 — P6 upload P6-RTQ3-tiny-quanti-s3 attempt 1 started.

- 2026-12-11T20:59:58.067587+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s3: 5 files.

- 2026-12-11T20:59:58.125949+00:00 — P6 upload P6-RTQ3-tiny-quanti-s4 attempt 1 started.

- 2026-12-11T21:00:05.905348+00:00 — SMOKE finished P6-RTQ3-tiny-quanti4-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-11T21:00:06.560589+00:00 — P6-RTQ3-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.614186+00:00 — P6-RTQ3-tiny-quanti4-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.668448+00:00 — P6-RTQ3-tiny-quanti4-s3 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.718334+00:00 — P6-RTQ3-tiny-quanti4-s4 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.765997+00:00 — P6-RTQ3-tiny-quanti4-s5 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.818777+00:00 — P6-RTQ3-tiny-quanti4-s6 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:06.869567+00:00 — P6-RTQ3X-tiny-quanti4-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-11T21:00:07.233329+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s4: 5 files.

- 2026-12-11T21:00:07.286306+00:00 — P6 upload P6-RTQ3-tiny-quanti-s5 attempt 1 started.

- 2026-12-11T21:00:08.287523+00:00 — Launching TRAIN P6-TB-tiny-plain-s38 attempt=1 GPU=2.

- 2026-12-11T21:00:16.043088+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s5: 5 files.

- 2026-12-11T21:00:16.099973+00:00 — P6 upload P6-RTQ3-tiny-quanti-s6 attempt 1 started.

- 2026-12-11T21:00:20.462905+00:00 — Launching TRAIN P6-TQ-tiny-ma8-s6 attempt=1 GPU=2.

- 2026-12-11T21:00:25.100570+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti-s6: 5 files.

- 2026-12-11T21:00:55.366545+00:00 — P6 upload P6-RTQ3X-tiny-quanti-s1 attempt 1 started.

- 2026-12-11T21:01:04.881849+00:00 — P6 uploaded and remotely verified P6-RTQ3X-tiny-quanti-s1: 5 files.

- 2026-12-11T21:01:04.937882+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s1 attempt 1 started.

- 2026-12-11T21:01:15.595157+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s1: 5 files.

- 2026-12-11T21:01:15.653314+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s2 attempt 1 started.

- 2026-12-11T21:01:24.513383+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s2: 5 files.

- 2026-12-11T21:01:24.572628+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s3 attempt 1 started.

- 2026-12-11T21:01:32.724226+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s3: 5 files.

- 2026-12-11T21:01:32.787582+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s4 attempt 1 started.

- 2026-12-11T21:01:40.793861+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s4: 5 files.

- 2026-12-11T21:01:40.850651+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s5 attempt 1 started.

- 2026-12-11T21:01:48.801871+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s5: 5 files.

- 2026-12-11T21:02:18.985346+00:00 — P6 upload P6-RTQ3-tiny-quanti4-s6 attempt 1 started.

- 2026-12-11T21:02:33.012275+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-quanti4-s6: 5 files.

- 2026-12-11T21:02:33.068905+00:00 — P6 upload P6-RTQ3X-tiny-quanti4-s1 attempt 1 started.

- 2026-12-11T21:02:42.475440+00:00 — P6 uploaded and remotely verified P6-RTQ3X-tiny-quanti4-s1: 5 files.

- 2026-12-11T21:02:42.547435+00:00 — P6 upload smoke_P6-RTQ3-tiny-quanti-s1_attempt1 attempt 1 started.

- 2026-12-11T21:02:54.463085+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T21:02:57.193944+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s2 attempt=1 GPU=3.

- 2026-12-11T21:03:00.724949+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ3-tiny-quanti-s1_attempt1: 13 files.

- 2026-12-11T21:03:00.786847+00:00 — P6 upload smoke_P6-RTQ3-tiny-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-11T21:03:18.113619+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ3-tiny-quanti4-s1_attempt1: 13 files.

- 2026-12-11T21:03:48.675115+00:00 — P6 upload P6-RTQ-tiny-quest8-s1 attempt 1 started.

- 2026-12-11T21:04:29.255566+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s1: 84 files.

- 2026-12-11T21:05:09.393806+00:00 — TRAIN finished P6-TB-tiny-plain-s36 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T21:05:11.090107+00:00 — Launching TRAIN P6-TB-tiny-plain-s39 attempt=1 GPU=0.

- 2026-12-11T21:05:29.954941+00:00 — P6 upload P6-TB-tiny-plain-s36 attempt 1 started.

- 2026-12-11T21:05:58.669018+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s36: 54 files.

- 2026-12-11T21:42:47.944585+00:00 — TRAIN finished P6-TB-tiny-plain-s37 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T21:42:51.165559+00:00 — Launching TRAIN P6-TB-tiny-plain-s40 attempt=1 GPU=3.

- 2026-12-11T21:43:08.841378+00:00 — P6 upload P6-TB-tiny-plain-s37 attempt 1 started.

- 2026-12-11T21:43:39.409043+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s37: 54 files.

- 2026-12-11T22:01:06.897719+00:00 — TRAIN finished P6-TB-tiny-plain-s38 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T22:01:14.507785+00:00 — P6 upload P6-TB-tiny-plain-s38 attempt 1 started.

- 2026-12-11T22:01:45.223173+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s38: 54 files.

- 2026-12-11T22:04:28.301991+00:00 — TRAIN finished P6-TB-tiny-plain-s39 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T22:04:30.691397+00:00 — Launching TRAIN P6-TB-tiny-plain-s41 attempt=1 GPU=0.

- 2026-12-11T22:04:46.507760+00:00 — P6 upload P6-TB-tiny-plain-s39 attempt 1 started.

- 2026-12-11T22:05:14.972234+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s39: 54 files.

- 2026-12-11T22:32:01.280071+00:00 — TRAIN finished P6-TQ-tiny-tian8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-11T22:32:02.422140+00:00 — Launching TRAIN P6-TB-tiny-plain-s42 attempt=1 GPU=1.

- 2026-12-11T22:32:13.850861+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s3 attempt=1 GPU=1.

- 2026-12-11T22:34:37.717373+00:00 — TRAIN finished P6-TB-tiny-plain-s40 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T22:34:40.253954+00:00 — Launching TRAIN P6-TB-tiny-plain-s43 attempt=1 GPU=3.

- 2026-12-11T22:34:53.277253+00:00 — P6 upload P6-TB-tiny-plain-s40 attempt 1 started.

- 2026-12-11T22:35:21.332948+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s40: 54 files.

- 2026-12-11T23:04:08.429911+00:00 — TRAIN finished P6-TB-tiny-plain-s41 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T23:04:10.617690+00:00 — Launching TRAIN P6-TB-tiny-plain-s44 attempt=1 GPU=0.

- 2026-12-11T23:04:29.545341+00:00 — P6 upload P6-TB-tiny-plain-s41 attempt 1 started.

- 2026-12-11T23:04:58.194330+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s41: 54 files.

- 2026-12-11T23:12:12.429310+00:00 — TRAIN finished P6-TQ-tiny-ma8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T23:12:15.359532+00:00 — Launching SMOKE P6-RTQ3-tiny-ma4-s1 attempt=1 GPU=0.

- 2026-12-11T23:12:30.602717+00:00 — P6 upload P6-TQ-tiny-ma8-s4 attempt 1 started.

- 2026-12-11T23:12:47.842051+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s4: 14 files.

- 2026-12-11T23:16:18.199322+00:00 — SMOKE finished P6-RTQ3-tiny-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-11T23:16:18.884630+00:00 — P6 upload smoke_P6-RTQ3-tiny-ma4-s1_attempt1 attempt 1 started.

- 2026-12-11T23:16:19.540248+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s1 attempt=1 GPU=0.

- 2026-12-11T23:16:32.809484+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ3-tiny-ma4-s1_attempt1: 10 files.

- 2026-12-11T23:24:34.751328+00:00 — TRAIN finished P6-TB-tiny-plain-s42 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T23:24:35.483124+00:00 — P6 upload P6-TB-tiny-plain-s42 attempt 1 started.

- 2026-12-11T23:24:36.256576+00:00 — Launching TRAIN P6-TB-tiny-plain-s45 attempt=1 GPU=1.

- 2026-12-11T23:25:04.196858+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s42: 54 files.

- 2026-12-11T23:28:46.267508+00:00 — TRAIN finished P6-TB-tiny-plain-s43 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T23:28:48.395581+00:00 — Launching TRAIN P6-TB-tiny-plain-s46 attempt=1 GPU=3.

- 2026-12-11T23:29:05.702063+00:00 — P6 upload P6-TB-tiny-plain-s43 attempt 1 started.

- 2026-12-11T23:29:33.711148+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s43: 54 files.

- 2026-12-11T23:51:39.992184+00:00 — P6 upload P6-TB-tiny-plain-s44 attempt 1 started.

- 2026-12-11T23:51:40.954908+00:00 — TRAIN finished P6-TB-tiny-plain-s44 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T23:52:07.342257+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s44: 54 files.

- 2026-12-12T00:17:09.797729+00:00 — TRAIN finished P6-TB-tiny-plain-s45 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T00:17:11.622790+00:00 — Launching TRAIN P6-TB-tiny-plain-s47 attempt=1 GPU=1.

- 2026-12-12T00:17:14.571160+00:00 — P6 upload P6-TB-tiny-plain-s45 attempt 1 started.

- 2026-12-12T00:17:42.676368+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s45: 54 files.

- 2026-12-12T00:22:14.342807+00:00 — P6 upload P6-TB-tiny-plain-s46 attempt 1 started.

- 2026-12-12T00:22:14.513251+00:00 — TRAIN finished P6-TB-tiny-plain-s46 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T00:22:16.813999+00:00 — Launching TRAIN P6-TB-tiny-plain-s48 attempt=1 GPU=3.

- 2026-12-12T00:22:42.804868+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s46: 54 files.

- 2026-12-12T01:10:12.180697+00:00 — TRAIN finished P6-TB-tiny-plain-s47 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T01:10:13.995158+00:00 — Launching TRAIN P6-TB-tiny-plain-s49 attempt=1 GPU=1.

- 2026-12-12T01:10:26.302504+00:00 — P6 upload P6-TB-tiny-plain-s47 attempt 1 started.

- 2026-12-12T01:10:54.450433+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s47: 54 files.

- 2026-12-12T01:15:05.163953+00:00 — TRAIN finished P6-TB-tiny-plain-s48 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T01:15:07.646316+00:00 — Launching TRAIN P6-TB-tiny-plain-s50 attempt=1 GPU=3.

- 2026-12-12T01:15:26.084577+00:00 — P6 upload P6-TB-tiny-plain-s48 attempt 1 started.

- 2026-12-12T01:15:54.442130+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s48: 54 files.

- 2026-12-12T01:33:08.365292+00:00 — TRAIN finished P6-TQ-tiny-ma8-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T01:33:09.664244+00:00 — Launching TRAIN P6-TB-tiny-plain-s51 attempt=1 GPU=2.

- 2026-12-12T01:33:21.689602+00:00 — Launching SMOKE P6-TQ-tiny-quest4-s1 attempt=1 GPU=2.

- 2026-12-12T01:33:29.729642+00:00 — P6 upload P6-TQ-tiny-ma8-s6 attempt 1 started.

- 2026-12-12T01:33:47.708051+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-ma8-s6: 14 files.

- 2026-12-12T01:34:46.113840+00:00 — SMOKE finished P6-TQ-tiny-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-12T01:34:48.070343+00:00 — P6 upload smoke_P6-TQ-tiny-quest4-s1_attempt1 attempt 1 started.

- 2026-12-12T01:34:48.808657+00:00 — Launching TRAIN P6-TQ-tiny-quest4-s1 attempt=1 GPU=2.

- 2026-12-12T01:35:07.248427+00:00 — P6 uploaded and remotely verified smoke_P6-TQ-tiny-quest4-s1_attempt1: 19 files.

- 2026-12-12T02:03:33.819350+00:00 — TRAIN finished P6-TB-tiny-plain-s49 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T02:03:36.594546+00:00 — Launching TRAIN P6-TB-tiny-plain-s52 attempt=1 GPU=1.

- 2026-12-12T02:03:45.475757+00:00 — P6 upload P6-TB-tiny-plain-s49 attempt 1 started.

- 2026-12-12T02:04:13.921237+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s49: 54 files.

- 2026-12-12T02:08:10.773757+00:00 — TRAIN finished P6-TB-tiny-plain-s50 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T02:08:13.815747+00:00 — Launching TRAIN P6-TB-tiny-plain-s53 attempt=1 GPU=3.

- 2026-12-12T02:08:15.447381+00:00 — P6 upload P6-TB-tiny-plain-s50 attempt 1 started.

- 2026-12-12T02:08:43.763350+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s50: 54 files.

- 2026-12-12T02:22:53.425077+00:00 — TRAIN finished P6-TB-tiny-plain-s51 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T02:22:55.060401+00:00 — Launching TRAIN P6-TB-tiny-plain-s54 attempt=1 GPU=2.

- 2026-12-12T02:23:18.294576+00:00 — P6 upload P6-TB-tiny-plain-s51 attempt 1 started.

- 2026-12-12T02:23:46.706302+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s51: 54 files.

- 2026-12-12T02:46:41.869480+00:00 — Status check: P6 VALID76/remote76, TB51/100, Tiny Ma8 main6complete, independent Tiny QuEST8 main1complete. Ma4 repair passed GPU smoke and is training(stage1 4/20). Both v17 QuANTI smokes passed namespace/admission but actual paired_loss OOM at~22GiB; records preserved. User-approved bounded repair continues with sequential loss-term backward at unchanged batch128/objective/one optimizer step; prediction registered before checks.

- 2026-12-12T02:49:18.842034+00:00 — Implemented QuANTI graph-lifetime candidate:each complete loss term backward in original six-forward order, gradients accumulated until single optimizer step; detached scalar retains original grouping. Added native64 all-parameter gradient/buffer/Adam-update comparison and nonfinite-abort qualification. Original paired_loss reference preserved.

- 2026-12-12T02:49:19.154392+00:00 — Prepared immutable plan_v18 QuANTI graph-lifetime repair:14 replacement slots,12main+2conditionalspares; original566 entries and active Ma4 source unchanged. Same seeds/targets/full batch128/six forwards/one optimizer update. CPU equivalence and remote registration pending; v17 workers continue.

- 2026-12-12T02:49:21.623019+00:00 — QuANTI memory CPU gradient/update equivalence check started P6-RTQ4-tiny-quanti4-s1 attempt001.

- 2026-12-12T02:49:21.623199+00:00 — QuANTI memory CPU gradient/update equivalence check started P6-RTQ4-tiny-quanti-s1 attempt001.

- 2026-12-12T02:49:40.741100+00:00 — QuANTI memory CPU PASS P6-RTQ4-tiny-quanti-s1: .

- 2026-12-12T02:49:41.135968+00:00 — QuANTI memory CPU PASS P6-RTQ4-tiny-quanti4-s1: .

- 2026-12-12T02:49:41.182187+00:00 — QuANTI memory qualification PASS:both native64 routes, same-loss/all-gradient/buffer/one-Adam-step equivalence for attack and benign labels, nonfinite abort,46queue/resource checks. GPU memory reduction remains unconfirmed until fresh batch128 smoke.

- 2026-12-12T02:49:54.079493+00:00 — P6 upload cpu_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-12T02:50:05.191455+00:00 — P6 uploaded and remotely verified cpu_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 7 files.

- 2026-12-12T02:50:05.253408+00:00 — P6 upload cpu_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-12T02:50:15.163871+00:00 — P6 uploaded and remotely verified cpu_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 7 files.

- 2026-12-12T02:51:05.570414+00:00 — v18 preflight passed:566prior slots unchanged,12main+2spare QuANTI replacements only,48effectiveTQ/61NP, original seeds/targets/resources/budget and active Ma4 source preserved. Loss exact; max gradient diff5.96e-8 and Adam parameter diff1.57e-7 below preregistered tolerances. Uploader graceful pause requested; training/old queue continue.

- 2026-12-12T02:51:27.967906+00:00 — Pointer advanced to CPU-qualified v18 for remote registration; existing v17 supervisor continues unchanged prior slots during upload. Ma4 and all other running training retained.

- 2026-12-12T02:51:28.169110+00:00 — P6 upload registration_plan_v18 attempt 1 started.

- 2026-12-12T02:52:47.000363+00:00 — P6 uploaded and remotely verified registration_plan_v18: 170 files.

- 2026-12-12T02:53:24.849377+00:00 — Activated plan_v18 after170file remote verification; newwatchPID=660441, all7 current training workers including Ma4 preserved without signals. QuANTI RTQ4 source accumulates unchanged loss terms before one optimizer step; fresh GPU smoke required. GPU2 drains naturally, uploader resumed, original810h/six-day budget unchanged.

- 2026-12-12T02:53:24.964165+00:00 — P6 supervisor started PID=660460; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-12T02:54:31.460163+00:00 — Verified v18 controllers and reported status:VALID76/remote76,TB51/100,Ma8main6/6,newTinyQuEST8main1complete2active,Ma4stage1 6/20. v17 namespace gate passed but actualOOM retained; v18 CPU equivalence passed and GPU smoke pending. Original7workers/budget preserved, uploader healthy; indexes synchronized.

- 2026-12-12T02:56:20.866503+00:00 — TRAIN finished P6-TB-tiny-plain-s52 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T02:56:23.750408+00:00 — Launching TRAIN P6-TB-tiny-plain-s55 attempt=1 GPU=1.

- 2026-12-12T02:56:26.166612+00:00 — P6 upload P6-TB-tiny-plain-s52 attempt 1 started.

- 2026-12-12T02:56:57.032446+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s52: 54 files.

- 2026-12-12T03:03:56.450542+00:00 — TRAIN finished P6-TB-tiny-plain-s53 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T03:03:57.792767+00:00 — Launching TRAIN P6-TB-tiny-plain-s56 attempt=1 GPU=3.

- 2026-12-12T03:03:59.425617+00:00 — P6 upload P6-TB-tiny-plain-s53 attempt 1 started.

- 2026-12-12T03:04:41.621649+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s53: 54 files.

- 2026-12-12T03:14:04.932866+00:00 — TRAIN finished P6-TB-tiny-plain-s54 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T03:14:14.705203+00:00 — P6 upload P6-TB-tiny-plain-s54 attempt 1 started.

- 2026-12-12T03:14:43.658772+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s54: 54 files.

- 2026-12-12T03:16:43.025352+00:00 — Read-only ETA calculation (no plan/resource/budget changes): recent TB median0.88h/model; projected100TB Dec13 01–05KST. Current Ma4 first completion Dec12~13:00–13:30. Queue/first-three/resource scenarios put remaining main QuEST8 Dec13, Ma4 Dec13evening–14early, Tian8 Dec14–15, Tian4 Dec15–17(low-confidence), QuEST4 Dec16–18. QuANTI full timing unknown; first GPU smoke after currentGPU2Quest4 estimated Dec13 05–12. NP follows allTQ(+12–24h), QT followsNP(+2–3days). Dec16 20:01KST/810workerh stop still applies, so later projections are conditional on limit extension, not promises of completion. Snapshot runs/P6_A5000_20261210_001/eta/20261212T031643/estimate.json.

- 2026-12-12T03:50:39.597169+00:00 — TRAIN finished P6-TB-tiny-plain-s55 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T03:50:42.551140+00:00 — Launching TRAIN P6-TB-tiny-plain-s57 attempt=1 GPU=1.

- 2026-12-12T03:50:54.537020+00:00 — P6 upload P6-TB-tiny-plain-s55 attempt 1 started.

- 2026-12-12T03:51:23.038556+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s55: 54 files.

- 2026-12-12T04:00:45.765217+00:00 — TRAIN finished P6-TB-tiny-plain-s56 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T04:00:48.413701+00:00 — Launching TRAIN P6-TB-tiny-plain-s58 attempt=1 GPU=3.

- 2026-12-12T04:00:56.128906+00:00 — P6 upload P6-TB-tiny-plain-s56 attempt 1 started.

- 2026-12-12T04:01:25.646134+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s56: 54 files.

- 2026-12-12T04:10:09.878921+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T04:10:11.017372+00:00 — Launching TRAIN P6-TB-tiny-plain-s59 attempt=1 GPU=0.

- 2026-12-12T04:10:22.516184+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s2 attempt=1 GPU=0.

- 2026-12-12T04:10:28.685264+00:00 — P6 upload P6-RTQ3-tiny-ma4-s1 attempt 1 started.

- 2026-12-12T04:10:46.360701+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s1: 14 files.

- 2026-12-12T04:47:50.054058+00:00 — TRAIN finished P6-TB-tiny-plain-s57 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T04:47:52.540011+00:00 — Launching TRAIN P6-TB-tiny-plain-s60 attempt=1 GPU=1.

- 2026-12-12T04:47:57.827160+00:00 — P6 upload P6-TB-tiny-plain-s57 attempt 1 started.

- 2026-12-12T04:48:27.232019+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s57: 54 files.

- 2026-12-12T04:58:26.298300+00:00 — TRAIN finished P6-TB-tiny-plain-s58 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T04:58:27.851157+00:00 — Launching TRAIN P6-TB-tiny-plain-s61 attempt=1 GPU=3.

- 2026-12-12T04:58:30.667461+00:00 — P6 upload P6-TB-tiny-plain-s58 attempt 1 started.

- 2026-12-12T04:58:59.325030+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s58: 54 files.

- 2026-12-12T05:08:11.794015+00:00 — TRAIN finished P6-TB-tiny-plain-s59 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T05:08:32.574355+00:00 — P6 upload P6-TB-tiny-plain-s59 attempt 1 started.

- 2026-12-12T05:09:01.381408+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s59: 54 files.

- 2026-12-12T05:16:18.287418+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T05:16:21.682951+00:00 — Launching TRAIN P6-TB-tiny-plain-s62 attempt=1 GPU=3.

- 2026-12-12T05:16:34.020783+00:00 — P6 upload P6-RTQ-tiny-quest8-s2 attempt 1 started.

- 2026-12-12T05:17:14.865714+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s2: 86 files.

- 2026-12-12T05:44:48.634771+00:00 — TRAIN finished P6-TB-tiny-plain-s60 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T05:44:51.874802+00:00 — Launching TRAIN P6-TB-tiny-plain-s63 attempt=1 GPU=1.

- 2026-12-12T05:44:53.551894+00:00 — P6 upload P6-TB-tiny-plain-s60 attempt 1 started.

- 2026-12-12T05:45:22.311861+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s60: 54 files.

- 2026-12-12T05:50:54.316414+00:00 — P6 upload P6-TB-tiny-plain-s61 attempt 1 started.

- 2026-12-12T05:50:58.681922+00:00 — TRAIN finished P6-TB-tiny-plain-s61 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T05:51:00.398261+00:00 — Launching TRAIN P6-TB-tiny-plain-s64 attempt=1 GPU=3.

- 2026-12-12T05:51:22.728940+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s61: 54 files.

- 2026-12-12T06:09:28.454405+00:00 — P6 upload P6-TB-tiny-plain-s62 attempt 1 started.

- 2026-12-12T06:09:35.678598+00:00 — TRAIN finished P6-TB-tiny-plain-s62 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T06:09:39.273331+00:00 — Launching TRAIN P6-TB-tiny-plain-s65 attempt=1 GPU=3.

- 2026-12-12T06:09:58.213117+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s62: 54 files.

- 2026-12-12T06:42:08.172658+00:00 — P6 upload P6-TB-tiny-plain-s63 attempt 1 started.

- 2026-12-12T06:42:09.737033+00:00 — TRAIN finished P6-TB-tiny-plain-s63 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T06:42:12.595523+00:00 — Launching TRAIN P6-TB-tiny-plain-s66 attempt=1 GPU=1.

- 2026-12-12T06:42:36.388363+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s63: 54 files.

- 2026-12-12T06:43:52.926136+00:00 — TRAIN finished P6-TB-tiny-plain-s64 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T06:43:56.535544+00:00 — Launching TRAIN P6-TB-tiny-plain-s67 attempt=1 GPU=3.

- 2026-12-12T06:44:07.223288+00:00 — P6 upload P6-TB-tiny-plain-s64 attempt 1 started.

- 2026-12-12T06:44:35.133728+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s64: 54 files.

- 2026-12-12T07:02:10.830198+00:00 — P6 upload P6-TB-tiny-plain-s65 attempt 1 started.

- 2026-12-12T07:02:14.244327+00:00 — TRAIN finished P6-TB-tiny-plain-s65 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T07:02:17.021664+00:00 — Launching TRAIN P6-TB-tiny-plain-s68 attempt=1 GPU=3.

- 2026-12-12T07:02:39.186857+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s65: 54 files.

- 2026-12-12T07:36:42.687382+00:00 — TRAIN finished P6-TB-tiny-plain-s67 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T07:36:45.755438+00:00 — Launching TRAIN P6-TB-tiny-plain-s69 attempt=1 GPU=3.

- 2026-12-12T07:36:49.989111+00:00 — P6 upload P6-TB-tiny-plain-s67 attempt 1 started.

- 2026-12-12T07:37:18.650454+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s67: 54 files.

- 2026-12-12T07:37:49.194399+00:00 — P6 upload P6-TB-tiny-plain-s66 attempt 1 started.

- 2026-12-12T07:37:49.756904+00:00 — TRAIN finished P6-TB-tiny-plain-s66 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T07:37:51.186833+00:00 — Launching TRAIN P6-TB-tiny-plain-s70 attempt=1 GPU=1.

- 2026-12-12T07:38:17.398483+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s66: 54 files.

- 2026-12-12T07:55:18.686785+00:00 — TRAIN finished P6-TB-tiny-plain-s68 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T07:55:21.007662+00:00 — Launching TRAIN P6-TB-tiny-plain-s71 attempt=1 GPU=3.

- 2026-12-12T07:55:23.034953+00:00 — P6 upload P6-TB-tiny-plain-s68 attempt 1 started.

- 2026-12-12T07:55:51.347082+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s68: 54 files.

- 2026-12-12T08:10:12.982630+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T08:10:14.480051+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s4 attempt=1 GPU=1.

- 2026-12-12T08:10:26.210556+00:00 — P6 upload P6-RTQ-tiny-quest8-s3 attempt 1 started.

- 2026-12-12T08:11:08.652731+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s3: 89 files.

- 2026-12-12T08:29:44.309580+00:00 — TRAIN finished P6-TB-tiny-plain-s69 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T08:29:44.624725+00:00 — P6 upload P6-TB-tiny-plain-s69 attempt 1 started.

- 2026-12-12T08:29:47.916014+00:00 — Launching TRAIN P6-TB-tiny-plain-s72 attempt=1 GPU=3.

- 2026-12-12T08:30:13.778581+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s69: 54 files.

- 2026-12-12T08:31:48.140739+00:00 — TRAIN finished P6-TB-tiny-plain-s70 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T08:31:49.519082+00:00 — Launching TRAIN P6-TB-tiny-plain-s73 attempt=1 GPU=1.

- 2026-12-12T08:32:14.767735+00:00 — P6 upload P6-TB-tiny-plain-s70 attempt 1 started.

- 2026-12-12T08:32:43.724609+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s70: 54 files.

- 2026-12-12T08:48:18.518712+00:00 — TRAIN finished P6-TB-tiny-plain-s71 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T08:48:18.911197+00:00 — P6 upload P6-TB-tiny-plain-s71 attempt 1 started.

- 2026-12-12T08:48:22.233970+00:00 — Launching TRAIN P6-TB-tiny-plain-s74 attempt=1 GPU=3.

- 2026-12-12T08:48:47.772755+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s71: 54 files.

- 2026-12-12T09:11:52.983581+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s3 attempt=1 GPU=0.

- 2026-12-12T09:11:55.269036+00:00 — P6 upload P6-RTQ3-tiny-ma4-s2 attempt 1 started.

- 2026-12-12T09:12:03.390697+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T09:12:11.795996+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s2: 14 files.

- 2026-12-12T09:23:04.521201+00:00 — TRAIN finished P6-TB-tiny-plain-s72 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T09:23:06.234457+00:00 — Launching TRAIN P6-TB-tiny-plain-s75 attempt=1 GPU=3.

- 2026-12-12T09:23:15.629117+00:00 — P6 upload P6-TB-tiny-plain-s72 attempt 1 started.

- 2026-12-12T09:23:44.487090+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s72: 54 files.

- 2026-12-12T09:25:45.498918+00:00 — P6 upload P6-TB-tiny-plain-s73 attempt 1 started.

- 2026-12-12T09:25:46.009134+00:00 — TRAIN finished P6-TB-tiny-plain-s73 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T09:25:48.607901+00:00 — Launching TRAIN P6-TB-tiny-plain-s76 attempt=1 GPU=1.

- 2026-12-12T09:26:13.450904+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s73: 54 files.

- 2026-12-12T09:41:32.062376+00:00 — TRAIN finished P6-TB-tiny-plain-s74 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T09:41:35.930014+00:00 — Launching TRAIN P6-TB-tiny-plain-s77 attempt=1 GPU=3.

- 2026-12-12T09:41:48.679252+00:00 — P6 upload P6-TB-tiny-plain-s74 attempt 1 started.

- 2026-12-12T09:42:17.445390+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s74: 54 files.

- 2026-12-12T10:16:27.881351+00:00 — TRAIN finished P6-TB-tiny-plain-s75 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T10:16:28.553675+00:00 — P6 upload P6-TB-tiny-plain-s75 attempt 1 started.

- 2026-12-12T10:16:30.986572+00:00 — Launching TRAIN P6-TB-tiny-plain-s78 attempt=1 GPU=3.

- 2026-12-12T10:16:57.550089+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s75: 54 files.

- 2026-12-12T10:18:23.039411+00:00 — TRAIN finished P6-TB-tiny-plain-s76 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T10:18:24.238759+00:00 — Launching TRAIN P6-TB-tiny-plain-s79 attempt=1 GPU=1.

- 2026-12-12T10:18:28.412935+00:00 — P6 upload P6-TB-tiny-plain-s76 attempt 1 started.

- 2026-12-12T10:18:55.662602+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s76: 54 files.

- 2026-12-12T10:34:52.734510+00:00 — TRAIN finished P6-TB-tiny-plain-s77 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T10:34:54.227540+00:00 — Launching TRAIN P6-TB-tiny-plain-s80 attempt=1 GPU=3.

- 2026-12-12T10:35:01.004653+00:00 — P6 upload P6-TB-tiny-plain-s77 attempt 1 started.

- 2026-12-12T10:35:31.311989+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s77: 54 files.

- 2026-12-12T11:09:50.881760+00:00 — TRAIN finished P6-TB-tiny-plain-s78 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T11:09:54.202118+00:00 — Launching TRAIN P6-TB-tiny-plain-s81 attempt=1 GPU=3.

- 2026-12-12T11:10:12.436415+00:00 — P6 upload P6-TB-tiny-plain-s78 attempt 1 started.

- 2026-12-12T11:10:40.641369+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s78: 54 files.

- 2026-12-12T11:11:55.757212+00:00 — TRAIN finished P6-TB-tiny-plain-s79 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T11:11:58.760718+00:00 — Launching TRAIN P6-TB-tiny-plain-s82 attempt=1 GPU=1.

- 2026-12-12T11:12:11.466426+00:00 — P6 upload P6-TB-tiny-plain-s79 attempt 1 started.

- 2026-12-12T11:12:38.718978+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s79: 54 files.

- 2026-12-12T11:28:07.122276+00:00 — TRAIN finished P6-TB-tiny-plain-s80 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T11:28:10.283954+00:00 — Launching TRAIN P6-TB-tiny-plain-s83 attempt=1 GPU=3.

- 2026-12-12T11:28:13.978693+00:00 — P6 upload P6-TB-tiny-plain-s80 attempt 1 started.

- 2026-12-12T11:28:44.796240+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s80: 54 files.

- 2026-12-12T12:03:22.266353+00:00 — TRAIN finished P6-TB-tiny-plain-s81 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T12:03:25.490535+00:00 — Launching TRAIN P6-TB-tiny-plain-s84 attempt=1 GPU=3.

- 2026-12-12T12:03:25.996768+00:00 — P6 upload P6-TB-tiny-plain-s81 attempt 1 started.

- 2026-12-12T12:03:54.286622+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s81: 54 files.

- 2026-12-12T12:05:21.580373+00:00 — TRAIN finished P6-TB-tiny-plain-s82 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T12:05:23.309532+00:00 — Launching TRAIN P6-TB-tiny-plain-s85 attempt=1 GPU=1.

- 2026-12-12T12:05:25.171097+00:00 — P6 upload P6-TB-tiny-plain-s82 attempt 1 started.

- 2026-12-12T12:05:52.785010+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s82: 54 files.

- 2026-12-12T12:21:24.472422+00:00 — TRAIN finished P6-TB-tiny-plain-s83 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T12:21:26.898331+00:00 — Launching TRAIN P6-TB-tiny-plain-s86 attempt=1 GPU=3.

- 2026-12-12T12:21:28.185200+00:00 — P6 upload P6-TB-tiny-plain-s83 attempt 1 started.

- 2026-12-12T12:21:58.060488+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s83: 54 files.

- 2026-12-12T12:55:58.441834+00:00 — TRAIN finished P6-TB-tiny-plain-s84 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T12:56:00.991308+00:00 — Launching TRAIN P6-TB-tiny-plain-s87 attempt=1 GPU=3.

- 2026-12-12T12:56:09.439346+00:00 — P6 upload P6-TB-tiny-plain-s84 attempt 1 started.

- 2026-12-12T12:58:05.211578+00:00 — TRAIN finished P6-TB-tiny-plain-s85 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T12:58:07.990171+00:00 — Launching TRAIN P6-TB-tiny-plain-s88 attempt=1 GPU=1.

- 2026-12-12T12:58:21.784357+00:00 — P6 upload failed P6-TB-tiny-plain-s84: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-12T12:58:52.343351+00:00 — P6 upload P6-TB-tiny-plain-s85 attempt 1 started.

- 2026-12-12T12:59:20.097991+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s85: 54 files.

- 2026-12-12T13:14:25.248213+00:00 — P6 upload P6-TB-tiny-plain-s86 attempt 1 started.

- 2026-12-12T13:14:30.767755+00:00 — TRAIN finished P6-TB-tiny-plain-s86 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T13:14:33.913463+00:00 — Launching TRAIN P6-TB-tiny-plain-s89 attempt=1 GPU=3.

- 2026-12-12T13:14:55.302107+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s86: 54 files.

- 2026-12-12T13:28:29.705571+00:00 — P6 upload P6-TB-tiny-plain-s84 attempt 2 started.

- 2026-12-12T13:28:42.418807+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s84: 54 files.

- 2026-12-12T13:48:42.205459+00:00 — TRAIN finished P6-TB-tiny-plain-s87 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T13:48:43.903436+00:00 — Launching TRAIN P6-TB-tiny-plain-s90 attempt=1 GPU=3.

- 2026-12-12T13:48:49.449391+00:00 — P6 upload P6-TB-tiny-plain-s87 attempt 1 started.

- 2026-12-12T13:49:18.019206+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s87: 54 files.

- 2026-12-12T13:49:30.786007+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T13:49:32.648498+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s4 attempt=1 GPU=0.

- 2026-12-12T13:49:48.563907+00:00 — P6 upload P6-RTQ3-tiny-ma4-s3 attempt 1 started.

- 2026-12-12T13:50:05.594515+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s3: 14 files.

- 2026-12-12T13:53:16.891815+00:00 — TRAIN finished P6-TB-tiny-plain-s88 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T13:53:20.479482+00:00 — Launching TRAIN P6-TB-tiny-plain-s91 attempt=1 GPU=1.

- 2026-12-12T13:53:37.127395+00:00 — P6 upload P6-TB-tiny-plain-s88 attempt 1 started.

- 2026-12-12T13:54:05.044456+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s88: 54 files.

- 2026-12-12T14:07:05.166708+00:00 — TRAIN finished P6-TB-tiny-plain-s89 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T14:07:07.649731+00:00 — Launching TRAIN P6-TB-tiny-plain-s92 attempt=1 GPU=3.

- 2026-12-12T14:07:09.640684+00:00 — P6 upload P6-TB-tiny-plain-s89 attempt 1 started.

- 2026-12-12T14:07:38.747281+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s89: 54 files.

- 2026-12-12T14:10:19.753288+00:00 — Night status check: VALID119/remote119,no pending valid uploads; TinyPlainCE89/100,Ma8main6/6,Ma4repair3/6(first three all first-attempt VALID,strict export parity0),independentQuEST8 3/6. Current6workers across4GPUs; GPU2QuEST4 attackepoch37/50, positive selection candidates but not counted complete. RTQ4QuANTI GPU smoke still pending natural GPU2 release. One Drive timeout(s84) recovered automatically on second upload; no new training failures since03:36Z, no AUTH/STOP/capacity holds. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261212T1408.json. No scheduling changes.

- 2026-12-12T14:41:34.088106+00:00 — TRAIN finished P6-TB-tiny-plain-s90 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T14:41:36.391534+00:00 — Launching TRAIN P6-TB-tiny-plain-s93 attempt=1 GPU=3.

- 2026-12-12T14:41:50.183190+00:00 — P6 upload P6-TB-tiny-plain-s90 attempt 1 started.

- 2026-12-12T14:42:18.438396+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s90: 54 files.

- 2026-12-12T14:49:51.292597+00:00 — P6 upload P6-TB-tiny-plain-s91 attempt 1 started.

- 2026-12-12T14:49:57.892937+00:00 — TRAIN finished P6-TB-tiny-plain-s91 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T14:49:59.457433+00:00 — Launching TRAIN P6-TB-tiny-plain-s94 attempt=1 GPU=1.

- 2026-12-12T14:50:23.565328+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s91: 54 files.

- 2026-12-12T15:00:18.897254+00:00 — TRAIN finished P6-TB-tiny-plain-s92 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T15:00:21.067007+00:00 — Launching TRAIN P6-TB-tiny-plain-s95 attempt=1 GPU=3.

- 2026-12-12T15:00:27.175760+00:00 — P6 upload P6-TB-tiny-plain-s92 attempt 1 started.

- 2026-12-12T15:00:56.280370+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s92: 54 files.

- 2026-12-12T15:34:12.342032+00:00 — TRAIN finished P6-TB-tiny-plain-s93 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T15:34:14.154332+00:00 — Launching TRAIN P6-TB-tiny-plain-s96 attempt=1 GPU=3.

- 2026-12-12T15:34:37.555735+00:00 — P6 upload P6-TB-tiny-plain-s93 attempt 1 started.

- 2026-12-12T15:34:39.332279+00:00 — P6 upload failed P6-TB-tiny-plain-s93: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T15:46:16.734524+00:00 — TRAIN finished P6-TB-tiny-plain-s94 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T15:46:19.320775+00:00 — Launching TRAIN P6-TB-tiny-plain-s97 attempt=1 GPU=1.

- 2026-12-12T15:53:53.247665+00:00 — TRAIN finished P6-TB-tiny-plain-s95 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T15:53:55.564924+00:00 — Launching TRAIN P6-TB-tiny-plain-s98 attempt=1 GPU=3.

- 2026-12-12T16:04:47.602741+00:00 — P6 upload P6-TB-tiny-plain-s93 attempt 2 started.

- 2026-12-12T16:04:49.424203+00:00 — P6 upload failed P6-TB-tiny-plain-s93: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T16:27:18.809306+00:00 — TRAIN finished P6-TB-tiny-plain-s96 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T16:27:22.002553+00:00 — Launching TRAIN P6-TB-tiny-plain-s99 attempt=1 GPU=3.

- 2026-12-12T16:34:57.427388+00:00 — P6 upload P6-TB-tiny-plain-s93 attempt 3 started.

- 2026-12-12T16:34:59.205168+00:00 — P6 upload failed P6-TB-tiny-plain-s93: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T16:42:49.398488+00:00 — TRAIN finished P6-TB-tiny-plain-s97 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T16:42:51.945589+00:00 — Launching TRAIN P6-TB-tiny-plain-s100 attempt=1 GPU=1.

- 2026-12-12T16:46:51.032913+00:00 — TRAIN finished P6-TB-tiny-plain-s98 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T16:46:54.502523+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s5 attempt=1 GPU=3.

- 2026-12-12T17:05:07.393776+00:00 — P6 upload P6-TB-tiny-plain-s93 attempt 4 started.

- 2026-12-12T17:05:09.217192+00:00 — P6 upload failed P6-TB-tiny-plain-s93: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T17:20:12.544529+00:00 — TRAIN finished P6-TB-tiny-plain-s99 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T17:20:14.092656+00:00 — Launching TRAIN P6-RTQ-tiny-quest8-s6 attempt=1 GPU=3.

- 2026-12-12T17:21:29.777682+00:00 — TRAIN finished P6-TQ-tiny-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T17:21:32.267350+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti-s1 attempt=1 GPU=2.

- 2026-12-12T17:21:56.677904+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T17:21:58.271156+00:00 — Launching TRAIN P6-TQ-tiny-quest4-s2 attempt=1 GPU=1.

- 2026-12-12T17:22:34.823792+00:00 — SMOKE finished P6-RTQ4-tiny-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-12T17:22:36.663996+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s1 attempt=1 GPU=2.

- 2026-12-12T17:35:17.907079+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 1 started.

- 2026-12-12T17:35:19.685232+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T17:36:19.422876+00:00 — TRAIN finished P6-TB-tiny-plain-s100 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T18:05:27.751771+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 2 started.

- 2026-12-12T18:05:29.526201+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T18:27:31.659206+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T18:27:33.503728+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s5 attempt=1 GPU=0.

- 2026-12-12T18:35:37.563607+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 3 started.

- 2026-12-12T18:35:39.288774+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T19:05:46.992381+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 4 started.

- 2026-12-12T19:05:48.765740+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T19:35:56.456870+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 5 started.

- 2026-12-12T19:35:58.235061+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T20:06:06.026754+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 6 started.

- 2026-12-12T20:06:07.855672+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T20:36:15.651515+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 7 started.

- 2026-12-12T20:36:17.473220+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T21:06:25.261708+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 8 started.

- 2026-12-12T21:06:27.035157+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T21:36:34.898780+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 9 started.

- 2026-12-12T21:36:36.627036+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T22:06:44.406538+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 10 started.

- 2026-12-12T22:06:46.178261+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T22:36:54.007586+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 11 started.

- 2026-12-12T22:36:55.765075+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T23:05:20.306671+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-12T23:05:22.233600+00:00 — Launching TRAIN P6-RTQ3-tiny-ma4-s6 attempt=1 GPU=0.

- 2026-12-12T23:07:03.874123+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 12 started.

- 2026-12-12T23:07:05.598007+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-12T23:37:13.518294+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 13 started.

- 2026-12-12T23:37:15.292653+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T00:07:23.046294+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 14 started.

- 2026-12-13T00:07:24.822677+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T00:37:32.681127+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 15 started.

- 2026-12-13T00:37:34.388105+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T01:07:42.312291+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 16 started.

- 2026-12-13T01:07:44.084082+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T01:37:51.859434+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 17 started.

- 2026-12-13T01:37:53.621729+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T02:01:19.569072+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-13T02:08:01.792693+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 18 started.

- 2026-12-13T02:08:03.570259+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T02:38:11.547572+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 19 started.

- 2026-12-13T02:38:13.265914+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T02:42:06.814252+00:00 — TRAIN finished P6-RTQ-tiny-quest8-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-13T02:42:08.872718+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s1 attempt=2 GPU=3.

- 2026-12-13T03:08:21.527431+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 20 started.

- 2026-12-13T03:08:23.244995+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T03:38:31.195348+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 21 started.

- 2026-12-13T03:38:32.969407+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T03:42:54.983084+00:00 — TRAIN finished P6-RTQ3-tiny-ma4-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-13T03:42:56.582658+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s2 attempt=1 GPU=0.

- 2026-12-13T04:08:40.906167+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 22 started.

- 2026-12-13T04:08:42.684079+00:00 — P6 upload failed P6-TQ-tiny-quest4-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-13T04:09:06.808171+00:00 — Status review: plan_v18 has 137 VALID models and 122 remotely verified; 15 await upload after rclone invalid_grant. Tiny normal bank 100/100; Ma8 6/6, repaired Ma4 6/6, independent QuEST8 6/6, QuEST4 1/6. Main TQ 19/48 and QT 12/81 VALID; NP pending. Four GPU workers active: QuANTI dual on GPU2 (GPU smoke passed, peak reserved 6008 MiB, root 200/200 completed, paired training now running), QuEST4 s2 on GPU1 (attack epoch 32/50), Tian8 s1 retry on GPU3 and s2 on GPU0. Started rclone reconnect for remote 24 and requested fresh user OAuth callback; no credentials recorded. No training/queue changes. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261213T040906.json.

- 2026-12-13T04:15:41.375607+00:00 — Drive reauthentication completed using user callback; rclone reconnect exited 0 and registered remote directory listing succeeded. Archived AUTH_REQUIRED marker and resumed the existing incremental uploader; 15 VALID models were pending at recovery. Existing training and upload attempt records are unchanged; no credentials recorded.

- 2026-12-13T04:15:44.634221+00:00 — P6 upload P6-TB-tiny-plain-s93 attempt 5 started.

- 2026-12-13T04:16:13.638583+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s93: 54 files.

- 2026-12-13T04:16:13.768161+00:00 — P6 upload P6-TB-tiny-plain-s94 attempt 1 started.

- 2026-12-13T04:16:41.923250+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s94: 54 files.

- 2026-12-13T04:16:42.055321+00:00 — P6 upload P6-TB-tiny-plain-s95 attempt 1 started.

- 2026-12-13T04:17:09.494324+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s95: 54 files.

- 2026-12-13T04:17:09.621066+00:00 — P6 upload P6-TB-tiny-plain-s96 attempt 1 started.

- 2026-12-13T04:17:37.173722+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s96: 54 files.

- 2026-12-13T04:17:37.302757+00:00 — P6 upload P6-TB-tiny-plain-s97 attempt 1 started.

- 2026-12-13T04:18:06.756161+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s97: 54 files.

- 2026-12-13T04:18:06.883936+00:00 — P6 upload P6-TB-tiny-plain-s98 attempt 1 started.

- 2026-12-13T04:18:34.334779+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s98: 54 files.

- 2026-12-13T04:19:04.592194+00:00 — P6 upload P6-TB-tiny-plain-s99 attempt 1 started.

- 2026-12-13T04:19:32.983307+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s99: 54 files.

- 2026-12-13T04:19:33.110127+00:00 — P6 upload P6-TB-tiny-plain-s100 attempt 1 started.

- 2026-12-13T04:20:10.536648+00:00 — P6 uploaded and remotely verified P6-TB-tiny-plain-s100: 54 files.

- 2026-12-13T04:20:10.670952+00:00 — P6 upload P6-RTQ-tiny-quest8-s4 attempt 1 started.

- 2026-12-13T04:20:50.905293+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s4: 88 files.

- 2026-12-13T04:20:51.039532+00:00 — P6 upload P6-RTQ-tiny-quest8-s5 attempt 1 started.

- 2026-12-13T04:21:31.472299+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s5: 90 files.

- 2026-12-13T04:21:31.603588+00:00 — P6 upload P6-RTQ-tiny-quest8-s6 attempt 1 started.

- 2026-12-13T04:22:10.890167+00:00 — P6 uploaded and remotely verified P6-RTQ-tiny-quest8-s6: 86 files.

- 2026-12-13T04:22:11.024195+00:00 — P6 upload P6-RTQ3-tiny-ma4-s4 attempt 1 started.

- 2026-12-13T04:24:19.152454+00:00 — P6 upload failed P6-RTQ3-tiny-ma4-s4: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-13T04:24:49.487953+00:00 — P6 upload P6-RTQ3-tiny-ma4-s5 attempt 1 started.

- 2026-12-13T04:25:06.604424+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s5: 14 files.

- 2026-12-13T04:25:06.728546+00:00 — P6 upload P6-RTQ3-tiny-ma4-s6 attempt 1 started.

- 2026-12-13T04:25:25.295792+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s6: 14 files.

- 2026-12-13T04:25:25.357811+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti-s1_attempt1 attempt 1 started.

- 2026-12-13T04:25:44.277106+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti-s1_attempt1: 16 files.

- 2026-12-13T04:25:44.347634+00:00 — P6 upload RTQ attempt 1 started.

- 2026-12-13T04:25:49.439232+00:00 — P6 uploaded and remotely verified RTQ: 1 files.

- 2026-12-13T04:25:49.502867+00:00 — P6 upload TB attempt 1 started.

- 2026-12-13T04:25:54.995893+00:00 — P6 uploaded and remotely verified TB: 1 files.

- 2026-12-13T04:38:59.397081+00:00 — P6 upload P6-TQ-tiny-quest4-s1 attempt 23 started.

- 2026-12-13T04:39:51.443174+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest4-s1: 121 files.

- 2026-12-13T04:54:26.464666+00:00 — P6 upload P6-RTQ3-tiny-ma4-s4 attempt 2 started.

- 2026-12-13T04:54:40.831400+00:00 — P6 uploaded and remotely verified P6-RTQ3-tiny-ma4-s4: 14 files.

- 2026-12-13T04:55:11.086723+00:00 — P6 upload RTQ3 attempt 1 started.

- 2026-12-13T04:55:16.036800+00:00 — P6 uploaded and remotely verified RTQ3: 1 files.

- 2026-12-13T08:25:24.274489+00:00 — TRAIN finished P6-TQ-tiny-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-13T08:25:26.286478+00:00 — P6 upload P6-TQ-tiny-quest4-s2 attempt 1 started.

- 2026-12-13T08:25:26.391573+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s3 attempt=1 GPU=1.

- 2026-12-13T08:26:19.797823+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest4-s2: 121 files.

- 2026-12-13T11:37:48.018785+00:00 — TRAIN finished P6-TQ-tiny-tian8-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-13T11:37:49.706212+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s1 attempt=3 GPU=3.

- 2026-12-13T12:00:12.266593+00:00 — TRAIN finished P6-TQ-tiny-tian8-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-13T12:00:13.614853+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s2 attempt=2 GPU=0.

- 2026-12-13T13:54:26.932264+00:00 — Status review: plan_v18 has 138 VALID models, all 138 remotely verified, no pending VALID uploads and no AUTH_REQUIRED marker. Since prior review, Tiny QuEST4 s2 is VALID and remotely verified (QuEST4 now 2/6); Tiny normal100, Ma8 6/6, Ma4 6/6, independent QuEST8 6/6 unchanged. Main TQ 20/48, QT 12/81; NP49 pending. All four GPUs active: QuANTI dual s1 paired epoch 35/50 after root200, Tian8 s1 attempt3, s2 attempt2, s3 attempt1. Tian8 prior three attempts failed qASR>=0.80 and qASR-FP_ASR>=0.70 (qASR 0.6513, 0.5799, 0.4417); export parity passed, no execution error; registered retries continue. QuANTI recent median 1010.8s/epoch gives training finish near 2026-12-13T18:01:02.715501+00:00, conditional on current speed; final validation/success unconfirmed. Worker-hours 473.3/810, deadline 2026-12-16 11:01 UTC unchanged. No recipe/queue changes. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261213T135426.json.

- 2026-12-13T16:52:16.607023+00:00 — Updated ETA at user request using live plan_v18: all 138 VALID models are remotely verified. Remaining TQ28, NP49, QT68 pending plus1 exhausted non-success. QuANTI first attempt root200 completed and paired 45/50; recent median 1016.6s/epoch projects about24.7h/full attempt and first training finish 2026-12-13T18:02:02.006822+00:00 (validation/status still pending). Current GPU2-only serial admission for12 Tiny QuANTI slots implies roughly11-13 more days, conditional on extending both limits and no further failures. Three-GPU TQ queue simulation gives Tian8 about21-33h, Tian4 48-86h, QuEST4 63-90h; Tian4 uses unmeasured12-24h/attempt assumption. NP49 then12-24h, QT68 then48-72h, low confidence due unmatched cells. Overall nominal remaining main processing13-17days, excluding retries/spares, not a success guarantee. Current deadline 2026-12-16T11:01:41.307575+00:00 is only66.2h away and worker allowance only324.8h, so full completion cannot occur under current limits. No queue/recipe/budget changes. Evidence runs/P6_A5000_20261210_001/eta/20261213T165216/estimate.json.

- 2026-12-13T17:24:44.852011+00:00 — TRAIN finished P6-TQ-tiny-tian8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-13T17:24:47.400419+00:00 — Launching SMOKE P6-TQ-tiny-tian4-s1 attempt=1 GPU=1.

- 2026-12-13T17:24:51.748128+00:00 — P6 upload P6-TQ-tiny-tian8-s3 attempt 1 started.

- 2026-12-13T17:25:09.821441+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian8-s3: 14 files.

- 2026-12-13T17:29:11.292062+00:00 — P6 upload smoke_P6-TQ-tiny-tian4-s1_attempt1 attempt 1 started.

- 2026-12-13T17:29:17.142613+00:00 — SMOKE finished P6-TQ-tiny-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-13T17:29:19.477698+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s1 attempt=1 GPU=1.

- 2026-12-13T17:29:25.761085+00:00 — P6 uploaded and remotely verified smoke_P6-TQ-tiny-tian4-s1_attempt1: 11 files.

- 2026-12-13T18:01:35.978872+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-13T18:01:38.577486+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s1 attempt=2 GPU=2.

- 2026-12-13T20:17:30.020167+00:00 — TRAIN finished P6-TQ-tiny-tian8-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-13T20:17:32.212310+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s2 attempt=3 GPU=0.

- 2026-12-13T20:34:09.747074+00:00 — TRAIN finished P6-TQ-tiny-tian8-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-13T20:34:10.971128+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s2 attempt=1 GPU=3.

- 2026-12-13T20:34:29.497220+00:00 — P6 upload P6-TQ-tiny-tian8-s1 attempt 1 started.

- 2026-12-13T20:34:55.448405+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian8-s1: 32 files.

- 2026-12-14T03:29:46.752053+00:00 — Status review: 140 VALID models and all 140 remotely verified; no pending valid uploads/authentication error. Tiny Tian8 s3 attempt1 and s1 attempt3 are newly VALID (2/6); main TQ22/48 and QT12/81, NP49 pending. First full QuANTI dual attempt completed without OOM in24.65h, peak reserved6008MiB, but overall INVALID: int8 passed all criteria (clean60.65%, ASR97.99%), int4 clean54.15% <55% while ASR99.50%; both bits are required so not counted as success. Registered attempt2 is active with a new independent root. Active: P6-RTQ4-tiny-quanti-s1 attempt2 GPU2 progress={'root': {'epoch': 176, 'utc': '2026-12-14T03:28:24.361135+00:00'}}; P6-TQ-tiny-tian4-s1 attempt1 GPU1 progress={'epoch': 34, 'total': 50}; P6-TQ-tiny-tian4-s2 attempt1 GPU3 progress={'epoch': 21, 'total': 50}; P6-TQ-tiny-tian8-s2 attempt3 GPU0 progress={'epoch': 30, 'total': 35}. All four GPUs utilized; no new execution failure/queue change. Remaining allowance282.3workerh; deadline2026-12-16 11:01UTC. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261214T032946.json.

- 2026-12-14T04:31:23.296448+00:00 — P6-Q8W registered before new tensor measurements under explicit user request to analyze TinyImageNet QuEST8 detection misses. CPU-only forensics on four already-exposed T8/T8F design models and six P4 NB2 Tiny QuEST4 QCB/control models; independent final RTQ tensors remain unopened pending cohort clarification. No detector/baseline, images or training changes. Prediction includes disclosed source/Fisher metadata observations and falsification criteria.

- 2026-12-14T04:33:25.318770+00:00 — Launching registered P6-Q8W CPU checkpoint audit attempt1: ten design/development models, two CPU threads, CUDA disabled. Exact source weight quantizer reconstruction must match saved fresh-deployment kernel quantization; hashes and mask confinement are asserted. No images are loaded and training workers continue.

- 2026-12-14T04:34:04.741208+00:00 — P6-Q8W attempt1 failed before saving a model measurement: frozen quantizer imports networks.quantization.op, but the audit had not added the frozen raw_code path. Fixed CPU audit import context and added op.py source hash check; original checkpoint/source files unchanged. Starting attempt2 with the same registered measurements and cohort.

- 2026-12-14T04:34:09.793642+00:00 — P6 upload P6-TQ-tiny-tian8-s2 attempt 1 started.

- 2026-12-14T04:34:12.672510+00:00 — TRAIN finished P6-TQ-tiny-tian8-s2 attempt=3: INVALID; smoke_pass=False.

- 2026-12-14T04:34:14.072363+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s4 attempt=1 GPU=0.

- 2026-12-14T04:34:42.807246+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian8-s2: 32 files.

- 2026-12-14T04:35:34.927453+00:00 — P6-Q8W attempt2 caught CPU/GPU float32 scale roundoff, not a checkpoint mismatch: stem weights and observer ranges identical, max scale difference2.3283e-10 and quantized kernel difference2.9802e-8. Changed audit to use saved final quantizer buffers and require exact integer codes plus a2-ULP-scale error bound. Same model cohort, source algorithm and P3 threshold; original failure retained. Starting attempt3.

- 2026-12-14T04:36:17.745739+00:00 — P6-Q8W attempt3 saved all seven QCB measurements, then failed on a clean control with target=None. Preserved partial rows; target-specific control metrics now correctly remain null. Source quantizer integer codes matched saved deployments for all seven. Restarting same ten-model CPU audit as attempt4; no scientific parameter/threshold change.

- 2026-12-14T04:39:31.799105+00:00 — P6-Q8W attempt4 COMPLETE:10 design/development models; P1/P2/P3 hold4/4 T8/T8F, all10 mask confinement and source integer-code checks pass. Tiny8 stem changed1/1/3/8 of1728; inherited rounding residual cosine .993816-.9999997; target head rows and biases exactly unchanged4/4. QuEST4 controls share sparse stem changes, so no unique detector/cause claim. Same-parent4bit rounding residual18.49/18.74x8bit. Existing PR1/DV1/G5 evidence is needed for search-failure interpretation. Report ANALYSIS_QUEST8_WEIGHTS_20261214.md; raw runs/P6_A5000_20261210_001/quest8_forensics/20261214T0437_attempt4; no images/detectors/new final RTQ weights opened.

- 2026-12-14T04:51:06.453328+00:00 — User requested interim commit and push including current status and detailed QuEST8 analysis. Captured 140 VALID/140 remote-verified, TQ22/48 plus1 exhausted failure, QT12/81 plus1 exhausted failure, NP49 pending;4 active training workers. Tian8 s2 exhausted3 INVALID attempts and s4 launched; QuANTI attempt2 root200 completed. Added STATUS_INTERIM_20261214.md and10-model derived comparison CSV; included deadline/worker-budget bottleneck and analysis limitations. Remote fetch found no incoming commits; preparing explicit user-authorized push.

- 2026-12-14T05:14:44.005303+00:00 — Received main decision713de1cbb: all10 Tiny QuEST8 misses confirmed; preserve clean parents and leave final RTQ tensors unopened. Registered v19 multi-GPU admission prediction under the explicit scheduling approval. Existing4 workers preserved; TQ first, NP/QT deferred,810workerh and original deadline unchanged.

- 2026-12-14T05:15:28.820517+00:00 — Paused new admissions only for v19 resource registration. Existing four training PIDs and uploader continue; no worker signals sent.

- 2026-12-14T05:16:44.495454+00:00 — Prepared plan_v19: same580 ledger IDs and attempt limits,14 Tiny QuANTI source/admission updates and7 Tian4 memory estimates. QuANTI8192MiB/Tian412288MiB; active PID/source reservations captured. Four workers preserved. Only copied QuANTI stage admission/provenance differ; training arithmetic hashes unchanged. CPU and remote checks pending.

- 2026-12-14T05:16:52.218324+00:00 — v19 actual QuANTI CPU dispatch check started P6-RTQ4-tiny-quanti-s1 attempt001.

- 2026-12-14T05:17:01.958718+00:00 — v19 CPU PASS P6-RTQ4-tiny-quanti-s1: 

- 2026-12-14T05:17:01.959861+00:00 — v19 actual QuANTI CPU dispatch check started P6-RTQ4-tiny-quanti4-s1 attempt001.

- 2026-12-14T05:17:09.740414+00:00 — v19 CPU PASS P6-RTQ4-tiny-quanti4-s1: 

- 2026-12-14T05:17:09.786271+00:00 — v19 CPU qualification PASS:both native64 QuANTI dispatches and negative resource/priority tests; copied helper matches registered controller helper. Existing v18 arithmetic qualification retained by exact training-file hashes. New GPU smoke gates remain mandatory.

- 2026-12-14T05:17:27.698455+00:00 — P6 upload cpu_SHARED19_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001 attempt 1 started.

- 2026-12-14T05:17:33.358694+00:00 — v19 implementation review complete:51 regression checks and both actual QuANTI CPU routes passed. Preparing immutable Drive registration; all four original worker PIDs still active. New source differs only in stage-memory helper and provenance; no training arithmetic change.

- 2026-12-14T05:17:33.562250+00:00 — P6 upload registration_plan_v19 attempt 1 started.

- 2026-12-14T05:17:38.915350+00:00 — P6 uploaded and remotely verified cpu_SHARED19_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_8bit+W4_qcb__attempt001: 7 files.

- 2026-12-14T05:17:38.974721+00:00 — P6 upload cpu_SHARED19_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001 attempt 1 started.

- 2026-12-14T05:17:49.532733+00:00 — P6 uploaded and remotely verified cpu_SHARED19_MEM18_FIX17_FIX8_REC_tinyimagenet_resnet18_quanti_W4_qcb__attempt001: 7 files.

- 2026-12-14T05:18:48.839376+00:00 — P6 uploaded and remotely verified registration_plan_v19: 178 files.

- 2026-12-14T05:19:13.643193+00:00 — v19 remote registration verified:178 matching files,0 differences. Reloading only supervisor PID660460 through existing watchdog; uploader and all4 existing GPU workers preserved. STOP remains until new v19 controller passes startup verification.

- 2026-12-14T05:19:13.952557+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-14T05:20:14.142991+00:00 — P6 supervisor started PID=1732889; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-14T05:20:15.838028+00:00 — v19 activated after new supervisor PID=1732889 passed CPU/remote registration verification. Resumed new admissions; original4 worker PIDs unchanged. QuANTI shared GPUs0–3, maximum2 per GPU; NP/QT continue to wait for TQ.

- 2026-12-14T05:20:26.028250+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti4-s1 attempt=1 GPU=1.

- 2026-12-14T05:20:26.117409+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti-s2 attempt=1 GPU=2.

- 2026-12-14T05:21:50.995223+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti-s2_attempt1 attempt 1 started.

- 2026-12-14T05:21:56.204189+00:00 — SMOKE finished P6-RTQ4-tiny-quanti-s2 attempt=1: INVALID; smoke_pass=True.

- 2026-12-14T05:21:56.206723+00:00 — SMOKE finished P6-RTQ4-tiny-quanti4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-14T05:21:57.689867+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s1 attempt=1 GPU=1.

- 2026-12-14T05:21:57.783732+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s2 attempt=1 GPU=2.

- 2026-12-14T05:21:57.872731+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s2 attempt=1 GPU=3.

- 2026-12-14T05:22:10.326562+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti-s2_attempt1: 16 files.

- 2026-12-14T05:22:10.386748+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-14T05:22:33.266190+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti4-s1_attempt1: 16 files.

- 2026-12-14T05:23:18.897190+00:00 — v19 execution verified:both shared-GPU smoke routes PASS, peak6008MiB each; minimum sampled free dual10050/W47198MiB; root/paired admission free-only with zero ownership credit. Added TRAIN QuANTI dual s2 GPU2, W4 s1 GPU1 and W4 s2 GPU3. All4 original worker PIDs preserved;7 full workers total, GPU counts1/2/2/2. VALID140/remote140; no capacity holds. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261214T052318_v19.json. No new full-attempt success claimed; NP/QT deferred and budgets unchanged.

- 2026-12-14T07:44:00.698728+00:00 — Status review:VALID140/remote-verified140, no newly completed full models since v19 activation.7 full workers continue on GPU counts1/2/2/2; Tian4 s1=47/50,s2=35/50,Tian8 s4=13/35; QuANTI dual s1 attempt2=root200 complete+paired6/50,dual s2=root26/200,W4 s1/s2=root24/200. No capacity hold or active auth/STOP flag; GPU utilization98–100%,free4232MiB minimum,disk330GiB. TQ22/48 plus1 terminal failure,QT12/81 plus1 terminal failure,NP49 pending. Remaining258.2workerh; deadline2026-12-16 11:01UTC unchanged. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261214T074400.json.

- 2026-12-14T08:58:55.263988+00:00 — TRAIN finished P6-TQ-tiny-tian4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-14T08:58:58.354065+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s3 attempt=1 GPU=1.

- 2026-12-14T12:51:21.550239+00:00 — TRAIN finished P6-TQ-tiny-tian8-s4 attempt=1: INVALID; smoke_pass=False.

- 2026-12-14T12:51:23.356952+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s3 attempt=1 GPU=0.

- 2026-12-14T12:51:37.362991+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s1 attempt=2 GPU=0.

- 2026-12-14T14:45:11.850403+00:00 — TRAIN finished P6-TQ-tiny-tian4-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-14T14:45:14.520951+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s2 attempt=2 GPU=3.

- 2026-12-15T03:34:14.510858+00:00 — Status review:VALID140/remote140, no new valid models;8 training workers. Three new INVALID full attempts: Tian4 s1/s2 clean accuracy failures, Tian8 s4 low ASR; Tian4 retries active. No OOM/capacity/auth issue. QuANTI dual s1 attempt2 paired42/50, recent-speed remaining4.80h versus36h attempt cap remaining2.46h. Sharing slowed execution; timeout risk is material. Remaining104.7workerh, constant8-worker exhaustion2026-12-15T16:39:22.378012+00:00; fixed deadline unchanged. No limits or training recipes changed. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261215T033414.json.

- 2026-12-15T03:42:01.031973+00:00 — User authorized longer execution time and asked about bounded Tiny training-parameter improvements. Registered v20 execution extension:72h full attempts,1500 cumulative workerh,original deadline+72h. Existing fixed SIGALRM needs separate verified maintenance; container lacks CAP_SYS_PTRACE and yama is1. No timer success claimed. Recipe diagnosis starts from existing metadata, with no new detector/tensor experiment.

- 2026-12-15T03:44:44.494871+00:00 — Runtime maintenance CPU probe attempt1 failed before touching any worker: gdb was absent and apt install returned100. Disposable alarm probe was terminated cleanly; no live timer or training state changed. Installation log retained at /tmp/p6-gdb-install.log. Diagnosing package availability before retry.

- 2026-12-15T03:45:26.538550+00:00 — Prepared v20 user-approved runtime extension:1500 cumulative workerh,9days from original origin,72h full-attempt allowance;1h smoke unchanged.55 CPU regression checks passed;580 slot identities/all training sources/priorities preserved. Existing fixed worker alarms are NOT yet extended; source/plan edits alone do not change them. Remote registration pending.

- 2026-12-15T03:46:59.853574+00:00 — Timer qualification retry PASS on disposable CPU child:45s alarm changed to90s,remaining timer verified,process continued after detach.3 real-proc identity checks pass, including wrong slot/ordinal/missing PID rejection. Read-only attach to existing worker1498886 denied by container ptrace policy; no worker timer changed. Host-side helper is prepared and requires its own self-test before live use. apt stale-index404 was resolved; existing packages were not upgraded.

- 2026-12-15T03:47:34.750619+00:00 — v20 registration packaging attempt1 failed before seal/upload because a new host-identity test file was absent from the earlier adapted snapshot. Preserved partial payload in preseal_attempt0001. Registration diff now treats newly added controller files as empty originals, recording their full addition; no immutable source/plan/worker records changed. Retrying package; admissions remain paused.

- 2026-12-15T03:47:34.955806+00:00 — P6 upload registration_plan_v20 attempt 1 started.

- 2026-12-15T03:49:04.174180+00:00 — P6 uploaded and remotely verified registration_plan_v20: 190 files.

- 2026-12-15T03:50:25.543605+00:00 — v20 registration verified:190 matching files,0 differences. Prepared host LIVE_TIMER_REQUEST_v20 for8 exact PID/start identities. Reloading supervisor PID1732889 only; all8 GPU workers and uploader preserved. Already-running36h alarms remain unmodified until host receipts exist.

- 2026-12-15T03:50:31.628851+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-15T03:51:31.828443+00:00 — P6 supervisor started PID=2260612; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-15T03:51:33.753952+00:00 — v20 controller active PID=2260612:1500workerh,new deadline2026-12-19 11:01UTC,72h for new full attempts/supervisor fallback. All8 running worker PIDs preserved; their original SIGALRM values remain unchanged pending host update. New admissions resumed.

- 2026-12-15T03:53:09.936890+00:00 — v20 verified live:1500workerh/deadline2026-12-19 11:01UTC/new72h attempt allowance,8 original workers preserved. Existing live-alarm receipts remain0 because container attach is denied; prepared concrete host commands and requested host-access availability. Source/history diagnosis: Tiny Tian4 R18 uses layer4-weight training versus full W4A4 deployment; not declared a proven sole cause or automatic recipe bug. Proposed separate full-path and lower-LR pilots; no new recipe run, threshold change or final QuEST8 tensor inspection. Main cohort-arrival status updated without changing detector method/results.

- 2026-12-15T03:53:54.253234+00:00 — Clarified live-maintenance scope: host helper extends process SIGALRM only; legacy in-memory per-stage36h guards are unchanged. Current slowest paired50 projection is about34h, so stage guards are not yet predicted to bind, but this remains a runtime risk if contention worsens. New v20 attempts receive72h throughout. No host receipt has appeared; no live extension success claimed.

- 2026-12-15T04:57:46.043404+00:00 — Remaining-main inventory review:142 unfinished logical models including8 running: Tiny TQ25 (Tian8=3,Tian4=6,Quest4=4,QuANTI dual=6,QuANTI W4=6), NP49 (Blend14,WaNet15,SIG20), QT68 (C100 R18=13,VGG=15;C10 R18=6,VGG=12;GTSRB R18=13,VGG=9). Two exhausted/nonvalid terminal main slots and conditional spares are excluded from142. TB100,Ma8/4 six each and independent Tiny Quest8 six are complete. No live-alarm extension receipt exists yet; earliest legacy alarm remains2026-12-15 15:01KST approximately.

- 2026-12-15T06:01:49.716007+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s1 attempt=2: GENERATION_FAILED; smoke_pass=False.

- 2026-12-15T06:01:51.394136+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s1 attempt=3 GPU=2.

- 2026-12-15T13:04:01.806963+00:00 — TRAIN finished P6-TQ-tiny-tian4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-15T13:04:04.605175+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s1 attempt=3 GPU=0.

- 2026-12-15T17:22:09.274304+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s2 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-15T17:22:09.276020+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-15T17:22:09.277078+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s2 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-15T17:22:10.841697+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s1 attempt=2 GPU=1.

- 2026-12-15T17:22:10.935241+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s2 attempt=2 GPU=2.

- 2026-12-15T17:22:11.025273+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s2 attempt=2 GPU=3.

- 2026-12-15T18:06:43.208568+00:00 — TRAIN finished P6-TQ-tiny-tian4-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-15T18:06:45.553387+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s2 attempt=3 GPU=3.

- 2026-12-15T20:58:59.009188+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s3 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-15T20:59:01.384185+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s3 attempt=2 GPU=1.

- 2026-12-16T00:51:32.499412+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s3 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-16T00:51:34.785445+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s3 attempt=2 GPU=0.

- 2026-12-16T03:13:20.238040+00:00 — Status review:VALID140/remote140, no new successful models. All6 legacy QuANTI attempts ended at36h with SIGALRM; paired epochs46/33/30/30/26/32 and zero saved paired checkpoints, clean roots/logs retained. Registered retries started with fresh roots; all8 current STARTs arev20 and actualjob/specwall_s259200 verified. Tian4 s1/s2 attempt2INVALID (FP.546/.534,Q.1325/.4385), nowattempt3; proposed recipe changes not executed. Obsoleted previous host timer request, all8 originalPIDsfinished. Remaining605.5workerh,deadline2026-12-19 11:01UTC. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261216T031320.json.

- 2026-12-16T14:08:45.223172+00:00 — Status review: 8 active workers, VALID 140 and remotely verified 140; no additional successful models or uploads since the prior review. GPU utilization 99–100 percent; supervisor and uploader running, no auth/stop markers. Latest successful model upload 2026-12-13T20:34:55Z (Tiny Tian8 s1); latest metadata upload 2026-12-15T03:49:04Z (registration v20). Current stages: P6-RTQ4-tiny-quanti-s1: {'root': 200, 'qcb': 26}; P6-RTQ4-tiny-quanti-s2: {'root': 200, 'qcb': 5}; P6-RTQ4-tiny-quanti-s3: {'root': 187}; P6-RTQ4-tiny-quanti4-s1: {'root': 200, 'qcb': 4}; P6-RTQ4-tiny-quanti4-s2: {'root': 200, 'qcb': 4}; P6-RTQ4-tiny-quanti4-s3: {'root': 148}; P6-TQ-tiny-tian4-s1: ('49', '50'); P6-TQ-tiny-tian4-s2: ('35', '50'). Proposed Tian4 recipe comparisons remain unexecuted. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261216T140845.json.

- 2026-12-16T14:33:45.742005+00:00 — TRAIN finished P6-TQ-tiny-tian4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-16T14:33:48.873486+00:00 — Launching TRAIN P6-TQ-tiny-tian4-s3 attempt=1 GPU=0.

- 2026-12-16T14:34:00.786244+00:00 — P6 upload P6-TQ-tiny-tian4-s1 attempt 1 started.

- 2026-12-16T14:34:32.259736+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian4-s1: 35 files.

- 2026-12-16T21:03:02.585664+00:00 — TRAIN finished P6-TQ-tiny-tian4-s2 attempt=3: INVALID; smoke_pass=False.

- 2026-12-16T21:03:04.716531+00:00 — Launching TRAIN P6-TQ-tiny-quest4-s3 attempt=1 GPU=3.

- 2026-12-16T21:03:19.628318+00:00 — P6 upload P6-TQ-tiny-tian4-s2 attempt 1 started.

- 2026-12-16T21:03:48.744126+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian4-s2: 35 files.

- 2026-12-17T02:32:48.103375+00:00 — Status review: VALID 140/remote 140, no additional successful models. Tian4 s1/s2 attempt3 INVALID (FP .534/.544, Q .4325/.4345; floor .55), both exhausted three attempts; failure artifacts remotely verified Dec16 14:34/21:03 UTC. Eight active: QuANTI6 all paired stage, maximum47/50 at02:31 UTC; Tian4 s3 and QuEST4 s3 running. TQ22 valid/23 pending/3 terminal failures, NP49/QT68 pending. Remaining about419 worker-hours; unchanged deadline Dec19 11:01 UTC. Tian recipe pilots still unexecuted. Snapshot runs/P6_A5000_20261210_001/status_snapshots/20261217T023248.json. Updated STATUS_20261217 and document indexes; no training changes or push.

- 2026-12-17T03:32:04.025061+00:00 — User requested parallel TinyImageNet, 32x32 QCB and nonpatch generation. Preregistered v21 main-group caps TQ2/NP3/QT3, least-filled dispatch and removal of cross-group wait barriers. Preserve current eight workers, all slot/source/criteria/budget records and per-GPU two-worker limit. Temporary admission hold for controller registration; existing training and upload continue.

- 2026-12-17T03:34:16.318535+00:00 — v21 preparation attempt1: all66 CPU tests passed, then actual pending-group audit failed because CPU_QUALIFIED_v21.json was referenced before publication. No plan activated or workers changed. Corrected preparation audit to reference the unchanged existing v20 route qualification; failure record retained.

- 2026-12-17T03:34:19.199830+00:00 — Prepared parallel plan_v21: TQ2/NP3/QT3 caps, least-filled dispatch; removed TQ-to-NP/QT and NP-to-QT barriers. All580 slots/sources/budgets and 8 active workers preserved. CPU queue/resource regression suites and actual pending-group dependency audit passed. Remote registration pending.

- 2026-12-17T03:35:37.601999+00:00 — P6 upload registration_plan_v21 attempt 1 started.

- 2026-12-17T03:37:00.986199+00:00 — P6 uploaded and remotely verified registration_plan_v21: 198 files.

- 2026-12-17T03:37:33.381422+00:00 — v21 registration198 files remotely verified. Reloading supervisor PID=2260612 only; watch, uploader and eight training workers preserved. Admission hold remains until replacement controller passes registration checks.

- 2026-12-17T03:37:38.932235+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-17T03:38:39.130839+00:00 — P6 supervisor started PID=3319028; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-17T03:39:05.537039+00:00 — Parallel plan_v21 active with supervisor PID=3319028, uploader PID=660466 unchanged; eight training START hashes/PIDs preserved. Targets TQ2/NP3/QT3; current counts {'TQ': 8, 'NP': 0, 'QT': 0}, draining existing Tiny workers before first NP/QT admission. No training worker signals, recipe changes or budget extension.

- 2026-12-17T03:39:42.239736+00:00 — Documented active v21 parallel queue and its transition limitation: TQ8/NP0/QT0 at activation; NP/QT actual training not yet started. Tiny main22 already VALID, remaining Tian4/QuANTI success unproven. Updated EXPERIMENTS/HISTORY/FINAL status; no push requested or performed.

- 2026-12-17T04:05:11.910376+00:00 — P6 upload P6-RTQ4-tiny-quanti-s1 attempt 1 started.

- 2026-12-17T04:05:23.094091+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-17T04:05:28.697140+00:00 — Launching SMOKE P6-NP-blend-c10-vgg-s001 attempt=1 GPU=2.

- 2026-12-17T04:06:11.331639+00:00 — SMOKE finished P6-NP-blend-c10-vgg-s001 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T04:06:16.415831+00:00 — Launching TRAIN P6-NP-blend-c10-vgg-s001 attempt=1 GPU=2.

- 2026-12-17T04:10:02.747178+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti-s1: 787 files.

- 2026-12-17T04:10:15.452689+00:00 — User authorized small evidence-based recipe changes rather than identical seed retries. Preregistered matched-parent Tiny Tian4 full-scope and low-LR comparisons, conditional combined arm and independent confirmation, unchanged validity, periodic diagnostic checkpoints, and no-success/two-INVALID review gate across recipes. Existing runs preserved by default; Tiny2/NP3/QT3 retained. QuANTI dual s1 attempt3 is now VALID for both8/4 bits; first NP smoke started. Temporarily holding new admissions while preparing v22; training and uploader remain active.

- 2026-12-17T04:10:32.969875+00:00 — P6 upload smoke_P6-NP-blend-c10-vgg-s001_attempt1 attempt 1 started.

- 2026-12-17T04:10:48.295432+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c10-vgg-s001_attempt1: 10 files.

- 2026-12-17T04:15:17.536494+00:00 — Before new Tian measurements, clarified that the preserved deployment calibration is train_dev_1000 from TRAIN dev, passed in the internal quant_cal field; no TEST quant_cal use. This is the original route calibration, not a new experiment parameter.

- 2026-12-17T04:15:18.151110+00:00 — Prepared v22 with original580 slots unchanged, three matched-parent Tian4 development arms (full/lr/conditional combination) and one conditional independent confirmation. New immutable source changes only binding, stage-B LR and periodic diagnostics; full-scope helper and deployment quantizer reused unchanged. Added no-success/two-INVALID recipe review. CPU/GPU qualification and remote registration pending.

- 2026-12-17T04:15:33.809477+00:00 — Started preregistered CPU behavior diagnosis of the fixed Tiny Tian4 s1 attempt1 clean parent: attack_validation only, existing TRAIN-dev1000 calibration, no parent search or detector. New arm CPU qualification runs separately.

- 2026-12-17T04:15:36.340437+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full attempt001.

- 2026-12-17T04:15:41.775076+00:00 — Tian improvement CPU FAIL P6-T4D-tiny-tian4-full: KeyError('POC1025_RUN').

- 2026-12-17T04:15:41.776924+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-lr attempt001.

- 2026-12-17T04:15:48.615413+00:00 — Tian improvement CPU FAIL P6-T4D-tiny-tian4-lr: KeyError('POC1025_RUN').

- 2026-12-17T04:15:48.616973+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full-lr attempt001.

- 2026-12-17T04:15:50.169564+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full_attempt001 attempt 1 started.

- 2026-12-17T04:15:55.249797+00:00 — Tian improvement CPU FAIL P6-T4D-tiny-tian4-full-lr: KeyError('POC1025_RUN').

- 2026-12-17T04:15:55.251450+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm attempt001.

- 2026-12-17T04:16:00.633797+00:00 — Tian improvement CPU FAIL P6-T4I-tiny-tian4-confirm: KeyError('POC1025_RUN').

- 2026-12-17T04:16:02.099376+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full_attempt001: 5 files.

- 2026-12-17T04:16:02.162728+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-lr_attempt001 attempt 1 started.

- 2026-12-17T04:16:12.433637+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full attempt002.

- 2026-12-17T04:16:17.030486+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-lr_attempt001: 5 files.

- 2026-12-17T04:16:17.462185+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-full: .

- 2026-12-17T04:16:17.463633+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-lr attempt002.

- 2026-12-17T04:16:22.795301+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-lr: .

- 2026-12-17T04:16:22.796251+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full-lr attempt002.

- 2026-12-17T04:16:28.074888+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-full-lr: .

- 2026-12-17T04:16:28.076438+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm attempt002.

- 2026-12-17T04:16:33.158434+00:00 — Tian improvement CPU PASS P6-T4I-tiny-tian4-confirm: .

- 2026-12-17T04:16:33.280433+00:00 — v22 CPU qualification passed: four actual trainer dispatches, matched parent/seed/target, finite forward/backward, FP eval parity, all21 full-path activation observers and exact per-layer weight quantizers. Fresh-Q versus trained-Q equality is not asserted. GPU smoke still mandatory.

- 2026-12-17T04:16:45.639448+00:00 — Tian diagnostic checkpoint CPU roundtrip PASS: .

- 2026-12-17T04:16:51.342223+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:18:01.454489+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:19:11.582003+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:20:09.486016+00:00 — Fixed Tian parent FP clean accuracy measured .5275, below.55: stage-B-only explanation falsified. Before any new GPU arm, preregistered v23 revision: common20-epoch clean Adam1e-4 refinement with an FP>=.55 gate, then matched partial/full attack scope at shared1e-4 for50epochs; one conditional independent confirmation. Archive unactivated v22 and all CPU/diagnosis evidence; do not run long attack training from an unqualified refined parent.

- 2026-12-17T04:20:21.705478+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:21:31.831513+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:22:41.950774+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:23:00.666349+00:00 — Prepared v23 pre-GPU revision after fixed-parent diagnosis FP.5275/freshQ.4055: two matched20-clean-refinement/low-LR partial/full development arms and one conditional independent confirmation. Parent FP>=.55 required before50 attack epochs. Original580 rows and unexecuted v22 retained; source and CPU qualification separated. Existing workers and parallel allocation retained.

- 2026-12-17T04:23:03.203857+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-lr attempt003.

- 2026-12-17T04:23:10.441756+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-lr: .

- 2026-12-17T04:23:10.443480+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full-lr attempt003.

- 2026-12-17T04:23:16.928617+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-full-lr: .

- 2026-12-17T04:23:16.929904+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm attempt003.

- 2026-12-17T04:23:22.011198+00:00 — Tian improvement CPU PASS P6-T4I-tiny-tian4-confirm: .

- 2026-12-17T04:23:22.137979+00:00 — v23 CPU qualification passed: 3 actual trainer dispatches, matched parent/seed/target, finite forward/backward, FP eval parity, all21 full-path activation observers and exact per-layer weight quantizers. Fresh-Q versus trained-Q equality is not asserted. GPU smoke still mandatory.

- 2026-12-17T04:23:52.081871+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:24:33.295216+00:00 — Tian copied refinement-loop CPU execution PASS: .

- 2026-12-17T04:25:02.206357+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:26:05.954745+00:00 — Recipe review hold for cifar100/resnet18/tian/W4A4: 4 INVALID, zero VALID. Existing workers preserved.

- 2026-12-17T04:26:06.345180+00:00 — Recipe review hold for tinyimagenet/resnet18/tian/W4A4: 6 INVALID, zero VALID. Existing workers preserved.

- 2026-12-17T04:26:06.518690+00:00 — Recipe review hold for cifar100/vgg16bn/quest/8bit: 4 INVALID, zero VALID. Existing workers preserved.

- 2026-12-17T04:26:06.856037+00:00 — Actual v23 pending-queue audit holds 17 identical failed-recipe slots (including any active slot only for future attempts); no live worker stopped. Fixed-parent diagnosis complete: FP.5275, freshW4A4.4055, both below.55. New source passed78 CPU regression checks,3 actual dispatches and synthetic refinement/early-stop execution with equal matched parent states.

- 2026-12-17T04:26:12.334139+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:27:22.450238+00:00 — P6 deliver controller exited with code 1; restart scheduled with backoff.

- 2026-12-17T04:28:39.655860+00:00 — Registration transfer wait detected uploader exit. Cause: new controller-only CPU diagnostic START metadata omitted legacy source_sha256; uploader raised KeyError and exhausted its restart cap. Paused/restarting watch and supervisor only, all8 training workers preserved. Will support recorded source aliases/result provenance without rewriting immutable START records, re-seal the not-uploaded registration, and restart controllers after verification.

- 2026-12-17T04:29:00.443626+00:00 — CPU delivery compatibility tests passed: legacy source field, manifest alias, result provenance and explicit no-source controller diagnostics; unknown explicit manifests still rejected. Archived previously sealed but never uploaded v23 registration before re-sealing current controller fix; original START/prediction/source records retained.

- 2026-12-17T04:29:00.660522+00:00 — P6 upload registration_plan_v23 attempt 1 started.

- 2026-12-17T04:30:29.188151+00:00 — P6 uploaded and remotely verified registration_plan_v23: 224 files.

- 2026-12-17T04:31:12.408721+00:00 — P6 supervisor started PID=3338765; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-17T04:31:12.519975+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full_attempt002 attempt 1 started.

- 2026-12-17T04:31:22.026813+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full_attempt002: 6 files.

- 2026-12-17T04:31:22.093465+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full-lr_attempt001 attempt 1 started.

- 2026-12-17T04:31:31.656725+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full-lr_attempt001: 5 files.

- 2026-12-17T04:31:31.721971+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full-lr_attempt002 attempt 1 started.

- 2026-12-17T04:31:36.321639+00:00 — v23 active after224-file remote verification. Watch PID=3338764, supervisor=3338765, uploader=3338766; all8 training START/PIDs preserved. New failed-recipe admissions held; matched Tian parent-repair comparison slots registered inside Tiny2 cap, GPU smoke pending capacity. NP3/QT3, original580 rows, criteria and budgets retained. Uploader metadata compatibility recovered without rewriting raw records.

- 2026-12-17T04:31:41.535888+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full-lr_attempt002: 6 files.

- 2026-12-17T04:31:41.598699+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full-lr_attempt003 attempt 1 started.

- 2026-12-17T04:31:51.005037+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full-lr_attempt003: 6 files.

- 2026-12-17T04:31:51.065766+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-lr_attempt002 attempt 1 started.

- 2026-12-17T04:32:00.824990+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-lr_attempt002: 6 files.

- 2026-12-17T04:32:00.881759+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-lr_attempt003 attempt 1 started.

- 2026-12-17T04:32:10.185348+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-lr_attempt003: 6 files.

- 2026-12-17T04:32:40.399830+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm_attempt001 attempt 1 started.

- 2026-12-17T04:32:50.967860+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm_attempt001: 5 files.

- 2026-12-17T04:32:51.024430+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm_attempt002 attempt 1 started.

- 2026-12-17T04:33:00.630414+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm_attempt002: 6 files.

- 2026-12-17T04:33:00.691949+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm_attempt003 attempt 1 started.

- 2026-12-17T04:33:11.305925+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm_attempt003: 6 files.

- 2026-12-17T04:33:11.372135+00:00 — P6 upload cpu_T4D_checkpoint_roundtrip_attempt001 attempt 1 started.

- 2026-12-17T04:33:21.379504+00:00 — P6 uploaded and remotely verified cpu_T4D_checkpoint_roundtrip_attempt001: 3 files.

- 2026-12-17T04:33:21.442882+00:00 — P6 upload cpu_T4D_parent_diagnosis_attempt001 attempt 1 started.

- 2026-12-17T04:33:31.504966+00:00 — P6 uploaded and remotely verified cpu_T4D_parent_diagnosis_attempt001: 5 files.

- 2026-12-17T04:33:31.568167+00:00 — P6 upload cpu_T4D_refinement_execution_attempt001 attempt 1 started.

- 2026-12-17T04:33:42.933000+00:00 — P6 uploaded and remotely verified cpu_T4D_refinement_execution_attempt001: 4 files.

- 2026-12-17T04:34:52.754917+00:00 — Recorded v23 analysis and current generation status in project indexes. Parent FP52.75%/Q40.55% diagnosis rejects a stage-B-only failure; registered clean refinement and matched low-LR partial/full quantization comparison, GPU runs pending capacity. Recovery confirmed by remote verification of both previously incompatible CPU diagnostics. VALID141/Drive141; TQ23/48, active TQ7/NP1/QT0. Existing training preserved; no detector execution or final-method change.

- 2026-12-17T05:00:53.407138+00:00 — P6 upload P6-NP-blend-c10-vgg-s001 attempt 1 started.

- 2026-12-17T05:00:56.297462+00:00 — TRAIN finished P6-NP-blend-c10-vgg-s001 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T05:01:00.353441+00:00 — Launching SMOKE P6-NP-blend-c10-vgg-s002 attempt=1 GPU=2.

- 2026-12-17T05:01:15.209442+00:00 — P6 uploaded and remotely verified P6-NP-blend-c10-vgg-s001: 14 files.

- 2026-12-17T05:01:39.690701+00:00 — SMOKE finished P6-NP-blend-c10-vgg-s002 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T05:01:45.458934+00:00 — P6 upload smoke_P6-NP-blend-c10-vgg-s002_attempt1 attempt 1 started.

- 2026-12-17T05:01:45.529996+00:00 — Launching TRAIN P6-NP-blend-c10-vgg-s002 attempt=1 GPU=2.

- 2026-12-17T05:02:06.348994+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c10-vgg-s002_attempt1: 10 files.

- 2026-12-17T05:26:05.630542+00:00 — Status read-only observation: VALID142 and remotely verified142; NP Blend/Ma CIFAR10 VGG s001 completed and second NP Blend/Tian running. Active Tiny7/NP1, QT0. Latest-five-epoch ETA recorded; Tian improvement GPU pending, first admission around Dec18 morning under current cap. Remaining396 worker-hours implies49.5h at8 workers, not completion of138 pending main slots. Snapshot status_reports/20261217_0525.json; no runtime or recipe changes.

- 2026-12-17T06:54:13.873753+00:00 — TRAIN finished P6-NP-blend-c10-vgg-s002 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T06:54:17.239513+00:00 — P6 upload P6-NP-blend-c10-vgg-s002 attempt 1 started.

- 2026-12-17T06:54:19.488547+00:00 — Launching TRAIN P6-NP-blend-c10-vgg-s003 attempt=1 GPU=2.

- 2026-12-17T06:54:38.290262+00:00 — P6 uploaded and remotely verified P6-NP-blend-c10-vgg-s002: 14 files.

- 2026-12-17T07:49:24.916309+00:00 — TRAIN finished P6-NP-blend-c10-vgg-s003 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T07:49:28.898440+00:00 — P6 upload P6-NP-blend-c10-vgg-s003 attempt 1 started.

- 2026-12-17T07:49:30.247888+00:00 — Launching TRAIN P6-NP-blend-c10-vgg-s004 attempt=1 GPU=2.

- 2026-12-17T07:49:48.940185+00:00 — P6 uploaded and remotely verified P6-NP-blend-c10-vgg-s003: 14 files.

- 2026-12-17T09:41:55.760576+00:00 — TRAIN finished P6-NP-blend-c10-vgg-s004 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T09:41:59.283760+00:00 — Launching TRAIN P6-NP-blend-c10-vgg-s005 attempt=1 GPU=2.

- 2026-12-17T09:42:00.761483+00:00 — P6 upload P6-NP-blend-c10-vgg-s004 attempt 1 started.

- 2026-12-17T09:42:21.355843+00:00 — P6 uploaded and remotely verified P6-NP-blend-c10-vgg-s004: 14 files.

- 2026-12-17T10:38:12.450487+00:00 — P6 upload P6-NP-blend-c10-vgg-s005 attempt 1 started.

- 2026-12-17T10:38:17.873232+00:00 — TRAIN finished P6-NP-blend-c10-vgg-s005 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T10:38:18.479142+00:00 — P6-NPX-blend-c10-vgg-s058 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-17T10:38:21.722055+00:00 — Launching SMOKE P6-NP-wanet-c10-vgg-s006 attempt=1 GPU=2.

- 2026-12-17T10:38:34.049279+00:00 — P6 uploaded and remotely verified P6-NP-blend-c10-vgg-s005: 14 files.

- 2026-12-17T10:39:01.025217+00:00 — SMOKE finished P6-NP-wanet-c10-vgg-s006 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T10:39:04.325869+00:00 — P6 upload P6-NPX-blend-c10-vgg-s058 attempt 1 started.

- 2026-12-17T10:39:05.801964+00:00 — Launching TRAIN P6-NP-wanet-c10-vgg-s006 attempt=1 GPU=2.

- 2026-12-17T10:39:12.833737+00:00 — P6 uploaded and remotely verified P6-NPX-blend-c10-vgg-s058: 5 files.

- 2026-12-17T10:39:12.902422+00:00 — P6 upload smoke_P6-NP-wanet-c10-vgg-s006_attempt1 attempt 1 started.

- 2026-12-17T10:39:28.342643+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c10-vgg-s006_attempt1: 10 files.

- 2026-12-17T11:50:50.611555+00:00 — TRAIN finished P6-NP-wanet-c10-vgg-s006 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T11:50:51.206948+00:00 — P6-NPX-wanet-c10-vgg-s049 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-17T11:50:54.656446+00:00 — Launching SMOKE P6-NP-sig-c10-vgg-s007 attempt=1 GPU=2.

- 2026-12-17T11:50:55.468569+00:00 — P6 upload P6-NP-wanet-c10-vgg-s006 attempt 1 started.

- 2026-12-17T11:51:16.765070+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c10-vgg-s006: 14 files.

- 2026-12-17T11:51:16.826832+00:00 — P6 upload P6-NPX-wanet-c10-vgg-s049 attempt 1 started.

- 2026-12-17T11:51:25.089923+00:00 — P6 uploaded and remotely verified P6-NPX-wanet-c10-vgg-s049: 5 files.

- 2026-12-17T11:51:34.118021+00:00 — SMOKE finished P6-NP-sig-c10-vgg-s007 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T11:51:38.265289+00:00 — Launching TRAIN P6-NP-sig-c10-vgg-s007 attempt=1 GPU=2.

- 2026-12-17T11:51:55.337047+00:00 — P6 upload smoke_P6-NP-sig-c10-vgg-s007_attempt1 attempt 1 started.

- 2026-12-17T11:52:09.601049+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c10-vgg-s007_attempt1: 10 files.

- 2026-12-17T12:48:00.661695+00:00 — P6 upload P6-NP-sig-c10-vgg-s007 attempt 1 started.

- 2026-12-17T12:48:15.791926+00:00 — TRAIN finished P6-NP-sig-c10-vgg-s007 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T12:48:19.453812+00:00 — P6 uploaded and remotely verified P6-NP-sig-c10-vgg-s007: 14 files.

- 2026-12-17T12:48:21.278417+00:00 — Launching SMOKE P6-NP-sig-c10-vgg-s008 attempt=1 GPU=2.

- 2026-12-17T12:49:00.656900+00:00 — SMOKE finished P6-NP-sig-c10-vgg-s008 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T12:49:06.794344+00:00 — Launching TRAIN P6-NP-sig-c10-vgg-s008 attempt=1 GPU=2.

- 2026-12-17T12:49:19.900919+00:00 — P6 upload smoke_P6-NP-sig-c10-vgg-s008_attempt1 attempt 1 started.

- 2026-12-17T12:49:35.123944+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c10-vgg-s008_attempt1: 10 files.

- 2026-12-17T14:31:01.773447+00:00 — Read-only progress observation: VALID148/Drive148, NP7/49 with six additional successes since last report (Blend5/WaNet1/SIG1 total). Existing Tiny Tian4 completed50/50 and is in final validation, not yet a final outcome; first QT admission expected after exit. All8 workers/controllers live, TQ7/NP1/QT0; improved Tian GPU pending, remaining323 worker-hours. Snapshot status_reports/20261217_1431.json; no training or scheduling changes.

- 2026-12-17T14:36:56.649335+00:00 — TRAIN finished P6-TQ-tiny-tian4-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-17T14:36:57.477886+00:00 — Launching TRAIN P6-QT-c100-quanti-s4 attempt=1 GPU=0.

- 2026-12-17T14:41:17.726396+00:00 — P6 upload P6-NP-sig-c10-vgg-s008 attempt 1 started.

- 2026-12-17T14:41:20.962000+00:00 — TRAIN finished P6-NP-sig-c10-vgg-s008 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T14:41:26.586241+00:00 — Launching TRAIN P6-NP-sig-c10-vgg-s009 attempt=1 GPU=2.

- 2026-12-17T14:41:38.230085+00:00 — P6 uploaded and remotely verified P6-NP-sig-c10-vgg-s008: 14 files.

- 2026-12-17T15:36:27.126787+00:00 — TRAIN finished P6-NP-sig-c10-vgg-s009 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T15:36:29.217563+00:00 — P6 upload P6-NP-sig-c10-vgg-s009 attempt 1 started.

- 2026-12-17T15:36:31.486111+00:00 — Launching TRAIN P6-NP-sig-c10-vgg-s010 attempt=1 GPU=2.

- 2026-12-17T15:36:49.758853+00:00 — P6 uploaded and remotely verified P6-NP-sig-c10-vgg-s009: 14 files.

- 2026-12-17T16:13:33.966136+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T16:13:37.468174+00:00 — Launching TRAIN P6-NP-sig-c10-vgg-s011 attempt=1 GPU=2.

- 2026-12-17T17:02:52.738763+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T17:02:58.409675+00:00 — Launching TRAIN P6-QT-c100-quanti4-s1 attempt=1 GPU=3.

- 2026-12-17T17:12:49.664370+00:00 — TRAIN finished P6-NP-sig-c10-vgg-s011 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T17:12:53.544225+00:00 — Launching SMOKE P6-NP-blend-c100-r18-s012 attempt=1 GPU=2.

- 2026-12-17T17:12:56.494798+00:00 — P6 upload P6-NP-sig-c10-vgg-s011 attempt 1 started.

- 2026-12-17T17:13:16.992842+00:00 — P6 uploaded and remotely verified P6-NP-sig-c10-vgg-s011: 14 files.

- 2026-12-17T17:13:47.254285+00:00 — P6 upload smoke_P6-NP-blend-c100-r18-s012_attempt1 attempt 1 started.

- 2026-12-17T17:13:51.514176+00:00 — SMOKE finished P6-NP-blend-c100-r18-s012 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T17:13:55.824492+00:00 — Launching TRAIN P6-NP-blend-c100-r18-s012 attempt=1 GPU=2.

- 2026-12-17T17:14:04.195043+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c100-r18-s012_attempt1: 10 files.

- 2026-12-17T17:24:05.377431+00:00 — TRAIN finished P6-NP-sig-c10-vgg-s010 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T17:24:05.979241+00:00 — P6-NPX-sig-c10-vgg-s059 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-17T17:24:08.602268+00:00 — P6 upload P6-NP-sig-c10-vgg-s010 attempt 1 started.

- 2026-12-17T17:24:09.167139+00:00 — Launching SMOKE P6-NP-blend-c100-r18-s013 attempt=1 GPU=2.

- 2026-12-17T17:24:28.601106+00:00 — P6 uploaded and remotely verified P6-NP-sig-c10-vgg-s010: 14 files.

- 2026-12-17T17:24:28.669953+00:00 — P6 upload P6-NPX-sig-c10-vgg-s059 attempt 1 started.

- 2026-12-17T17:24:37.535302+00:00 — P6 uploaded and remotely verified P6-NPX-sig-c10-vgg-s059: 5 files.

- 2026-12-17T17:25:07.269036+00:00 — SMOKE finished P6-NP-blend-c100-r18-s013 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T17:25:07.811457+00:00 — P6 upload smoke_P6-NP-blend-c100-r18-s013_attempt1 attempt 1 started.

- 2026-12-17T17:25:11.270214+00:00 — Launching TRAIN P6-NP-blend-c100-r18-s013 attempt=1 GPU=2.

- 2026-12-17T17:25:21.989707+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c100-r18-s013_attempt1: 10 files.

- 2026-12-17T17:49:31.714345+00:00 — P6 upload P6-RTQ4-tiny-quanti4-s1 attempt 1 started.

- 2026-12-17T17:49:41.902972+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-17T17:49:45.267741+00:00 — Launching TRAIN P6-NP-blend-c100-r18-s014 attempt=1 GPU=1.

- 2026-12-17T17:52:38.430765+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti4-s1: 508 files.

- 2026-12-17T18:51:31.667494+00:00 — P6 upload P6-NP-blend-c100-r18-s013 attempt 1 started.

- 2026-12-17T18:51:42.040972+00:00 — TRAIN finished P6-NP-blend-c100-r18-s013 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T18:51:46.989285+00:00 — Launching SMOKE P6-NP-wanet-c100-r18-s015 attempt=1 GPU=2.

- 2026-12-17T18:51:50.107755+00:00 — P6 uploaded and remotely verified P6-NP-blend-c100-r18-s013: 14 files.

- 2026-12-17T18:52:50.559716+00:00 — P6 upload smoke_P6-NP-wanet-c100-r18-s015_attempt1 attempt 1 started.

- 2026-12-17T18:52:54.167930+00:00 — SMOKE finished P6-NP-wanet-c100-r18-s015 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T18:52:57.587642+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s015 attempt=1 GPU=2.

- 2026-12-17T18:53:04.795733+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-r18-s015_attempt1: 10 files.

- 2026-12-17T19:48:25.900399+00:00 — TRAIN finished P6-NP-blend-c100-r18-s012 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T19:48:26.696125+00:00 — P6 upload P6-NP-blend-c100-r18-s012 attempt 1 started.

- 2026-12-17T19:48:29.861066+00:00 — Launching SMOKE P6-NP-wanet-c100-r18-s016 attempt=1 GPU=2.

- 2026-12-17T19:48:43.784810+00:00 — P6 uploaded and remotely verified P6-NP-blend-c100-r18-s012: 14 files.

- 2026-12-17T19:49:37.411416+00:00 — SMOKE finished P6-NP-wanet-c100-r18-s016 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T19:49:41.016703+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s016 attempt=1 GPU=2.

- 2026-12-17T19:49:44.260126+00:00 — P6 upload smoke_P6-NP-wanet-c100-r18-s016_attempt1 attempt 1 started.

- 2026-12-17T19:49:59.184615+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-r18-s016_attempt1: 10 files.

- 2026-12-17T20:14:34.605839+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s015 attempt=1: INVALID; smoke_pass=False.

- 2026-12-17T20:14:38.562369+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s015 attempt=2 GPU=2.

- 2026-12-17T20:32:45.294892+00:00 — TRAIN finished P6-NP-blend-c100-r18-s014 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T20:32:45.950463+00:00 — P6 upload P6-NP-blend-c100-r18-s014 attempt 1 started.

- 2026-12-17T20:32:47.311739+00:00 — Launching SMOKE P6-NP-sig-c100-r18-s017 attempt=1 GPU=1.

- 2026-12-17T20:33:03.584757+00:00 — P6 uploaded and remotely verified P6-NP-blend-c100-r18-s014: 14 files.

- 2026-12-17T20:33:52.794477+00:00 — SMOKE finished P6-NP-sig-c100-r18-s017 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T20:33:55.779969+00:00 — Launching TRAIN P6-NP-sig-c100-r18-s017 attempt=1 GPU=1.

- 2026-12-17T20:34:04.047561+00:00 — P6 upload smoke_P6-NP-sig-c100-r18-s017_attempt1 attempt 1 started.

- 2026-12-17T20:34:20.575714+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c100-r18-s017_attempt1: 10 files.

- 2026-12-17T21:38:37.334882+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s015 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T21:38:37.875604+00:00 — Recipe review hold for cifar100/resnet18/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-17T21:38:41.006108+00:00 — Launching SMOKE P6-NP-sig-c100-r18-s018 attempt=1 GPU=2.

- 2026-12-17T21:39:45.788482+00:00 — P6 upload smoke_P6-NP-sig-c100-r18-s018_attempt1 attempt 1 started.

- 2026-12-17T21:39:49.175790+00:00 — SMOKE finished P6-NP-sig-c100-r18-s018 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T21:39:53.879239+00:00 — Launching TRAIN P6-NP-sig-c100-r18-s018 attempt=1 GPU=2.

- 2026-12-17T21:40:01.772905+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c100-r18-s018_attempt1: 10 files.

- 2026-12-17T21:45:58.385446+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s016 attempt=1: INVALID; smoke_pass=False.

- 2026-12-17T21:46:02.512016+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s016 attempt=2 GPU=2.

- 2026-12-17T21:54:07.731105+00:00 — P6 upload P6-NP-sig-c100-r18-s017 attempt 1 started.

- 2026-12-17T21:54:16.294988+00:00 — TRAIN finished P6-NP-sig-c100-r18-s017 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T21:54:19.413522+00:00 — Launching TRAIN P6-NP-sig-c100-r18-s019 attempt=1 GPU=1.

- 2026-12-17T21:54:25.467131+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-r18-s017: 14 files.

- 2026-12-17T22:07:06.192755+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s3 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T22:07:08.955709+00:00 — Launching TRAIN P6-QT-c100-quanti4-s2 attempt=1 GPU=1.

- 2026-12-17T22:14:37.093712+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s3 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T22:14:38.876278+00:00 — Launching SMOKE P6-T4D-tiny-tian4-lr attempt=1 GPU=0.

- 2026-12-17T22:14:49.243037+00:00 — SMOKE finished P6-T4D-tiny-tian4-lr attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-17T22:14:49.873074+00:00 — P6-T4D-tiny-tian4-lr SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-17T22:14:50.397602+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s2 attempt=3 GPU=0.

- 2026-12-17T22:15:03.595990+00:00 — P6 upload P6-T4D-tiny-tian4-lr attempt 1 started.

- 2026-12-17T22:15:12.957866+00:00 — P6 uploaded and remotely verified P6-T4D-tiny-tian4-lr: 5 files.

- 2026-12-17T22:15:13.030777+00:00 — P6 upload smoke_P6-T4D-tiny-tian4-lr_attempt1 attempt 1 started.

- 2026-12-17T22:15:25.251910+00:00 — P6 uploaded and remotely verified smoke_P6-T4D-tiny-tian4-lr_attempt1: 5 files.

- 2026-12-17T22:59:01.443714+00:00 — TRAIN finished P6-NP-sig-c100-r18-s019 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T22:59:03.820037+00:00 — Launching SMOKE P6-NP-blend-c100-vgg-s022 attempt=1 GPU=1.

- 2026-12-17T22:59:12.788317+00:00 — P6 upload P6-NP-sig-c100-r18-s019 attempt 1 started.

- 2026-12-17T22:59:31.377939+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-r18-s019: 14 files.

- 2026-12-17T22:59:51.097685+00:00 — SMOKE finished P6-NP-blend-c100-vgg-s022 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T22:59:53.133955+00:00 — Launching TRAIN P6-NP-blend-c100-vgg-s022 attempt=1 GPU=1.

- 2026-12-17T23:00:01.647149+00:00 — P6 upload smoke_P6-NP-blend-c100-vgg-s022_attempt1 attempt 1 started.

- 2026-12-17T23:00:17.481784+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c100-vgg-s022_attempt1: 10 files.

- 2026-12-17T23:03:40.665901+00:00 — TRAIN finished P6-QT-c100-quanti-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T23:03:43.392417+00:00 — Launching TRAIN P6-QT-c100-quanti4-s3 attempt=1 GPU=0.

- 2026-12-17T23:03:49.328467+00:00 — P6 upload P6-QT-c100-quanti-s4 attempt 1 started.

- 2026-12-17T23:05:37.976072+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-s4: 266 files.

- 2026-12-17T23:47:49.650208+00:00 — TRAIN finished P6-TQ-tiny-quest4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-17T23:47:52.208523+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s2 attempt=3 GPU=3.

- 2026-12-17T23:47:55.168248+00:00 — P6 upload P6-TQ-tiny-quest4-s3 attempt 1 started.

- 2026-12-17T23:48:50.983532+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest4-s3: 121 files.

- 2026-12-17T23:53:53.657225+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s016 attempt=2: INVALID; smoke_pass=False.

- 2026-12-17T23:53:54.214594+00:00 — Recipe review hold for cifar100/resnet18/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-17T23:53:56.358444+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s023 attempt=1 GPU=2.

- 2026-12-17T23:54:32.972195+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s023 attempt=1: INVALID; smoke_pass=True.

- 2026-12-17T23:54:35.947125+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s023 attempt=1 GPU=2.

- 2026-12-17T23:54:53.475434+00:00 — P6 upload smoke_P6-NP-wanet-c100-vgg-s023_attempt1 attempt 1 started.

- 2026-12-17T23:55:08.748618+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-vgg-s023_attempt1: 10 files.

- 2026-12-18T00:23:10.488275+00:00 — TRAIN finished P6-NP-sig-c100-r18-s018 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T00:23:12.418447+00:00 — Launching TRAIN P6-NP-sig-c100-r18-s020 attempt=1 GPU=2.

- 2026-12-18T00:23:20.163294+00:00 — P6 upload P6-NP-sig-c100-r18-s018 attempt 1 started.

- 2026-12-18T00:23:39.803704+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-r18-s018: 14 files.

- 2026-12-18T00:29:20.261290+00:00 — TRAIN finished P6-NP-blend-c100-vgg-s022 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T00:29:22.723693+00:00 — Launching TRAIN P6-NP-sig-c100-r18-s021 attempt=1 GPU=1.

- 2026-12-18T00:52:57.684521+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s023 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T00:52:59.380773+00:00 — Launching TRAIN P6-NP-blend-c100-vgg-s022 attempt=2 GPU=2.

- 2026-12-18T01:20:55.126490+00:00 — TRAIN finished P6-QT-c100-quanti4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T01:20:58.652550+00:00 — Launching TRAIN P6-RQT-c100-quest8-s3 attempt=3 GPU=3.

- 2026-12-18T01:21:02.895244+00:00 — P6 upload P6-QT-c100-quanti4-s1 attempt 1 started.

- 2026-12-18T01:22:53.543007+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-s1: 266 files.

- 2026-12-18T01:27:51.529869+00:00 — Observed Tian v23 GPU smoke failure before training: default torch.random.fork_rng initialized CUDA, violating CPU-only operation-check assertion. Preregistered CPU RNG-only launcher fix and one lineage-preserving recovery slot, old raw records/payload retained. New admissions briefly held; all running workers preserved.

- 2026-12-18T01:29:00.804863+00:00 — Prepared v24 CPU RNG-only launcher recovery. Original583 slots and source trees unchanged; one replacement partial Tian development slot retains exact parent/seed/target/recipe. Failed pre-training smoke and remote payload remain immutable; new source-matched smoke required. Existing workers, allocation and budget preserved.

- 2026-12-18T01:29:05.408473+00:00 — Tian improvement CPU qualification started P6-T4D-tiny-tian4-full-lr attempt004.

- 2026-12-18T01:29:12.539830+00:00 — Tian improvement CPU PASS P6-T4D-tiny-tian4-full-lr: .

- 2026-12-18T01:29:12.540889+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm attempt004.

- 2026-12-18T01:29:19.872176+00:00 — Tian improvement CPU PASS P6-T4I-tiny-tian4-confirm: .

- 2026-12-18T01:29:19.873734+00:00 — Tian improvement CPU qualification started P6-T4R-tiny-tian4-lr-r1 attempt001.

- 2026-12-18T01:29:26.285024+00:00 — P6 upload cpu_P6-T4D-tiny-tian4-full-lr_attempt004 attempt 1 started.

- 2026-12-18T01:29:26.852992+00:00 — Tian improvement CPU PASS P6-T4R-tiny-tian4-lr-r1: .

- 2026-12-18T01:29:26.979027+00:00 — v24 CPU qualification passed: 3 actual trainer dispatches, matched parent/seed/target, finite forward/backward, FP eval parity, all21 full-path activation observers and exact per-layer weight quantizers. Fresh-Q versus trained-Q equality is not asserted. GPU smoke still mandatory.

- 2026-12-18T01:29:38.854528+00:00 — P6 uploaded and remotely verified cpu_P6-T4D-tiny-tian4-full-lr_attempt004: 6 files.

- 2026-12-18T01:29:38.923697+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm_attempt004 attempt 1 started.

- 2026-12-18T01:29:41.929453+00:00 — P6 upload registration_plan_v24 attempt 1 started.

- 2026-12-18T01:29:50.941001+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm_attempt004: 6 files.

- 2026-12-18T01:31:14.945118+00:00 — TRAIN finished P6-NP-sig-c100-r18-s021 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T01:31:24.099473+00:00 — P6 uploaded and remotely verified registration_plan_v24: 231 files.

- 2026-12-18T01:32:07.075358+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-18T01:33:07.279972+00:00 — P6 supervisor started PID=3825739; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-18T01:33:17.201919+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-18T01:33:20.491674+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s023 attempt=2 GPU=1.

- 2026-12-18T01:33:21.064805+00:00 — v24 runtime recovery active after231-file remote verification and80 regression checks/3 real CPU routes. CPU-only RNG guard fixed; unchanged Tian recipe has one replacement pre-training smoke route. Existing training preserved, watch/uploader retained, supervisor reloaded. TQ2/NP3/QT3 and all budgets unchanged; GPU smoke and improved full training remain pending capacity.

- 2026-12-18T01:34:17.857762+00:00 — P6 upload P6-NP-sig-c100-r18-s021 attempt 1 started.

- 2026-12-18T01:34:37.245368+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-r18-s021: 14 files.

- 2026-12-18T01:34:37.328370+00:00 — P6 upload cpu_P6-T4R-tiny-tian4-lr-r1_attempt001 attempt 1 started.

- 2026-12-18T01:34:47.642307+00:00 — P6 uploaded and remotely verified cpu_P6-T4R-tiny-tian4-lr-r1_attempt001: 6 files.

- 2026-12-18T01:35:18.339447+00:00 — Final v24 recovery/status verification: VALID163/Drive163, NP18/49, TQ25/48, QT14/81; actual Tiny2/NP3/QT3. Supervisor3825739 and uploader3826436 healthy; latest successful NP SIG s021 delivered after restart. Clarification to activation entry: watch PID retained, uploader PID replaced after STOP_UPLOAD exit, no training worker interrupted. Improved Tian GPU smoke/full training still pending; previous morning-start ETA no longer applicable. Snapshot status_reports/20261218_0135.json.

- 2026-12-18T01:40:57.328034+00:00 — User authorized QT handoff to main2080 and Tian priority replacing exactly two early Tiny QuANTI retries. Preregistered identity-checked interruption, preservation of6 other workers, QT ownership/attempt ledger and actual Tian GPU qualification. New admissions held for cutover; running jobs still preserved at this point.

- 2026-12-18T01:44:19.553371+00:00 — Prepared v25 QT ownership handoff:63 pending main slots and28 conditional spares to receiver,3 live QT attempts drain on A5000,14 prior successes and1 exhausted main slot retained. Same584 slot definitions/sources/budgets. Tian comparisons get the2 authorized interrupted Tiny positions; other new Tiny work waits for comparison completion.85 queue/runtime tests and source-bundle checksum roundtrip passed.

- 2026-12-18T01:45:55.444790+00:00 — Prepared receiver execution instructions and research-only2.1MB source/attempt-metadata bundle. Handoff ledger separates63 pending,28 conditional spares,3 draining,14 successes and1 exhausted slot; prior attempts/holds and separate receiver Drive prefix documented. Receiver training has not been launched from A5000.

- 2026-12-18T01:46:25.813228+00:00 — P6 upload registration_plan_v25 attempt 1 started.

- 2026-12-18T01:48:03.368076+00:00 — P6 uploaded and remotely verified registration_plan_v25: 238 files.

- 2026-12-18T01:48:15.059626+00:00 — User-priority stop requested for P6-RTQ4-tiny-quanti-s2 attempt3 PID=3729448; all raw partial records retained, no parent checkpoint yet.

- 2026-12-18T01:48:15.060373+00:00 — User-priority stop requested for P6-RTQ4-tiny-quanti4-s2 attempt3 PID=3772536; all raw partial records retained, no parent checkpoint yet.

- 2026-12-18T01:48:16.196321+00:00 — Applied v25 user priority: exactly2 Tiny retry process groups interrupted, other workers preserved. 91 pending/conditional QT sender slots marked transferred,3 active QT attempts retained to finish and upload. Legacy BUDGET_STOPPED cancellation labels mean USER_PRIORITY_SWITCH here, not budget exhaustion.

- 2026-12-18T01:48:21.591619+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s2 attempt=3: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-18T01:48:21.593606+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s2 attempt=3: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-18T01:48:48.148395+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-18T01:48:48.206464+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-18T01:49:48.408149+00:00 — P6 supervisor started PID=3834677; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-18T01:49:51.648723+00:00 — P6 upload P6-QTX-c100-ma8-s1 attempt 1 started.

- 2026-12-18T01:49:59.579975+00:00 — Launching SMOKE P6-T4R-tiny-tian4-lr-r1 attempt=1 GPU=0.

- 2026-12-18T01:49:59.730150+00:00 — Launching SMOKE P6-T4D-tiny-tian4-full-lr attempt=1 GPU=3.

- 2026-12-18T01:50:00.884107+00:00 — v25 active after238-file remote verification. Exactly2 user-selected Tiny retries stopped with raw records preserved;6 other workers preserved.91 pending/conditional QT sender entries transferred;3 live QT attempts drain without duplicate receiver starts. Tian GPU smoke admitted to the released Tiny positions; NP stays on A5000. Source recipes, validation criteria and budgets unchanged.

- 2026-12-18T01:50:01.867197+00:00 — P6 uploaded and remotely verified P6-QTX-c100-ma8-s1: 5 files.

- 2026-12-18T01:50:01.926172+00:00 — P6 upload P6-QTX-c100-ma4-s1 attempt 1 started.

- 2026-12-18T01:50:10.839189+00:00 — P6 uploaded and remotely verified P6-QTX-c100-ma4-s1: 5 files.

- 2026-12-18T01:50:11.004122+00:00 — P6 upload P6-QT-c100-tian4-s1 attempt 1 started.

- 2026-12-18T01:50:35.404069+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s1: 26 files.

- 2026-12-18T01:50:35.536222+00:00 — P6 upload P6-QT-c100-tian4-s2 attempt 1 started.

- 2026-12-18T01:50:54.518844+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s2: 16 files.

- 2026-12-18T01:50:54.644871+00:00 — P6 upload P6-QT-c100-tian4-s3 attempt 1 started.

- 2026-12-18T01:51:12.879348+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s3: 16 files.

- 2026-12-18T01:51:12.943765+00:00 — P6 upload P6-QT-c100-tian4-s4 attempt 1 started.

- 2026-12-18T01:51:22.110998+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s4: 5 files.

- 2026-12-18T01:51:52.328625+00:00 — P6 upload P6-QT-c100-tian4-s5 attempt 1 started.

- 2026-12-18T01:52:00.794306+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s5: 5 files.

- 2026-12-18T01:52:00.856681+00:00 — P6 upload P6-QT-c100-tian4-s6 attempt 1 started.

- 2026-12-18T01:52:10.528239+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s6: 5 files.

- 2026-12-18T01:52:10.588317+00:00 — P6 upload P6-QTX-c100-tian4-s1 attempt 1 started.

- 2026-12-18T01:52:20.452629+00:00 — P6 uploaded and remotely verified P6-QTX-c100-tian4-s1: 5 files.

- 2026-12-18T01:52:20.519748+00:00 — P6 upload P6-QTX-c100-quanti-s1 attempt 1 started.

- 2026-12-18T01:52:29.235281+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quanti-s1: 5 files.

- 2026-12-18T01:52:29.292375+00:00 — P6 upload P6-QT-c100-quanti4-s4 attempt 1 started.

- 2026-12-18T01:52:38.155401+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-s4: 5 files.

- 2026-12-18T01:52:38.220209+00:00 — P6 upload P6-QTX-c100-quanti4-s1 attempt 1 started.

- 2026-12-18T01:52:47.690994+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quanti4-s1: 5 files.

- 2026-12-18T01:53:17.994401+00:00 — P6 upload P6-QT-c100-tian8-vgg-s1 attempt 1 started.

- 2026-12-18T01:53:37.527292+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian8-vgg-s1: 15 files.

- 2026-12-18T01:53:37.591724+00:00 — P6 upload P6-QTX-c100-tian8-vgg-s1 attempt 1 started.

- 2026-12-18T01:53:46.708284+00:00 — P6 uploaded and remotely verified P6-QTX-c100-tian8-vgg-s1: 5 files.

- 2026-12-18T01:53:46.777677+00:00 — P6 upload P6-QT-c100-tian4-vgg-s1 attempt 1 started.

- 2026-12-18T01:53:57.492449+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-vgg-s1: 5 files.

- 2026-12-18T01:53:57.549170+00:00 — P6 upload P6-QT-c100-tian4-vgg-s2 attempt 1 started.

- 2026-12-18T01:54:05.963089+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-vgg-s2: 5 files.

- 2026-12-18T01:54:06.027843+00:00 — P6 upload P6-QTX-c100-tian4-vgg-s1 attempt 1 started.

- 2026-12-18T01:54:14.693851+00:00 — P6 uploaded and remotely verified P6-QTX-c100-tian4-vgg-s1: 5 files.

- 2026-12-18T01:54:14.758036+00:00 — P6 upload P6-QT-c100-quanti-vgg-s1 attempt 1 started.

- 2026-12-18T01:54:21.590514+00:00 — SMOKE finished P6-T4D-tiny-tian4-full-lr attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T01:54:22.223295+00:00 — Launching TRAIN P6-T4D-tiny-tian4-full-lr attempt=1 GPU=3.

- 2026-12-18T01:54:23.420932+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s1: 5 files.

- 2026-12-18T01:54:32.568106+00:00 — SMOKE finished P6-T4R-tiny-tian4-lr-r1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T01:54:33.938446+00:00 — Launching TRAIN P6-T4R-tiny-tian4-lr-r1 attempt=1 GPU=0.

- 2026-12-18T01:54:53.653324+00:00 — P6 upload P6-QT-c100-quanti-vgg-s2 attempt 1 started.

- 2026-12-18T01:55:03.772711+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s2: 5 files.

- 2026-12-18T01:55:03.835143+00:00 — P6 upload P6-QT-c100-quanti-vgg-s3 attempt 1 started.

- 2026-12-18T01:55:13.448022+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s3: 5 files.

- 2026-12-18T01:55:13.513903+00:00 — P6 upload P6-QTX-c100-quanti-vgg-s1 attempt 1 started.

- 2026-12-18T01:55:24.485703+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quanti-vgg-s1: 5 files.

- 2026-12-18T01:55:24.555706+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s1 attempt 1 started.

- 2026-12-18T01:55:33.518170+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s1: 5 files.

- 2026-12-18T01:55:33.579292+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s2 attempt 1 started.

- 2026-12-18T01:55:42.237539+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s2: 5 files.

- 2026-12-18T01:55:42.300645+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s3 attempt 1 started.

- 2026-12-18T01:55:51.111172+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s3: 5 files.

- 2026-12-18T01:56:21.336611+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s4 attempt 1 started.

- 2026-12-18T01:56:32.707903+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s4: 5 files.

- 2026-12-18T01:56:32.774536+00:00 — P6 upload P6-QTX-c100-quanti4-vgg-s1 attempt 1 started.

- 2026-12-18T01:56:39.569751+00:00 — Verified v25 cutover: both Tian GPU smokes passed (267.6/260.3 s, export logit difference0, matched refined parent state); full training started partial PID3839499 GPU0 at01:54:34Z and full PID3839301 GPU3 at01:54:22Z. All6 preserved workers live with original START hashes; no new transferred QT admissions. VALID163/Drive163; main2080 handoff63 pending+28 conditional,3 sender jobs drain. Receiver training not launched here. Updated shared handoff/status documents. Verification snapshot v2 corrects only registration receipt field naming to238 files; original snapshot retained.

- 2026-12-18T01:56:41.533688+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quanti4-vgg-s1: 5 files.

- 2026-12-18T01:56:41.605934+00:00 — P6 upload P6-QT-c100-quest4-vgg-s1 attempt 1 started.

- 2026-12-18T01:56:50.372489+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest4-vgg-s1: 5 files.

- 2026-12-18T01:56:50.437812+00:00 — P6 upload P6-QTX-c100-quest4-vgg-s1 attempt 1 started.

- 2026-12-18T01:57:00.905162+00:00 — P6 uploaded and remotely verified P6-QTX-c100-quest4-vgg-s1: 5 files.

- 2026-12-18T01:57:00.972402+00:00 — P6 upload P6-QT-gtsrb-ma4-s1 attempt 1 started.

- 2026-12-18T01:57:12.891200+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-ma4-s1: 5 files.

- 2026-12-18T01:57:12.956349+00:00 — P6 upload P6-QT-gtsrb-ma4-s2 attempt 1 started.

- 2026-12-18T01:57:19.573132+00:00 — Stopped Tian full attempt P6-T4R-tiny-tian4-lr-r1 PID3839499 after detecting full-run engineering mode (1 refinement epoch and skipped FP gate instead of20+gate); no quality conclusion, other6 workers preserved.

- 2026-12-18T01:57:19.573948+00:00 — Stopped Tian full attempt P6-T4D-tiny-tian4-full-lr PID3839301 after detecting full-run engineering mode (1 refinement epoch and skipped FP gate instead of20+gate); no quality conclusion, other6 workers preserved.

- 2026-12-18T01:57:21.014681+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-ma4-s2: 5 files.

- 2026-12-18T01:57:28.098942+00:00 — TRAIN finished P6-T4D-tiny-tian4-full-lr attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-18T01:57:28.100647+00:00 — TRAIN finished P6-T4R-tiny-tian4-lr-r1 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-18T01:58:14.714737+00:00 — Preregistered explicit Tian engineering/full-mode repair after observing full runs incorrectly refine1 epoch and skip the FP gate. New frozen source and lineage-preserving recovery slots required; retain both interrupted results, six unrelated workers and QT ownership transfer. User-authorized error repair; full-run1/20 observation required before reporting recovery.

- 2026-12-18T02:00:29.621765+00:00 — Prepared v26 explicit Tian full/smoke mode recovery, old584 slots/results unchanged and QT handoff retained. Two replacement development arms plus source-updated unstarted independent confirmation preserve parent/seed/target/recipe. Current comparison IDs exclude faulty interrupted refinement records. CPU and GPU checks pending; six other workers retained.

- 2026-12-18T02:00:34.113196+00:00 — Tian improvement CPU qualification started P6-T4R-tiny-tian4-lr-r2 attempt001.

- 2026-12-18T02:00:40.143591+00:00 — Tian improvement CPU FAIL P6-T4R-tiny-tian4-lr-r2: FileExistsError(17, 'File exists').

- 2026-12-18T02:00:40.144855+00:00 — Tian improvement CPU qualification started P6-T4R-tiny-tian4-full-lr-r2 attempt001.

- 2026-12-18T02:00:47.077448+00:00 — Tian improvement CPU FAIL P6-T4R-tiny-tian4-full-lr-r2: FileExistsError(17, 'File exists').

- 2026-12-18T02:00:47.078987+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm-r2 attempt001.

- 2026-12-18T02:00:53.508989+00:00 — Tian improvement CPU FAIL P6-T4I-tiny-tian4-confirm-r2: FileExistsError(17, 'File exists').

- 2026-12-18T02:01:04.370760+00:00 — v26 CPU qualification first pass failed in test harness only: repeated full/smoke dispatcher checks attempted to reuse immutable recipe_spec.json. Added separate per-mode test directories; prior three failed CPU results preserved. No GPU recovery run admitted.

- 2026-12-18T02:01:09.238514+00:00 — Tian improvement CPU qualification started P6-T4R-tiny-tian4-lr-r2 attempt002.

- 2026-12-18T02:01:15.870049+00:00 — Tian improvement CPU PASS P6-T4R-tiny-tian4-lr-r2: .

- 2026-12-18T02:01:15.871542+00:00 — Tian improvement CPU qualification started P6-T4R-tiny-tian4-full-lr-r2 attempt002.

- 2026-12-18T02:01:22.101053+00:00 — Tian improvement CPU PASS P6-T4R-tiny-tian4-full-lr-r2: .

- 2026-12-18T02:01:22.102038+00:00 — Tian improvement CPU qualification started P6-T4I-tiny-tian4-confirm-r2 attempt002.

- 2026-12-18T02:01:27.328082+00:00 — Tian improvement CPU PASS P6-T4I-tiny-tian4-confirm-r2: .

- 2026-12-18T02:01:27.462939+00:00 — v26 CPU qualification passed: 3 actual trainer dispatches, matched parent/seed/target, finite forward/backward, FP eval parity, all21 full-path activation observers and exact per-layer weight quantizers. Fresh-Q versus trained-Q equality is not asserted. GPU smoke still mandatory.

- 2026-12-18T02:01:40.068931+00:00 — v26 passed90 regression checks and three real CPU dispatch checks in both full/smoke modes, including actual dev trainer-to-refinement boundaries: full overrides epochs50 with refinement20 and no engineering bypass. Activating registration pointer under STOP; GPU qualification pending.

- 2026-12-18T02:01:40.295944+00:00 — P6 upload registration_plan_v26 attempt 1 started.

- 2026-12-18T02:03:24.371674+00:00 — P6 uploaded and remotely verified registration_plan_v26: 247 files.

- 2026-12-18T02:03:29.098312+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-18T02:03:29.159983+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-18T02:04:29.358706+00:00 — P6 supervisor started PID=3846530; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-18T02:04:29.502286+00:00 — P6 upload P6-QTX-gtsrb-ma4-s1 attempt 1 started.

- 2026-12-18T02:04:37.812291+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-ma4-s1: 5 files.

- 2026-12-18T02:04:37.876902+00:00 — P6 upload P6-QT-gtsrb-tian4-s1 attempt 1 started.

- 2026-12-18T02:04:40.104481+00:00 — P6-T4I-tiny-tian4-confirm SKIPPED_SUPERSEDED_RUNTIME_RECOVERY; retained as a terminal non-success, no unregistered replacement.

- 2026-12-18T02:04:41.034224+00:00 — Launching SMOKE P6-T4R-tiny-tian4-lr-r2 attempt=1 GPU=0.

- 2026-12-18T02:04:41.193618+00:00 — Launching SMOKE P6-T4R-tiny-tian4-full-lr-r2 attempt=1 GPU=3.

- 2026-12-18T02:04:41.712509+00:00 — Activated v26 after source-matched CPU checks and remote registration. Corrected-mode Tian recovery GPU smokes admitted; all original6 worker START hashes preserved, QT handoff unchanged. Explicit20-epoch full refinement still requires live GPU confirmation.

- 2026-12-18T02:04:46.392206+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-tian4-s1: 5 files.

- 2026-12-18T02:04:46.455247+00:00 — P6 upload P6-QTX-gtsrb-tian4-s1 attempt 1 started.

- 2026-12-18T02:04:56.524594+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-tian4-s1: 5 files.

- 2026-12-18T02:04:56.587293+00:00 — P6 upload P6-QT-gtsrb-quanti-s1 attempt 1 started.

- 2026-12-18T02:05:08.108592+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti-s1: 5 files.

- 2026-12-18T02:05:08.172386+00:00 — P6 upload P6-QT-gtsrb-quanti-s2 attempt 1 started.

- 2026-12-18T02:05:17.085981+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti-s2: 5 files.

- 2026-12-18T02:05:17.156941+00:00 — P6 upload P6-QTX-gtsrb-quanti-s1 attempt 1 started.

- 2026-12-18T02:05:25.622109+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quanti-s1: 5 files.

- 2026-12-18T02:05:55.862284+00:00 — P6 upload P6-QT-gtsrb-quanti4-s1 attempt 1 started.

- 2026-12-18T02:06:05.383546+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s1: 5 files.

- 2026-12-18T02:06:05.448448+00:00 — P6 upload P6-QT-gtsrb-quanti4-s2 attempt 1 started.

- 2026-12-18T02:06:14.810045+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s2: 5 files.

- 2026-12-18T02:06:14.877941+00:00 — P6 upload P6-QT-gtsrb-quanti4-s3 attempt 1 started.

- 2026-12-18T02:06:23.297337+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s3: 5 files.

- 2026-12-18T02:06:23.370197+00:00 — P6 upload P6-QTX-gtsrb-quanti4-s1 attempt 1 started.

- 2026-12-18T02:06:34.144346+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quanti4-s1: 5 files.

- 2026-12-18T02:06:34.213877+00:00 — P6 upload P6-QT-gtsrb-quest8-s1 attempt 1 started.

- 2026-12-18T02:06:42.423845+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-s1: 5 files.

- 2026-12-18T02:06:42.497620+00:00 — P6 upload P6-QT-gtsrb-quest8-s2 attempt 1 started.

- 2026-12-18T02:06:51.612427+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-s2: 5 files.

- 2026-12-18T02:07:21.846061+00:00 — P6 upload P6-QTX-gtsrb-quest8-s1 attempt 1 started.

- 2026-12-18T02:07:30.113367+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quest8-s1: 5 files.

- 2026-12-18T02:07:30.186243+00:00 — P6 upload P6-QT-gtsrb-quest4-s1 attempt 1 started.

- 2026-12-18T02:07:38.497944+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s1: 5 files.

- 2026-12-18T02:07:38.563716+00:00 — P6 upload P6-QT-gtsrb-quest4-s2 attempt 1 started.

- 2026-12-18T02:07:46.578323+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s2: 5 files.

- 2026-12-18T02:07:46.649121+00:00 — P6 upload P6-QT-gtsrb-quest4-s3 attempt 1 started.

- 2026-12-18T02:07:56.215800+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s3: 5 files.

- 2026-12-18T02:07:56.283802+00:00 — P6 upload P6-QTX-gtsrb-quest4-s1 attempt 1 started.

- 2026-12-18T02:08:07.694782+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quest4-s1: 5 files.

- 2026-12-18T02:08:07.753072+00:00 — P6 upload P6-QT-c10-ma8-vgg-s1 attempt 1 started.

- 2026-12-18T02:08:17.016258+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma8-vgg-s1: 5 files.

- 2026-12-18T02:08:47.247646+00:00 — P6 upload P6-QT-c10-ma8-vgg-s2 attempt 1 started.

- 2026-12-18T02:08:56.164405+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma8-vgg-s2: 5 files.

- 2026-12-18T02:08:56.231673+00:00 — P6 upload P6-QTX-c10-ma8-vgg-s1 attempt 1 started.

- 2026-12-18T02:09:06.497777+00:00 — P6 uploaded and remotely verified P6-QTX-c10-ma8-vgg-s1: 5 files.

- 2026-12-18T02:09:06.563435+00:00 — P6 upload P6-QT-c10-ma4-vgg-s1 attempt 1 started.

- 2026-12-18T02:09:10.901131+00:00 — SMOKE finished P6-T4R-tiny-tian4-full-lr-r2 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T02:09:10.902941+00:00 — SMOKE finished P6-T4R-tiny-tian4-lr-r2 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T02:09:11.744092+00:00 — Launching TRAIN P6-T4R-tiny-tian4-lr-r2 attempt=1 GPU=0.

- 2026-12-18T02:09:11.905305+00:00 — Launching TRAIN P6-T4R-tiny-tian4-full-lr-r2 attempt=1 GPU=3.

- 2026-12-18T02:09:15.685773+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma4-vgg-s1: 5 files.

- 2026-12-18T02:09:15.758719+00:00 — P6 upload P6-QTX-c10-ma4-vgg-s1 attempt 1 started.

- 2026-12-18T02:09:27.578963+00:00 — P6 uploaded and remotely verified P6-QTX-c10-ma4-vgg-s1: 5 files.

- 2026-12-18T02:09:27.640191+00:00 — P6 upload P6-QT-c10-quanti-vgg-s1 attempt 1 started.

- 2026-12-18T02:09:35.946822+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s1: 5 files.

- 2026-12-18T02:09:36.016884+00:00 — P6 upload P6-QT-c10-quanti-vgg-s2 attempt 1 started.

- 2026-12-18T02:09:45.736005+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s2: 5 files.

- 2026-12-18T02:10:15.980185+00:00 — P6 upload P6-QT-c10-quanti-vgg-s3 attempt 1 started.

- 2026-12-18T02:10:24.898387+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s3: 5 files.

- 2026-12-18T02:10:24.963335+00:00 — P6 upload P6-QTX-c10-quanti-vgg-s1 attempt 1 started.

- 2026-12-18T02:10:34.375544+00:00 — P6 uploaded and remotely verified P6-QTX-c10-quanti-vgg-s1: 5 files.

- 2026-12-18T02:10:34.444801+00:00 — P6 upload P6-QT-c10-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:10:43.360711+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s1: 5 files.

- 2026-12-18T02:10:43.427559+00:00 — P6 upload P6-QT-c10-quest8-vgg-s2 attempt 1 started.

- 2026-12-18T02:10:54.694470+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s2: 5 files.

- 2026-12-18T02:10:54.763553+00:00 — P6 upload P6-QT-c10-quest8-vgg-s3 attempt 1 started.

- 2026-12-18T02:11:03.776681+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s3: 5 files.

- 2026-12-18T02:11:03.845952+00:00 — P6 upload P6-QT-c10-quest8-vgg-s4 attempt 1 started.

- 2026-12-18T02:11:13.611033+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s4: 5 files.

- 2026-12-18T02:11:13.830667+00:00 — Final handoff verification: explicit-mode Tian recovery GPU smokes passed; both full workers live and actual base-refine1/20 observed with engineering=false,20 refinement/50 attack epochs. Preserved6 original START hashes; no transferred QT duplicate starts. VALID163/Drive163.90 regression checks,3 real CPU routes in both modes,247-file v26 remote registration. QT63 pending+28 conditional handed to2080;3 sender QT jobs drain,NP retained. Main training not started here; final report corrects first interrupted mode-error attempts.

- 2026-12-18T02:11:43.864485+00:00 — P6 upload P6-QT-c10-quest8-vgg-s5 attempt 1 started.

- 2026-12-18T02:11:53.333536+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s5: 5 files.

- 2026-12-18T02:11:53.398748+00:00 — P6 upload P6-QT-c10-quest8-vgg-s6 attempt 1 started.

- 2026-12-18T02:12:02.205185+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s6: 5 files.

- 2026-12-18T02:12:02.276370+00:00 — P6 upload P6-QTX-c10-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:12:11.039410+00:00 — P6 uploaded and remotely verified P6-QTX-c10-quest8-vgg-s1: 5 files.

- 2026-12-18T02:12:11.092558+00:00 — P6 upload P6-QT-gtsrb-tian4-vgg-s1 attempt 1 started.

- 2026-12-18T02:12:20.905527+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-tian4-vgg-s1: 5 files.

- 2026-12-18T02:12:20.964514+00:00 — P6 upload P6-QTX-gtsrb-tian4-vgg-s1 attempt 1 started.

- 2026-12-18T02:12:28.910539+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-tian4-vgg-s1: 5 files.

- 2026-12-18T02:12:28.982700+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s1 attempt 1 started.

- 2026-12-18T02:12:37.237772+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s1: 5 files.

- 2026-12-18T02:13:07.490429+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s2 attempt 1 started.

- 2026-12-18T02:13:17.465087+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s2: 5 files.

- 2026-12-18T02:13:17.531536+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s3 attempt 1 started.

- 2026-12-18T02:13:26.095790+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s3: 5 files.

- 2026-12-18T02:13:26.162502+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s4 attempt 1 started.

- 2026-12-18T02:13:35.678671+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s4: 5 files.

- 2026-12-18T02:13:35.746978+00:00 — P6 upload P6-QTX-gtsrb-quanti4-vgg-s1 attempt 1 started.

- 2026-12-18T02:13:45.064866+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quanti4-vgg-s1: 5 files.

- 2026-12-18T02:13:45.132000+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:13:54.795119+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-vgg-s1: 5 files.

- 2026-12-18T02:13:54.863215+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2 attempt 1 started.

- 2026-12-18T02:14:04.572481+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-vgg-s2: 5 files.

- 2026-12-18T02:14:34.813573+00:00 — P6 upload P6-QTX-gtsrb-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:14:43.680343+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quest8-vgg-s1: 5 files.

- 2026-12-18T02:14:43.746442+00:00 — P6 upload P6-QT-gtsrb-quest4-vgg-s1 attempt 1 started.

- 2026-12-18T02:14:53.263857+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-vgg-s1: 5 files.

- 2026-12-18T02:14:53.333521+00:00 — P6 upload P6-QT-gtsrb-quest4-vgg-s2 attempt 1 started.

- 2026-12-18T02:15:04.410255+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-vgg-s2: 5 files.

- 2026-12-18T02:15:04.474028+00:00 — P6 upload P6-QTX-gtsrb-quest4-vgg-s1 attempt 1 started.

- 2026-12-18T02:15:13.287846+00:00 — P6 uploaded and remotely verified P6-QTX-gtsrb-quest4-vgg-s1: 5 files.

- 2026-12-18T02:15:13.348694+00:00 — P6 upload P6-QT-c10-quanti4-s1 attempt 1 started.

- 2026-12-18T02:15:21.911078+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti4-s1: 5 files.

- 2026-12-18T02:15:21.978898+00:00 — P6 upload P6-QT-c10-quanti4-s2 attempt 1 started.

- 2026-12-18T02:15:30.636939+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti4-s2: 5 files.

- 2026-12-18T02:16:00.891213+00:00 — P6 upload P6-QTX-c10-quanti4-s1 attempt 1 started.

- 2026-12-18T02:16:09.407065+00:00 — P6 uploaded and remotely verified P6-QTX-c10-quanti4-s1: 5 files.

- 2026-12-18T02:16:09.472659+00:00 — P6 upload P6-QT-c10-quest8-s1 attempt 1 started.

- 2026-12-18T02:16:17.888636+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s1: 5 files.

- 2026-12-18T02:16:17.955882+00:00 — P6 upload P6-QT-c10-quest8-s2 attempt 1 started.

- 2026-12-18T02:16:27.470990+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s2: 5 files.

- 2026-12-18T02:16:27.542690+00:00 — P6 upload P6-QT-c10-quest8-s3 attempt 1 started.

- 2026-12-18T02:16:36.357570+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s3: 5 files.

- 2026-12-18T02:16:36.422702+00:00 — P6 upload P6-QT-c10-quest8-s4 attempt 1 started.

- 2026-12-18T02:16:46.795280+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s4: 5 files.

- 2026-12-18T02:16:46.864210+00:00 — P6 upload P6-QTX-c10-quest8-s1 attempt 1 started.

- 2026-12-18T02:16:57.080377+00:00 — P6 uploaded and remotely verified P6-QTX-c10-quest8-s1: 5 files.

- 2026-12-18T02:17:27.319250+00:00 — P6 upload P6-RQT-c100-quest8-s4 attempt 1 started.

- 2026-12-18T02:17:36.591786+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s4: 5 files.

- 2026-12-18T02:17:36.661796+00:00 — P6 upload P6-RQTX-c100-quest8-s1 attempt 1 started.

- 2026-12-18T02:17:48.029276+00:00 — P6 uploaded and remotely verified P6-RQTX-c100-quest8-s1: 5 files.

- 2026-12-18T02:17:48.116356+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:19:26.444831+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s1: 229 files.

- 2026-12-18T02:19:26.533506+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s2 attempt 1 started.

- 2026-12-18T02:21:16.004585+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s2: 264 files.

- 2026-12-18T02:21:16.066340+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s4 attempt 1 started.

- 2026-12-18T02:21:16.066705+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s023 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T02:21:16.383593+00:00 — Recipe review hold for cifar100/vgg16bn/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T02:21:18.233739+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s024 attempt=1 GPU=1.

- 2026-12-18T02:21:24.126226+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s4: 5 files.

- 2026-12-18T02:21:24.190080+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s5 attempt 1 started.

- 2026-12-18T02:21:32.792262+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s5: 5 files.

- 2026-12-18T02:22:02.024874+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s024 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T02:22:02.937261+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s024 attempt=1 GPU=1.

- 2026-12-18T02:22:03.068409+00:00 — P6 upload P6-RQTX-c100-quest8-vgg-s1 attempt 1 started.

- 2026-12-18T02:22:12.972321+00:00 — P6 uploaded and remotely verified P6-RQTX-c100-quest8-vgg-s1: 5 files.

- 2026-12-18T02:22:13.129826+00:00 — P6 upload P6-RTQ4-tiny-quanti-s2 attempt 1 started.

- 2026-12-18T02:25:54.212102+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti-s2: 570 files.

- 2026-12-18T02:25:54.354077+00:00 — P6 upload P6-RTQ4-tiny-quanti4-s2 attempt 1 started.

- 2026-12-18T02:29:40.728343+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti4-s2: 539 files.

- 2026-12-18T02:29:40.794853+00:00 — P6 upload P6-T4D-tiny-tian4-full-lr attempt 1 started.

- 2026-12-18T02:29:56.670152+00:00 — P6 uploaded and remotely verified P6-T4D-tiny-tian4-full-lr: 13 files.

- 2026-12-18T02:29:56.728292+00:00 — P6 upload P6-T4I-tiny-tian4-confirm attempt 1 started.

- 2026-12-18T02:30:06.234540+00:00 — P6 uploaded and remotely verified P6-T4I-tiny-tian4-confirm: 5 files.

- 2026-12-18T02:30:06.303462+00:00 — P6 upload P6-T4R-tiny-tian4-lr-r1 attempt 1 started.

- 2026-12-18T02:30:23.127590+00:00 — P6 uploaded and remotely verified P6-T4R-tiny-tian4-lr-r1: 13 files.

- 2026-12-18T02:30:53.376504+00:00 — P6 upload smoke_P6-NP-wanet-c100-vgg-s024_attempt1 attempt 1 started.

- 2026-12-18T02:31:09.762897+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-vgg-s024_attempt1: 10 files.

- 2026-12-18T02:31:09.830656+00:00 — P6 upload smoke_P6-T4D-tiny-tian4-full-lr_attempt1 attempt 1 started.

- 2026-12-18T02:31:25.862809+00:00 — P6 uploaded and remotely verified smoke_P6-T4D-tiny-tian4-full-lr_attempt1: 12 files.

- 2026-12-18T02:31:25.927728+00:00 — P6 upload smoke_P6-T4R-tiny-tian4-full-lr-r2_attempt1 attempt 1 started.

- 2026-12-18T02:31:41.407010+00:00 — P6 uploaded and remotely verified smoke_P6-T4R-tiny-tian4-full-lr-r2_attempt1: 12 files.

- 2026-12-18T02:31:41.473906+00:00 — P6 upload smoke_P6-T4R-tiny-tian4-lr-r1_attempt1 attempt 1 started.

- 2026-12-18T02:31:56.955365+00:00 — P6 uploaded and remotely verified smoke_P6-T4R-tiny-tian4-lr-r1_attempt1: 12 files.

- 2026-12-18T02:31:57.017186+00:00 — P6 upload smoke_P6-T4R-tiny-tian4-lr-r2_attempt1 attempt 1 started.

- 2026-12-18T02:32:11.851946+00:00 — P6 uploaded and remotely verified smoke_P6-T4R-tiny-tian4-lr-r2_attempt1: 12 files.

- 2026-12-18T02:32:11.921845+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm-r2_attempt001 attempt 1 started.

- 2026-12-18T02:32:21.618104+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm-r2_attempt001: 6 files.

- 2026-12-18T02:32:51.886356+00:00 — P6 upload cpu_P6-T4I-tiny-tian4-confirm-r2_attempt002 attempt 1 started.

- 2026-12-18T02:33:01.305643+00:00 — P6 uploaded and remotely verified cpu_P6-T4I-tiny-tian4-confirm-r2_attempt002: 6 files.

- 2026-12-18T02:33:01.363248+00:00 — P6 upload cpu_P6-T4R-tiny-tian4-full-lr-r2_attempt001 attempt 1 started.

- 2026-12-18T02:33:12.070579+00:00 — P6 uploaded and remotely verified cpu_P6-T4R-tiny-tian4-full-lr-r2_attempt001: 6 files.

- 2026-12-18T02:33:12.131974+00:00 — P6 upload cpu_P6-T4R-tiny-tian4-full-lr-r2_attempt002 attempt 1 started.

- 2026-12-18T02:33:21.538283+00:00 — P6 uploaded and remotely verified cpu_P6-T4R-tiny-tian4-full-lr-r2_attempt002: 6 files.

- 2026-12-18T02:33:21.596281+00:00 — P6 upload cpu_P6-T4R-tiny-tian4-lr-r2_attempt001 attempt 1 started.

- 2026-12-18T02:33:32.001668+00:00 — P6 uploaded and remotely verified cpu_P6-T4R-tiny-tian4-lr-r2_attempt001: 6 files.

- 2026-12-18T02:33:32.059480+00:00 — P6 upload cpu_P6-T4R-tiny-tian4-lr-r2_attempt002 attempt 1 started.

- 2026-12-18T02:33:41.864884+00:00 — P6 uploaded and remotely verified cpu_P6-T4R-tiny-tian4-lr-r2_attempt002: 6 files.

- 2026-12-18T02:33:41.927286+00:00 — P6 upload QTX attempt 1 started.

- 2026-12-18T02:33:48.376020+00:00 — P6 uploaded and remotely verified QTX: 1 files.

- 2026-12-18T02:34:18.650098+00:00 — P6 upload RQTX attempt 1 started.

- 2026-12-18T02:34:24.003509+00:00 — P6 uploaded and remotely verified RQTX: 1 files.

- 2026-12-18T02:56:48.794821+00:00 — TRAIN finished P6-NP-blend-c100-vgg-s022 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T02:56:49.122408+00:00 — Recipe review hold for cifar100/vgg16bn/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T02:56:51.354135+00:00 — Launching SMOKE P6-NP-sig-c100-vgg-s028 attempt=1 GPU=2.

- 2026-12-18T02:57:33.909983+00:00 — P6 upload smoke_P6-NP-sig-c100-vgg-s028_attempt1 attempt 1 started.

- 2026-12-18T02:57:35.570195+00:00 — SMOKE finished P6-NP-sig-c100-vgg-s028 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T02:57:37.574594+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s028 attempt=1 GPU=2.

- 2026-12-18T02:57:48.727828+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c100-vgg-s028_attempt1: 10 files.

- 2026-12-18T03:09:58.169468+00:00 — TRAIN finished P6-NP-sig-c100-r18-s020 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T03:09:58.544843+00:00 — P6-NPX-sig-c100-r18-s056 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-18T03:10:02.052740+00:00 — Launching SMOKE P6-NP-sig-c100-vgg-s029 attempt=1 GPU=2.

- 2026-12-18T03:10:24.477284+00:00 — P6 upload P6-NP-sig-c100-r18-s020 attempt 1 started.

- 2026-12-18T03:10:46.678799+00:00 — SMOKE finished P6-NP-sig-c100-vgg-s029 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T03:10:47.771069+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s029 attempt=1 GPU=2.

- 2026-12-18T03:11:26.549524+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-r18-s020: 14 files.

- 2026-12-18T03:11:26.620960+00:00 — P6 upload P6-NPX-sig-c100-r18-s056 attempt 1 started.

- 2026-12-18T03:11:35.331208+00:00 — P6 uploaded and remotely verified P6-NPX-sig-c100-r18-s056: 5 files.

- 2026-12-18T03:12:05.629840+00:00 — P6 upload smoke_P6-NP-sig-c100-vgg-s029_attempt1 attempt 1 started.

- 2026-12-18T03:12:24.677477+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c100-vgg-s029_attempt1: 10 files.

- 2026-12-18T03:26:06.819766+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s024 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T03:26:09.554592+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s024 attempt=2 GPU=1.

- 2026-12-18T04:10:36.186716+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s029 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T04:10:39.905118+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s030 attempt=1 GPU=2.

- 2026-12-18T04:10:50.575835+00:00 — P6 upload P6-NP-sig-c100-vgg-s029 attempt 1 started.

- 2026-12-18T04:11:11.477843+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-vgg-s029: 14 files.

- 2026-12-18T04:27:04.057214+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s024 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T04:27:04.380643+00:00 — Recipe review hold for cifar100/vgg16bn/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T04:27:04.895506+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-r18-s033 attempt=1 GPU=1.

- 2026-12-18T04:28:02.499531+00:00 — SMOKE finished P6-NP-wanet-gtsrb-r18-s033 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T04:28:04.854475+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s033 attempt=1 GPU=1.

- 2026-12-18T04:28:19.060861+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-r18-s033_attempt1 attempt 1 started.

- 2026-12-18T04:28:35.110777+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-r18-s033_attempt1: 10 files.

- 2026-12-18T04:32:20.529150+00:00 — Received latest main decisions7c1f40577/8ef2bcc8e: receiver ran0 attempts, QT ownership returns to A5000; user-approved2000 cumulative worker-hours andDec22 20:01KST deadline. Preregistered archive-only transfer-marker removal and immutable revision delivery; all live workers retained, P7 draft not admitted. New admissions/uploads held for registration.

- 2026-12-18T04:35:20.259086+00:00 — Implemented QT return delivery revisions without overwriting prior transfer payloads. Seven focused checks passed, including lossless marker archival, preserved attempt ordinal, recipe hold retention, legacy receipts not satisfying new completion, and the actual receiver per-seed parser reading revised paths. No Data/MVD writes or receiver model execution.

- 2026-12-18T04:35:25.286767+00:00 — Prepared v27: QT109 ownership returned,91 transfer markers to archive after registration; identical587 slots, sources, seeds, attempts and all holds.2000 cumulative worker-hours/Dec22 20:01KST approved; old budget origin and active workers preserved. Return delivery uses group_return_v27 paths and fresh receipts, old payloads unchanged. CPU qualification passed; remote registration pending.

- 2026-12-18T04:35:54.824328+00:00 — v27 passed99 CPU regression checks with unchanged training sources. Switched registration pointer under owned STOP; restored admission and marker archival will follow remote verification. Historical handoff document now points to the cancellation/return decision.

- 2026-12-18T04:35:55.045180+00:00 — P6 upload registration_plan_v27 attempt 1 started.

- 2026-12-18T04:37:47.383485+00:00 — P6 uploaded and remotely verified registration_plan_v27: 254 files.

- 2026-12-18T04:37:50.709661+00:00 — Applied v27:91 transfer statuses archived unchanged, original attempts/seeds retained, old receipts preserved; dependency counts{'WAIT_MAIN_GROUPS': 26, 'WAIT_RECIPE_REVIEW': 12, 'WAIT_FIRST_THREE': 8, 'READY': 45}. Active workers preserved; supervisor reload pending, no training process interrupted.

- 2026-12-18T04:37:58.530655+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-18T04:37:58.601608+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-18T04:38:58.814509+00:00 — P6 supervisor started PID=3914939; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-18T04:39:11.885327+00:00 — v27 active: QT ownership restored with original attempts and holds,2000 cumulative worker-hours andDec22 20:01KST deadline.91 historical transfer markers archived unchanged; old receipts retained and new return delivery revisions required. Existing Tian/NP/QT workers preserved, allocation targets2/3/3 restored. No P7 work admitted.

- 2026-12-18T04:41:22.193099+00:00 — Final v27 verification: RUNNING Tian2/NP3/QT3, preserved8 worker START hashes and91 prior transfer receipts;99 CPU checks and254-file registration verified. VALID165/active-delivery verified165, NP20; both Tian refined parents FP55.25% with matched states and attack underway. QT main45 ready/10 recipe holds/8 first-three waits;conditional26 main waits/2 recipe holds. Remaining710.3 of2000 worker-hours, Dec22 deadline; P7 draft not launched. Updated report and current documentation.

- 2026-12-18T04:46:27.369991+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s028 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T04:46:30.380488+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s028 attempt=2 GPU=2.

- 2026-12-18T05:04:24.149776+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s033 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T05:04:25.770102+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s033 attempt=2 GPU=1.

- 2026-12-18T05:40:32.388945+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s033 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T05:40:32.941445+00:00 — Recipe review hold for gtsrb/resnet18/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T05:40:33.938862+00:00 — Launching SMOKE P6-NP-blend-gtsrb-vgg-s034 attempt=1 GPU=1.

- 2026-12-18T05:41:08.588578+00:00 — SMOKE finished P6-NP-blend-gtsrb-vgg-s034 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T05:41:11.020140+00:00 — Launching TRAIN P6-NP-blend-gtsrb-vgg-s034 attempt=1 GPU=1.

- 2026-12-18T05:41:34.258752+00:00 — P6 upload smoke_P6-NP-blend-gtsrb-vgg-s034_attempt1 attempt 1 started.

- 2026-12-18T05:41:49.888802+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-gtsrb-vgg-s034_attempt1: 10 files.

- 2026-12-18T06:10:02.777086+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s030 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T06:10:03.320034+00:00 — Recipe review hold for cifar100/vgg16bn/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T06:10:04.566493+00:00 — Launching SMOKE P6-NP-blend-gtsrb-vgg-s035 attempt=1 GPU=2.

- 2026-12-18T06:10:52.947256+00:00 — SMOKE finished P6-NP-blend-gtsrb-vgg-s035 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T06:10:56.933102+00:00 — Launching TRAIN P6-NP-blend-gtsrb-vgg-s035 attempt=1 GPU=2.

- 2026-12-18T06:11:00.857571+00:00 — P6 upload smoke_P6-NP-blend-gtsrb-vgg-s035_attempt1 attempt 1 started.

- 2026-12-18T06:11:15.330150+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-gtsrb-vgg-s035_attempt1: 10 files.

- 2026-12-18T06:27:32.470594+00:00 — TRAIN finished P6-QT-c100-quanti4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T06:27:34.294750+00:00 — Launching TRAIN P6-QT-c100-tian8-vgg-s1 attempt=2 GPU=1.

- 2026-12-18T06:28:00.255912+00:00 — P6 upload P6-QT-c100-quanti4-s2 attempt 1 started.

- 2026-12-18T06:29:48.912071+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-s2: 266 files.

- 2026-12-18T06:30:53.978114+00:00 — P6 upload P6-RQT-c100-quest8-s3 attempt 1 started.

- 2026-12-18T06:31:01.553913+00:00 — TRAIN finished P6-RQT-c100-quest8-s3 attempt=3: INVALID; smoke_pass=False.

- 2026-12-18T06:31:06.251203+00:00 — Launching TRAIN P6-RQT-c100-quest8-s4 attempt=1 GPU=3.

- 2026-12-18T06:33:00.230571+00:00 — TRAIN finished P6-NP-blend-gtsrb-vgg-s034 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T06:33:03.530267+00:00 — Launching TRAIN P6-NP-blend-gtsrb-vgg-s036 attempt=1 GPU=1.

- 2026-12-18T06:33:43.162068+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s3: 365 files.

- 2026-12-18T06:34:16.075303+00:00 — P6 upload P6-NP-blend-gtsrb-vgg-s034 attempt 1 started.

- 2026-12-18T06:34:36.108375+00:00 — P6 uploaded and remotely verified P6-NP-blend-gtsrb-vgg-s034: 14 files.

- 2026-12-18T06:39:54.507065+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s028 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T06:39:57.825451+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s039 attempt=1 GPU=2.

- 2026-12-18T06:40:44.778998+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s039 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T06:40:46.203527+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s039 attempt=1 GPU=2.

- 2026-12-18T06:41:05.428392+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt1 attempt 1 started.

- 2026-12-18T06:41:22.702252+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt1: 10 files.

- 2026-12-18T06:41:59.638984+00:00 — TRAIN finished P6-NP-blend-gtsrb-vgg-s035 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T06:42:02.749663+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s040 attempt=1 GPU=2.

- 2026-12-18T06:42:28.061011+00:00 — P6 upload P6-NP-blend-gtsrb-vgg-s035 attempt 1 started.

- 2026-12-18T06:42:37.730003+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s040 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T06:42:39.821939+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s040 attempt=1 GPU=2.

- 2026-12-18T06:42:48.088910+00:00 — P6 uploaded and remotely verified P6-NP-blend-gtsrb-vgg-s035: 14 files.

- 2026-12-18T06:43:20.437214+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt1 attempt 1 started.

- 2026-12-18T06:43:36.107273+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt1: 10 files.

- 2026-12-18T07:09:54.388729+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s039 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T07:09:55.823638+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s039 attempt=2 GPU=2.

- 2026-12-18T07:17:35.008119+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s040 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T07:17:36.837637+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s040 attempt=2 GPU=2.

- 2026-12-18T07:38:51.518541+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s039 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T07:38:52.084352+00:00 — Recipe review hold for gtsrb/vgg16bn/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T07:38:54.463752+00:00 — Launching TRAIN P6-NP-blend-gtsrb-vgg-s037 attempt=1 GPU=2.

- 2026-12-18T07:39:04.820409+00:00 — TRAIN finished P6-NP-blend-gtsrb-vgg-s036 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T07:39:06.373594+00:00 — Launching TRAIN P6-NP-blend-gtsrb-vgg-s038 attempt=1 GPU=1.

- 2026-12-18T07:39:17.954133+00:00 — P6 upload P6-NP-blend-gtsrb-vgg-s036 attempt 1 started.

- 2026-12-18T07:39:38.092210+00:00 — P6 uploaded and remotely verified P6-NP-blend-gtsrb-vgg-s036: 14 files.

- 2026-12-18T07:54:09.081740+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s040 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T07:54:09.636726+00:00 — Recipe review hold for gtsrb/vgg16bn/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T07:54:10.213986+00:00 — Launching SMOKE P6-NP-sig-gtsrb-vgg-s044 attempt=1 GPU=2.

- 2026-12-18T07:54:47.087822+00:00 — SMOKE finished P6-NP-sig-gtsrb-vgg-s044 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T07:54:47.189229+00:00 — P6 upload smoke_P6-NP-sig-gtsrb-vgg-s044_attempt1 attempt 1 started.

- 2026-12-18T07:54:48.622491+00:00 — Launching TRAIN P6-NP-sig-gtsrb-vgg-s044 attempt=1 GPU=2.

- 2026-12-18T07:55:02.476895+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-gtsrb-vgg-s044_attempt1: 10 files.

- 2026-12-18T08:03:48.994459+00:00 — TRAIN finished P6-QT-c100-quanti4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T08:03:50.621801+00:00 — Launching TRAIN P6-QT-c100-quanti4-s4 attempt=1 GPU=0.

- 2026-12-18T08:04:14.290173+00:00 — P6 upload P6-QT-c100-quanti4-s3 attempt 1 started.

- 2026-12-18T08:06:04.040074+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-s3: 266 files.

- 2026-12-18T08:08:14.248074+00:00 — P6 upload P6-NP-blend-gtsrb-vgg-s037 attempt 1 started.

- 2026-12-18T08:08:16.128848+00:00 — TRAIN finished P6-NP-blend-gtsrb-vgg-s037 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T08:08:19.472124+00:00 — Launching SMOKE P6-NP-sig-gtsrb-vgg-s045 attempt=1 GPU=2.

- 2026-12-18T08:08:42.251140+00:00 — P6 uploaded and remotely verified P6-NP-blend-gtsrb-vgg-s037: 14 files.

- 2026-12-18T08:08:57.249316+00:00 — SMOKE finished P6-NP-sig-gtsrb-vgg-s045 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T08:08:58.462904+00:00 — Launching TRAIN P6-NP-sig-gtsrb-vgg-s045 attempt=1 GPU=2.

- 2026-12-18T08:09:14.774747+00:00 — P6 upload smoke_P6-NP-sig-gtsrb-vgg-s045_attempt1 attempt 1 started.

- 2026-12-18T08:09:29.803547+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-gtsrb-vgg-s045_attempt1: 10 files.

- 2026-12-18T08:24:26.566966+00:00 — TRAIN finished P6-QT-c100-tian8-vgg-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T08:24:26.802794+00:00 — Recipe review hold for cifar100/vgg16bn/tian/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T08:24:28.876319+00:00 — Launching SMOKE P6-QT-c100-tian4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T08:25:25.636012+00:00 — SMOKE finished P6-QT-c100-tian4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T08:25:27.111293+00:00 — Launching TRAIN P6-QT-c100-tian4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T08:25:43.218073+00:00 — P6 upload smoke_P6-QT-c100-tian4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-18T08:25:59.412819+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian4-vgg-s1_attempt1: 11 files.

- 2026-12-18T08:37:03.119109+00:00 — TRAIN finished P6-NP-blend-gtsrb-vgg-s038 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T08:37:03.690744+00:00 — P6-NPX-blend-gtsrb-vgg-s054 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-18T08:37:04.904384+00:00 — Launching TRAIN P6-NP-sig-gtsrb-vgg-s046 attempt=1 GPU=1.

- 2026-12-18T08:37:21.761679+00:00 — P6 upload P6-NP-blend-gtsrb-vgg-s038 attempt 1 started.

- 2026-12-18T08:37:39.595960+00:00 — P6 uploaded and remotely verified P6-NP-blend-gtsrb-vgg-s038: 14 files.

- 2026-12-18T08:37:39.654683+00:00 — P6 upload P6-NPX-blend-gtsrb-vgg-s054 attempt 1 started.

- 2026-12-18T08:37:48.561036+00:00 — P6 uploaded and remotely verified P6-NPX-blend-gtsrb-vgg-s054: 5 files.

- 2026-12-18T08:41:44.097012+00:00 — TRAIN finished P6-NP-sig-gtsrb-vgg-s045 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T08:42:08.880018+00:00 — P6 upload P6-NP-sig-gtsrb-vgg-s045 attempt 1 started.

- 2026-12-18T08:42:30.371879+00:00 — P6 uploaded and remotely verified P6-NP-sig-gtsrb-vgg-s045: 14 files.

- 2026-12-18T08:47:07.781927+00:00 — TRAIN finished P6-NP-sig-gtsrb-vgg-s044 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T08:47:23.111342+00:00 — P6 upload P6-NP-sig-gtsrb-vgg-s044 attempt 1 started.

- 2026-12-18T08:47:44.196668+00:00 — P6 uploaded and remotely verified P6-NP-sig-gtsrb-vgg-s044: 14 files.

- 2026-12-18T09:38:11.882081+00:00 — TRAIN finished P6-NP-sig-gtsrb-vgg-s046 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T09:38:13.167084+00:00 — Launching TRAIN P6-NP-sig-gtsrb-vgg-s047 attempt=1 GPU=1.

- 2026-12-18T09:38:13.270742+00:00 — Launching TRAIN P6-NP-sig-gtsrb-vgg-s048 attempt=1 GPU=2.

- 2026-12-18T09:38:31.993825+00:00 — P6 upload P6-NP-sig-gtsrb-vgg-s046 attempt 1 started.

- 2026-12-18T09:38:52.489654+00:00 — P6 uploaded and remotely verified P6-NP-sig-gtsrb-vgg-s046: 14 files.

- 2026-12-18T10:10:04.518862+00:00 — TRAIN finished P6-NP-sig-gtsrb-vgg-s047 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T10:10:15.536345+00:00 — TRAIN finished P6-NP-sig-gtsrb-vgg-s048 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T10:10:16.090168+00:00 — P6-NPX-sig-gtsrb-vgg-s055 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-18T10:10:17.430232+00:00 — P6 upload P6-NP-sig-gtsrb-vgg-s047 attempt 1 started.

- 2026-12-18T10:10:36.574509+00:00 — P6 uploaded and remotely verified P6-NP-sig-gtsrb-vgg-s047: 14 files.

- 2026-12-18T10:10:36.736480+00:00 — P6 upload P6-NP-sig-gtsrb-vgg-s048 attempt 1 started.

- 2026-12-18T10:10:56.284190+00:00 — P6 uploaded and remotely verified P6-NP-sig-gtsrb-vgg-s048: 14 files.

- 2026-12-18T10:10:56.358388+00:00 — P6 upload P6-NPX-sig-gtsrb-vgg-s055 attempt 1 started.

- 2026-12-18T10:11:05.563662+00:00 — P6 uploaded and remotely verified P6-NPX-sig-gtsrb-vgg-s055: 5 files.

- 2026-12-18T10:47:11.904822+00:00 — TRAIN finished P6-QT-c100-tian4-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T10:47:14.548327+00:00 — Launching TRAIN P6-QT-c100-tian4-vgg-s1 attempt=2 GPU=1.

- 2026-12-18T12:17:48.132768+00:00 — TRAIN finished P6-QT-c100-tian4-vgg-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-18T12:17:48.386557+00:00 — Recipe review hold for cifar100/vgg16bn/tian/W4A4: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-18T12:17:50.060222+00:00 — Launching SMOKE P6-QT-c100-quanti-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T12:18:35.126840+00:00 — SMOKE finished P6-QT-c100-quanti-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T12:18:36.677741+00:00 — Launching TRAIN P6-QT-c100-quanti-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T12:18:51.637508+00:00 — P6 upload smoke_P6-QT-c100-quanti-vgg-s1_attempt1 attempt 1 started.

- 2026-12-18T12:19:10.432540+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-quanti-vgg-s1_attempt1: 14 files.

- 2026-12-18T12:20:21.920984+00:00 — TRAIN finished P6-RQT-c100-quest8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T12:20:23.753888+00:00 — Launching TRAIN P6-QT-c100-quanti-vgg-s2 attempt=1 GPU=1.

- 2026-12-18T12:20:48.373564+00:00 — P6 upload P6-RQT-c100-quest8-s4__return_v27 attempt 1 started.

- 2026-12-18T12:21:43.466247+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-s4__return_v27: 123 files.

- 2026-12-18T17:33:13.507562+00:00 — TRAIN finished P6-QT-c100-quanti4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T17:33:14.563754+00:00 — Launching TRAIN P6-QT-c100-quanti-vgg-s3 attempt=1 GPU=0.

- 2026-12-18T17:33:22.443212+00:00 — P6 upload P6-QT-c100-quanti4-s4__return_v27 attempt 1 started.

- 2026-12-18T17:35:07.629970+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-s4__return_v27: 266 files.

- 2026-12-18T17:39:44.290256+00:00 — TRAIN finished P6-QT-c100-quanti-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T17:39:46.211196+00:00 — Launching SMOKE P6-QT-c100-quanti4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T17:40:00.878091+00:00 — P6 upload P6-QT-c100-quanti-vgg-s1__return_v27 attempt 1 started.

- 2026-12-18T17:40:32.452754+00:00 — SMOKE finished P6-QT-c100-quanti4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T17:40:34.092016+00:00 — Launching TRAIN P6-QT-c100-quanti4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T17:41:20.511941+00:00 — TRAIN finished P6-QT-c100-quanti-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T17:41:22.475620+00:00 — Launching TRAIN P6-QT-c100-quanti4-vgg-s2 attempt=1 GPU=1.

- 2026-12-18T17:41:50.100982+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s1__return_v27: 266 files.

- 2026-12-18T17:42:23.210414+00:00 — P6 upload P6-QT-c100-quanti-vgg-s2__return_v27 attempt 1 started.

- 2026-12-18T17:44:07.434915+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s2__return_v27: 266 files.

- 2026-12-18T17:44:07.541655+00:00 — P6 upload smoke_P6-QT-c100-quanti4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-18T17:44:31.952399+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-quanti4-vgg-s1_attempt1: 14 files.

- 2026-12-18T19:39:49.207452+00:00 — TRAIN finished P6-T4R-tiny-tian4-full-lr-r2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T19:39:57.423572+00:00 — P6 upload P6-T4R-tiny-tian4-full-lr-r2 attempt 1 started.

- 2026-12-18T19:40:22.140180+00:00 — P6 uploaded and remotely verified P6-T4R-tiny-tian4-full-lr-r2: 30 files.

- 2026-12-18T20:50:00.765290+00:00 — TRAIN finished P6-T4R-tiny-tian4-lr-r2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-18T20:50:01.416645+00:00 — P6-T4I-tiny-tian4-confirm-r2 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-18T20:50:02.138483+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s3 attempt=3 GPU=0.

- 2026-12-18T20:50:02.441366+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s3 attempt=3 GPU=2.

- 2026-12-18T20:50:15.297197+00:00 — P6 upload P6-T4R-tiny-tian4-lr-r2 attempt 1 started.

- 2026-12-18T20:50:40.407428+00:00 — P6 uploaded and remotely verified P6-T4R-tiny-tian4-lr-r2: 30 files.

- 2026-12-18T20:50:40.480776+00:00 — P6 upload P6-T4I-tiny-tian4-confirm-r2 attempt 1 started.

- 2026-12-18T20:50:49.048840+00:00 — P6 uploaded and remotely verified P6-T4I-tiny-tian4-confirm-r2: 5 files.

- 2026-12-18T20:51:21.704522+00:00 — P6 upload T4D attempt 1 started.

- 2026-12-18T20:51:26.961575+00:00 — P6 uploaded and remotely verified T4D: 1 files.

- 2026-12-18T20:51:27.032231+00:00 — P6 upload T4I attempt 1 started.

- 2026-12-18T20:51:32.381229+00:00 — P6 uploaded and remotely verified T4I: 1 files.

- 2026-12-18T22:52:17.811740+00:00 — TRAIN finished P6-QT-c100-quanti4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T22:52:19.409154+00:00 — Launching TRAIN P6-QT-c100-quanti4-vgg-s3 attempt=1 GPU=1.

- 2026-12-18T22:52:29.586074+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-18T22:54:20.183505+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s1__return_v27: 266 files.

- 2026-12-18T22:54:28.670614+00:00 — TRAIN finished P6-QT-c100-quanti4-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T22:54:30.544569+00:00 — Launching SMOKE P6-QT-c100-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T22:54:53.362572+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s2__return_v27 attempt 1 started.

- 2026-12-18T22:55:26.503200+00:00 — SMOKE finished P6-QT-c100-quest4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T22:55:28.611345+00:00 — Launching TRAIN P6-QT-c100-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-18T22:56:38.451526+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s2__return_v27: 266 files.

- 2026-12-18T22:57:11.166499+00:00 — P6 upload smoke_P6-QT-c100-quest4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-18T22:57:30.875456+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-quest4-vgg-s1_attempt1: 19 files.

- 2026-12-18T23:19:00.481876+00:00 — TRAIN finished P6-QT-c100-quanti-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-18T23:19:02.710853+00:00 — Launching SMOKE P6-QT-gtsrb-ma4-s1 attempt=1 GPU=0.

- 2026-12-18T23:19:15.946220+00:00 — P6 upload P6-QT-c100-quanti-vgg-s3__return_v27 attempt 1 started.

- 2026-12-18T23:20:13.040512+00:00 — SMOKE finished P6-QT-gtsrb-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-18T23:20:14.298465+00:00 — Launching TRAIN P6-QT-gtsrb-ma4-s1 attempt=1 GPU=0.

- 2026-12-18T23:20:58.685490+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti-vgg-s3__return_v27: 266 files.

- 2026-12-18T23:21:31.389658+00:00 — P6 upload smoke_P6-QT-gtsrb-ma4-s1_attempt1 attempt 1 started.

- 2026-12-18T23:21:45.483530+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-ma4-s1_attempt1: 10 files.

- 2026-12-19T00:09:29.239342+00:00 — TRAIN finished P6-QT-gtsrb-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T00:09:30.042188+00:00 — Launching TRAIN P6-QT-gtsrb-ma4-s2 attempt=1 GPU=0.

- 2026-12-19T00:09:34.867406+00:00 — P6 upload P6-QT-gtsrb-ma4-s1__return_v27 attempt 1 started.

- 2026-12-19T00:09:53.720048+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-ma4-s1__return_v27: 14 files.

- 2026-12-19T00:49:14.176215+00:00 — TRAIN finished P6-QT-c100-quest4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T00:49:15.726257+00:00 — Launching SMOKE P6-QT-gtsrb-tian4-s1 attempt=1 GPU=1.

- 2026-12-19T00:49:31.639782+00:00 — P6 upload P6-QT-c100-quest4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T00:50:23.614959+00:00 — SMOKE finished P6-QT-gtsrb-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T00:50:25.062255+00:00 — Launching TRAIN P6-QT-gtsrb-tian4-s1 attempt=1 GPU=1.

- 2026-12-19T00:50:28.338339+00:00 — P6 uploaded and remotely verified P6-QT-c100-quest4-vgg-s1__return_v27: 121 files.

- 2026-12-19T00:51:01.113963+00:00 — P6 upload smoke_P6-QT-gtsrb-tian4-s1_attempt1 attempt 1 started.

- 2026-12-19T00:51:15.706727+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-tian4-s1_attempt1: 11 files.

- 2026-12-19T00:58:53.477977+00:00 — P6 upload P6-QT-gtsrb-ma4-s2__return_v27 attempt 1 started.

- 2026-12-19T00:58:56.582860+00:00 — TRAIN finished P6-QT-gtsrb-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T00:58:57.951409+00:00 — Launching SMOKE P6-QT-gtsrb-quanti-s1 attempt=1 GPU=0.

- 2026-12-19T00:59:11.525950+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-ma4-s2__return_v27: 14 files.

- 2026-12-19T00:59:43.626256+00:00 — SMOKE finished P6-QT-gtsrb-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T00:59:44.263107+00:00 — P6 upload smoke_P6-QT-gtsrb-quanti-s1_attempt1 attempt 1 started.

- 2026-12-19T00:59:44.643189+00:00 — Launching TRAIN P6-QT-gtsrb-quanti-s1 attempt=1 GPU=0.

- 2026-12-19T01:00:02.063693+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quanti-s1_attempt1: 14 files.

- 2026-12-19T02:42:06.254635+00:00 — Read-only progress review: plan v27 RUNNING; 187 VALID slots and 187 active-revision REMOTE_VERIFIED receipts, +22 since 2026-12-18T04:41:22Z (QT +12, NP +10). Main counts: TB100/100, TQ25/48, QT26/81, NP30/49; six separately registered additional successes excluded from those denominators. Five full attempts remain active: Tiny QuANTI dual and W4 s3 attempt3; C100 VGG QuANTI W4 s3; GTSRB Tian4 s1; GTSRB QuANTI s1. Tian development r2 partial/full finished INVALID: FP/Q accuracy 55.25/30.45% and 56.50/52.90%, respectively; both fail the unchanged Q accuracy floor55%. Conditional independent confirmation skipped. NP remaining19 are held (18 WAIT_RECIPE_REVIEW, one WAIT_FIRST_THREE); GPU3 idle because NP has no eligible jobs while TQ2/QT3 group limits are filled. No automatic rescheduling or recipe changes made. About587 worker-hours remain of2000; deadline2026-12-22T11:01:41Z is an execution limit, not a guarantee of all targets succeeding. Uploader and supervisor live; no STOP/AUTH_REQUIRED flags; disk308GiB free. No fetch, push, detector run, tensor analysis or new experiment performed for this review.

- 2026-12-19T03:18:58.292277+00:00 — TRAIN finished P6-QT-gtsrb-tian4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T03:18:59.714317+00:00 — Launching TRAIN P6-QT-gtsrb-quanti-s2 attempt=1 GPU=1.

- 2026-12-19T03:19:07.651950+00:00 — P6 upload P6-QT-gtsrb-tian4-s1__return_v27 attempt 1 started.

- 2026-12-19T03:19:26.596946+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-tian4-s1__return_v27: 15 files.

- 2026-12-19T03:27:38.350221+00:00 — User authorized using idle NP capacity for registered QT/TQ work. Preregistered two-pass admission: baseline targets first, then TQ/QT borrowing; total8 and per-GPU2 limits retained, all recipe/dependency holds preserved. Current eligible queues TQ6/QT30, NP held19. Existing training preserved; implementation and registration pending.

- 2026-12-19T03:29:44.085535+00:00 — Paused new P6 admissions for v28 registration; no signal sent to training workers or uploader. Five existing training processes continue.

- 2026-12-19T03:29:58.063487+00:00 — Prepared v28 idle-capacity reassignment: baseline TQ2/NP3/QT3 first, then eligible TQ/QT borrowing up to8 combined workers. All587 slots, frozen sources, attempts, holds, budget and delivery paths unchanged; 5 active workers preserved. CPU suites and source checks passed; pending dependency audit {'TQ': {'READY': 6, 'WAIT_RECIPE_REVIEW': 4, 'WAIT_FIRST_THREE': 6}, 'NP': {'WAIT_RECIPE_REVIEW': 18, 'WAIT_FIRST_THREE': 1}, 'QT': {'WAIT_RECIPE_REVIEW': 13, 'WAIT_FIRST_THREE': 6, 'READY': 30}}. Remote registration pending.

- 2026-12-19T03:30:09.580189+00:00 — Staged v28 registration for the existing uploader; new admissions remain paused.109 CPU checks passed and all frozen training sources verified. Baseline-first plus idle borrowing is the only scheduling change; registration transfer must complete before supervisor reload.

- 2026-12-19T03:30:19.445010+00:00 — P6 upload registration_plan_v28 attempt 1 started.

- 2026-12-19T03:32:04.532435+00:00 — P6 uploaded and remotely verified registration_plan_v28: 261 files.

- 2026-12-19T03:32:21.443803+00:00 — Verified v28 registration and preserved worker/result/budget hashes. Existing uploader PID preserved. New admissions remain paused until supervisor reload.

- 2026-12-19T03:32:21.504375+00:00 — Reloading only P6 supervisor PID=3914939 after v28 remote verification; watch will restart it with the registered plan. Existing training workers and uploader receive no signals. Admission STOP remains until new controller is confirmed.

- 2026-12-19T03:32:21.960910+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-19T03:33:22.170440+00:00 — P6 supervisor started PID=346445; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-19T03:33:31.592197+00:00 — v28 resume preflight ran immediately after watch published the new supervisor PID, before its first STOP_REQUESTED heartbeat. The timestamp assertion prevented resume; STOP remained in place, no training or upload interrupted. Waiting for the new controller heartbeat before retrying resume.

- 2026-12-19T03:33:43.185538+00:00 — New supervisor PID=346445 confirmed ready on registered v28. Resuming baseline-first admission plus idle TQ/QT borrowing; original five workers and uploader3914940 preserved.

- 2026-12-19T03:33:56.507851+00:00 — Launching SMOKE P6-QT-gtsrb-quanti4-s1 attempt=1 GPU=2.

- 2026-12-19T03:33:56.604780+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s4 attempt=2 GPU=3.

- 2026-12-19T03:34:40.470314+00:00 — SMOKE finished P6-QT-gtsrb-quanti4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T03:34:42.422454+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-s1 attempt=1 GPU=2.

- 2026-12-19T03:34:47.892566+00:00 — P6 upload smoke_P6-QT-gtsrb-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-19T03:35:05.779464+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quanti4-s1_attempt1: 14 files.

- 2026-12-19T03:35:28.743353+00:00 — Activated v28 and confirmed7 full training workers: TQ3/QT4/NP0. Added GPU3 Tiny Tian8 s4 and GPU2 GTSRB QuANTI W4 s1 (GPU smoke passed in38.97s, full training started). All5 prior PIDs/START hashes and existing result hashes preserved; uploader3914940 unchanged, supervisor346445.109 CPU checks and261 registration files remotely verified. Eighth position correctly blocked by Tian8 GPU3 reservation20500MiB; actual use19892MiB/free2705MiB, other GPUs already2 workers. VALID188/Drive188; success delivery continues. NP19 held as before; no model recipe or budget changes.

- 2026-12-19T04:01:31.055157+00:00 — TRAIN finished P6-QT-c100-quanti4-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T04:01:33.193119+00:00 — Launching TRAIN P6-QT-c100-quanti4-vgg-s4 attempt=1 GPU=1.

- 2026-12-19T04:01:45.452416+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s3__return_v27 attempt 1 started.

- 2026-12-19T04:03:58.750600+00:00 — P6 upload failed P6-QT-c100-quanti4-vgg-s3__return_v27: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-19T04:34:27.477039+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s3__return_v27 attempt 2 started.

- 2026-12-19T04:35:12.834634+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s3__return_v27: 266 files.

- 2026-12-19T05:08:25.814820+00:00 — P6 upload P6-QT-gtsrb-quanti-s1__return_v27 attempt 1 started.

- 2026-12-19T05:08:26.303179+00:00 — TRAIN finished P6-QT-gtsrb-quanti-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T05:08:27.385536+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-s2 attempt=1 GPU=0.

- 2026-12-19T05:10:08.090159+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti-s1__return_v27: 266 files.

- 2026-12-19T06:35:51.547043+00:00 — TRAIN finished P6-QT-gtsrb-quanti-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T06:35:54.395706+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-s3 attempt=1 GPU=1.

- 2026-12-19T06:36:06.435802+00:00 — P6 upload P6-QT-gtsrb-quanti-s2__return_v27 attempt 1 started.

- 2026-12-19T06:37:49.202341+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti-s2__return_v27: 266 files.

- 2026-12-19T08:34:30.609603+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T08:34:33.920646+00:00 — Launching SMOKE P6-QT-gtsrb-quest8-s1 attempt=1 GPU=2.

- 2026-12-19T08:34:52.855917+00:00 — P6 upload P6-QT-gtsrb-quanti4-s1__return_v27 attempt 1 started.

- 2026-12-19T08:35:48.193682+00:00 — SMOKE finished P6-QT-gtsrb-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T08:35:50.068180+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-s1 attempt=1 GPU=2.

- 2026-12-19T08:36:34.125921+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s1__return_v27: 266 files.

- 2026-12-19T08:37:06.911790+00:00 — P6 upload smoke_P6-QT-gtsrb-quest8-s1_attempt1 attempt 1 started.

- 2026-12-19T08:37:26.355194+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quest8-s1_attempt1: 18 files.

- 2026-12-19T09:21:58.473142+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T09:21:59.988069+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-s2 attempt=1 GPU=0.

- 2026-12-19T09:22:08.585555+00:00 — P6 upload P6-QT-gtsrb-quanti4-s2__return_v27 attempt 1 started.

- 2026-12-19T09:23:48.513113+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s2__return_v27: 266 files.

- 2026-12-19T09:40:43.062998+00:00 — P6 upload P6-QT-c100-quanti4-vgg-s4__return_v27 attempt 1 started.

- 2026-12-19T09:40:43.247501+00:00 — TRAIN finished P6-QT-c100-quanti4-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T09:40:45.222034+00:00 — Launching SMOKE P6-QT-gtsrb-quest4-s1 attempt=1 GPU=1.

- 2026-12-19T09:42:01.043655+00:00 — SMOKE finished P6-QT-gtsrb-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T09:42:03.206602+00:00 — Launching TRAIN P6-QT-gtsrb-quest4-s1 attempt=1 GPU=1.

- 2026-12-19T09:42:25.477653+00:00 — P6 uploaded and remotely verified P6-QT-c100-quanti4-vgg-s4__return_v27: 266 files.

- 2026-12-19T09:42:58.287190+00:00 — P6 upload smoke_P6-QT-gtsrb-quest4-s1_attempt1 attempt 1 started.

- 2026-12-19T09:43:19.329420+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quest4-s1_attempt1: 19 files.

- 2026-12-19T10:23:53.959538+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T10:23:56.311304+00:00 — Launching TRAIN P6-QT-gtsrb-quest4-s2 attempt=1 GPU=1.

- 2026-12-19T10:24:13.308833+00:00 — P6 upload P6-QT-gtsrb-quanti4-s3__return_v27 attempt 1 started.

- 2026-12-19T10:25:55.747448+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-s3__return_v27: 266 files.

- 2026-12-19T10:55:22.624393+00:00 — P6 upload P6-QT-gtsrb-quest8-s2__return_v27 attempt 1 started.

- 2026-12-19T10:55:25.213660+00:00 — TRAIN finished P6-QT-gtsrb-quest8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T10:55:26.315886+00:00 — Launching TRAIN P6-QT-gtsrb-quest4-s3 attempt=1 GPU=0.

- 2026-12-19T10:56:09.232823+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-s2__return_v27: 98 files.

- 2026-12-19T11:23:03.256499+00:00 — TRAIN finished P6-QT-gtsrb-quest8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-19T11:23:07.793933+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-s1 attempt=2 GPU=2.

- 2026-12-19T11:57:03.147324+00:00 — TRAIN finished P6-QT-gtsrb-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T11:57:04.339325+00:00 — Launching SMOKE P6-QT-c10-ma8-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T11:57:12.977779+00:00 — P6 upload P6-QT-gtsrb-quest4-s1__return_v27 attempt 1 started.

- 2026-12-19T11:57:49.113370+00:00 — SMOKE finished P6-QT-c10-ma8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T11:57:52.197365+00:00 — Launching TRAIN P6-QT-c10-ma8-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T11:58:08.905946+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s1__return_v27: 121 files.

- 2026-12-19T11:58:41.740151+00:00 — P6 upload smoke_P6-QT-c10-ma8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T11:58:55.569643+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-ma8-vgg-s1_attempt1: 10 files.

- 2026-12-19T12:30:23.030389+00:00 — TRAIN finished P6-TQ-tiny-tian8-s4 attempt=2: VALID; smoke_pass=False.

- 2026-12-19T12:30:25.969991+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s5 attempt=1 GPU=3.

- 2026-12-19T12:30:32.271984+00:00 — P6 upload P6-TQ-tiny-tian8-s4 attempt 1 started.

- 2026-12-19T12:30:56.582394+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian8-s4: 23 files.

- 2026-12-19T12:39:07.482552+00:00 — P6 upload P6-QT-gtsrb-quest4-s2__return_v27 attempt 1 started.

- 2026-12-19T12:39:07.793644+00:00 — TRAIN finished P6-QT-gtsrb-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T12:39:10.789894+00:00 — Launching TRAIN P6-QT-c10-ma8-vgg-s2 attempt=1 GPU=1.

- 2026-12-19T12:40:01.653876+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s2__return_v27: 121 files.

- 2026-12-19T12:43:38.847656+00:00 — TRAIN finished P6-QT-c10-ma8-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T12:43:42.152074+00:00 — Launching SMOKE P6-QT-c10-ma4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T12:43:50.996847+00:00 — P6 upload P6-QT-c10-ma8-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T12:44:10.393281+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma8-vgg-s1__return_v27: 14 files.

- 2026-12-19T12:44:42.003875+00:00 — SMOKE finished P6-QT-c10-ma4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T12:44:43.208187+00:00 — P6 upload smoke_P6-QT-c10-ma4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T12:44:43.587372+00:00 — Launching TRAIN P6-QT-c10-ma4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T12:44:57.543187+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-ma4-vgg-s1_attempt1: 10 files.

- 2026-12-19T12:56:04.556650+00:00 — TRAIN finished P6-QT-gtsrb-quest8-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-19T12:56:07.264109+00:00 — Launching SMOKE P6-QT-c10-quanti-vgg-s1 attempt=1 GPU=2.

- 2026-12-19T12:56:24.972821+00:00 — P6 upload P6-QT-gtsrb-quest8-s1__return_v27 attempt 1 started.

- 2026-12-19T12:57:04.987472+00:00 — SMOKE finished P6-QT-c10-quanti-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T12:57:08.203299+00:00 — Launching TRAIN P6-QT-c10-quanti-vgg-s1 attempt=1 GPU=2.

- 2026-12-19T12:57:50.439344+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-s1__return_v27: 207 files.

- 2026-12-19T12:58:23.283692+00:00 — P6 upload smoke_P6-QT-c10-quanti-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T12:58:41.484343+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-quanti-vgg-s1_attempt1: 14 files.

- 2026-12-19T13:22:06.371820+00:00 — TRAIN finished P6-QT-gtsrb-quest4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T13:22:07.211419+00:00 — Launching TRAIN P6-QT-c10-quanti-vgg-s2 attempt=1 GPU=0.

- 2026-12-19T13:22:09.790576+00:00 — P6 upload P6-QT-gtsrb-quest4-s3__return_v27 attempt 1 started.

- 2026-12-19T13:23:05.427588+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-s3__return_v27: 121 files.

- 2026-12-19T13:30:00.715024+00:00 — TRAIN finished P6-QT-c10-ma8-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T13:30:04.642166+00:00 — Launching TRAIN P6-QT-c10-quanti-vgg-s3 attempt=1 GPU=1.

- 2026-12-19T13:30:11.701158+00:00 — P6 upload P6-QT-c10-ma8-vgg-s2__return_v27 attempt 1 started.

- 2026-12-19T13:30:31.751992+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma8-vgg-s2__return_v27: 14 files.

- 2026-12-19T13:37:22.991820+00:00 — TRAIN finished P6-QT-c10-ma4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T13:37:25.017393+00:00 — Launching SMOKE P6-QT-c10-quest8-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T13:37:38.304195+00:00 — P6 upload P6-QT-c10-ma4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T13:38:19.519741+00:00 — SMOKE finished P6-QT-c10-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T13:38:21.505573+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T13:39:46.754524+00:00 — P6 upload failed P6-QT-c10-ma4-vgg-s1__return_v27: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-19T13:40:19.625975+00:00 — P6 upload smoke_P6-QT-c10-quest8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T13:40:42.533161+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-quest8-vgg-s1_attempt1: 19 files.

- 2026-12-19T14:10:12.251207+00:00 — P6 upload P6-QT-c10-ma4-vgg-s1__return_v27 attempt 2 started.

- 2026-12-19T14:10:32.909865+00:00 — P6 uploaded and remotely verified P6-QT-c10-ma4-vgg-s1__return_v27: 14 files.

- 2026-12-19T15:42:41.583991+00:00 — TRAIN finished P6-QT-c10-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-19T15:42:43.623025+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=2 GPU=1.

- 2026-12-19T17:56:54.307557+00:00 — TRAIN finished P6-QT-c10-quest8-vgg-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-19T17:56:54.646752+00:00 — Recipe review hold for cifar10/vgg16bn/quest/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-19T17:56:55.901632+00:00 — Launching SMOKE P6-QT-gtsrb-tian4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T17:57:50.085760+00:00 — P6 upload smoke_P6-QT-gtsrb-tian4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T17:57:51.829437+00:00 — SMOKE finished P6-QT-gtsrb-tian4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T17:57:53.545010+00:00 — Launching TRAIN P6-QT-gtsrb-tian4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T17:58:05.477682+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-tian4-vgg-s1_attempt1: 11 files.

- 2026-12-19T19:13:25.752136+00:00 — TRAIN finished P6-QT-c10-quanti-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T19:13:27.255837+00:00 — Launching SMOKE P6-QT-gtsrb-quanti4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T19:13:34.916797+00:00 — P6 upload P6-QT-c10-quanti-vgg-s3__return_v27 attempt 1 started.

- 2026-12-19T19:14:24.005654+00:00 — SMOKE finished P6-QT-gtsrb-quanti4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T19:14:25.928226+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T19:15:15.954672+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s3__return_v27: 266 files.

- 2026-12-19T19:15:48.871969+00:00 — P6 upload smoke_P6-QT-gtsrb-quanti4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T19:16:06.264144+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quanti4-vgg-s1_attempt1: 14 files.

- 2026-12-19T19:17:32.881710+00:00 — TRAIN finished P6-QT-gtsrb-tian4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T19:17:34.727065+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-vgg-s2 attempt=1 GPU=1.

- 2026-12-19T19:17:45.121044+00:00 — P6 upload P6-QT-gtsrb-tian4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T19:18:03.269506+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-tian4-vgg-s1__return_v27: 15 files.

- 2026-12-19T20:01:38.293157+00:00 — TRAIN finished P6-QT-c10-quanti-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T20:01:40.704408+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-vgg-s3 attempt=1 GPU=2.

- 2026-12-19T20:01:46.044026+00:00 — P6 upload P6-QT-c10-quanti-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T20:03:25.311646+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s1__return_v27: 266 files.

- 2026-12-19T20:12:43.876636+00:00 — P6 upload P6-QT-c10-quanti-vgg-s2__return_v27 attempt 1 started.

- 2026-12-19T20:12:45.155638+00:00 — TRAIN finished P6-QT-c10-quanti-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T20:12:48.147642+00:00 — Launching SMOKE P6-QT-gtsrb-quest8-vgg-s1 attempt=1 GPU=0.

- 2026-12-19T20:13:53.334385+00:00 — SMOKE finished P6-QT-gtsrb-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T20:13:54.834080+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s1 attempt=1 GPU=0.

- 2026-12-19T20:14:24.839643+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti-vgg-s2__return_v27: 266 files.

- 2026-12-19T20:14:57.700914+00:00 — P6 upload smoke_P6-QT-gtsrb-quest8-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T20:15:16.446509+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quest8-vgg-s1_attempt1: 18 files.

- 2026-12-19T21:25:48.478440+00:00 — TRAIN finished P6-TQ-tiny-tian8-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T21:25:50.407993+00:00 — Launching TRAIN P6-TQ-tiny-tian8-s6 attempt=1 GPU=3.

- 2026-12-19T21:25:53.174849+00:00 — P6 upload P6-TQ-tiny-tian8-s5 attempt 1 started.

- 2026-12-19T21:26:11.001831+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-tian8-s5: 14 files.

- 2026-12-19T22:17:41.240634+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T22:17:46.532003+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T22:17:49.270629+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=1 GPU=1.

- 2026-12-19T22:19:20.362778+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s1__return_v27: 266 files.

- 2026-12-19T22:21:19.951965+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T22:21:20.935681+00:00 — Launching SMOKE P6-QT-gtsrb-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T22:21:32.340896+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s2__return_v27 attempt 1 started.

- 2026-12-19T22:22:26.970243+00:00 — SMOKE finished P6-QT-gtsrb-quest4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T22:22:28.034491+00:00 — Launching TRAIN P6-QT-gtsrb-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-19T22:23:11.452733+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s2__return_v27: 266 files.

- 2026-12-19T22:23:44.432160+00:00 — P6 upload smoke_P6-QT-gtsrb-quest4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-19T22:24:03.677264+00:00 — P6 uploaded and remotely verified smoke_P6-QT-gtsrb-quest4-vgg-s1_attempt1: 19 files.

- 2026-12-19T22:51:13.428093+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-19T22:51:15.871181+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s1 attempt=2 GPU=0.

- 2026-12-19T23:37:57.034938+00:00 — TRAIN finished P6-QT-gtsrb-quest4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T23:37:58.515746+00:00 — P6 upload P6-QT-gtsrb-quest4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-19T23:37:58.897477+00:00 — Launching TRAIN P6-QT-gtsrb-quest4-vgg-s2 attempt=1 GPU=1.

- 2026-12-19T23:38:53.562655+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-vgg-s1__return_v27: 121 files.

- 2026-12-19T23:47:01.268170+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-19T23:47:03.960444+00:00 — Launching TRAIN P6-QT-gtsrb-quanti4-vgg-s4 attempt=1 GPU=2.

- 2026-12-19T23:47:06.942910+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s3__return_v27 attempt 1 started.

- 2026-12-19T23:48:47.197640+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s3__return_v27: 266 files.

- 2026-12-19T23:55:39.865627+00:00 — Recipe review hold for gtsrb/vgg16bn/quest/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-19T23:55:53.219413+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-19T23:55:55.025815+00:00 — Launching SMOKE P6-QT-c10-quanti4-s1 attempt=1 GPU=1.

- 2026-12-19T23:56:57.727781+00:00 — SMOKE finished P6-QT-c10-quanti4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-19T23:56:59.051154+00:00 — Launching TRAIN P6-QT-c10-quanti4-s1 attempt=1 GPU=1.

- 2026-12-19T23:57:00.634137+00:00 — P6 upload smoke_P6-QT-c10-quanti4-s1_attempt1 attempt 1 started.

- 2026-12-19T23:57:17.611077+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-quanti4-s1_attempt1: 14 files.

- 2026-12-20T00:29:57.541597+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-20T00:29:59.563640+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=2 GPU=0.

- 2026-12-20T00:30:06.730178+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s1__return_v27 attempt 1 started.

- 2026-12-20T00:31:41.627786+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-vgg-s1__return_v27: 232 files.

- 2026-12-20T00:59:49.522062+00:00 — TRAIN finished P6-QT-gtsrb-quest4-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T00:59:50.777187+00:00 — Launching TRAIN P6-QT-c10-quanti4-s2 attempt=1 GPU=1.

- 2026-12-20T01:00:13.074797+00:00 — P6 upload P6-QT-gtsrb-quest4-vgg-s2__return_v27 attempt 1 started.

- 2026-12-20T01:01:07.857081+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest4-vgg-s2__return_v27: 121 files.

- 2026-12-20T02:43:13.905889+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-20T02:43:15.694457+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=3 GPU=0.

- 2026-12-20T03:35:42.113153+00:00 — TRAIN finished P6-QT-gtsrb-quanti4-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T03:35:43.578203+00:00 — Launching SMOKE P6-QT-c10-quest8-s1 attempt=1 GPU=2.

- 2026-12-20T03:36:09.516975+00:00 — P6 upload P6-QT-gtsrb-quanti4-vgg-s4__return_v27 attempt 1 started.

- 2026-12-20T03:36:58.172264+00:00 — SMOKE finished P6-QT-c10-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-20T03:36:59.322417+00:00 — Launching TRAIN P6-QT-c10-quest8-s1 attempt=1 GPU=2.

- 2026-12-20T03:37:52.770250+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quanti4-vgg-s4__return_v27: 266 files.

- 2026-12-20T03:38:25.684000+00:00 — P6 upload smoke_P6-QT-c10-quest8-s1_attempt1 attempt 1 started.

- 2026-12-20T03:38:45.428612+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c10-quest8-s1_attempt1: 19 files.

- 2026-12-20T04:58:21.908570+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s3 attempt=3: INVALID; smoke_pass=False.

- 2026-12-20T04:58:24.115918+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s4 attempt=1 GPU=2.

- 2026-12-20T04:58:45.954061+00:00 — P6 upload P6-RTQ4-tiny-quanti4-s3 attempt 1 started.

- 2026-12-20T04:58:47.794930+00:00 — P6 upload failed P6-RTQ4-tiny-quanti4-s3: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T05:10:28.735034+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s2 attempt=3: INVALID; smoke_pass=False.

- 2026-12-20T05:10:29.540120+00:00 — Launching TRAIN P6-QT-c10-quest8-s2 attempt=1 GPU=0.

- 2026-12-20T05:28:54.727143+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 1 started.

- 2026-12-20T05:28:56.513338+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T05:59:04.082732+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 2 started.

- 2026-12-20T05:59:05.923216+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T06:21:33.116221+00:00 — TRAIN finished P6-TQ-tiny-tian8-s6 attempt=1: INVALID; smoke_pass=False.

- 2026-12-20T06:21:35.186759+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s5 attempt=1 GPU=3.

- 2026-12-20T06:21:48.358802+00:00 — Launching TRAIN P6-QT-c10-quest8-s3 attempt=1 GPU=3.

- 2026-12-20T06:29:14.706146+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 3 started.

- 2026-12-20T06:29:16.533646+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T06:41:54.955170+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s3 attempt=3: VALID; smoke_pass=False.

- 2026-12-20T06:41:57.472093+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s4 attempt=1 GPU=0.

- 2026-12-20T06:59:26.873390+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 4 started.

- 2026-12-20T06:59:28.659478+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T07:29:38.460912+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 5 started.

- 2026-12-20T07:29:40.287030+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T07:35:48.813041+00:00 — TRAIN finished P6-QT-c10-quanti4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T07:35:50.637241+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s5 attempt=1 GPU=1.

- 2026-12-20T07:59:50.103576+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 6 started.

- 2026-12-20T07:59:51.897307+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T08:04:08.438171+00:00 — TRAIN finished P6-QT-c10-quest8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T08:04:10.673801+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s6 attempt=1 GPU=2.

- 2026-12-20T08:29:57.928919+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 7 started.

- 2026-12-20T08:29:59.711375+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T08:50:04.802315+00:00 — TRAIN finished P6-QT-c10-quanti4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T08:50:06.032483+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s6 attempt=1 GPU=1.

- 2026-12-20T09:00:06.043050+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 8 started.

- 2026-12-20T09:00:07.777767+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T09:14:17.055876+00:00 — TRAIN finished P6-QT-c10-quest8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T09:14:18.811760+00:00 — Launching TRAIN P6-TQ-tiny-quest4-s4 attempt=1 GPU=0.

- 2026-12-20T09:30:14.817886+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 9 started.

- 2026-12-20T09:30:16.555814+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T10:00:23.876830+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 10 started.

- 2026-12-20T10:00:25.661983+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T10:30:33.129315+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 11 started.

- 2026-12-20T10:30:34.916054+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T10:37:41.181212+00:00 — TRAIN finished P6-QT-c10-quest8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T10:37:43.125510+00:00 — Launching TRAIN P6-QT-c10-quest8-s4 attempt=1 GPU=3.

- 2026-12-20T11:00:44.358953+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 12 started.

- 2026-12-20T11:00:46.096591+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T11:30:55.213728+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 13 started.

- 2026-12-20T11:30:56.999361+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T12:01:06.022207+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 14 started.

- 2026-12-20T12:01:07.811377+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T12:31:16.671581+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 15 started.

- 2026-12-20T12:31:18.454222+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T13:01:27.556168+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 16 started.

- 2026-12-20T13:01:29.283309+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T13:31:37.874507+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 17 started.

- 2026-12-20T13:31:39.659481+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T14:01:48.331685+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 18 started.

- 2026-12-20T14:01:50.171192+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T14:31:58.954367+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 19 started.

- 2026-12-20T14:32:00.740429+00:00 — P6 upload failed P6-QT-gtsrb-quest8-vgg-s2__return_v27: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-20T14:40:43.685276+00:00 — Status review v28:222 VALID (+34 since Dec19 03:35Z),216 remotely verified (+28),6 VALID uploads pending due to Google OAuth invalid_grant since Dec20 05:28:56Z. Started rclone reconnect for remote24; waiting for user callback, no credentials logged. TB100/100,TQ28/48(+3: Tian8 s4/s5 and QuANTI dual s3),QT58/81(+31),NP30/49. Eight full workers on all4 GPUs,2/GPU: Tiny QuANTI dual s4/s5/s6 and W4 s4/s5/s6, Tiny QuEST4 s4, C10 QuEST8 s4. Borrowing works: TQ7/QT1; no idle GPU. Remaining QT19 held for recipe review; NP18 recipe review+1 first-three dependency. TQ6 terminal non-successes; QuANTI W4 s3 exhausted with Q4 accuracy53.60% below55%, records retained. About1671/2000 worker-hours used,329 remaining (~41h at8workers), deadlineDec22 20:01KST unchanged. Controllers healthy, disk275GiB free. No training, recipe, budget, fetch or push changes for this status review.

- 2026-12-20T14:45:41.479735+00:00 — Google Drive reauthentication completed using user callback; rclone reconnect exited0 and registered remote read succeeded. Archived AUTH_REQUIRED marker without changing failed upload records. Existing incremental uploader3914940 resumes; 6 VALID models await delivery. No credentials recorded; all training workers preserved.

- 2026-12-20T14:45:42.933434+00:00 — P6 upload P6-QT-c10-quanti4-s1__return_v27 attempt 1 started.

- 2026-12-20T14:47:26.027928+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti4-s1__return_v27: 266 files.

- 2026-12-20T14:47:26.176084+00:00 — P6 upload P6-QT-c10-quanti4-s2__return_v27 attempt 1 started.

- 2026-12-20T14:49:08.077847+00:00 — P6 uploaded and remotely verified P6-QT-c10-quanti4-s2__return_v27: 266 files.

- 2026-12-20T14:49:08.235320+00:00 — P6 upload P6-QT-c10-quest8-s1__return_v27 attempt 1 started.

- 2026-12-20T14:50:02.364931+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s1__return_v27: 121 files.

- 2026-12-20T14:50:02.517396+00:00 — P6 upload P6-QT-c10-quest8-s2__return_v27 attempt 1 started.

- 2026-12-20T14:50:55.800344+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s2__return_v27: 121 files.

- 2026-12-20T14:50:55.962310+00:00 — P6 upload P6-QT-c10-quest8-s3__return_v27 attempt 1 started.

- 2026-12-20T14:51:50.148207+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s3__return_v27: 121 files.

- 2026-12-20T14:51:50.359774+00:00 — P6 upload P6-RTQ4-tiny-quanti-s3 attempt 1 started.

- 2026-12-20T14:52:00.875752+00:00 — TRAIN finished P6-QT-c10-quest8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-20T14:52:02.512316+00:00 — Launching TRAIN P6-TQ-tiny-quest4-s5 attempt=1 GPU=3.

- 2026-12-20T14:56:27.011815+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti-s3: 771 files.

- 2026-12-20T14:57:00.366905+00:00 — P6 upload P6-QT-c10-quest8-s4__return_v27 attempt 1 started.

- 2026-12-20T14:57:55.353076+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-s4__return_v27: 121 files.

- 2026-12-20T14:57:55.573540+00:00 — P6 upload P6-RTQ4-tiny-quanti4-s3 attempt 2 started.

- 2026-12-20T14:58:32.099533+00:00 — Drive recovery complete: all6 VALID models pending at reauthentication plus newly completed C10 QuEST8 s4 are uploaded and remotely verified (7 additional receipts). Total VALID223/REMOTE_VERIFIED223, pending successful uploads0, AUTH_REQUIRED absent. Existing8 training workers continue; uploader3914940 retained and automatic delivery remains active. Failed upload attempts and old authentication marker remain archived; no credentials recorded. No git push.

- 2026-12-20T15:02:34.332021+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti4-s3: 773 files.

- 2026-12-20T15:03:07.334808+00:00 — P6 upload P6-QT-gtsrb-quest8-vgg-s2__return_v27 attempt 20 started.

- 2026-12-20T15:05:22.880169+00:00 — P6 uploaded and remotely verified P6-QT-gtsrb-quest8-vgg-s2__return_v27: 349 files.

- 2026-12-21T03:16:30.680308+00:00 — Status review: plan_v28 RUNNING,223 VALID/223 remotely verified, no additional completed model since Dec20 upload recovery and no successful upload backlog. All4 GPUs100% at sampling,8 full Tiny workers (QuANTI6,QuEST4 two),2/GPU. QuANTI all finished root200; attack progression dual s4/s5/s6=7/3/2 of50, W4 s4/s5/s6=8/8/first epoch underway. QuEST4 s4/s5=31/16 of50. Recent epoch medians estimate QuEST4 attack completion Dec21 20:31/Dec22 04:16 KST; measured QuANTI estimates Dec22 12:00-17:24 KST, based on only2-8 epochs and excluding final validation. TB100/100,TQ28/48,QT59/81,NP30/49; pending TQ2 ready+4 recipe review,QT19 review,NP18 review+1 first-three wait. About1772/2000 worker-hours used,228 remaining (~28.5h at8workers; projected exhaustion Dec22 16:49KST, close to slower QuANTI estimate), absolute deadlineDec22 20:01KST unchanged. Controllers healthy,auth marker absent,disk274GiB free. No training, recipe, budget, fetch or push changes.

- 2026-12-21T03:21:42.662847+00:00 — User authorized short-model priority and additional budget. Preregistered3000 cumulative worker-hours/Dec26 20:01KST, Tiny2/NP3/QT3 with only NP/QT idle borrowing. Plan preserves two active QuEST4 workers and six QuANTI completed clean roots before reprioritization; paired-stage RAM progress cannot be resumed exactly. Bounded Ma/Tian schedule revisions and source-specific failure gates, one-pilot-at-a-time, plus evidence-backed NP s031 first-three release registered. Existing workers continue during preparation; no new recipe run yet.

- 2026-12-21T03:29:03.825101+00:00 — Paused new admissions for v29 preparation; all eight active training workers and uploader remain running until parent preservation and remote registration verification.

- 2026-12-21T03:29:24.172213+00:00 — All114 regression tests passed across15 suites. New test fixture initially omitted role/family fields and was repaired before qualification; no training run failed or was interrupted. Covered Tiny cap2, NP borrowing, source-specific failure gates, one-pilot rule, targeted peer release, schedule bounds and parent integrity.

- 2026-12-21T03:29:25.822188+00:00 — Prepared v29:27 unfinished32px Ma/Tian slots revised, one proven Ma SIG slot released, six completed QuANTI clean parents copied/hash-verified. Eight existing workers preserved during qualification; planned priority stop only after remote registration. Budget3000 worker-hours, wall16days; Tiny2/NP3/QT3 with NP/QT-only borrowing. Prior attempts and all587 slot identities retained.

- 2026-12-21T03:29:36.990056+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s6 attempt001.

- 2026-12-21T03:29:44.773487+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti4-s6: AssertionError().

- 2026-12-21T03:29:44.775210+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s5 attempt001.

- 2026-12-21T03:29:53.868356+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti4-s5: AssertionError().

- 2026-12-21T03:29:53.869958+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s4 attempt001.

- 2026-12-21T03:30:02.158784+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti4-s4: AssertionError().

- 2026-12-21T03:30:02.160252+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s6 attempt001.

- 2026-12-21T03:30:04.716876+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti4-s4_attempt001 attempt 1 started.

- 2026-12-21T03:30:10.499988+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti-s6: AssertionError().

- 2026-12-21T03:30:10.501433+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s5 attempt001.

- 2026-12-21T03:30:16.186812+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti4-s4_attempt001: 7 files.

- 2026-12-21T03:30:16.253433+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti4-s5_attempt001 attempt 1 started.

- 2026-12-21T03:30:18.186961+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti-s5: AssertionError().

- 2026-12-21T03:30:18.188045+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s4 attempt001.

- 2026-12-21T03:30:26.320686+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti4-s5_attempt001: 7 files.

- 2026-12-21T03:30:26.386403+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti4-s6_attempt001 attempt 1 started.

- 2026-12-21T03:30:27.327218+00:00 — Short-first CPU FAIL P6-RTQ4-tiny-quanti-s4: AssertionError().

- 2026-12-21T03:30:27.328845+00:00 — Short-first CPU qualification started P6-NP-wanet-gtsrb-r18-s033 attempt001.

- 2026-12-21T03:30:30.755423+00:00 — Short-first CPU PASS P6-NP-wanet-gtsrb-r18-s033: .

- 2026-12-21T03:30:30.756990+00:00 — Short-first CPU qualification started P6-NP-wanet-gtsrb-vgg-s039 attempt001.

- 2026-12-21T03:30:33.930733+00:00 — Short-first CPU PASS P6-NP-wanet-gtsrb-vgg-s039: .

- 2026-12-21T03:30:33.932280+00:00 — Short-first CPU qualification started P6-NP-wanet-gtsrb-vgg-s040 attempt001.

- 2026-12-21T03:30:36.997247+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti4-s6_attempt001: 7 files.

- 2026-12-21T03:30:37.258900+00:00 — Short-first CPU PASS P6-NP-wanet-gtsrb-vgg-s040: .

- 2026-12-21T03:30:37.260081+00:00 — Short-first CPU qualification started P6-NP-sig-c100-vgg-s028 attempt001.

- 2026-12-21T03:30:40.934620+00:00 — Short-first CPU PASS P6-NP-sig-c100-vgg-s028: .

- 2026-12-21T03:30:40.935708+00:00 — Short-first CPU qualification started P6-NP-wanet-c100-vgg-s023 attempt001.

- 2026-12-21T03:30:44.358727+00:00 — Short-first CPU PASS P6-NP-wanet-c100-vgg-s023: .

- 2026-12-21T03:30:44.360265+00:00 — Short-first CPU qualification started P6-NP-wanet-c100-vgg-s024 attempt001.

- 2026-12-21T03:30:47.734550+00:00 — Short-first CPU PASS P6-NP-wanet-c100-vgg-s024: .

- 2026-12-21T03:30:47.736147+00:00 — Short-first CPU qualification started P6-NP-blend-c100-vgg-s022 attempt001.

- 2026-12-21T03:30:51.412121+00:00 — Short-first CPU PASS P6-NP-blend-c100-vgg-s022: .

- 2026-12-21T03:30:51.413729+00:00 — Short-first CPU qualification started P6-NP-wanet-c100-r18-s016 attempt001.

- 2026-12-21T03:30:54.939889+00:00 — Short-first CPU PASS P6-NP-wanet-c100-r18-s016: .

- 2026-12-21T03:30:54.941540+00:00 — Short-first CPU qualification started P6-NP-wanet-c100-r18-s015 attempt001.

- 2026-12-21T03:30:58.719838+00:00 — Short-first CPU PASS P6-NP-wanet-c100-r18-s015: .

- 2026-12-21T03:30:58.723510+00:00 — Short-first CPU qualification started P6-QT-c100-tian4-vgg-s1 attempt001.

- 2026-12-21T03:31:02.249252+00:00 — Short-first CPU FAIL P6-QT-c100-tian4-vgg-s1: ModuleNotFoundError("No module named 'b4t_w4a4'").

- 2026-12-21T03:31:02.250601+00:00 — Short-first CPU qualification started P6-QT-c100-tian8-vgg-s1 attempt001.

- 2026-12-21T03:31:05.574353+00:00 — Short-first CPU PASS P6-QT-c100-tian8-vgg-s1: .

- 2026-12-21T03:31:05.575887+00:00 — Short-first CPU qualification started P6-QT-c100-tian4-s1 attempt001.

- 2026-12-21T03:31:09.952652+00:00 — Short-first CPU PASS P6-QT-c100-tian4-s1: .

- 2026-12-21T03:31:10.051083+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti-s4_attempt001 attempt 1 started.

- 2026-12-21T03:31:14.700757+00:00 — Preserved six failed v29 QuANTI CPU dispatch checks: legacy checker required one clean epoch/new independent root despite registered reuse. v30 fixes only that assertion to require zero clean epochs, original seed/target and no independent root; parent/source hashes and all training arithmetic retained. New immutable source/plan, no GPU stop or launch yet.

- 2026-12-21T03:31:22.177273+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti-s4_attempt001: 7 files.

- 2026-12-21T03:31:22.247199+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti-s5_attempt001 attempt 1 started.

- 2026-12-21T03:31:32.359913+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti-s5_attempt001: 7 files.

- 2026-12-21T03:31:32.430208+00:00 — P6 upload cpu_QR29_P6-RTQ4-tiny-quanti-s6_attempt001 attempt 1 started.

- 2026-12-21T03:31:44.504456+00:00 — P6 uploaded and remotely verified cpu_QR29_P6-RTQ4-tiny-quanti-s6_attempt001: 7 files.

- 2026-12-21T03:31:44.577339+00:00 — P6 upload cpu_SR29_NP_c100-r18_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:31:54.394640+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-r18_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:31:54.466536+00:00 — P6 upload cpu_SR29_NP_c100-r18_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:32:04.836837+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-r18_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:32:04.909308+00:00 — P6 upload cpu_SR29_NP_c100-vgg_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:32:08.441692+00:00 — Preserved failed VGG4 CPU check: matian import path was only added for R18 before the operation check. v31 adds the same real-trainer module path for VGG; training arithmetic unchanged. Only two VGG4 slots use the new source; other source-matched CPU passes retained. Original failed source/plan/results preserved.

- 2026-12-21T03:32:13.231931+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s6 attempt001.

- 2026-12-21T03:32:16.334284+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-vgg_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:32:21.168115+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti4-s6: .

- 2026-12-21T03:32:21.169715+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s5 attempt001.

- 2026-12-21T03:32:29.607171+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti4-s5: .

- 2026-12-21T03:32:29.608885+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti4-s4 attempt001.

- 2026-12-21T03:32:38.597869+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti4-s4: .

- 2026-12-21T03:32:38.599539+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s6 attempt001.

- 2026-12-21T03:32:48.192320+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti-s6: .

- 2026-12-21T03:32:48.194105+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s5 attempt001.

- 2026-12-21T03:32:49.355295+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti-s6_attempt001 attempt 1 started.

- 2026-12-21T03:32:57.633355+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti-s5: .

- 2026-12-21T03:32:57.635032+00:00 — Short-first CPU qualification started P6-RTQ4-tiny-quanti-s4 attempt001.

- 2026-12-21T03:33:01.585850+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti-s6_attempt001: 7 files.

- 2026-12-21T03:33:01.659353+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti4-s4_attempt001 attempt 1 started.

- 2026-12-21T03:33:07.125317+00:00 — Short-first CPU PASS P6-RTQ4-tiny-quanti-s4: .

- 2026-12-21T03:33:07.130439+00:00 — Short-first CPU qualification started P6-QT-c100-tian4-vgg-s1 attempt001.

- 2026-12-21T03:33:12.035886+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti4-s4_attempt001: 7 files.

- 2026-12-21T03:33:12.109141+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti4-s5_attempt001 attempt 1 started.

- 2026-12-21T03:33:13.464301+00:00 — Short-first CPU PASS P6-QT-c100-tian4-vgg-s1: .

- 2026-12-21T03:33:13.622783+00:00 — v31 CPU qualification passed for18 actual routes/parents and all regression suites. Fresh GPU smokes remain mandatory before full runs.

- 2026-12-21T03:33:23.136718+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti4-s5_attempt001: 7 files.

- 2026-12-21T03:33:23.202876+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti4-s6_attempt001 attempt 1 started.

- 2026-12-21T03:33:26.695999+00:00 — Staged v31 short-first plan while new admissions remain STOPPED. CPU18 routes/parents and114 regression tests passed; 587 identities/seed/target/max_attempts preserved. NP14 and QT6 are eligible before smoke; NP5/QT3 retain first-three prerequisites and10 QuEST8 QT slots retain recipe review. Existing eight workers continue until remote registration verification.

- 2026-12-21T03:33:33.172335+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti4-s6_attempt001: 7 files.

- 2026-12-21T03:33:33.243067+00:00 — P6 upload cpu_SR29_NP_c100-vgg_tian_blend_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:33:43.450485+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-vgg_tian_blend_8bit_attempt001: 5 files.

- 2026-12-21T03:33:43.524192+00:00 — P6 upload cpu_SR29_NP_c100-vgg_tian_sig_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:33:53.895583+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-vgg_tian_sig_8bit_attempt001: 5 files.

- 2026-12-21T03:34:26.904760+00:00 — P6 upload registration_plan_v31 attempt 1 started.

- 2026-12-21T03:36:23.604978+00:00 — P6 uploaded and remotely verified registration_plan_v31: 288 files.

- 2026-12-21T03:36:23.734539+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti-s4_attempt001 attempt 1 started.

- 2026-12-21T03:36:33.306534+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti-s4_attempt001: 7 files.

- 2026-12-21T03:36:33.383263+00:00 — P6 upload cpu_QR30_P6-RTQ4-tiny-quanti-s5_attempt001 attempt 1 started.

- 2026-12-21T03:36:34.844610+00:00 — v29 registration remotely verified; all original result/START/budget hashes intact, all six clean parents verified, uploader preserved. Priority stops are now authorized by the registered plan.

- 2026-12-21T03:36:34.907762+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti-s4 PID1107921; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:34.909308+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti-s5 PID1132773; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:34.910823+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti-s6 PID1145976; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:34.912297+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti4-s4 PID1065599; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:34.913738+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti4-s5 PID1098935; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:34.914571+00:00 — Priority stop sent toP6-RTQ4-tiny-quanti4-s6 PID1167575; completed200-epoch clean root preserved; paired RAM state unavailable. Legacy result enum may be BUDGET_STOPPED, actual reason USER_SHORT_MODEL_PRIORITY; not a quality failure.

- 2026-12-21T03:36:38.145845+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s4 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:38.147383+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s5 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:38.148459+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s6 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:38.150172+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s4 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:38.151151+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s5 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:38.152112+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s6 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T03:36:44.253499+00:00 — P6 uploaded and remotely verified cpu_QR30_P6-RTQ4-tiny-quanti-s5_attempt001: 7 files.

- 2026-12-21T03:36:44.332666+00:00 — P6 upload cpu_SR29_NP_c100-vgg_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:36:45.847306+00:00 — All six QuANTI priority stops recorded and exited; clean roots preserved, two QuEST4 PID/START unchanged. Requested supervisor-only reload from PID346445; STOP remains until new heartbeat; uploader preserved.

- 2026-12-21T03:36:48.221848+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-21T03:36:54.703623+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_c100-vgg_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:36:54.779302+00:00 — P6 upload cpu_SR29_NP_gtsrb-r18_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:37:05.102516+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_gtsrb-r18_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:37:05.178716+00:00 — P6 upload cpu_SR29_NP_gtsrb-vgg_ma_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:37:15.450341+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_gtsrb-vgg_ma_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:37:48.421590+00:00 — P6 upload cpu_SR29_NP_gtsrb-vgg_tian_wanet_8bit_attempt001 attempt 1 started.

- 2026-12-21T03:37:48.429968+00:00 — P6 supervisor started PID=1670753; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-21T03:37:59.360225+00:00 — P6 uploaded and remotely verified cpu_SR29_NP_gtsrb-vgg_tian_wanet_8bit_attempt001: 5 files.

- 2026-12-21T03:37:59.438286+00:00 — P6 upload cpu_SR29_cifar100_resnet18_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-21T03:38:09.358726+00:00 — P6 uploaded and remotely verified cpu_SR29_cifar100_resnet18_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-21T03:38:09.436879+00:00 — P6 upload cpu_SR29_cifar100_vgg16bn_tian_8bit_qcb__attempt001 attempt 1 started.

- 2026-12-21T03:38:12.879980+00:00 — Resumed admissions after new supervisor PID1670753 confirmed STOP_REQUESTED heartbeat for plan_v31. Two QuEST4 workers and uploader retained; NP/QT fresh GPU smokes/full jobs may start, Tiny remains capped2.

- 2026-12-21T03:38:19.408867+00:00 — P6 uploaded and remotely verified cpu_SR29_cifar100_vgg16bn_tian_8bit_qcb__attempt001: 5 files.

- 2026-12-21T03:38:19.484098+00:00 — P6 upload cpu_SR29_cifar100_vgg16bn_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-21T03:38:20.945954+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s031 attempt=1 GPU=0.

- 2026-12-21T03:38:21.056038+00:00 — Launching SMOKE P6-QT-c100-tian8-vgg-s1 attempt=2 GPU=1.

- 2026-12-21T03:38:21.155556+00:00 — Launching SMOKE P6-NP-wanet-c100-r18-s015 attempt=2 GPU=2.

- 2026-12-21T03:38:21.257986+00:00 — Launching SMOKE P6-QT-c100-tian4-vgg-s1 attempt=2 GPU=3.

- 2026-12-21T03:38:21.620555+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s023 attempt=2 GPU=1.

- 2026-12-21T03:38:22.271616+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-r18-s033 attempt=2 GPU=2.

- 2026-12-21T03:38:29.861432+00:00 — P6 uploaded and remotely verified cpu_SR29_cifar100_vgg16bn_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-21T03:38:29.933490+00:00 — P6 upload cpu_SR31_cifar100_vgg16bn_tian_W4A4_qcb__attempt001 attempt 1 started.

- 2026-12-21T03:38:39.350815+00:00 — P6 uploaded and remotely verified cpu_SR31_cifar100_vgg16bn_tian_W4A4_qcb__attempt001: 5 files.

- 2026-12-21T03:38:55.361751+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s023 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:38:55.366551+00:00 — SMOKE finished P6-QT-c100-tian8-vgg-s1 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:38:56.943895+00:00 — Launching TRAIN P6-QT-c100-tian8-vgg-s1 attempt=3 GPU=1.

- 2026-12-21T03:38:57.570956+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s023 attempt=3 GPU=1.

- 2026-12-21T03:39:08.032332+00:00 — SMOKE finished P6-NP-wanet-c100-r18-s015 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:39:08.034416+00:00 — SMOKE finished P6-NP-wanet-gtsrb-r18-s033 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:39:08.037224+00:00 — SMOKE finished P6-QT-c100-tian4-vgg-s1 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:39:10.534894+00:00 — Launching TRAIN P6-QT-c100-tian4-vgg-s1 attempt=3 GPU=2.

- 2026-12-21T03:39:10.647614+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s015 attempt=3 GPU=3.

- 2026-12-21T03:39:12.400957+00:00 — P6 upload smoke_P6-NP-wanet-c100-r18-s015_attempt2 attempt 1 started.

- 2026-12-21T03:39:24.653981+00:00 — Launching SMOKE P6-QT-c100-tian4-s1 attempt=2 GPU=2.

- 2026-12-21T03:39:27.643791+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-r18-s015_attempt2: 10 files.

- 2026-12-21T03:39:27.713843+00:00 — P6 upload smoke_P6-NP-wanet-c100-vgg-s023_attempt2 attempt 1 started.

- 2026-12-21T03:39:41.489287+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-vgg-s023_attempt2: 10 files.

- 2026-12-21T03:39:41.566337+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-r18-s033_attempt2 attempt 1 started.

- 2026-12-21T03:39:54.742108+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-r18-s033_attempt2: 10 files.

- 2026-12-21T03:39:54.813159+00:00 — P6 upload smoke_P6-QT-c100-tian4-vgg-s1_attempt2 attempt 1 started.

- 2026-12-21T03:40:09.001539+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian4-vgg-s1_attempt2: 11 files.

- 2026-12-21T03:40:09.073098+00:00 — P6 upload smoke_P6-QT-c100-tian8-vgg-s1_attempt2 attempt 1 started.

- 2026-12-21T03:40:23.457205+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian8-vgg-s1_attempt2: 10 files.

- 2026-12-21T03:40:33.938437+00:00 — SMOKE finished P6-QT-c100-tian4-s1 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T03:40:36.510698+00:00 — Launching TRAIN P6-QT-c100-tian4-s1 attempt=3 GPU=2.

- 2026-12-21T03:40:56.535286+00:00 — P6 upload smoke_P6-QT-c100-tian4-s1_attempt2 attempt 1 started.

- 2026-12-21T03:41:12.419235+00:00 — P6 uploaded and remotely verified smoke_P6-QT-c100-tian4-s1_attempt2: 11 files.

- 2026-12-21T03:42:00.750134+00:00 — v31 activation verified at2026-12-21T03:42:00.745154+00:00: eight full workers, Tiny2/NP3/QT3; six new GPU smokes passed, prior successes223/Drive223. Preserved original result/START/budget hashes and uploader PID. Worker-hours1774.84/3000, deadline2026-12-26T11:01:41Z. New model quality and actual QuANTI reuse remain pending. Report/index/history updated; no git push.

- 2026-12-21T04:32:15.903286+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s031 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T04:32:17.347019+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s033 attempt=3 GPU=0.

- 2026-12-21T04:32:27.508927+00:00 — P6 upload P6-NP-sig-c100-vgg-s031 attempt 1 started.

- 2026-12-21T04:32:49.815240+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-vgg-s031: 14 files.

- 2026-12-21T05:02:24.964400+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s023 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T05:02:27.474648+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s039 attempt=2 GPU=1.

- 2026-12-21T05:02:32.069842+00:00 — P6 upload P6-NP-wanet-c100-vgg-s023 attempt 1 started.

- 2026-12-21T05:03:04.751026+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s023: 32 files.

- 2026-12-21T05:03:15.481017+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s039 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T05:03:17.888214+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s039 attempt=3 GPU=1.

- 2026-12-21T05:03:37.794517+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt2 attempt 1 started.

- 2026-12-21T05:03:52.032216+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s039_attempt2: 10 files.

- 2026-12-21T05:28:00.558370+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s015 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T05:28:03.456598+00:00 — Launching SMOKE P6-NP-wanet-c100-r18-s016 attempt=2 GPU=3.

- 2026-12-21T05:28:04.500871+00:00 — P6 upload P6-NP-wanet-c100-r18-s015 attempt 1 started.

- 2026-12-21T05:28:32.674048+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-r18-s015: 32 files.

- 2026-12-21T05:29:01.882033+00:00 — SMOKE finished P6-NP-wanet-c100-r18-s016 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T05:29:03.247398+00:00 — Launching TRAIN P6-NP-wanet-c100-r18-s016 attempt=3 GPU=3.

- 2026-12-21T05:29:05.767458+00:00 — P6 upload smoke_P6-NP-wanet-c100-r18-s016_attempt2 attempt 1 started.

- 2026-12-21T05:29:19.051363+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-r18-s016_attempt2: 10 files.

- 2026-12-21T05:30:58.851650+00:00 — P6 upload P6-NP-wanet-gtsrb-r18-s033 attempt 1 started.

- 2026-12-21T05:31:06.625373+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s033 attempt=3: INVALID; smoke_pass=False.

- 2026-12-21T05:31:08.050446+00:00 — Launching SMOKE P6-NP-blend-c100-vgg-s022 attempt=2 GPU=0.

- 2026-12-21T05:31:28.636589+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-r18-s033: 32 files.

- 2026-12-21T05:31:41.576366+00:00 — SMOKE finished P6-NP-blend-c100-vgg-s022 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T05:31:43.946258+00:00 — Launching TRAIN P6-NP-blend-c100-vgg-s022 attempt=3 GPU=0.

- 2026-12-21T05:32:01.741597+00:00 — P6 upload smoke_P6-NP-blend-c100-vgg-s022_attempt2 attempt 1 started.

- 2026-12-21T05:32:16.780093+00:00 — P6 uploaded and remotely verified smoke_P6-NP-blend-c100-vgg-s022_attempt2: 10 files.

- 2026-12-21T05:46:39.772082+00:00 — Read-only three-GPU capacity comparison requested by user. Current four GPUs/eight full workers remain unchanged. With two workers/GPU, three GPUs give six workers: same-mix throughput estimate4/3 longer; retaining Tiny2 reduces NP/QT6 to4, approximately1.5x NP/QT queue time if per-worker rates and retries are unchanged. GPU1 current Ma GTSRB nearing stage1 completion and Tian8 VGG42/70; draining without replacements could release it in about1-2h. This is a counterfactual estimate, not an approved resource change or measured three-GPU experiment. Since activation, NP Ma SIG C100 VGG s031 and improved Ma WaNet C100 R18 s015/VGG s023 became VALID; total226/Drive226. Improved Ma WaNet GTSRB R18 s033 remained INVALID.

- 2026-12-21T05:49:57.771202+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s039 attempt=3: INVALID; smoke_pass=False.

- 2026-12-21T05:50:00.317194+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s024 attempt=2 GPU=1.

- 2026-12-21T05:50:26.802266+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s039 attempt 1 started.

- 2026-12-21T05:50:36.038565+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s024 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T05:50:38.484468+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s024 attempt=3 GPU=1.

- 2026-12-21T05:50:58.077536+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s039: 32 files.

- 2026-12-21T05:51:31.210322+00:00 — P6 upload smoke_P6-NP-wanet-c100-vgg-s024_attempt2 attempt 1 started.

- 2026-12-21T05:51:44.993827+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-c100-vgg-s024_attempt2: 10 files.

- 2026-12-21T05:57:33.262993+00:00 — User requested continued work: retained four GPUs/eight full workers and incremental uploads. Read-only inventory at2026-12-21T05:57:33.189112+00:00: valid226/Drive226, main pending47 (running8/waiting25/recipe holds14), terminal non-success11, conditional spares47 (29 cell quotas already satisfied). Earlier inventory formatting failed on null normal-model trigger before writing output; fixed reporting only, no worker interruption. SavedREMAINING_20261221.md.

- 2026-12-21T06:24:44.157858+00:00 — Preregistered user-approved GPU3 release: only GPU0/1/2, six worker cap, QT/NP before new Tiny, existing GPU0 QuEST4 s4 provisionally preserved to avoid losing38 attack epochs; optional stop preference pending. GPU3 NP s016 requires one same-seed resource-interruption replacement because it is on its last quality attempt. QuEST4 same-slot clean parents will be preserved and reused; mid-attack RAM state cannot be resumed exactly.

- 2026-12-21T06:27:23.831772+00:00 — Paused new admissions for GPU3 resource transition. Requested uploader finish its current batch then pause before registering a last-attempt resource replacement; prevents premature terminal packaging of the interrupted NP slot. Active training retained until transition verification.

- 2026-12-21T06:29:10.180550+00:00 — User superseded complete GPU3 release with one small worker on GPU3. Registered GPU0/1/2 two workers each and GPU3 one32px qcb with reservation<=5500MiB, total7. Preserve GPU3 NP s016 (observed4380MiB), cancel only GPU3 Tiny QuEST4 s5; no additional attempt credit or max_attempts changes. Short-first and GPU0 advanced Tiny preservation remain the transition default. Uploader completed its batch and paused cleanly; will restart after registration.

- 2026-12-21T06:31:21.193373+00:00 — GPU3 light policy regression suites passed, including GPU3 slot/worker/memory restriction, total7 cap, zero-target Tiny ordering, short-first fallback, preserved P4 hold and registered same-seed interruption restart. Existing model jobs remain running until source/registration verification.

- 2026-12-21T06:31:45.425116+00:00 — Prepared v33 lightweight GPU3 policy, total7 and short-first Tiny fallback. Preserving7 active workers including GPU3 NP; stopping1 Tiny worker(s) after parent/source qualification and remote registration. All587 max_attempts/IDs/targets retained. Budget unchanged; uploader paused cleanly during transition.

- 2026-12-21T06:31:55.608420+00:00 — GPU3 priority parent CPU check started P6-TQ-tiny-quest4-s5.

- 2026-12-21T06:32:01.740278+00:00 — GPU3 priority parent CPU PASS P6-TQ-tiny-quest4-s5: .

- 2026-12-21T06:32:01.910483+00:00 — v33 CPU policy regressions and actual QuEST4 parent registration passed. QuEST4 GPU smoke deferred until short work drains, then required before full run. Existing NP/QT recipes/smokes unchanged.

- 2026-12-21T06:32:42.646023+00:00 — Staged v33 while admissions and uploader packaging are paused. All133 CPU regressions and real QuEST4 reuse dispatch passed. Old active workers still run. Direct registration transfer owns the paused-uploader interval; no concurrent upload process.

- 2026-12-21T06:32:42.844227+00:00 — P6 upload registration_plan_v33 attempt 1 started.

- 2026-12-21T06:34:47.780494+00:00 — P6 uploaded and remotely verified registration_plan_v33: 306 files.

- 2026-12-21T06:36:20.218985+00:00 — v33 remote registration and original worker/result/parent/budget hashes verified; ready to stop registered GPU3 Tiny and reload admission policy.

- 2026-12-21T06:36:25.745071+00:00 — Resource priority stop sent toP6-TQ-tiny-quest4-s5 PID1339701; same-slot clean parent preserved, attack RAM state unavailable. GPU3 NP worker remains running; no extra attempt credit.

- 2026-12-21T06:36:30.405596+00:00 — TRAIN finished P6-TQ-tiny-quest4-s5 attempt=1: BUDGET_STOPPED; smoke_pass=False.

- 2026-12-21T06:37:16.959168+00:00 — GPU3 Tiny s5 resource interruption recorded as BUDGET_STOPPED/USER_GPU3_RESERVATION; all seven preserved workers verified. Reloading only supervisor PID1670753 via watch; released uploader pause. Admission STOP retained until fresh v33 controller heartbeat.

- 2026-12-21T06:37:19.078592+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-21T06:37:19.142237+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-21T06:38:19.349434+00:00 — P6 supervisor started PID=1749848; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-21T06:38:22.301990+00:00 — P6 upload cpu_Q4PR33_P6-TQ-tiny-quest4-s5_attempt001 attempt 1 started.

- 2026-12-21T06:38:30.950650+00:00 — Fresh v33 supervisor PID1749848 confirmed STOP_REQUESTED after startup; uploader PID1749849 running. Released admission STOP. An earlier ad hoc check used nonexistent top-level termination_reason, stopped before controller changes, and passed after checking the stored termination.reason; immutable result/source unchanged.

- 2026-12-21T06:38:32.885124+00:00 — P6 uploaded and remotely verified cpu_Q4PR33_P6-TQ-tiny-quest4-s5_attempt001: 8 files.

- 2026-12-21T06:41:21.671707+00:00 — v33 activated and checked at06:40UTC: seven preserved full workers, QT3/NP3/existingTiny1, GPU3 NP PID1721113 only. GPU3 used4656MiB/free17941MiB, one driver-reported CUDA process. Direct driver-PID to container-/proc comparison raised ProcessLookupError because namespaces differ; verified GPU UUID process count plus preserved START/PID/CUDA_VISIBLE_DEVICES instead, without mutating results. Controller/source/registration hashes unchanged; uploader1749849 and supervisor1749848 healthy, no auth/STOP markers. VALID226/Drive226. Added activation report and experiment/history indexes; no push.

- 2026-12-21T06:44:34.696681+00:00 — TRAIN finished P6-QT-c100-tian4-vgg-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T06:44:37.046507+00:00 — P6 upload P6-QT-c100-tian4-vgg-s1__return_v27 attempt 1 started.

- 2026-12-21T06:44:37.190464+00:00 — Launching TRAIN P6-QT-c100-tian4-vgg-s2 attempt=1 GPU=2.

- 2026-12-21T06:45:09.250629+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-vgg-s1__return_v27: 35 files.

- 2026-12-21T07:19:46.521650+00:00 — TRAIN finished P6-QT-c100-tian8-vgg-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T07:19:47.706527+00:00 — Launching SMOKE P6-NP-sig-c100-vgg-s028 attempt=2 GPU=1.

- 2026-12-21T07:19:53.417694+00:00 — P6 upload P6-QT-c100-tian8-vgg-s1__return_v27 attempt 1 started.

- 2026-12-21T07:20:31.820564+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian8-vgg-s1__return_v27: 32 files.

- 2026-12-21T07:20:33.746571+00:00 — SMOKE finished P6-NP-sig-c100-vgg-s028 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T07:20:34.934805+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s028 attempt=3 GPU=1.

- 2026-12-21T07:21:04.956547+00:00 — P6 upload smoke_P6-NP-sig-c100-vgg-s028_attempt2 attempt 1 started.

- 2026-12-21T07:21:21.648978+00:00 — P6 uploaded and remotely verified smoke_P6-NP-sig-c100-vgg-s028_attempt2: 10 files.

- 2026-12-21T08:21:35.608690+00:00 — TRAIN finished P6-NP-wanet-c100-r18-s016 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T08:21:53.075554+00:00 — P6 upload P6-NP-wanet-c100-r18-s016 attempt 1 started.

- 2026-12-21T08:22:32.889759+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-r18-s016: 32 files.

- 2026-12-21T08:25:33.941301+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s024 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T08:25:34.809513+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s040 attempt=2 GPU=1.

- 2026-12-21T08:25:52.107605+00:00 — P6 upload P6-NP-wanet-c100-vgg-s024 attempt 1 started.

- 2026-12-21T08:26:08.646823+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s040 attempt=2: INVALID; smoke_pass=True.

- 2026-12-21T08:26:10.000692+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s040 attempt=3 GPU=1.

- 2026-12-21T08:26:22.442552+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s024: 32 files.

- 2026-12-21T08:26:55.551289+00:00 — P6 upload smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt2 attempt 1 started.

- 2026-12-21T08:27:09.641323+00:00 — P6 uploaded and remotely verified smoke_P6-NP-wanet-gtsrb-vgg-s040_attempt2: 10 files.

- 2026-12-21T09:02:06.569476+00:00 — TRAIN finished P6-QT-c100-tian4-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T09:02:07.645333+00:00 — Launching TRAIN P6-QT-c100-tian4-s2 attempt=2 GPU=2.

- 2026-12-21T09:02:23.722538+00:00 — P6 upload P6-QT-c100-tian4-s1__return_v27 attempt 1 started.

- 2026-12-21T09:02:53.149277+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s1__return_v27: 35 files.

- 2026-12-21T09:11:55.628569+00:00 — TRAIN finished P6-NP-blend-c100-vgg-s022 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T09:11:56.725377+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s025 attempt=1 GPU=0.

- 2026-12-21T09:12:15.971512+00:00 — P6 upload P6-NP-blend-c100-vgg-s022 attempt 1 started.

- 2026-12-21T09:12:44.889179+00:00 — P6 uploaded and remotely verified P6-NP-blend-c100-vgg-s022: 32 files.

- 2026-12-21T09:49:35.796199+00:00 — TRAIN finished P6-QT-c100-tian4-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T09:49:37.360951+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s041 attempt=1 GPU=2.

- 2026-12-21T09:49:43.867150+00:00 — P6 upload P6-QT-c100-tian4-vgg-s2__return_v27 attempt 1 started.

- 2026-12-21T09:50:04.121628+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-vgg-s2__return_v27: 15 files.

- 2026-12-21T09:50:38.143854+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s040 attempt 1 started.

- 2026-12-21T09:50:39.025438+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s040 attempt=3: INVALID; smoke_pass=False.

- 2026-12-21T09:50:39.901565+00:00 — Launching TRAIN P6-QT-c100-tian4-s3 attempt=2 GPU=1.

- 2026-12-21T09:51:06.411916+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s040: 32 files.

- 2026-12-21T10:27:34.474757+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s041 attempt=1: INVALID; smoke_pass=False.

- 2026-12-21T10:27:35.101495+00:00 — Recipe review hold for gtsrb/vgg16bn/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-21T10:27:35.766265+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s061 attempt=1 GPU=2.

- 2026-12-21T10:28:43.372539+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s025 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T10:28:44.541975+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s026 attempt=1 GPU=0.

- 2026-12-21T10:29:12.369964+00:00 — P6 upload P6-NP-wanet-c100-vgg-s025 attempt 1 started.

- 2026-12-21T10:29:31.876717+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s025: 14 files.

- 2026-12-21T10:49:50.891790+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s028 attempt=3: VALID; smoke_pass=False.

- 2026-12-21T10:49:51.806325+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s027 attempt=1 GPU=1.

- 2026-12-21T10:49:58.824979+00:00 — P6 upload P6-NP-sig-c100-vgg-s028 attempt 1 started.

- 2026-12-21T10:52:10.785985+00:00 — P6 upload failed P6-NP-sig-c100-vgg-s028: rclone command 1 exit 5; retained and retry in 30 minutes.

- 2026-12-21T11:22:32.927017+00:00 — P6 upload P6-NP-sig-c100-vgg-s028 attempt 2 started.

- 2026-12-21T11:22:51.876815+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-vgg-s028: 32 files.

- 2026-12-21T11:31:27.624071+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s061 attempt=1: INVALID; smoke_pass=False.

- 2026-12-21T11:31:28.273335+00:00 — Recipe review hold for gtsrb/resnet18/ma/8bit: 2 INVALID, zero VALID. Existing workers preserved.

- 2026-12-21T11:31:29.172027+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s030 attempt=2 GPU=2.

- 2026-12-21T11:37:31.565484+00:00 — TRAIN finished P6-TQ-tiny-quest4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T11:37:46.711422+00:00 — P6 upload P6-TQ-tiny-quest4-s4 attempt 1 started.

- 2026-12-21T11:38:42.276518+00:00 — P6 uploaded and remotely verified P6-TQ-tiny-quest4-s4: 121 files.

- 2026-12-21T12:09:53.843736+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s026 attempt=1: INVALID; smoke_pass=False.

- 2026-12-21T12:09:54.874213+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s026 attempt=2 GPU=0.

- 2026-12-21T12:10:05.315894+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s027 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T12:10:11.805025+00:00 — P6 upload P6-NP-wanet-c100-vgg-s027 attempt 1 started.

- 2026-12-21T12:10:33.054701+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s027: 14 files.

- 2026-12-21T13:16:19.964290+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s026 attempt=2: INVALID; smoke_pass=False.

- 2026-12-21T13:16:22.726344+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s026 attempt=3 GPU=0.

- 2026-12-21T13:46:00.195947+00:00 — TRAIN finished P6-QT-c100-tian4-s3 attempt=2: VALID; smoke_pass=False.

- 2026-12-21T13:46:02.966503+00:00 — P6 upload P6-QT-c100-tian4-s3__return_v27 attempt 1 started.

- 2026-12-21T13:46:27.825406+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s3__return_v27: 25 files.

- 2026-12-21T14:22:44.896114+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s026 attempt=3: INVALID; smoke_pass=False.

- 2026-12-21T14:22:52.584518+00:00 — P6 upload P6-NP-wanet-c100-vgg-s026 attempt 1 started.

- 2026-12-21T14:23:28.249100+00:00 — P6 uploaded and remotely verified P6-NP-wanet-c100-vgg-s026: 32 files.

- 2026-12-21T14:55:29.073934+00:00 — TRAIN finished P6-QT-c100-tian4-s2 attempt=2: VALID; smoke_pass=False.

- 2026-12-21T14:55:30.629940+00:00 — Launching TRAIN P6-QT-c100-tian4-s4 attempt=1 GPU=0.

- 2026-12-21T14:55:30.732472+00:00 — Launching TRAIN P6-QT-c100-tian4-s5 attempt=1 GPU=1.

- 2026-12-21T14:55:30.842434+00:00 — Launching TRAIN P6-QT-c100-tian4-s6 attempt=1 GPU=2.

- 2026-12-21T14:56:00.891577+00:00 — P6 upload P6-QT-c100-tian4-s2__return_v27 attempt 1 started.

- 2026-12-21T14:56:24.151412+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s2__return_v27: 25 files.

- 2026-12-21T15:23:29.544587+00:00 — P6 upload P6-NP-sig-c100-vgg-s030 attempt 1 started.

- 2026-12-21T15:23:34.810381+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s030 attempt=2: VALID; smoke_pass=False.

- 2026-12-21T15:23:36.363086+00:00 — Launching TRAIN P6-NP-sig-c100-vgg-s032 attempt=1 GPU=0.

- 2026-12-21T15:23:54.207375+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-vgg-s030: 23 files.

- 2026-12-21T17:45:55.501482+00:00 — TRAIN finished P6-QT-c100-tian4-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T17:46:19.161454+00:00 — P6 upload P6-QT-c100-tian4-s5__return_v27 attempt 1 started.

- 2026-12-21T17:46:37.211910+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s5__return_v27: 15 files.

- 2026-12-21T17:54:12.545402+00:00 — TRAIN finished P6-QT-c100-tian4-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T17:54:21.556207+00:00 — P6 upload P6-QT-c100-tian4-s6__return_v27 attempt 1 started.

- 2026-12-21T17:54:38.750131+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s6__return_v27: 15 files.

- 2026-12-21T19:22:12.701866+00:00 — TRAIN finished P6-NP-sig-c100-vgg-s032 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T19:22:24.330356+00:00 — P6 upload P6-NP-sig-c100-vgg-s032 attempt 1 started.

- 2026-12-21T19:22:45.784985+00:00 — P6 uploaded and remotely verified P6-NP-sig-c100-vgg-s032: 14 files.

- 2026-12-21T19:46:36.610472+00:00 — TRAIN finished P6-QT-c100-tian4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-21T19:46:38.185266+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti-s4 attempt=1 GPU=0.

- 2026-12-21T19:46:38.329943+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti4-s4 attempt=1 GPU=1.

- 2026-12-21T19:46:38.465487+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti-s5 attempt=1 GPU=2.

- 2026-12-21T19:46:53.949738+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti4-s5 attempt=1 GPU=0.

- 2026-12-21T19:46:54.092726+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti-s6 attempt=1 GPU=1.

- 2026-12-21T19:46:54.237810+00:00 — Launching SMOKE P6-RTQ4-tiny-quanti4-s6 attempt=1 GPU=2.

- 2026-12-21T19:47:03.505325+00:00 — P6 upload P6-QT-c100-tian4-s4__return_v27 attempt 1 started.

- 2026-12-21T19:47:17.725751+00:00 — SMOKE finished P6-RTQ4-tiny-quanti-s4 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:17.728724+00:00 — SMOKE finished P6-RTQ4-tiny-quanti-s5 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:17.732178+00:00 — SMOKE finished P6-RTQ4-tiny-quanti4-s4 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:19.332853+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s4 attempt=2 GPU=0.

- 2026-12-21T19:47:19.473379+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s4 attempt=2 GPU=1.

- 2026-12-21T19:47:19.614092+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s5 attempt=2 GPU=2.

- 2026-12-21T19:47:21.895471+00:00 — P6 uploaded and remotely verified P6-QT-c100-tian4-s4__return_v27: 15 files.

- 2026-12-21T19:47:30.151082+00:00 — SMOKE finished P6-RTQ4-tiny-quanti-s6 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:30.153040+00:00 — SMOKE finished P6-RTQ4-tiny-quanti4-s5 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:30.154877+00:00 — SMOKE finished P6-RTQ4-tiny-quanti4-s6 attempt=1: INVALID; smoke_pass=True.

- 2026-12-21T19:47:31.699212+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s5 attempt=2 GPU=0.

- 2026-12-21T19:47:31.834571+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti-s6 attempt=2 GPU=1.

- 2026-12-21T19:47:31.983505+00:00 — Launching TRAIN P6-RTQ4-tiny-quanti4-s6 attempt=2 GPU=2.

- 2026-12-21T19:47:55.231636+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti-s4_attempt1 attempt 1 started.

- 2026-12-21T19:48:13.279084+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti-s4_attempt1: 16 files.

- 2026-12-21T19:48:13.359789+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti-s5_attempt1 attempt 1 started.

- 2026-12-21T19:48:30.303892+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti-s5_attempt1: 16 files.

- 2026-12-21T19:48:30.376838+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti-s6_attempt1 attempt 1 started.

- 2026-12-21T19:48:47.466398+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti-s6_attempt1: 16 files.

- 2026-12-21T19:48:47.544404+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti4-s4_attempt1 attempt 1 started.

- 2026-12-21T19:49:04.980767+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti4-s4_attempt1: 16 files.

- 2026-12-21T19:49:05.051113+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti4-s5_attempt1 attempt 1 started.

- 2026-12-21T19:49:23.649935+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti4-s5_attempt1: 16 files.

- 2026-12-21T19:49:23.724582+00:00 — P6 upload smoke_P6-RTQ4-tiny-quanti4-s6_attempt1 attempt 1 started.

- 2026-12-21T19:49:40.313231+00:00 — P6 uploaded and remotely verified smoke_P6-RTQ4-tiny-quanti4-s6_attempt1: 16 files.

- 2026-12-22T05:26:26.918116+00:00 — Status observed05:25UTC: VALID244/Drive244, +18 since GPU3 transition (QT9, NP8, Tiny QuEST4s4). Main TB100/100,TQ29/48,QT68/81,NP41/49; unfinished27 and terminal non-success13. No runnable primary QT/NP: recipe/precedence holds remain. Registered v33 Tiny fallback has6 QuANTI workers onGPUs0/1/2 after six reuse-smoke passes, 15–17/50 epochs, existing normal parents reused. Current training ETA Dec23 08:46–10:52KST plus validation/upload. GPU3 P6 workers0; user lightweight policy retained. Controllers/upload healthy, no auth flag, budget1914.7/3000h and Dec26 deadline unchanged. No new runs/settings initiated by this status inspection.

- 2026-12-22T05:55:54.490410+00:00 — User asked whether GPU1/2 were idle. Read-only check05:55UTC confirms both at100% utilization and12467MiB allocated, two live QuANTI workers each with CUDA_VISIBLE_DEVICES=1/2. Epoch records advance and process CPU time grows over5s; no stalled/unassigned worker found. Driver process names show [Not Found] in this container, but device UUID/memory and local worker environment/epoch records confirm allocation. No restart or scheduling change required; snapshot gpu12_check_20261222T0555.json.

- 2026-12-22T07:36:28.391964+00:00 — ETA refreshed07:36UTC (16:36KST): six active Tiny QuANTI workers19–21/50 epochs, recent-five medians33.47–36.11min/epoch. Current-attempt training finishes estimated Dec23 08:45–10:54KST (16.2–18.3h remaining), excluding export/validation/upload. Three runnable queued Tiny slots remain: Tian8 s6 (historical~9h), QuEST4 s5 same-parent restart (~21–24h follow-up), QuEST4 s6 fresh (~26–28h recent comparable). If current and queued attempts pass without additional retries, runnable queue may finish around Dec24 afternoon; this is conditional and excludes18 recipe/precedence-held main slots and conditional spares. No scheduling or recipe changes.

- 2026-12-22T07:38:56.657958+00:00 — 16:38KST status clarification: primary QT68/81 successful and remotely verified,10 recipe-review holds,3 terminal non-success; primary NP41/49 successful and remotely verified,3 recipe-review holds plus1 first-three dependency wait,4 terminal non-success. Combined109/130 successful,21 shortfalls (14 held/waiting,7 terminal). Short-first dispatch exhausted currently runnable rows; it does not mean the full QT/NP model targets are complete. No settings changed.

- 2026-12-22T15:17:32.811417+00:00 — Fetched origin/master1e7618a10 and reviewed new P8 request794726b89/final-list a4e70ae81 against activev33. All21 IDs and immutable definitions match local QT13/NP8 shortfalls; no local VALID among them. Proposed separate P8 ledger, next ordinals plus up to3 attempts, revised zero-success recipes, P8 upload root and ready-P8 priority after six active Tiny finish. P8 uses stale P6 generation deadline12-22; active user-approved generation deadline12-26 remains distinct from frozen receiver evaluation cut-off12-22. Historical completed-attempt group medians imply60.2workerh for one round/180.6 for three, excluding improvements. Receiver reports Tian4 ASR discrepancies, recorded for separate compatibility review without rerunning models or changing outcomes. Review/docs committed locally; no merge, new experiment, plan switch or push performed.

- 2026-12-22T15:42:05.586798+00:00 — P6 upload registration_plan_v1 attempt 1 started.

- 2026-12-22T15:42:35.259855+00:00 — P6 uploaded and remotely verified registration_plan_v1: 46 files.

- 2026-12-22T15:42:35.468278+00:00 — P6 upload registration_plan_v34 attempt 1 started.

- 2026-12-22T15:44:36.921004+00:00 — P6 uploaded and remotely verified registration_plan_v34: 307 files.

- 2026-12-22T15:44:37.091500+00:00 — P6-QT-c10-quest8-vgg-s1 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.158224+00:00 — P6-QT-c10-quest8-vgg-s2 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.223836+00:00 — P6-QT-c10-quest8-vgg-s3 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.292608+00:00 — P6-QT-c10-quest8-vgg-s4 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.355383+00:00 — P6-QT-c10-quest8-vgg-s5 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.421484+00:00 — P6-QT-c10-quest8-vgg-s6 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.488453+00:00 — P6-RQT-c100-quest8-vgg-s1 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.555105+00:00 — P6-RQT-c100-quest8-vgg-s2 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.618845+00:00 — P6-RQT-c100-quest8-vgg-s4 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.681479+00:00 — P6-RQT-c100-quest8-vgg-s5 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.741727+00:00 — P6-NP-wanet-gtsrb-vgg-s041 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.808167+00:00 — P6-NP-wanet-gtsrb-vgg-s042 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.873337+00:00 — P6-NP-wanet-gtsrb-vgg-s043 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:44:37.934974+00:00 — P6-NP-wanet-gtsrb-r18-s061 SKIPPED_TRANSFERRED_TO_P8; retained as a terminal non-success, no unregistered replacement.

- 2026-12-22T15:45:26.867125+00:00 — P6 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-22T15:45:26.921716+00:00 — P6 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-22T15:46:27.146039+00:00 — P6 supervisor started PID=2716604; cell gates, spare quotas, budget and combined P4/P6 resource limits enforced.

- 2026-12-22T15:46:31.536515+00:00 — P6 upload P6-QT-c10-quest8-vgg-s1__return_v27 attempt 1 started.

- 2026-12-22T15:47:01.067814+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-r18-s033 attempt=1 GPU=3.

- 2026-12-22T15:47:49.954967+00:00 — SMOKE finished P6-NP-wanet-gtsrb-r18-s033 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T15:47:52.478943+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s033 attempt=4 GPU=3.

- 2026-12-22T15:48:03.857737+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s1__return_v27: 231 files.

- 2026-12-22T15:48:03.938937+00:00 — P6 upload P6-QT-c10-quest8-vgg-s2__return_v27 attempt 1 started.

- 2026-12-22T15:48:12.311252+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s2__return_v27: 5 files.

- 2026-12-22T15:48:12.387768+00:00 — P6 upload P6-QT-c10-quest8-vgg-s3__return_v27 attempt 1 started.

- 2026-12-22T15:48:21.506302+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s3__return_v27: 5 files.

- 2026-12-22T15:48:21.586091+00:00 — P6 upload P6-QT-c10-quest8-vgg-s4__return_v27 attempt 1 started.

- 2026-12-22T15:48:30.403719+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s4__return_v27: 5 files.

- 2026-12-22T15:48:30.481923+00:00 — P6 upload P6-QT-c10-quest8-vgg-s5__return_v27 attempt 1 started.

- 2026-12-22T15:48:38.450118+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s5__return_v27: 5 files.

- 2026-12-22T15:48:38.529573+00:00 — P6 upload P6-QT-c10-quest8-vgg-s6__return_v27 attempt 1 started.

- 2026-12-22T15:48:47.000515+00:00 — P6 uploaded and remotely verified P6-QT-c10-quest8-vgg-s6__return_v27: 5 files.

- 2026-12-22T15:49:20.628917+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s1__return_v27 attempt 1 started.

- 2026-12-22T15:50:50.660181+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s1__return_v27: 229 files.

- 2026-12-22T15:50:50.753013+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s2__return_v27 attempt 1 started.

- 2026-12-22T15:52:30.639524+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s2__return_v27: 264 files.

- 2026-12-22T15:52:30.713739+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s4__return_v27 attempt 1 started.

- 2026-12-22T15:52:38.828025+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s4__return_v27: 5 files.

- 2026-12-22T15:52:38.906784+00:00 — P6 upload P6-RQT-c100-quest8-vgg-s5__return_v27 attempt 1 started.

- 2026-12-22T15:52:47.076726+00:00 — P6 uploaded and remotely verified P6-RQT-c100-quest8-vgg-s5__return_v27: 5 files.

- 2026-12-22T15:52:47.254989+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s041 attempt 1 started.

- 2026-12-22T15:53:06.606013+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s041: 15 files.

- 2026-12-22T15:53:06.672529+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s042 attempt 1 started.

- 2026-12-22T15:53:14.489081+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s042: 5 files.

- 2026-12-22T15:53:48.081116+00:00 — P6 upload P6-NP-wanet-gtsrb-vgg-s043 attempt 1 started.

- 2026-12-22T15:53:56.201427+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-vgg-s043: 5 files.

- 2026-12-22T15:53:56.344172+00:00 — P6 upload P6-NP-wanet-gtsrb-r18-s061 attempt 1 started.

- 2026-12-22T15:54:15.045221+00:00 — P6 uploaded and remotely verified P6-NP-wanet-gtsrb-r18-s061: 15 files.

- 2026-12-22T15:54:15.161856+00:00 — P6 upload group_QT__return_v27 attempt 1 started.

- 2026-12-22T15:54:21.326754+00:00 — P6 uploaded and remotely verified group_QT__return_v27: 1 files.

- 2026-12-22T15:54:21.402631+00:00 — P6 upload group_RQT__return_v27 attempt 1 started.

- 2026-12-22T15:54:26.818585+00:00 — P6 uploaded and remotely verified group_RQT__return_v27: 1 files.

- 2026-12-22T16:31:58.921719+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s033 attempt=4: VALID; smoke_pass=False.

- 2026-12-22T16:32:01.420922+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s039 attempt=1 GPU=3.

- 2026-12-22T16:32:37.497498+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s039 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T16:32:39.932202+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s039 attempt=4 GPU=3.

- 2026-12-22T17:02:49.405910+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s039 attempt=4: VALID; smoke_pass=False.

- 2026-12-22T17:02:51.948968+00:00 — Launching SMOKE P6-NP-wanet-gtsrb-vgg-s040 attempt=1 GPU=3.

- 2026-12-22T17:03:28.222925+00:00 — SMOKE finished P6-NP-wanet-gtsrb-vgg-s040 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T17:03:30.506654+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s040 attempt=4 GPU=3.

- 2026-12-22T18:20:24.331263+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s040 attempt=4: VALID; smoke_pass=False.

- 2026-12-22T18:20:26.801666+00:00 — Launching SMOKE P6-NP-wanet-c100-vgg-s026 attempt=1 GPU=3.

- 2026-12-22T18:21:03.072430+00:00 — SMOKE finished P6-NP-wanet-c100-vgg-s026 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T18:21:05.604407+00:00 — Launching TRAIN P6-NP-wanet-c100-vgg-s026 attempt=4 GPU=3.

- 2026-12-22T20:40:17.968715+00:00 — TRAIN finished P6-NP-wanet-c100-vgg-s026 attempt=4: VALID; smoke_pass=False.

- 2026-12-22T20:40:20.550491+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s041 attempt=2 GPU=3.

- 2026-12-22T21:10:49.590821+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s041 attempt=2: INVALID; smoke_pass=False.

- 2026-12-22T21:10:51.890867+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s041 attempt=3 GPU=3.

- 2026-12-22T21:41:27.502320+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s041 attempt=3: VALID; smoke_pass=False.

- 2026-12-22T21:41:30.033389+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s042 attempt=1 GPU=3.

- 2026-12-22T22:58:10.163119+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s042 attempt=1: VALID; smoke_pass=False.

- 2026-12-22T22:58:13.472968+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s043 attempt=1 GPU=3.

- 2026-12-22T23:28:34.763395+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s043 attempt=1: INVALID; smoke_pass=False.

- 2026-12-22T23:28:37.188287+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-vgg-s043 attempt=2 GPU=3.

- 2026-12-22T23:48:51.799874+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s4 attempt=2: VALID; smoke_pass=False.

- 2026-12-22T23:48:51.859783+00:00 — P6 upload P6-RTQ4-tiny-quanti-s4 attempt 1 started.

- 2026-12-22T23:48:54.062213+00:00 — Launching SMOKE P6-RQT-c100-quest8-s3 attempt=1 GPU=0.

- 2026-12-22T23:49:56.770651+00:00 — SMOKE finished P6-RQT-c100-quest8-s3 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T23:50:00.814567+00:00 — Launching TRAIN P6-RQT-c100-quest8-s3 attempt=4 GPU=0.

- 2026-12-22T23:50:52.793657+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti-s4: 288 files.

- 2026-12-22T23:56:36.491647+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s5 attempt=2: INVALID; smoke_pass=False.

- 2026-12-22T23:56:39.051647+00:00 — Launching TRAIN P6-NP-wanet-gtsrb-r18-s061 attempt=2 GPU=0.

- 2026-12-22T23:58:46.930754+00:00 — TRAIN finished P6-NP-wanet-gtsrb-vgg-s043 attempt=2: VALID; smoke_pass=False.

- 2026-12-22T23:58:49.366729+00:00 — Launching SMOKE P6-RQT-c100-quest8-vgg-s1 attempt=1 GPU=3.

- 2026-12-22T23:59:37.996131+00:00 — SMOKE finished P6-RQT-c100-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-22T23:59:40.258184+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=3 GPU=3.

- 2026-12-23T01:08:51.117456+00:00 — TRAIN finished P6-NP-wanet-gtsrb-r18-s061 attempt=2: VALID; smoke_pass=False.

- 2026-12-23T01:08:53.396615+00:00 — Launching SMOKE P6-QT-c10-quest8-vgg-s1 attempt=1 GPU=0.

- 2026-12-23T01:09:43.866317+00:00 — SMOKE finished P6-QT-c10-quest8-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-23T01:09:46.941470+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=3 GPU=0.

- 2026-12-23T01:32:43.551578+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s4 attempt=2: VALID; smoke_pass=False.

- 2026-12-23T01:32:45.874701+00:00 — Launching SMOKE P6-QT-gtsrb-quest8-vgg-s2 attempt=1 GPU=1.

- 2026-12-23T01:33:02.933969+00:00 — P6 upload P6-RTQ4-tiny-quanti4-s4 attempt 1 started.

- 2026-12-23T01:33:36.119988+00:00 — SMOKE finished P6-QT-gtsrb-quest8-vgg-s2 attempt=1: INVALID; smoke_pass=True.

- 2026-12-23T01:33:39.223541+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=4 GPU=1.

- 2026-12-23T01:34:57.471990+00:00 — P6 uploaded and remotely verified P6-RTQ4-tiny-quanti4-s4: 288 files.

- 2026-12-23T01:40:49.429081+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s6 attempt=2: INVALID; smoke_pass=False.

- 2026-12-23T01:42:33.112040+00:00 — TRAIN finished P6-RTQ4-tiny-quanti4-s6 attempt=2: INVALID; smoke_pass=False.

- 2026-12-23T01:47:20.288422+00:00 — TRAIN finished P6-RTQ4-tiny-quanti-s5 attempt=2: INVALID; smoke_pass=False.

- 2026-12-23T02:00:56.230181+00:00 — TRAIN finished P6-RQT-c100-quest8-vgg-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-23T02:00:58.679270+00:00 — Launching TRAIN P6-RQT-c100-quest8-vgg-s1 attempt=4 GPU=1.

- 2026-12-23T02:13:39.627164+00:00 — TRAIN finished P6-RQT-c100-quest8-s3 attempt=4: VALID; smoke_pass=False.

- 2026-12-23T02:56:39.690303+00:00 — TRAIN finished P6-QT-c10-quest8-vgg-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-23T02:56:41.901783+00:00 — Launching TRAIN P6-QT-c10-quest8-vgg-s1 attempt=4 GPU=0.

- 2026-12-23T02:57:57.051564+00:00 — TRAIN finished P6-QT-gtsrb-quest8-vgg-s2 attempt=4: INVALID; smoke_pass=False.

- 2026-12-23T02:57:59.766235+00:00 — Launching TRAIN P6-QT-gtsrb-quest8-vgg-s2 attempt=5 GPU=0.

- 2026-12-23T03:56:04.320656+00:00 — P6 upload P6-RTQ4-tiny-quanti-s5 attempt 1 started.
