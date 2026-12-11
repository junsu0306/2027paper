# P4 LOG (UTC, 덧붙이기만)

- 2026-12-06T14:59Z 받는 쪽(2080 Ti)이 요청을 작성했습니다(사용자 승인 2026-12-06, REQUEST.md 첫 줄). REQUEST.md, prediction.md, SLOTS.json(132 슬롯: V 103, F 15, MB 14), make_slots.py. 근거는 2026-12-05T16:10Z 받는 쪽 Drive 감사(P3 기록 42개, 기록 없음 10)와 Data MODEL_MANIFEST.csv(정상 레시피, 정확도 하한, 데이터 해시)입니다. A5000 작업은 아직 시작 전입니다.

- 2026-12-07T03:02:48.105477+00:00 A5000 planning audit for the user request to inspect latest commits and make a training plan. Fetched origin/master 2f118887 and merged without conflicts; request commit fb3d0aef. P2 46 VALID/19 exhausted, all 65 slot payloads remote-verified. P3 45 VALID/5 exhausted/2 smoke-skipped, all 52 slot payloads and campaign summary remote-verified; generation complete 2026-12-05T15:53:58Z, delivery complete 16:23:39Z. All ten F slots marked missing by the receiver audit are already VALID and uploaded; no retraining planned. Registered denominator remains 132, new candidates 122 (V103/F5/MB14), stage counts 3/76/8/27/2/6. CIFAR-100 npz and split hashes match the request. Existing catalog lacks CIFAR-100 QuEST-8; retain that coverage gap. POCFILL source uses FP80+QAT20 for GTSRB/C100 EFRAP normals, versus P3 FP40+QAT20; full path diagnosis remains prerequisite. Planned H calibration fix uses registered quant_cal instead of oversampling TRAIN dev. Added PLAN_20261207.md, READINESS_20261207.json and dated prediction supplement. Optional P4 budget preference question sent: 24h first-window proposal versus request 96h/640 worker-hours; no new budget armed. Metadata-only checks passed (slot reproducibility, counts, target rules, partitions). No P4 CPU model qualification, GPU smoke, training, or detector run performed.

- 2026-12-07T03:20:35.084565+00:00 — User approved execution of the committed P4 plan ("그럼 진행해줘"). Adopt its default 24-hour/192 worker-hour hard limit from first GPU smoke; no automatic extension. Preparing isolated P4 implementation; preserve P2/P3 and all ten already-delivered P3 slots. No new GPU task has started.

- 2026-12-07T03:31:56.297862+00:00 — P4 실행기 구현: EFRAP uint8 보정 계약과 원래 FP80 spec 복원; STL quant_cal 보정; 10개 P3 참조 제외; 역할 분리·독립 부모·stage/round 한도·24시간 종료·F 전달 경로 구현. MobileNetV2 ReLU6 및 마지막 공간 단계 대응은 DIAGNOSIS에 실행 전 고정. 다음은 CPU qualification이며 GPU 타이머는 시작하지 않았다.

- 2026-12-07T03:32:05.583398+00:00 — P4 prepared plan_v1.json: 132 registrations, 10 verified P3 references, 122 new candidates. Sources copied and hashed; no GPU timer started.

- 2026-12-07T03:32:11.102679+00:00 — P4 CPU qualification start P3-H-tian8-s1 attempt001.

- 2026-12-07T03:32:11.102829+00:00 — P4 CPU qualification start P4-F-gtsrb-qat-efrap4-s1 attempt001.

- 2026-12-07T03:32:14.777474+00:00 — P4 CPU qualification PASS P3-H-tian8-s1: .

- 2026-12-07T03:32:14.779425+00:00 — P4 CPU qualification start P4-V-c10-quest4-s1 attempt001.

- 2026-12-07T03:32:15.530058+00:00 — P4 CPU qualification PASS P4-F-gtsrb-qat-efrap4-s1: .

- 2026-12-07T03:32:15.532036+00:00 — P4 CPU qualification start P4-V-c10-quest8-s1 attempt001.

- 2026-12-07T03:32:18.654125+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-s1: .

- 2026-12-07T03:32:18.655898+00:00 — P4 CPU qualification start P4-V-c10-ma8-s1 attempt001.

- 2026-12-07T03:32:19.206520+00:00 — P4 CPU qualification PASS P4-V-c10-quest8-s1: .

- 2026-12-07T03:32:19.208382+00:00 — P4 CPU qualification start P4-V-c10-ma4-s1 attempt001.

- 2026-12-07T03:32:21.728547+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-s1: .

- 2026-12-07T03:32:21.730378+00:00 — P4 CPU qualification start P4-V-c10-tian8-s1 attempt001.

- 2026-12-07T03:32:22.281071+00:00 — P4 CPU qualification PASS P4-V-c10-ma4-s1: .

- 2026-12-07T03:32:22.282823+00:00 — P4 CPU qualification start P4-V-c10-tian4-s1 attempt001.

- 2026-12-07T03:32:24.852581+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-s1: .

- 2026-12-07T03:32:24.854330+00:00 — P4 CPU qualification start P4-V-c10-quanti-s1 attempt001.

- 2026-12-07T03:32:25.153464+00:00 — P4 CPU qualification PASS P4-V-c10-tian4-s1: .

- 2026-12-07T03:32:25.154937+00:00 — P4 CPU qualification start P4-V-c10-quest4-vgg-s1 attempt001.

- 2026-12-07T03:32:26.473404+00:00 — P4 CPU qualification FAIL P4-V-c10-quanti-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:32:26.475266+00:00 — P4 CPU qualification start P4-V-c10-quanti-vgg-s1 attempt001.

- 2026-12-07T03:32:28.044248+00:00 — P4 CPU qualification FAIL P4-V-c10-quanti-vgg-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:32:28.045481+00:00 — P4 CPU qualification start P4-V-c10-ma8-blend-s1 attempt001.

- 2026-12-07T03:32:28.979233+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-vgg-s1: .

- 2026-12-07T03:32:28.980952+00:00 — P4 CPU qualification start P4-V-c10-tian8-blend-s1 attempt001.

- 2026-12-07T03:32:31.217688+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-blend-s1: .

- 2026-12-07T03:32:31.219573+00:00 — P4 CPU qualification start P4-V-c10-ma8-sig-s1 attempt001.

- 2026-12-07T03:32:32.153330+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-blend-s1: .

- 2026-12-07T03:32:32.155096+00:00 — P4 CPU qualification start P4-V-c10-ma8-wanet-s1 attempt001.

- 2026-12-07T03:32:34.141302+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-sig-s1: .

- 2026-12-07T03:32:34.143165+00:00 — P4 CPU qualification start P4-V-c10-tian8-wanet-s1 attempt001.

- 2026-12-07T03:32:35.226955+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-wanet-s1: .

- 2026-12-07T03:32:35.228778+00:00 — P4 CPU qualification start P4-V-c10-plain-s1 attempt001.

- 2026-12-07T03:32:37.215542+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-wanet-s1: .

- 2026-12-07T03:32:37.217154+00:00 — P4 CPU qualification start P4-V-c10-adam-s1 attempt001.

- 2026-12-07T03:32:38.451733+00:00 — P4 CPU qualification PASS P4-V-c10-plain-s1: .

- 2026-12-07T03:32:38.453568+00:00 — P4 CPU qualification start P4-V-c10-sgd200-s1 attempt001.

- 2026-12-07T03:32:40.338946+00:00 — P4 CPU qualification PASS P4-V-c10-adam-s1: .

- 2026-12-07T03:32:40.340719+00:00 — P4 CPU qualification start P4-V-c10-ls-s1 attempt001.

- 2026-12-07T03:32:41.575421+00:00 — P4 CPU qualification PASS P4-V-c10-sgd200-s1: .

- 2026-12-07T03:32:41.576553+00:00 — P4 CPU qualification start P4-V-c10-qatw8-s1 attempt001.

- 2026-12-07T03:32:43.412562+00:00 — P4 CPU qualification PASS P4-V-c10-ls-s1: .

- 2026-12-07T03:32:43.414416+00:00 — P4 CPU qualification start P4-V-c10-qatiao4-s1 attempt001.

- 2026-12-07T03:32:44.698020+00:00 — P4 CPU qualification PASS P4-V-c10-qatw8-s1: .

- 2026-12-07T03:32:44.699900+00:00 — P4 CPU qualification start P4-V-c10-qatefrap4-s1 attempt001.

- 2026-12-07T03:32:46.837766+00:00 — P4 CPU qualification PASS P4-V-c10-qatiao4-s1: .

- 2026-12-07T03:32:46.839501+00:00 — P4 CPU qualification start P4-V-c10-cleanparent-quest-s1 attempt001.

- 2026-12-07T03:32:48.423755+00:00 — P4 CPU qualification FAIL P4-V-c10-qatefrap4-s1: KeyError('cifar10_v1').

- 2026-12-07T03:32:48.425658+00:00 — P4 CPU qualification start P4-V-c10-plain-vgg-s1 attempt001.

- 2026-12-07T03:32:50.563231+00:00 — P4 CPU qualification PASS P4-V-c10-cleanparent-quest-s1: .

- 2026-12-07T03:32:50.565140+00:00 — P4 CPU qualification start P4-V-c10-qatiao4-vgg-s1 attempt001.

- 2026-12-07T03:32:51.597625+00:00 — P4 CPU qualification PASS P4-V-c10-plain-vgg-s1: .

- 2026-12-07T03:32:51.598819+00:00 — P4 CPU qualification start P4-V-c10-quest4-clean-s1 attempt001.

- 2026-12-07T03:32:53.938428+00:00 — P4 CPU qualification PASS P4-V-c10-qatiao4-vgg-s1: .

- 2026-12-07T03:32:53.939678+00:00 — P4 CPU qualification start P4-V-c10-tian8-clean-s1 attempt001.

- 2026-12-07T03:32:55.522194+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-clean-s1: .

- 2026-12-07T03:32:55.524047+00:00 — P4 CPU qualification start P4-V-c10-quanti4-clean-s1 attempt001.

- 2026-12-07T03:32:57.211646+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-clean-s1: .

- 2026-12-07T03:32:57.212890+00:00 — P4 CPU qualification start P4-V-c100-quest4-s1 attempt001.

- 2026-12-07T03:32:59.998969+00:00 — P4 CPU qualification PASS P4-V-c10-quanti4-clean-s1: .

- 2026-12-07T03:33:00.000917+00:00 — P4 CPU qualification start P4-V-c100-ma8-s1 attempt001.

- 2026-12-07T03:33:00.985909+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-s1: .

- 2026-12-07T03:33:00.987729+00:00 — P4 CPU qualification start P4-V-c100-ma4-s1 attempt001.

- 2026-12-07T03:33:03.023451+00:00 — P4 CPU qualification PASS P4-V-c100-ma8-s1: .

- 2026-12-07T03:33:03.025054+00:00 — P4 CPU qualification start P4-V-c100-tian8-s1 attempt001.

- 2026-12-07T03:33:04.009650+00:00 — P4 CPU qualification PASS P4-V-c100-ma4-s1: .

- 2026-12-07T03:33:04.011287+00:00 — P4 CPU qualification start P4-V-c100-tian4-s1 attempt001.

- 2026-12-07T03:33:06.299049+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-s1: .

- 2026-12-07T03:33:06.300715+00:00 — P4 CPU qualification start P4-V-c100-quanti-s1 attempt001.

- 2026-12-07T03:33:07.184243+00:00 — P4 CPU qualification PASS P4-V-c100-tian4-s1: .

- 2026-12-07T03:33:07.186171+00:00 — P4 CPU qualification start P4-V-c100-quest4-vgg-s1 attempt001.

- 2026-12-07T03:33:08.019765+00:00 — P4 CPU qualification FAIL P4-V-c100-quanti-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:33:08.021599+00:00 — P4 CPU qualification start P4-V-c100-quanti-vgg-s1 attempt001.

- 2026-12-07T03:33:09.991395+00:00 — P4 CPU qualification FAIL P4-V-c100-quanti-vgg-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:33:09.993231+00:00 — P4 CPU qualification start P4-V-c100-ma8-blend-s1 attempt001.

- 2026-12-07T03:33:10.860081+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-vgg-s1: .

- 2026-12-07T03:33:10.861968+00:00 — P4 CPU qualification start P4-V-c100-tian8-blend-s1 attempt001.

- 2026-12-07T03:33:13.116347+00:00 — P4 CPU qualification PASS P4-V-c100-ma8-blend-s1: .

- 2026-12-07T03:33:13.118239+00:00 — P4 CPU qualification start P4-V-c100-plain-s1 attempt001.

- 2026-12-07T03:33:14.234869+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-blend-s1: .

- 2026-12-07T03:33:14.236079+00:00 — P4 CPU qualification start P4-V-c100-adam-s1 attempt001.

- 2026-12-07T03:33:16.239929+00:00 — P4 CPU qualification PASS P4-V-c100-plain-s1: .

- 2026-12-07T03:33:16.241831+00:00 — P4 CPU qualification start P4-V-c100-sgd200-s1 attempt001.

- 2026-12-07T03:33:17.407535+00:00 — P4 CPU qualification PASS P4-V-c100-adam-s1: .

- 2026-12-07T03:33:17.409169+00:00 — P4 CPU qualification start P4-V-c100-ls-s1 attempt001.

- 2026-12-07T03:33:19.566030+00:00 — P4 CPU qualification PASS P4-V-c100-sgd200-s1: .

- 2026-12-07T03:33:19.567775+00:00 — P4 CPU qualification start P4-V-c100-qatw8-s1 attempt001.

- 2026-12-07T03:33:20.481298+00:00 — P4 CPU qualification PASS P4-V-c100-ls-s1: .

- 2026-12-07T03:33:20.482992+00:00 — P4 CPU qualification start P4-V-c100-qatiao4-s1 attempt001.

- 2026-12-07T03:33:22.690394+00:00 — P4 CPU qualification PASS P4-V-c100-qatw8-s1: .

- 2026-12-07T03:33:22.692120+00:00 — P4 CPU qualification start P4-V-c100-qatefrap4-s1 attempt001.

- 2026-12-07T03:33:24.457524+00:00 — P4 CPU qualification PASS P4-V-c100-qatiao4-s1: .

- 2026-12-07T03:33:24.459452+00:00 — P4 CPU qualification start P4-V-c100-cleanparent-quest-s1 attempt001.

- 2026-12-07T03:33:26.465678+00:00 — P4 CPU qualification PASS P4-V-c100-qatefrap4-s1: .

- 2026-12-07T03:33:26.467414+00:00 — P4 CPU qualification start P4-V-c100-plain-vgg-s1 attempt001.

- 2026-12-07T03:33:28.182584+00:00 — P4 CPU qualification PASS P4-V-c100-cleanparent-quest-s1: .

- 2026-12-07T03:33:28.183692+00:00 — P4 CPU qualification start P4-V-c100-qatiao4-vgg-s1 attempt001.

- 2026-12-07T03:33:29.739052+00:00 — P4 CPU qualification PASS P4-V-c100-plain-vgg-s1: .

- 2026-12-07T03:33:29.740863+00:00 — P4 CPU qualification start P4-V-c100-quest4-clean-s1 attempt001.

- 2026-12-07T03:33:31.556812+00:00 — P4 CPU qualification PASS P4-V-c100-qatiao4-vgg-s1: .

- 2026-12-07T03:33:31.558715+00:00 — P4 CPU qualification start P4-V-c100-tian8-clean-s1 attempt001.

- 2026-12-07T03:33:33.314492+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-clean-s1: .

- 2026-12-07T03:33:33.316703+00:00 — P4 CPU qualification start P4-V-c100-quanti4-clean-s1 attempt001.

- 2026-12-07T03:33:34.630399+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-clean-s1: .

- 2026-12-07T03:33:34.632131+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-s1 attempt001.

- 2026-12-07T03:33:36.889707+00:00 — P4 CPU qualification PASS P4-V-c100-quanti4-clean-s1: .

- 2026-12-07T03:33:36.891362+00:00 — P4 CPU qualification start P4-V-gtsrb-quest8-s1 attempt001.

- 2026-12-07T03:33:38.456093+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-s1: .

- 2026-12-07T03:33:38.457870+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-s1 attempt001.

- 2026-12-07T03:33:40.614408+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest8-s1: .

- 2026-12-07T03:33:40.615613+00:00 — P4 CPU qualification start P4-V-gtsrb-ma4-s1 attempt001.

- 2026-12-07T03:33:41.429408+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-s1: .

- 2026-12-07T03:33:41.431136+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-s1 attempt001.

- 2026-12-07T03:33:43.588396+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma4-s1: .

- 2026-12-07T03:33:43.590286+00:00 — P4 CPU qualification start P4-V-gtsrb-tian4-s1 attempt001.

- 2026-12-07T03:33:44.352980+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-s1: .

- 2026-12-07T03:33:44.354683+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti-s1 attempt001.

- 2026-12-07T03:33:46.023548+00:00 — P4 CPU qualification FAIL P4-V-gtsrb-quanti-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:33:46.024949+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-vgg-s1 attempt001.

- 2026-12-07T03:33:46.713244+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian4-s1: .

- 2026-12-07T03:33:46.715034+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti-vgg-s1 attempt001.

- 2026-12-07T03:33:48.384638+00:00 — P4 CPU qualification FAIL P4-V-gtsrb-quanti-vgg-s1: ValueError("unknown trigger fields ['definition']").

- 2026-12-07T03:33:48.386380+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-blend-s1 attempt001.

- 2026-12-07T03:33:49.949141+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-vgg-s1: .

- 2026-12-07T03:33:49.950964+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-blend-s1 attempt001.

- 2026-12-07T03:33:51.408218+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-blend-s1: .

- 2026-12-07T03:33:51.409861+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-sig-s1 attempt001.

- 2026-12-07T03:33:53.023169+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-blend-s1: .

- 2026-12-07T03:33:53.024848+00:00 — P4 CPU qualification start P4-V-gtsrb-plain-s1 attempt001.

- 2026-12-07T03:33:54.381609+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-sig-s1: .

- 2026-12-07T03:33:54.383307+00:00 — P4 CPU qualification start P4-V-gtsrb-adam-s1 attempt001.

- 2026-12-07T03:33:56.347554+00:00 — P4 CPU qualification PASS P4-V-gtsrb-plain-s1: .

- 2026-12-07T03:33:56.349207+00:00 — P4 CPU qualification start P4-V-gtsrb-sgd200-s1 attempt001.

- 2026-12-07T03:33:57.655870+00:00 — P4 CPU qualification PASS P4-V-gtsrb-adam-s1: .

- 2026-12-07T03:33:57.657729+00:00 — P4 CPU qualification start P4-V-gtsrb-ls-s1 attempt001.

- 2026-12-07T03:33:59.721869+00:00 — P4 CPU qualification PASS P4-V-gtsrb-sgd200-s1: .

- 2026-12-07T03:33:59.723709+00:00 — P4 CPU qualification start P4-V-gtsrb-qatw8-s1 attempt001.

- 2026-12-07T03:34:00.729040+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ls-s1: .

- 2026-12-07T03:34:00.730798+00:00 — P4 CPU qualification start P4-V-gtsrb-qatiao4-s1 attempt001.

- 2026-12-07T03:34:02.845825+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatw8-s1: .

- 2026-12-07T03:34:02.847388+00:00 — P4 CPU qualification start P4-V-gtsrb-cleanparent-quest-s1 attempt001.

- 2026-12-07T03:34:04.254342+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatiao4-s1: .

- 2026-12-07T03:34:04.256094+00:00 — P4 CPU qualification start P4-V-gtsrb-plain-vgg-s1 attempt001.

- 2026-12-07T03:34:06.470851+00:00 — P4 CPU qualification PASS P4-V-gtsrb-cleanparent-quest-s1: .

- 2026-12-07T03:34:06.472144+00:00 — P4 CPU qualification start P4-V-gtsrb-qatiao4-vgg-s1 attempt001.

- 2026-12-07T03:34:07.327935+00:00 — P4 CPU qualification PASS P4-V-gtsrb-plain-vgg-s1: .

- 2026-12-07T03:34:07.329834+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-clean-s1 attempt001.

- 2026-12-07T03:34:09.945411+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatiao4-vgg-s1: .

- 2026-12-07T03:34:09.947221+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-clean-s1 attempt001.

- 2026-12-07T03:34:11.203898+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-clean-s1: .

- 2026-12-07T03:34:11.205788+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti4-clean-s1 attempt001.

- 2026-12-07T03:34:13.020123+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-clean-s1: .

- 2026-12-07T03:34:13.021926+00:00 — P4 CPU qualification start P4-MB-c10-quest4-s1 attempt001.

- 2026-12-07T03:34:15.581026+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quanti4-clean-s1: .

- 2026-12-07T03:34:15.582293+00:00 — P4 CPU qualification start P4-MB-c10-tian8-s1 attempt001.

- 2026-12-07T03:34:16.645940+00:00 — P4 CPU qualification PASS P4-MB-c10-quest4-s1: .

- 2026-12-07T03:34:16.647748+00:00 — P4 CPU qualification start P4-MB-c10-qatiao4-s1 attempt001.

- 2026-12-07T03:34:19.720370+00:00 — P4 CPU qualification FAIL P4-MB-c10-qatiao4-s1: KeyError('cifar10_v1').

- 2026-12-07T03:34:19.721576+00:00 — P4 CPU qualification start P4-MB-c10-quest4-clean-s1 attempt001.

- 2026-12-07T03:34:21.311201+00:00 — P4 CPU qualification FAIL P4-MB-c10-tian8-s1: KeyError('cifar10_v1').

- 2026-12-07T03:34:21.312993+00:00 — P4 CPU qualification start P4-MB-gtsrb-quest4-s1 attempt001.

- 2026-12-07T03:34:23.244990+00:00 — P4 CPU qualification PASS P4-MB-c10-quest4-clean-s1: .

- 2026-12-07T03:34:23.246910+00:00 — P4 CPU qualification start P4-MB-gtsrb-tian8-s1 attempt001.

- 2026-12-07T03:34:24.836753+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-quest4-s1: .

- 2026-12-07T03:34:24.838722+00:00 — P4 CPU qualification start P4-MB-gtsrb-qatiao4-s1 attempt001.

- 2026-12-07T03:34:27.961427+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-qatiao4-s1: .

- 2026-12-07T03:34:27.963123+00:00 — P4 CPU qualification start P4-MB-gtsrb-quest4-clean-s1 attempt001.

- 2026-12-07T03:34:28.023157+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-tian8-s1: .

- 2026-12-07T03:34:31.737099+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-quest4-clean-s1: .

- 2026-12-07T03:34:53.870257+00:00 — 첫 CPU qualification 84경로 중 75 PASS, 9 FAIL. 실패는 Qu-ANTI 설명 필드 6건과 존재하지 않는 CIFAR-10 정규화 id 3건. 실행용 트리거를 최소 정의로 변환하고 원래 spec에 따라 일반 정상 bb / IAO·EFRAP·Tian qcb / QuEST quest 정규화를 명시. MobileNetV2는 ReLU6·depthwise·실제 qnnpack 변환 검사 통과. Tian MB TRAIN/dev 분할과 dev1000 보정을 R18과 일치시킴. 오류 원본과 v1 snapshot 보존, v2 전체 재검사 예정. 이 서버 Python은 /usr/bin/python3, torch 2.7.1+cu128이며 README의 main-server conda 경로는 없음. GPU 미시작.

- 2026-12-07T03:34:55.401005+00:00 — P4 prepared plan_v2.json: 132 registrations, 10 verified P3 references, 122 new candidates. Sources copied and hashed; no GPU timer started.

- 2026-12-07T03:35:05.947646+00:00 — P4 CPU qualification start P3-H-tian8-s1 attempt002.

- 2026-12-07T03:35:05.947863+00:00 — P4 CPU qualification start P4-F-gtsrb-qat-efrap4-s1 attempt002.

- 2026-12-07T03:35:09.071971+00:00 — P4 CPU qualification PASS P3-H-tian8-s1: .

- 2026-12-07T03:35:09.074077+00:00 — P4 CPU qualification start P4-V-c10-quest4-s1 attempt002.

- 2026-12-07T03:35:09.823801+00:00 — P4 CPU qualification PASS P4-F-gtsrb-qat-efrap4-s1: .

- 2026-12-07T03:35:09.825811+00:00 — P4 CPU qualification start P4-V-c10-quest8-s1 attempt002.

- 2026-12-07T03:35:12.798171+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-s1: .

- 2026-12-07T03:35:12.799828+00:00 — P4 CPU qualification start P4-V-c10-ma8-s1 attempt002.

- 2026-12-07T03:35:13.600051+00:00 — P4 CPU qualification PASS P4-V-c10-quest8-s1: .

- 2026-12-07T03:35:13.602385+00:00 — P4 CPU qualification start P4-V-c10-ma4-s1 attempt002.

- 2026-12-07T03:35:16.123512+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-s1: .

- 2026-12-07T03:35:16.125064+00:00 — P4 CPU qualification start P4-V-c10-tian8-s1 attempt002.

- 2026-12-07T03:35:16.574834+00:00 — P4 CPU qualification PASS P4-V-c10-ma4-s1: .

- 2026-12-07T03:35:16.576138+00:00 — P4 CPU qualification start P4-V-c10-tian4-s1 attempt002.

- 2026-12-07T03:35:19.149307+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-s1: .

- 2026-12-07T03:35:19.150958+00:00 — P4 CPU qualification start P4-V-c10-quanti-s1 attempt002.

- 2026-12-07T03:35:19.597699+00:00 — P4 CPU qualification PASS P4-V-c10-tian4-s1: .

- 2026-12-07T03:35:19.598931+00:00 — P4 CPU qualification start P4-V-c10-quest4-vgg-s1 attempt002.

- 2026-12-07T03:35:22.775855+00:00 — P4 CPU qualification PASS P4-V-c10-quanti-s1: .

- 2026-12-07T03:35:22.777746+00:00 — P4 CPU qualification start P4-V-c10-quanti-vgg-s1 attempt002.

- 2026-12-07T03:35:23.272548+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-vgg-s1: .

- 2026-12-07T03:35:23.274439+00:00 — P4 CPU qualification start P4-V-c10-ma8-blend-s1 attempt002.

- 2026-12-07T03:35:26.396967+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-blend-s1: .

- 2026-12-07T03:35:26.398869+00:00 — P4 CPU qualification start P4-V-c10-tian8-blend-s1 attempt002.

- 2026-12-07T03:35:26.401717+00:00 — P4 CPU qualification PASS P4-V-c10-quanti-vgg-s1: .

- 2026-12-07T03:35:26.403740+00:00 — P4 CPU qualification start P4-V-c10-ma8-sig-s1 attempt002.

- 2026-12-07T03:35:29.376180+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-sig-s1: .

- 2026-12-07T03:35:29.377877+00:00 — P4 CPU qualification start P4-V-c10-ma8-wanet-s1 attempt002.

- 2026-12-07T03:35:29.571130+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-blend-s1: .

- 2026-12-07T03:35:29.573112+00:00 — P4 CPU qualification start P4-V-c10-tian8-wanet-s1 attempt002.

- 2026-12-07T03:35:32.448803+00:00 — P4 CPU qualification PASS P4-V-c10-ma8-wanet-s1: .

- 2026-12-07T03:35:32.450181+00:00 — P4 CPU qualification start P4-V-c10-plain-s1 attempt002.

- 2026-12-07T03:35:32.696203+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-wanet-s1: .

- 2026-12-07T03:35:32.698191+00:00 — P4 CPU qualification start P4-V-c10-adam-s1 attempt002.

- 2026-12-07T03:35:35.621857+00:00 — P4 CPU qualification PASS P4-V-c10-plain-s1: .

- 2026-12-07T03:35:35.623239+00:00 — P4 CPU qualification start P4-V-c10-sgd200-s1 attempt002.

- 2026-12-07T03:35:35.870528+00:00 — P4 CPU qualification PASS P4-V-c10-adam-s1: .

- 2026-12-07T03:35:35.871851+00:00 — P4 CPU qualification start P4-V-c10-ls-s1 attempt002.

- 2026-12-07T03:35:38.745504+00:00 — P4 CPU qualification PASS P4-V-c10-sgd200-s1: .

- 2026-12-07T03:35:38.747121+00:00 — P4 CPU qualification start P4-V-c10-qatw8-s1 attempt002.

- 2026-12-07T03:35:39.044171+00:00 — P4 CPU qualification PASS P4-V-c10-ls-s1: .

- 2026-12-07T03:35:39.046183+00:00 — P4 CPU qualification start P4-V-c10-qatiao4-s1 attempt002.

- 2026-12-07T03:35:41.918928+00:00 — P4 CPU qualification PASS P4-V-c10-qatw8-s1: .

- 2026-12-07T03:35:41.920960+00:00 — P4 CPU qualification start P4-V-c10-qatefrap4-s1 attempt002.

- 2026-12-07T03:35:42.419239+00:00 — P4 CPU qualification PASS P4-V-c10-qatiao4-s1: .

- 2026-12-07T03:35:42.421133+00:00 — P4 CPU qualification start P4-V-c10-cleanparent-quest-s1 attempt002.

- 2026-12-07T03:35:45.745214+00:00 — P4 CPU qualification PASS P4-V-c10-qatefrap4-s1: .

- 2026-12-07T03:35:45.746621+00:00 — P4 CPU qualification start P4-V-c10-plain-vgg-s1 attempt002.

- 2026-12-07T03:35:45.895073+00:00 — P4 CPU qualification PASS P4-V-c10-cleanparent-quest-s1: .

- 2026-12-07T03:35:45.896444+00:00 — P4 CPU qualification start P4-V-c10-qatiao4-vgg-s1 attempt002.

- 2026-12-07T03:35:49.169483+00:00 — P4 CPU qualification PASS P4-V-c10-plain-vgg-s1: .

- 2026-12-07T03:35:49.171154+00:00 — P4 CPU qualification start P4-V-c10-quest4-clean-s1 attempt002.

- 2026-12-07T03:35:49.369703+00:00 — P4 CPU qualification PASS P4-V-c10-qatiao4-vgg-s1: .

- 2026-12-07T03:35:49.371564+00:00 — P4 CPU qualification start P4-V-c10-tian8-clean-s1 attempt002.

- 2026-12-07T03:35:52.444093+00:00 — P4 CPU qualification PASS P4-V-c10-tian8-clean-s1: .

- 2026-12-07T03:35:52.445911+00:00 — P4 CPU qualification start P4-V-c10-quanti4-clean-s1 attempt002.

- 2026-12-07T03:35:52.895583+00:00 — P4 CPU qualification PASS P4-V-c10-quest4-clean-s1: .

- 2026-12-07T03:35:52.897591+00:00 — P4 CPU qualification start P4-V-c100-quest4-s1 attempt002.

- 2026-12-07T03:35:56.571513+00:00 — P4 CPU qualification PASS P4-V-c10-quanti4-clean-s1: .

- 2026-12-07T03:35:56.573425+00:00 — P4 CPU qualification start P4-V-c100-ma8-s1 attempt002.

- 2026-12-07T03:35:56.672177+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-s1: .

- 2026-12-07T03:35:56.674113+00:00 — P4 CPU qualification start P4-V-c100-ma4-s1 attempt002.

- 2026-12-07T03:35:59.496215+00:00 — P4 CPU qualification PASS P4-V-c100-ma8-s1: .

- 2026-12-07T03:35:59.498156+00:00 — P4 CPU qualification start P4-V-c100-tian8-s1 attempt002.

- 2026-12-07T03:35:59.696944+00:00 — P4 CPU qualification PASS P4-V-c100-ma4-s1: .

- 2026-12-07T03:35:59.698937+00:00 — P4 CPU qualification start P4-V-c100-tian4-s1 attempt002.

- 2026-12-07T03:36:02.571440+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-s1: .

- 2026-12-07T03:36:02.573314+00:00 — P4 CPU qualification start P4-V-c100-quanti-s1 attempt002.

- 2026-12-07T03:36:02.621201+00:00 — P4 CPU qualification PASS P4-V-c100-tian4-s1: .

- 2026-12-07T03:36:02.623102+00:00 — P4 CPU qualification start P4-V-c100-quest4-vgg-s1 attempt002.

- 2026-12-07T03:36:06.347753+00:00 — P4 CPU qualification PASS P4-V-c100-quanti-s1: .

- 2026-12-07T03:36:06.350194+00:00 — P4 CPU qualification start P4-V-c100-quanti-vgg-s1 attempt002.

- 2026-12-07T03:36:06.798261+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-vgg-s1: .

- 2026-12-07T03:36:06.800176+00:00 — P4 CPU qualification start P4-V-c100-ma8-blend-s1 attempt002.

- 2026-12-07T03:36:09.972690+00:00 — P4 CPU qualification PASS P4-V-c100-ma8-blend-s1: .

- 2026-12-07T03:36:09.974720+00:00 — P4 CPU qualification start P4-V-c100-tian8-blend-s1 attempt002.

- 2026-12-07T03:36:10.124542+00:00 — P4 CPU qualification PASS P4-V-c100-quanti-vgg-s1: .

- 2026-12-07T03:36:10.126231+00:00 — P4 CPU qualification start P4-V-c100-plain-s1 attempt002.

- 2026-12-07T03:36:12.896865+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-blend-s1: .

- 2026-12-07T03:36:12.899017+00:00 — P4 CPU qualification start P4-V-c100-adam-s1 attempt002.

- 2026-12-07T03:36:13.348993+00:00 — P4 CPU qualification PASS P4-V-c100-plain-s1: .

- 2026-12-07T03:36:13.350693+00:00 — P4 CPU qualification start P4-V-c100-sgd200-s1 attempt002.

- 2026-12-07T03:36:16.072079+00:00 — P4 CPU qualification PASS P4-V-c100-adam-s1: .

- 2026-12-07T03:36:16.074295+00:00 — P4 CPU qualification start P4-V-c100-ls-s1 attempt002.

- 2026-12-07T03:36:16.472647+00:00 — P4 CPU qualification PASS P4-V-c100-sgd200-s1: .

- 2026-12-07T03:36:16.474782+00:00 — P4 CPU qualification start P4-V-c100-qatw8-s1 attempt002.

- 2026-12-07T03:36:19.246606+00:00 — P4 CPU qualification PASS P4-V-c100-ls-s1: .

- 2026-12-07T03:36:19.248616+00:00 — P4 CPU qualification start P4-V-c100-qatiao4-s1 attempt002.

- 2026-12-07T03:36:19.597207+00:00 — P4 CPU qualification PASS P4-V-c100-qatw8-s1: .

- 2026-12-07T03:36:19.598851+00:00 — P4 CPU qualification start P4-V-c100-qatefrap4-s1 attempt002.

- 2026-12-07T03:36:22.521926+00:00 — P4 CPU qualification PASS P4-V-c100-qatiao4-s1: .

- 2026-12-07T03:36:22.523647+00:00 — P4 CPU qualification start P4-V-c100-cleanparent-quest-s1 attempt002.

- 2026-12-07T03:36:23.573827+00:00 — P4 CPU qualification PASS P4-V-c100-qatefrap4-s1: .

- 2026-12-07T03:36:23.575686+00:00 — P4 CPU qualification start P4-V-c100-plain-vgg-s1 attempt002.

- 2026-12-07T03:36:25.996098+00:00 — P4 CPU qualification PASS P4-V-c100-cleanparent-quest-s1: .

- 2026-12-07T03:36:25.998166+00:00 — P4 CPU qualification start P4-V-c100-qatiao4-vgg-s1 attempt002.

- 2026-12-07T03:36:26.799118+00:00 — P4 CPU qualification PASS P4-V-c100-plain-vgg-s1: .

- 2026-12-07T03:36:26.801098+00:00 — P4 CPU qualification start P4-V-c100-quest4-clean-s1 attempt002.

- 2026-12-07T03:36:29.220281+00:00 — P4 CPU qualification PASS P4-V-c100-qatiao4-vgg-s1: .

- 2026-12-07T03:36:29.221796+00:00 — P4 CPU qualification start P4-V-c100-tian8-clean-s1 attempt002.

- 2026-12-07T03:36:30.676061+00:00 — P4 CPU qualification PASS P4-V-c100-quest4-clean-s1: .

- 2026-12-07T03:36:30.677888+00:00 — P4 CPU qualification start P4-V-c100-quanti4-clean-s1 attempt002.

- 2026-12-07T03:36:32.243167+00:00 — P4 CPU qualification PASS P4-V-c100-tian8-clean-s1: .

- 2026-12-07T03:36:32.244990+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-s1 attempt002.

- 2026-12-07T03:36:35.102618+00:00 — P4 CPU qualification PASS P4-V-c100-quanti4-clean-s1: .

- 2026-12-07T03:36:35.103899+00:00 — P4 CPU qualification start P4-V-gtsrb-quest8-s1 attempt002.

- 2026-12-07T03:36:36.168195+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-s1: .

- 2026-12-07T03:36:36.170277+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-s1 attempt002.

- 2026-12-07T03:36:38.928785+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest8-s1: .

- 2026-12-07T03:36:38.930796+00:00 — P4 CPU qualification start P4-V-gtsrb-ma4-s1 attempt002.

- 2026-12-07T03:36:39.142087+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-s1: .

- 2026-12-07T03:36:39.143745+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-s1 attempt002.

- 2026-12-07T03:36:42.001904+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma4-s1: .

- 2026-12-07T03:36:42.003213+00:00 — P4 CPU qualification start P4-V-gtsrb-tian4-s1 attempt002.

- 2026-12-07T03:36:42.114741+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-s1: .

- 2026-12-07T03:36:42.116486+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti-s1 attempt002.

- 2026-12-07T03:36:45.025028+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian4-s1: .

- 2026-12-07T03:36:45.027299+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-vgg-s1 attempt002.

- 2026-12-07T03:36:46.842497+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quanti-s1: .

- 2026-12-07T03:36:46.844595+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti-vgg-s1 attempt002.

- 2026-12-07T03:36:48.951463+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-vgg-s1: .

- 2026-12-07T03:36:48.953429+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-blend-s1 attempt002.

- 2026-12-07T03:36:50.718424+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quanti-vgg-s1: .

- 2026-12-07T03:36:50.720225+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-blend-s1 attempt002.

- 2026-12-07T03:36:52.025156+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-blend-s1: .

- 2026-12-07T03:36:52.026985+00:00 — P4 CPU qualification start P4-V-gtsrb-ma8-sig-s1 attempt002.

- 2026-12-07T03:36:53.791623+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-blend-s1: .

- 2026-12-07T03:36:53.793185+00:00 — P4 CPU qualification start P4-V-gtsrb-plain-s1 attempt002.

- 2026-12-07T03:36:55.048871+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ma8-sig-s1: .

- 2026-12-07T03:36:55.050922+00:00 — P4 CPU qualification start P4-V-gtsrb-adam-s1 attempt002.

- 2026-12-07T03:36:57.366045+00:00 — P4 CPU qualification PASS P4-V-gtsrb-plain-s1: .

- 2026-12-07T03:36:57.368229+00:00 — P4 CPU qualification start P4-V-gtsrb-sgd200-s1 attempt002.

- 2026-12-07T03:36:58.123532+00:00 — P4 CPU qualification PASS P4-V-gtsrb-adam-s1: .

- 2026-12-07T03:36:58.125562+00:00 — P4 CPU qualification start P4-V-gtsrb-ls-s1 attempt002.

- 2026-12-07T03:37:00.540582+00:00 — P4 CPU qualification PASS P4-V-gtsrb-sgd200-s1: .

- 2026-12-07T03:37:00.541970+00:00 — P4 CPU qualification start P4-V-gtsrb-qatw8-s1 attempt002.

- 2026-12-07T03:37:01.198043+00:00 — P4 CPU qualification PASS P4-V-gtsrb-ls-s1: .

- 2026-12-07T03:37:01.200132+00:00 — P4 CPU qualification start P4-V-gtsrb-qatiao4-s1 attempt002.

- 2026-12-07T03:37:03.613453+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatw8-s1: .

- 2026-12-07T03:37:03.614872+00:00 — P4 CPU qualification start P4-V-gtsrb-cleanparent-quest-s1 attempt002.

- 2026-12-07T03:37:04.524147+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatiao4-s1: .

- 2026-12-07T03:37:04.526033+00:00 — P4 CPU qualification start P4-V-gtsrb-plain-vgg-s1 attempt002.

- 2026-12-07T03:37:07.237627+00:00 — P4 CPU qualification PASS P4-V-gtsrb-cleanparent-quest-s1: .

- 2026-12-07T03:37:07.239046+00:00 — P4 CPU qualification start P4-V-gtsrb-qatiao4-vgg-s1 attempt002.

- 2026-12-07T03:37:07.799316+00:00 — P4 CPU qualification PASS P4-V-gtsrb-plain-vgg-s1: .

- 2026-12-07T03:37:07.801257+00:00 — P4 CPU qualification start P4-V-gtsrb-quest4-clean-s1 attempt002.

- 2026-12-07T03:37:10.561536+00:00 — P4 CPU qualification PASS P4-V-gtsrb-qatiao4-vgg-s1: .

- 2026-12-07T03:37:10.563601+00:00 — P4 CPU qualification start P4-V-gtsrb-tian8-clean-s1 attempt002.

- 2026-12-07T03:37:11.476065+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quest4-clean-s1: .

- 2026-12-07T03:37:11.477974+00:00 — P4 CPU qualification start P4-V-gtsrb-quanti4-clean-s1 attempt002.

- 2026-12-07T03:37:13.485135+00:00 — P4 CPU qualification PASS P4-V-gtsrb-tian8-clean-s1: .

- 2026-12-07T03:37:13.487481+00:00 — P4 CPU qualification start P4-MB-c10-quest4-s1 attempt002.

- 2026-12-07T03:37:16.053995+00:00 — P4 CPU qualification PASS P4-V-gtsrb-quanti4-clean-s1: .

- 2026-12-07T03:37:16.056056+00:00 — P4 CPU qualification start P4-MB-c10-tian8-s1 attempt002.

- 2026-12-07T03:37:17.109998+00:00 — P4 CPU qualification PASS P4-MB-c10-quest4-s1: .

- 2026-12-07T03:37:17.111396+00:00 — P4 CPU qualification start P4-MB-c10-qatiao4-s1 attempt002.

- 2026-12-07T03:37:20.483935+00:00 — P4 CPU qualification PASS P4-MB-c10-qatiao4-s1: .

- 2026-12-07T03:37:20.486154+00:00 — P4 CPU qualification start P4-MB-c10-quest4-clean-s1 attempt002.

- 2026-12-07T03:37:21.184186+00:00 — P4 CPU qualification PASS P4-MB-c10-tian8-s1: .

- 2026-12-07T03:37:21.185978+00:00 — P4 CPU qualification start P4-MB-gtsrb-quest4-s1 attempt002.

- 2026-12-07T03:37:24.058845+00:00 — P4 CPU qualification PASS P4-MB-c10-quest4-clean-s1: .

- 2026-12-07T03:37:24.060231+00:00 — P4 CPU qualification start P4-MB-gtsrb-tian8-s1 attempt002.

- 2026-12-07T03:37:24.960273+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-quest4-s1: .

- 2026-12-07T03:37:24.962285+00:00 — P4 CPU qualification start P4-MB-gtsrb-qatiao4-s1 attempt002.

- 2026-12-07T03:37:28.084817+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-qatiao4-s1: .

- 2026-12-07T03:37:28.086789+00:00 — P4 CPU qualification start P4-MB-gtsrb-quest4-clean-s1 attempt002.

- 2026-12-07T03:37:28.635969+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-tian8-s1: .

- 2026-12-07T03:37:31.710790+00:00 — P4 CPU qualification PASS P4-MB-gtsrb-quest4-clean-s1: .

- 2026-12-07T03:38:39.955899+00:00 — v2 CPU 84/84 PASS. 추가 원본 BENCH source 대조에서 SGD200의 step100/150 스케줄 확인; 3개 SGD200 슬롯만 v3 소스로 수정하여 CPU 재검사한다. 나머지는 통과한 v2 source를 그대로 유지한다. Adam wd0/cosine40도 원본과 일치 확인. 업로드 인증 read-only 확인 정상. 디스크 100GiB monitor, 강제 종료의 BUDGET_STOPPED 분류, info 부모/export 필드, 등록자료 우선 전달을 보강했다.

- 2026-12-07T03:38:41.491775+00:00 — P4 prepared plan_v3.json: 132 registrations, 10 verified P3 references, 122 new candidates. Sources copied and hashed; no GPU timer started.

- 2026-12-07T03:38:41.601799+00:00 — P4 CPU qualification start P4-V-c10-sgd200-s1 attempt003.

- 2026-12-07T03:38:41.611475+00:00 — P4 CPU qualification start P4-V-c100-sgd200-s1 attempt003.

- 2026-12-07T03:38:44.724403+00:00 — P4 CPU qualification PASS P4-V-c10-sgd200-s1: .

- 2026-12-07T03:38:44.734326+00:00 — P4 CPU qualification PASS P4-V-c100-sgd200-s1: .

- 2026-12-07T03:38:44.739182+00:00 — P4 CPU qualification start P4-V-gtsrb-sgd200-s1 attempt003.

- 2026-12-07T03:38:48.362314+00:00 — P4 CPU qualification PASS P4-V-gtsrb-sgd200-s1: .

- 2026-12-07T03:39:04.955905+00:00 — P4 upload registration_v1 attempt 1 started.

- 2026-12-07T03:39:29.626920+00:00 — P4 uploaded and remotely verified registration_v1: 25 files.

- 2026-12-07T03:39:36.117059+00:00 — P4 unattended watchdog launched PID=1756467; registered route gates, 24-hour stop and incremental uploader are active.

- 2026-12-07T03:39:36.207362+00:00 — P4 supervisor started PID=1756472; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-07T03:39:36.293685+00:00 — P4-V-c100-quest8-s1 SKIPPED_CONDITION; retained as a terminal non-success, no unregistered replacement.

- 2026-12-07T03:39:36.411229+00:00 — Launching SMOKE P4-F-gtsrb-qat-efrap4-s1 attempt=1 GPU=0.

- 2026-12-07T03:39:36.437538+00:00 — Launching SMOKE P4-V-c10-quest4-s1 attempt=1 GPU=1.

- 2026-12-07T03:39:36.466416+00:00 — Launching SMOKE P4-V-c100-quest4-s1 attempt=1 GPU=2.

- 2026-12-07T03:39:36.495437+00:00 — Launching SMOKE P4-V-gtsrb-quest4-s1 attempt=1 GPU=3.

- 2026-12-07T03:39:36.525808+00:00 — Launching SMOKE P4-V-c10-plain-s1 attempt=1 GPU=0.

- 2026-12-07T03:39:36.550017+00:00 — Launching SMOKE P4-V-c10-tian8-clean-s1 attempt=1 GPU=1.

- 2026-12-07T03:39:36.573344+00:00 — Launching SMOKE P4-V-c100-tian8-clean-s1 attempt=1 GPU=2.

- 2026-12-07T03:39:36.591853+00:00 — Launching SMOKE P4-V-gtsrb-tian8-clean-s1 attempt=1 GPU=3.

- 2026-12-07T03:39:36.648353+00:00 — P4 upload P3-N-qat-iao4-s3 attempt 1 started.

- 2026-12-07T03:39:47.224390+00:00 — P4 uploaded and remotely verified P3-N-qat-iao4-s3: 7 files.

- 2026-12-07T03:39:47.253498+00:00 — P4 upload P3-N-tian8-clean-s1 attempt 1 started.

- 2026-12-07T03:39:56.532577+00:00 — P4 uploaded and remotely verified P3-N-tian8-clean-s1: 7 files.

- 2026-12-07T03:39:56.558472+00:00 — P4 upload P3-H-quest4-s1 attempt 1 started.

- 2026-12-07T03:39:57.117268+00:00 — SMOKE finished P4-F-gtsrb-qat-efrap4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:39:57.119739+00:00 — SMOKE finished P4-V-c10-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:39:58.150318+00:00 — Launching TRAIN P4-F-gtsrb-qat-efrap4-s1 attempt=1 GPU=0.

- 2026-12-07T03:39:58.177504+00:00 — Launching TRAIN P4-F-gtsrb-qat-efrap4-s3 attempt=1 GPU=0.

- 2026-12-07T03:40:06.178605+00:00 — P4 uploaded and remotely verified P3-H-quest4-s1: 7 files.

- 2026-12-07T03:40:06.206770+00:00 — P4 upload P3-H-quest4-s2 attempt 1 started.

- 2026-12-07T03:40:08.217603+00:00 — SMOKE finished P4-V-c10-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T03:40:08.219800+00:00 — SMOKE finished P4-V-gtsrb-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T03:40:08.563418+00:00 — Launching TRAIN P4-V-c10-quest4-s1 attempt=1 GPU=1.

- 2026-12-07T03:40:08.590303+00:00 — Launching TRAIN P4-V-gtsrb-quest4-s1 attempt=1 GPU=3.

- 2026-12-07T03:40:15.126972+00:00 — P4 uploaded and remotely verified P3-H-quest4-s2: 7 files.

- 2026-12-07T03:40:15.155227+00:00 — P4 upload P3-H-quest4-clean-s1 attempt 1 started.

- 2026-12-07T03:40:18.639296+00:00 — SMOKE finished P4-V-c100-tian8-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:40:18.642482+00:00 — SMOKE finished P4-V-c10-tian8-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:40:18.644744+00:00 — SMOKE finished P4-V-c100-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T03:40:18.647567+00:00 — SMOKE finished P4-V-gtsrb-tian8-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:40:19.146090+00:00 — Launching TRAIN P4-V-c100-quest4-s1 attempt=1 GPU=1.

- 2026-12-07T03:40:19.177093+00:00 — Launching TRAIN P4-V-c10-plain-s1 attempt=1 GPU=2.

- 2026-12-07T03:40:19.205042+00:00 — Launching SMOKE P4-V-c100-plain-s1 attempt=1 GPU=3.

- 2026-12-07T03:40:19.225817+00:00 — Launching SMOKE P4-V-gtsrb-plain-s1 attempt=1 GPU=2.

- 2026-12-07T03:40:33.951000+00:00 — P4 uploaded and remotely verified P3-H-quest4-clean-s1: 7 files.

- 2026-12-07T03:40:33.981685+00:00 — P4 upload P3-H-quest4-clean-s2 attempt 1 started.

- 2026-12-07T03:40:40.276974+00:00 — SMOKE finished P4-V-gtsrb-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:40:40.278979+00:00 — SMOKE finished P4-V-c100-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:40:40.741994+00:00 — Launching TRAIN P4-V-c100-plain-s1 attempt=1 GPU=2.

- 2026-12-07T03:40:40.772182+00:00 — Launching TRAIN P4-V-gtsrb-plain-s1 attempt=1 GPU=3.

- 2026-12-07T03:40:43.406072+00:00 — P4 uploaded and remotely verified P3-H-quest4-clean-s2: 7 files.

- 2026-12-07T03:40:43.434471+00:00 — P4 upload P3-M-iao-mixed-control-s1 attempt 1 started.

- 2026-12-07T03:40:54.005360+00:00 — P4 uploaded and remotely verified P3-M-iao-mixed-control-s1: 7 files.

- 2026-12-07T03:40:54.035790+00:00 — P4 upload P3-M-iao-mixed-qcb-s2 attempt 1 started.

- 2026-12-07T03:41:03.406500+00:00 — P4 uploaded and remotely verified P3-M-iao-mixed-qcb-s2: 7 files.

- 2026-12-07T03:41:03.427451+00:00 — P4 upload P3-M-iao-mixed-control-s3 attempt 1 started.

- 2026-12-07T03:41:13.298852+00:00 — P4 uploaded and remotely verified P3-M-iao-mixed-control-s3: 7 files.

- 2026-12-07T03:41:13.328543+00:00 — P4 upload P3-M-iao-mixed-qcb-s3 attempt 1 started.

- 2026-12-07T03:41:21.996231+00:00 — P4 uploaded and remotely verified P3-M-iao-mixed-qcb-s3: 7 files.

- 2026-12-07T03:41:22.025509+00:00 — P4 upload cpu_ma_8bit_cifar100_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T03:41:31.995592+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar100_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T03:41:32.020638+00:00 — P4 upload cpu_ma_8bit_cifar100_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T03:41:33.700924+00:00 — P4 launch observation: 10/10 initial GPU engineering smokes passed; 8 production workers running (2/GPU), EFRAP training epochs recorded. Found round gate also applied to F seed2; request restricts it to V/MB. Corrected group condition and added regression assertion. Restarting only supervisor; training workers and 24-hour start remain unchanged.

- 2026-12-07T03:41:36.261777+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-07T03:41:40.487239+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar100_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T03:41:40.511790+00:00 — P4 upload cpu_ma_8bit_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:41:49.936973+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:41:49.961130+00:00 — P4 upload cpu_ma_8bit_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:41:58.828818+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T03:41:58.855545+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T03:42:08.326111+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T03:42:08.356139+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T03:42:17.524595+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T03:42:17.547136+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:42:26.662212+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:42:26.693217+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:42:35.364136+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T03:42:35.391838+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__sig_attempt001 attempt 1 started.

- 2026-12-07T03:42:36.397869+00:00 — P4 supervisor started PID=1759815; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-07T03:42:44.409950+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__sig_attempt001: 5 files.

- 2026-12-07T03:42:44.441724+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__sig_attempt002 attempt 1 started.

- 2026-12-07T03:42:53.911258+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__sig_attempt002: 5 files.

- 2026-12-07T03:42:53.936155+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__wanet_attempt001 attempt 1 started.

- 2026-12-07T03:43:02.955388+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__wanet_attempt001: 5 files.

- 2026-12-07T03:43:02.981628+00:00 — P4 upload cpu_ma_8bit_cifar10_resnet18_qcb__wanet_attempt002 attempt 1 started.

- 2026-12-07T03:43:11.701762+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_cifar10_resnet18_qcb__wanet_attempt002: 5 files.

- 2026-12-07T03:43:11.726263+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T03:43:20.594140+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T03:43:20.619808+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T03:43:25.788003+00:00 — P4 uploader fairness adjustment: re-scan after at most six packages so newly finished models take priority over the 171 CPU qualification records. Source/generation unchanged. Restart uploader only between child commands; preserve and record any unfinished upload operation.

- 2026-12-07T03:43:29.789358+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T03:43:29.842271+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:43:39.201654+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:43:39.230549+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:43:48.638593+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T03:43:48.668307+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__sig_attempt001 attempt 1 started.

- 2026-12-07T03:43:58.990596+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__sig_attempt001: 5 files.

- 2026-12-07T03:43:59.015680+00:00 — P4 upload cpu_ma_8bit_gtsrb_resnet18_qcb__sig_attempt002 attempt 1 started.

- 2026-12-07T03:44:08.936573+00:00 — P4 uploaded and remotely verified cpu_ma_8bit_gtsrb_resnet18_qcb__sig_attempt002: 5 files.

- 2026-12-07T03:44:08.961578+00:00 — P4 upload cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:44:18.178715+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:44:18.208803+00:00 — P4 upload cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:44:25.931629+00:00 — Uploader reload attempt found no child-free boundary and left uploader running. For controlled reload, pause only uploader parent and let its current external command finish; training is unaffected.

- 2026-12-07T03:44:28.962869+00:00 — Uploader controlled reload retained delivery/cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt002/upload_attempt0001 for retry; no external command interrupted.

- 2026-12-07T03:44:36.453851+00:00 — P4 deliver controller exited with code -15; restart scheduled with backoff.

- 2026-12-07T03:45:36.638759+00:00 — P4 upload registration_controller_v2 attempt 1 started.

- 2026-12-07T03:45:46.860068+00:00 — P4 uploaded and remotely verified registration_controller_v2: 11 files.

- 2026-12-07T03:45:46.889219+00:00 — P4 upload P4-V-c100-quest8-s1 attempt 1 started.

- 2026-12-07T03:45:54.495429+00:00 — P4 launch handoff verified: watchdog, corrected supervisor and incremental uploader healthy; 8 production attempts active (2 per A5000), 10 initial GPU smokes passed, no production runtime failure. First GPU start 2026-12-07T03:39:36Z, hard deadline 2026-12-08T03:39:36Z (12:39 KST). Registration_v1 remotely verified; new slot results are prioritized over diagnostic metadata. Existing P3 successes remain references; no push performed.

- 2026-12-07T03:45:55.802528+00:00 — P4 uploaded and remotely verified P4-V-c100-quest8-s1: 5 files.

- 2026-12-07T03:45:55.831607+00:00 — P4 upload smoke_P4-F-gtsrb-qat-efrap4-s1_attempt1 attempt 1 started.

- 2026-12-07T03:46:11.919069+00:00 — P4 uploaded and remotely verified smoke_P4-F-gtsrb-qat-efrap4-s1_attempt1: 12 files.

- 2026-12-07T03:46:11.947226+00:00 — P4 upload smoke_P4-V-c10-plain-s1_attempt1 attempt 1 started.

- 2026-12-07T03:46:16.075351+00:00 — TRAIN finished P4-V-gtsrb-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T03:46:16.290349+00:00 — Launching TRAIN P4-F-gtsrb-qat-efrap4-s2 attempt=1 GPU=3.

- 2026-12-07T03:46:26.531371+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-plain-s1_attempt1: 11 files.

- 2026-12-07T03:46:26.562636+00:00 — P4 upload smoke_P4-V-c10-quest4-s1_attempt1 attempt 1 started.

- 2026-12-07T03:46:45.698477+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quest4-s1_attempt1: 19 files.

- 2026-12-07T03:46:45.722993+00:00 — P4 upload smoke_P4-V-c10-tian8-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T03:47:07.563550+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-tian8-clean-s1_attempt1: 10 files.

- 2026-12-07T03:47:37.975504+00:00 — P4 upload P4-V-gtsrb-plain-s1 attempt 1 started.

- 2026-12-07T03:48:06.981582+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-plain-s1: 54 files.

- 2026-12-07T03:48:07.002232+00:00 — P4 upload smoke_P4-V-c100-plain-s1_attempt1 attempt 1 started.

- 2026-12-07T03:48:20.224463+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-plain-s1_attempt1: 11 files.

- 2026-12-07T03:48:20.252018+00:00 — P4 upload smoke_P4-V-c100-quest4-s1_attempt1 attempt 1 started.

- 2026-12-07T03:48:25.199266+00:00 — TRAIN finished P4-V-c10-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T03:48:26.564699+00:00 — Launching SMOKE P4-V-c10-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T03:48:39.743595+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quest4-s1_attempt1: 19 files.

- 2026-12-07T03:48:39.775244+00:00 — P4 upload smoke_P4-V-c100-tian8-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T03:48:53.309364+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-tian8-clean-s1_attempt1: 10 files.

- 2026-12-07T03:48:53.339838+00:00 — P4 upload smoke_P4-V-gtsrb-plain-s1_attempt1 attempt 1 started.

- 2026-12-07T03:48:58.601154+00:00 — TRAIN finished P4-V-c100-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T03:48:59.367887+00:00 — Launching SMOKE P4-V-c100-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T03:49:12.583644+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-plain-s1_attempt1: 11 files.

- 2026-12-07T03:49:12.611066+00:00 — P4 upload smoke_P4-V-gtsrb-quest4-s1_attempt1 attempt 1 started.

- 2026-12-07T03:49:21.139032+00:00 — SMOKE finished P4-V-c10-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:49:21.961795+00:00 — Launching TRAIN P4-V-c10-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T03:49:31.510013+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quest4-s1_attempt1: 19 files.

- 2026-12-07T03:49:54.359776+00:00 — SMOKE finished P4-V-c100-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T03:49:55.332401+00:00 — Launching TRAIN P4-V-c100-quest4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T03:50:02.172939+00:00 — P4 upload P4-V-c10-plain-s1 attempt 1 started.

- 2026-12-07T03:50:30.130039+00:00 — P4 uploaded and remotely verified P4-V-c10-plain-s1: 54 files.

- 2026-12-07T03:50:30.226155+00:00 — P4 upload P4-V-c100-plain-s1 attempt 1 started.

- 2026-12-07T03:51:00.546628+00:00 — P4 uploaded and remotely verified P4-V-c100-plain-s1: 54 files.

- 2026-12-07T03:51:00.576405+00:00 — P4 upload smoke_P4-V-c10-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T03:51:20.368851+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quest4-clean-s1_attempt1: 19 files.

- 2026-12-07T03:51:20.396849+00:00 — P4 upload smoke_P4-V-c100-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T03:51:40.291965+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quest4-clean-s1_attempt1: 19 files.

- 2026-12-07T03:51:40.322693+00:00 — P4 upload smoke_P4-V-gtsrb-tian8-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T03:51:53.709519+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-tian8-clean-s1_attempt1: 10 files.

- 2026-12-07T03:51:53.741332+00:00 — P4 upload cpu_ma_W4A4_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:52:02.912255+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:52:32.994651+00:00 — P4 upload cpu_ma_W4A4_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:52:42.319953+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T03:52:42.349106+00:00 — P4 upload cpu_ma_W4A4_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T03:52:51.518242+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T03:52:51.551036+00:00 — P4 upload cpu_ma_W4A4_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T03:53:00.171410+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T03:53:00.208445+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-07T03:53:09.177965+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-07T03:53:09.198465+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_adam_none_attempt002 attempt 1 started.

- 2026-12-07T03:53:18.410161+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_adam_none_attempt002: 5 files.

- 2026-12-07T03:53:18.433629+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_cleanparent-quest_none_attempt001 attempt 1 started.

- 2026-12-07T03:53:27.250128+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_cleanparent-quest_none_attempt001: 5 files.

- 2026-12-07T03:53:57.333893+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_cleanparent-quest_none_attempt002 attempt 1 started.

- 2026-12-07T03:54:06.353242+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_cleanparent-quest_none_attempt002: 5 files.

- 2026-12-07T03:54:06.380744+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-07T03:54:16.405368+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-07T03:54:16.432696+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_ls_none_attempt002 attempt 1 started.

- 2026-12-07T03:54:25.454925+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_ls_none_attempt002: 5 files.

- 2026-12-07T03:54:25.482416+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T03:54:34.549617+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-07T03:54:34.575576+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T03:54:43.545467+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_plain_none_attempt002: 5 files.

- 2026-12-07T03:54:43.571737+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt001 attempt 1 started.

- 2026-12-07T03:54:52.796749+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt001: 5 files.

- 2026-12-07T03:55:22.883588+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt002 attempt 1 started.

- 2026-12-07T03:55:31.658100+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt002: 5 files.

- 2026-12-07T03:55:31.690239+00:00 — P4 upload cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt003 attempt 1 started.

- 2026-12-07T03:55:40.207022+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_resnet18_normal_sgd200_none_attempt003: 5 files.

- 2026-12-07T03:55:40.233587+00:00 — P4 upload cpu_normal_FP32_cifar100_vgg16bn_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T03:55:49.350263+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_vgg16bn_normal_plain_none_attempt001: 5 files.

- 2026-12-07T03:55:49.387234+00:00 — P4 upload cpu_normal_FP32_cifar100_vgg16bn_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T03:55:57.819024+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar100_vgg16bn_normal_plain_none_attempt002: 5 files.

- 2026-12-07T03:55:57.851040+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-07T03:56:07.182233+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-07T03:56:07.224172+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_adam_none_attempt002 attempt 1 started.

- 2026-12-07T03:56:16.101619+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_adam_none_attempt002: 5 files.

- 2026-12-07T03:56:46.193916+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_cleanparent-quest_none_attempt001 attempt 1 started.

- 2026-12-07T03:56:56.277896+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_cleanparent-quest_none_attempt001: 5 files.

- 2026-12-07T03:56:56.310113+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_cleanparent-quest_none_attempt002 attempt 1 started.

- 2026-12-07T03:57:05.141246+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_cleanparent-quest_none_attempt002: 5 files.

- 2026-12-07T03:57:05.177035+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-07T03:57:14.509928+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-07T03:57:14.545001+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_ls_none_attempt002 attempt 1 started.

- 2026-12-07T03:57:23.124259+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_ls_none_attempt002: 5 files.

- 2026-12-07T03:57:23.161726+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T03:57:31.895250+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-07T03:57:31.931582+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T03:57:40.761945+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_plain_none_attempt002: 5 files.

- 2026-12-07T03:58:10.858349+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt001 attempt 1 started.

- 2026-12-07T03:58:20.492138+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt001: 5 files.

- 2026-12-07T03:58:20.525307+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt002 attempt 1 started.

- 2026-12-07T03:58:29.608888+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt002: 5 files.

- 2026-12-07T03:58:29.642580+00:00 — P4 upload cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt003 attempt 1 started.

- 2026-12-07T03:58:38.525086+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_resnet18_normal_sgd200_none_attempt003: 5 files.

- 2026-12-07T03:58:38.560379+00:00 — P4 upload cpu_normal_FP32_cifar10_vgg16bn_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T03:58:48.195821+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_vgg16bn_normal_plain_none_attempt001: 5 files.

- 2026-12-07T03:58:48.229442+00:00 — P4 upload cpu_normal_FP32_cifar10_vgg16bn_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T03:58:59.967044+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_cifar10_vgg16bn_normal_plain_none_attempt002: 5 files.

- 2026-12-07T03:59:00.003945+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-07T03:59:08.884281+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-07T03:59:38.981527+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_adam_none_attempt002 attempt 1 started.

- 2026-12-07T03:59:47.969917+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_adam_none_attempt002: 5 files.

- 2026-12-07T03:59:48.003509+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_cleanparent-quest_none_attempt001 attempt 1 started.

- 2026-12-07T03:59:57.485025+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_cleanparent-quest_none_attempt001: 5 files.

- 2026-12-07T03:59:57.518982+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_cleanparent-quest_none_attempt002 attempt 1 started.

- 2026-12-07T04:00:07.097368+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_cleanparent-quest_none_attempt002: 5 files.

- 2026-12-07T04:00:07.129958+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-07T04:00:16.609411+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-07T04:00:16.637715+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt002 attempt 1 started.

- 2026-12-07T04:00:25.968142+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt002: 5 files.

- 2026-12-07T04:00:25.996654+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T04:00:43.446041+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-07T04:01:13.533922+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T04:01:23.816305+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_plain_none_attempt002: 5 files.

- 2026-12-07T04:01:23.846953+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt001 attempt 1 started.

- 2026-12-07T04:01:34.177479+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt001: 5 files.

- 2026-12-07T04:01:34.215488+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt002 attempt 1 started.

- 2026-12-07T04:01:53.415536+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt002: 5 files.

- 2026-12-07T04:01:53.446437+00:00 — P4 upload cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt003 attempt 1 started.

- 2026-12-07T04:02:06.985074+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_resnet18_normal_sgd200_none_attempt003: 5 files.

- 2026-12-07T04:02:07.013976+00:00 — P4 upload cpu_normal_FP32_gtsrb_vgg16bn_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T04:02:16.990884+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_vgg16bn_normal_plain_none_attempt001: 5 files.

- 2026-12-07T04:02:17.015773+00:00 — P4 upload cpu_normal_FP32_gtsrb_vgg16bn_normal_plain_none_attempt002 attempt 1 started.

- 2026-12-07T04:02:25.834968+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb_vgg16bn_normal_plain_none_attempt002: 5 files.

- 2026-12-07T04:02:55.927228+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qat-efrap4_none_attempt001 attempt 1 started.

- 2026-12-07T04:03:09.805762+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qat-efrap4_none_attempt001: 5 files.

- 2026-12-07T04:03:09.832437+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qat-efrap4_none_attempt002 attempt 1 started.

- 2026-12-07T04:03:10.707923+00:00 — TRAIN finished P4-F-gtsrb-qat-efrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T04:03:12.060476+00:00 — Launching SMOKE P4-V-gtsrb-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-07T04:03:19.504596+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qat-efrap4_none_attempt002: 5 files.

- 2026-12-07T04:03:19.537018+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:03:22.123883+00:00 — TRAIN finished P4-F-gtsrb-qat-efrap4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T04:03:22.566374+00:00 — Launching SMOKE P4-V-c10-quest8-s1 attempt=1 GPU=0.

- 2026-12-07T04:03:29.115450+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:03:29.142542+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:03:38.313185+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:03:38.342738+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-07T04:03:47.726916+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-07T04:03:47.749244+00:00 — P4 upload cpu_normal_W4A4_cifar100_resnet18_normal_qatw8_none_attempt002 attempt 1 started.

- 2026-12-07T04:03:57.428715+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_resnet18_normal_qatw8_none_attempt002: 5 files.

- 2026-12-07T04:04:04.619324+00:00 — SMOKE finished P4-V-gtsrb-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T04:04:05.968171+00:00 — Launching TRAIN P4-V-gtsrb-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-07T04:04:16.029000+00:00 — SMOKE finished P4-V-c10-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T04:04:16.224317+00:00 — Launching TRAIN P4-V-c10-quest8-s1 attempt=1 GPU=0.

- 2026-12-07T04:04:28.116301+00:00 — P4 upload P4-F-gtsrb-qat-efrap4-s1 attempt 1 started.

- 2026-12-07T04:05:17.087590+00:00 — P4 uploaded and remotely verified P4-F-gtsrb-qat-efrap4-s1: 114 files.

- 2026-12-07T04:05:17.184384+00:00 — P4 upload P4-F-gtsrb-qat-efrap4-s3 attempt 1 started.

- 2026-12-07T04:06:06.148064+00:00 — P4 uploaded and remotely verified P4-F-gtsrb-qat-efrap4-s3: 114 files.

- 2026-12-07T04:06:06.180239+00:00 — P4 upload smoke_P4-V-c10-quest8-s1_attempt1 attempt 1 started.

- 2026-12-07T04:06:25.928822+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quest8-s1_attempt1: 19 files.

- 2026-12-07T04:06:25.957067+00:00 — P4 upload smoke_P4-V-gtsrb-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T04:06:55.231107+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quest4-clean-s1_attempt1: 19 files.

- 2026-12-07T04:06:55.260889+00:00 — P4 upload cpu_normal_W4A4_cifar100_vgg16bn_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:07:04.480785+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_vgg16bn_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:07:04.514249+00:00 — P4 upload cpu_normal_W4A4_cifar100_vgg16bn_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:07:13.689227+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar100_vgg16bn_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:07:43.763416+00:00 — P4 upload cpu_normal_W4A4_cifar10_mobilenetv2_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:07:53.791192+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_mobilenetv2_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:07:53.818297+00:00 — P4 upload cpu_normal_W4A4_cifar10_mobilenetv2_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:08:03.846261+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_mobilenetv2_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:08:03.882915+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qat-efrap4_none_attempt001 attempt 1 started.

- 2026-12-07T04:08:12.652463+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qat-efrap4_none_attempt001: 5 files.

- 2026-12-07T04:08:12.683226+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qat-efrap4_none_attempt002 attempt 1 started.

- 2026-12-07T04:08:21.512837+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qat-efrap4_none_attempt002: 5 files.

- 2026-12-07T04:08:21.546381+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:08:30.471186+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:08:30.501276+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:08:39.419265+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:09:09.511884+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-07T04:09:21.397845+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-07T04:09:21.421489+00:00 — P4 upload cpu_normal_W4A4_cifar10_resnet18_normal_qatw8_none_attempt002 attempt 1 started.

- 2026-12-07T04:09:30.032257+00:00 — TRAIN finished P4-F-gtsrb-qat-efrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T04:09:30.967570+00:00 — Launching SMOKE P4-V-gtsrb-quest8-s1 attempt=1 GPU=3.

- 2026-12-07T04:09:31.445079+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_resnet18_normal_qatw8_none_attempt002: 5 files.

- 2026-12-07T04:09:31.471175+00:00 — P4 upload cpu_normal_W4A4_cifar10_vgg16bn_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:09:40.742786+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_vgg16bn_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:09:40.776930+00:00 — P4 upload cpu_normal_W4A4_cifar10_vgg16bn_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:09:50.361050+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_cifar10_vgg16bn_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:09:50.385051+00:00 — P4 upload cpu_normal_W4A4_gtsrb_mobilenetv2_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:09:59.981489+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_mobilenetv2_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:10:00.010999+00:00 — P4 upload cpu_normal_W4A4_gtsrb_mobilenetv2_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:10:08.588930+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_mobilenetv2_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:10:26.523808+00:00 — SMOKE finished P4-V-gtsrb-quest8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T04:10:27.899131+00:00 — Launching TRAIN P4-V-gtsrb-quest8-s1 attempt=1 GPU=3.

- 2026-12-07T04:10:39.029932+00:00 — P4 upload P4-F-gtsrb-qat-efrap4-s2 attempt 1 started.

- 2026-12-07T04:11:30.149526+00:00 — P4 uploaded and remotely verified P4-F-gtsrb-qat-efrap4-s2: 114 files.

- 2026-12-07T04:11:30.179536+00:00 — P4 upload smoke_P4-V-gtsrb-quest8-s1_attempt1 attempt 1 started.

- 2026-12-07T04:11:49.469494+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quest8-s1_attempt1: 18 files.

- 2026-12-07T04:11:49.504188+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qat-efrap4_none_attempt001 attempt 1 started.

- 2026-12-07T04:11:58.883227+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qat-efrap4_none_attempt001: 5 files.

- 2026-12-07T04:11:58.919792+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qat-efrap4_none_attempt002 attempt 1 started.

- 2026-12-07T04:12:08.596713+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qat-efrap4_none_attempt002: 5 files.

- 2026-12-07T04:12:08.629540+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:12:17.805779+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:12:17.842021+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:12:27.028750+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:12:57.123038+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-07T04:13:08.458583+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-07T04:13:08.497098+00:00 — P4 upload cpu_normal_W4A4_gtsrb_resnet18_normal_qatw8_none_attempt002 attempt 1 started.

- 2026-12-07T04:13:17.571392+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_resnet18_normal_qatw8_none_attempt002: 5 files.

- 2026-12-07T04:13:17.598159+00:00 — P4 upload cpu_normal_W4A4_gtsrb_vgg16bn_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T04:13:26.966569+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_vgg16bn_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T04:13:27.004190+00:00 — P4 upload cpu_normal_W4A4_gtsrb_vgg16bn_normal_qat-iao4_none_attempt002 attempt 1 started.

- 2026-12-07T04:13:36.030716+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb_vgg16bn_normal_qat-iao4_none_attempt002: 5 files.

- 2026-12-07T04:13:36.063056+00:00 — P4 upload cpu_quanti_8bit+W4_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:13:45.042573+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:13:45.077928+00:00 — P4 upload cpu_quanti_8bit+W4_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:13:53.903320+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:14:23.995827+00:00 — P4 upload cpu_quanti_8bit+W4_cifar100_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:14:33.428962+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar100_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:14:33.463016+00:00 — P4 upload cpu_quanti_8bit+W4_cifar100_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:14:42.289500+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar100_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:14:42.326517+00:00 — P4 upload cpu_quanti_8bit+W4_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:14:51.557526+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:14:51.582223+00:00 — P4 upload cpu_quanti_8bit+W4_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:15:00.305964+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:15:00.330503+00:00 — P4 upload cpu_quanti_8bit+W4_cifar10_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:15:09.802391+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar10_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:15:09.839962+00:00 — P4 upload cpu_quanti_8bit+W4_cifar10_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:15:18.467970+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_cifar10_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:15:48.563750+00:00 — P4 upload cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt002 attempt 2 started.

- 2026-12-07T04:15:53.531007+00:00 — P4 uploaded and remotely verified cpu_ma_W4A4_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:15:53.571795+00:00 — P4 upload cpu_quanti_8bit+W4_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:16:02.809034+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:16:02.839363+00:00 — P4 upload cpu_quanti_8bit+W4_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:16:11.964929+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:16:11.992291+00:00 — P4 upload cpu_quanti_8bit+W4_gtsrb_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:16:21.613221+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_gtsrb_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:16:21.647368+00:00 — P4 upload cpu_quanti_8bit+W4_gtsrb_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:16:30.324839+00:00 — P4 uploaded and remotely verified cpu_quanti_8bit+W4_gtsrb_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:16:30.352199+00:00 — P4 upload cpu_quanti_W4_cifar100_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:16:40.025128+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_cifar100_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:17:10.115540+00:00 — P4 upload cpu_quanti_W4_cifar100_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:17:18.943065+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_cifar100_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:17:18.977053+00:00 — P4 upload cpu_quanti_W4_cifar10_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:17:28.003286+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_cifar10_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:17:28.027924+00:00 — P4 upload cpu_quanti_W4_cifar10_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:17:41.909505+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_cifar10_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:17:41.940435+00:00 — P4 upload cpu_quanti_W4_gtsrb_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:17:51.666296+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_gtsrb_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:17:51.706504+00:00 — P4 upload cpu_quanti_W4_gtsrb_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:18:00.536943+00:00 — P4 uploaded and remotely verified cpu_quanti_W4_gtsrb_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:18:00.572636+00:00 — P4 upload cpu_quest_8bit_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:18:10.904393+00:00 — P4 uploaded and remotely verified cpu_quest_8bit_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:18:40.995129+00:00 — P4 upload cpu_quest_8bit_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:18:50.429436+00:00 — P4 uploaded and remotely verified cpu_quest_8bit_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:18:50.470158+00:00 — P4 upload cpu_quest_8bit_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:19:00.102165+00:00 — P4 uploaded and remotely verified cpu_quest_8bit_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:19:00.134535+00:00 — P4 upload cpu_quest_8bit_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:19:11.318154+00:00 — P4 uploaded and remotely verified cpu_quest_8bit_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:19:11.352607+00:00 — P4 upload cpu_quest_W4A4_cifar100_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:19:24.294740+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:19:24.333317+00:00 — P4 upload cpu_quest_W4A4_cifar100_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:19:33.012610+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:19:33.043994+00:00 — P4 upload cpu_quest_W4A4_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:19:41.910825+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:20:12.006268+00:00 — P4 upload cpu_quest_W4A4_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:20:20.993017+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:20:21.018829+00:00 — P4 upload cpu_quest_W4A4_cifar100_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:20:30.643353+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:20:30.681101+00:00 — P4 upload cpu_quest_W4A4_cifar100_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:20:44.475558+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar100_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:20:44.504538+00:00 — P4 upload cpu_quest_W4A4_cifar10_mobilenetv2_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:20:54.380208+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_mobilenetv2_control__none_attempt001: 5 files.

- 2026-12-07T04:20:54.414489+00:00 — P4 upload cpu_quest_W4A4_cifar10_mobilenetv2_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:21:03.944317+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_mobilenetv2_control__none_attempt002: 5 files.

- 2026-12-07T04:21:03.981957+00:00 — P4 upload cpu_quest_W4A4_cifar10_mobilenetv2_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:21:13.761835+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_mobilenetv2_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:21:43.858607+00:00 — P4 upload cpu_quest_W4A4_cifar10_mobilenetv2_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:21:53.242009+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_mobilenetv2_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:21:53.278329+00:00 — P4 upload cpu_quest_W4A4_cifar10_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:22:01.961808+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:22:01.989793+00:00 — P4 upload cpu_quest_W4A4_cifar10_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:22:10.863696+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:22:10.895001+00:00 — P4 upload cpu_quest_W4A4_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:22:21.469909+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:22:21.502367+00:00 — P4 upload cpu_quest_W4A4_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:22:34.891013+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:22:34.924554+00:00 — P4 upload cpu_quest_W4A4_cifar10_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:22:44.206667+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:23:14.292069+00:00 — P4 upload cpu_quest_W4A4_cifar10_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:23:23.164562+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_cifar10_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:23:23.196860+00:00 — P4 upload cpu_quest_W4A4_gtsrb_mobilenetv2_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:23:32.470082+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_mobilenetv2_control__none_attempt001: 5 files.

- 2026-12-07T04:23:32.507599+00:00 — P4 upload cpu_quest_W4A4_gtsrb_mobilenetv2_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:23:41.631991+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_mobilenetv2_control__none_attempt002: 5 files.

- 2026-12-07T04:23:41.664221+00:00 — P4 upload cpu_quest_W4A4_gtsrb_mobilenetv2_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:23:50.998472+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_mobilenetv2_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:23:51.030524+00:00 — P4 upload cpu_quest_W4A4_gtsrb_mobilenetv2_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:24:05.226445+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_mobilenetv2_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:24:05.263265+00:00 — P4 upload cpu_quest_W4A4_gtsrb_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:24:14.694527+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:24:44.796132+00:00 — P4 upload cpu_quest_W4A4_gtsrb_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:24:53.732023+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:24:53.764472+00:00 — P4 upload cpu_quest_W4A4_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:25:03.240626+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:25:03.267836+00:00 — P4 upload cpu_quest_W4A4_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:25:12.189760+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:25:12.223913+00:00 — P4 upload cpu_quest_W4A4_gtsrb_vgg16bn_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:25:23.404972+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_vgg16bn_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:25:23.443229+00:00 — P4 upload cpu_quest_W4A4_gtsrb_vgg16bn_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:25:32.419380+00:00 — P4 uploaded and remotely verified cpu_quest_W4A4_gtsrb_vgg16bn_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:25:32.448676+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:25:42.583855+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:26:12.675452+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:26:21.510887+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:26:21.547576+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T04:26:31.682457+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T04:26:31.713068+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T04:26:40.936565+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T04:26:40.974417+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:26:50.308538+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:26:50.333649+00:00 — P4 upload cpu_tian_8bit_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:27:01.108470+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:27:01.140705+00:00 — P4 upload cpu_tian_8bit_cifar10_mobilenetv2_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:27:10.826275+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_mobilenetv2_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:27:40.889837+00:00 — P4 upload cpu_tian_8bit_cifar10_mobilenetv2_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:27:49.916596+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_mobilenetv2_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:27:49.956871+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:27:59.942209+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:27:59.977929+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:28:08.856162+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:28:08.894628+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T04:28:18.323669+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T04:28:18.365134+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T04:28:29.606255+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T04:28:29.632471+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:28:38.963940+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:29:09.051928+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:29:18.583214+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:29:18.609695+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__wanet_attempt001 attempt 1 started.

- 2026-12-07T04:29:27.781842+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__wanet_attempt001: 5 files.

- 2026-12-07T04:29:27.814684+00:00 — P4 upload cpu_tian_8bit_cifar10_resnet18_qcb__wanet_attempt002 attempt 1 started.

- 2026-12-07T04:29:36.645579+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_cifar10_resnet18_qcb__wanet_attempt002: 5 files.

- 2026-12-07T04:29:36.685461+00:00 — P4 upload cpu_tian_8bit_gtsrb_mobilenetv2_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:29:46.316387+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_mobilenetv2_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:29:46.354330+00:00 — P4 upload cpu_tian_8bit_gtsrb_mobilenetv2_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:29:55.227970+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_mobilenetv2_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:29:55.260849+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-07T04:30:09.254271+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_control__none_attempt001: 5 files.

- 2026-12-07T04:30:39.349846+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_control__none_attempt002 attempt 1 started.

- 2026-12-07T04:30:48.135124+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_control__none_attempt002: 5 files.

- 2026-12-07T04:30:48.161398+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_qcb__blended_attempt001 attempt 1 started.

- 2026-12-07T04:30:57.337591+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_qcb__blended_attempt001: 5 files.

- 2026-12-07T04:30:57.373176+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_qcb__blended_attempt002 attempt 1 started.

- 2026-12-07T04:31:06.156865+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_qcb__blended_attempt002: 5 files.

- 2026-12-07T04:31:06.194119+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:31:16.277781+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:31:16.311045+00:00 — P4 upload cpu_tian_8bit_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:31:25.398173+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:31:25.437211+00:00 — P4 upload cpu_tian_8bit_stl10native_resnet18_qcb_tian8_patch_attempt001 attempt 1 started.

- 2026-12-07T04:31:34.669720+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_stl10native_resnet18_qcb_tian8_patch_attempt001: 5 files.

- 2026-12-07T04:32:04.756439+00:00 — P4 upload cpu_tian_8bit_stl10native_resnet18_qcb_tian8_patch_attempt002 attempt 1 started.

- 2026-12-07T04:32:13.291105+00:00 — P4 uploaded and remotely verified cpu_tian_8bit_stl10native_resnet18_qcb_tian8_patch_attempt002: 5 files.

- 2026-12-07T04:32:13.326373+00:00 — P4 upload cpu_tian_W4A4_cifar100_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:32:22.951088+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_cifar100_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:32:22.991752+00:00 — P4 upload cpu_tian_W4A4_cifar100_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:32:31.769919+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_cifar100_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:32:31.808115+00:00 — P4 upload cpu_tian_W4A4_cifar10_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:32:41.439537+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_cifar10_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:32:41.474932+00:00 — P4 upload cpu_tian_W4A4_cifar10_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:32:50.360775+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_cifar10_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T04:32:50.395747+00:00 — P4 upload cpu_tian_W4A4_gtsrb_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-07T04:33:04.490408+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_gtsrb_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-07T04:33:34.580341+00:00 — P4 upload cpu_tian_W4A4_gtsrb_resnet18_qcb__patch_attempt002 attempt 1 started.

- 2026-12-07T04:33:44.306531+00:00 — P4 uploaded and remotely verified cpu_tian_W4A4_gtsrb_resnet18_qcb__patch_attempt002: 5 files.

- 2026-12-07T05:39:22.314677+00:00 — P4 upload P4-V-gtsrb-quest4-s1 attempt 1 started.

- 2026-12-07T05:39:24.510427+00:00 — TRAIN finished P4-V-gtsrb-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T05:39:25.495320+00:00 — Launching SMOKE P4-V-c10-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:39:58.420697+00:00 — SMOKE finished P4-V-c10-adam-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T05:39:58.819139+00:00 — Launching TRAIN P4-V-c10-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:40:15.964232+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quest4-s1: 121 files.

- 2026-12-07T05:40:46.064018+00:00 — P4 upload smoke_P4-V-c10-adam-s1_attempt1 attempt 1 started.

- 2026-12-07T05:41:00.870472+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-adam-s1_attempt1: 11 files.

- 2026-12-07T05:48:45.321482+00:00 — TRAIN finished P4-V-c10-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T05:48:47.109682+00:00 — Launching SMOKE P4-V-c100-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:49:02.197353+00:00 — P4 upload P4-V-c10-adam-s1 attempt 1 started.

- 2026-12-07T05:49:18.458231+00:00 — SMOKE finished P4-V-c100-adam-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T05:49:20.517405+00:00 — Launching TRAIN P4-V-c100-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:49:32.841660+00:00 — P4 uploaded and remotely verified P4-V-c10-adam-s1: 54 files.

- 2026-12-07T05:50:02.952043+00:00 — P4 upload smoke_P4-V-c100-adam-s1_attempt1 attempt 1 started.

- 2026-12-07T05:50:17.000883+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-adam-s1_attempt1: 11 files.

- 2026-12-07T05:58:16.752292+00:00 — TRAIN finished P4-V-c100-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T05:58:18.351414+00:00 — P4 upload P4-V-c100-adam-s1 attempt 1 started.

- 2026-12-07T05:58:19.540720+00:00 — Launching SMOKE P4-V-gtsrb-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:58:40.811531+00:00 — SMOKE finished P4-V-gtsrb-adam-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T05:58:42.266599+00:00 — Launching TRAIN P4-V-gtsrb-adam-s1 attempt=1 GPU=3.

- 2026-12-07T05:58:47.044196+00:00 — P4 uploaded and remotely verified P4-V-c100-adam-s1: 54 files.

- 2026-12-07T05:59:17.142458+00:00 — P4 upload smoke_P4-V-gtsrb-adam-s1_attempt1 attempt 1 started.

- 2026-12-07T05:59:30.891700+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-adam-s1_attempt1: 11 files.

- 2026-12-07T06:03:56.993816+00:00 — TRAIN finished P4-V-gtsrb-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T06:03:58.517945+00:00 — Launching TRAIN P4-V-c10-tian8-clean-s1 attempt=1 GPU=3.

- 2026-12-07T06:04:01.805389+00:00 — P4 upload P4-V-gtsrb-adam-s1 attempt 1 started.

- 2026-12-07T06:04:31.093632+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-adam-s1: 54 files.

- 2026-12-07T06:11:01.336779+00:00 — TRAIN finished P4-V-gtsrb-quest8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T06:11:01.600119+00:00 — Launching TRAIN P4-V-gtsrb-quest8-s1 attempt=2 GPU=3.

- 2026-12-07T06:14:23.582248+00:00 — TRAIN finished P4-V-gtsrb-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T06:14:23.964720+00:00 — Launching TRAIN P4-V-c100-tian8-clean-s1 attempt=1 GPU=0.

- 2026-12-07T06:14:32.733877+00:00 — P4 upload P4-V-gtsrb-quest4-clean-s1 attempt 1 started.

- 2026-12-07T06:15:34.869220+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quest4-clean-s1: 121 files.

- 2026-12-07T07:47:40.280216+00:00 — TRAIN finished P4-V-c10-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T07:47:40.716004+00:00 — Launching TRAIN P4-V-gtsrb-tian8-clean-s1 attempt=1 GPU=1.

- 2026-12-07T07:47:46.558879+00:00 — P4 upload P4-V-c10-quest4-s1 attempt 1 started.

- 2026-12-07T07:47:50.800208+00:00 — TRAIN finished P4-V-c100-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T07:47:51.120371+00:00 — Launching SMOKE P4-V-c10-ma8-s1 attempt=1 GPU=1.

- 2026-12-07T07:48:42.163379+00:00 — P4 uploaded and remotely verified P4-V-c10-quest4-s1: 121 files.

- 2026-12-07T07:48:42.270364+00:00 — P4 upload P4-V-c100-quest4-s1 attempt 1 started.

- 2026-12-07T07:48:50.163235+00:00 — SMOKE finished P4-V-c10-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T07:48:50.612250+00:00 — Launching TRAIN P4-V-c10-ma8-s1 attempt=1 GPU=1.

- 2026-12-07T07:49:36.485918+00:00 — P4 uploaded and remotely verified P4-V-c100-quest4-s1: 121 files.

- 2026-12-07T07:50:06.589745+00:00 — P4 upload smoke_P4-V-c10-ma8-s1_attempt1 attempt 1 started.

- 2026-12-07T07:50:20.836771+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ma8-s1_attempt1: 10 files.

- 2026-12-07T07:55:22.214005+00:00 — P4 upload P4-V-c10-quest4-clean-s1 attempt 1 started.

- 2026-12-07T07:55:26.459383+00:00 — TRAIN finished P4-V-c10-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T07:55:26.461523+00:00 — TRAIN finished P4-V-c100-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T07:55:27.565849+00:00 — Launching SMOKE P4-V-c100-ma8-s1 attempt=1 GPU=2.

- 2026-12-07T07:55:27.599873+00:00 — Launching SMOKE P4-V-gtsrb-ma8-s1 attempt=1 GPU=2.

- 2026-12-07T07:56:15.934233+00:00 — P4 uploaded and remotely verified P4-V-c10-quest4-clean-s1: 121 files.

- 2026-12-07T07:56:16.050738+00:00 — P4 upload P4-V-c100-quest4-clean-s1 attempt 1 started.

- 2026-12-07T07:56:20.941636+00:00 — SMOKE finished P4-V-gtsrb-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T07:56:20.944293+00:00 — SMOKE finished P4-V-c100-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T07:56:21.767763+00:00 — Launching TRAIN P4-V-c100-ma8-s1 attempt=1 GPU=2.

- 2026-12-07T07:56:21.796525+00:00 — Launching TRAIN P4-V-gtsrb-ma8-s1 attempt=1 GPU=2.

- 2026-12-07T07:57:10.861733+00:00 — P4 uploaded and remotely verified P4-V-c100-quest4-clean-s1: 121 files.

- 2026-12-07T07:57:40.964000+00:00 — P4 upload smoke_P4-V-c100-ma8-s1_attempt1 attempt 1 started.

- 2026-12-07T07:58:01.101366+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-ma8-s1_attempt1: 10 files.

- 2026-12-07T07:58:01.128059+00:00 — P4 upload smoke_P4-V-gtsrb-ma8-s1_attempt1 attempt 1 started.

- 2026-12-07T07:58:15.053950+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-ma8-s1_attempt1: 10 files.

- 2026-12-07T08:00:00.531381+00:00 — TRAIN finished P4-V-c10-quest8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T08:00:02.925866+00:00 — Launching TRAIN P4-V-c10-quest8-s1 attempt=2 GPU=0.

- 2026-12-07T08:13:56.950643+00:00 — TRAIN finished P4-V-c10-tian8-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:13:57.613041+00:00 — Launching SMOKE P4-V-c10-sgd200-s1 attempt=1 GPU=3.

- 2026-12-07T08:14:17.264783+00:00 — P4 upload P4-V-c10-tian8-clean-s1 attempt 1 started.

- 2026-12-07T08:14:30.008833+00:00 — SMOKE finished P4-V-c10-sgd200-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T08:14:30.756744+00:00 — Launching TRAIN P4-V-c10-sgd200-s1 attempt=1 GPU=3.

- 2026-12-07T08:14:38.118271+00:00 — P4 uploaded and remotely verified P4-V-c10-tian8-clean-s1: 14 files.

- 2026-12-07T08:15:08.213187+00:00 — P4 upload smoke_P4-V-c10-sgd200-s1_attempt1 attempt 1 started.

- 2026-12-07T08:15:22.691395+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-sgd200-s1_attempt1: 11 files.

- 2026-12-07T08:31:41.590790+00:00 — User requested latest commits and priority update. Fetched origin/master d39c8d79; 5828ea4d adds NB87 before existing stages. Holding new dispatch during registration update; existing 8 training processes continue. Existing 24-hour budget retained pending any direct change.
- 2026-12-07T08:12Z 받는 쪽이 묶음 NB(87 슬롯, development)를 더했습니다(사용자 지시 2026-12-07, REQUEST.md 0절, prediction.md 덧붙임). 기존 132 슬롯은 바뀌지 않았습니다(make_slots.py로 다시 만들어 비교함). push 전이라 A5000 작업은 아직 시작 전입니다.

- 2026-12-07T08:33:25.441008+00:00 — P4 upload P4-V-c100-tian8-clean-s1 attempt 1 started.

- 2026-12-07T08:33:26.304396+00:00 — TRAIN finished P4-V-c100-tian8-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:33:42.554132+00:00 — P4 uploaded and remotely verified P4-V-c100-tian8-clean-s1: 14 files.

- 2026-12-07T08:37:52.823004+00:00 — NB execution specification written before dataset derivation/new qualification: balanced GTSRB10, Tiny original60 epochs for plain/LS/W8, IAO40+20, first-priority alternating datasets/recipes. User requested latest-commit execution; no repeated approval requested.

- 2026-12-07T08:37:55.627207+00:00 — Built GTSRB10: classes [1, 2, 4, 5, 9, 10, 12, 13, 25, 38], 5000 balanced TRAIN, 6480 TEST; data and split hashes registered locally.

- 2026-12-07T08:37:57.265589+00:00 — TRAIN finished P4-V-gtsrb-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:37:59.605117+00:00 — NB candidate plan_v4.json prepared: 219 slots, source nb_v1, existing 132 executable slots unchanged. GTSRB10 data audited, Tiny bytes verified. Candidate not active; new route CPU qualification and data delivery required.

- 2026-12-07T08:38:13.491209+00:00 — P4 upload P4-V-gtsrb-ma8-s1 attempt 1 started.

- 2026-12-07T08:38:30.932783+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma8-s1: 14 files.

- 2026-12-07T08:39:08.220544+00:00 — P4 CPU qualification start P4-NB-tiny-ls-s1 attempt001.

- 2026-12-07T08:39:08.220694+00:00 — P4 CPU qualification start P4-NB-tiny-plain-s1 attempt001.

- 2026-12-07T08:39:11.443759+00:00 — P4 CPU qualification PASS P4-NB-tiny-plain-s1: .

- 2026-12-07T08:39:11.445109+00:00 — P4 CPU qualification start P4-NB-tiny-qatw8-s1 attempt001.

- 2026-12-07T08:39:11.493399+00:00 — P4 CPU qualification PASS P4-NB-tiny-ls-s1: .

- 2026-12-07T08:39:11.495123+00:00 — P4 CPU qualification start P4-NB-tiny-qatiao4-s1 attempt001.

- 2026-12-07T08:39:14.865680+00:00 — P4 CPU qualification PASS P4-NB-tiny-qatw8-s1: .

- 2026-12-07T08:39:14.867396+00:00 — P4 CPU qualification start P4-NB-gtsrb10-plain-s1 attempt001.

- 2026-12-07T08:39:15.067763+00:00 — P4 CPU qualification PASS P4-NB-tiny-qatiao4-s1: .

- 2026-12-07T08:39:15.069052+00:00 — P4 CPU qualification start P4-NB-gtsrb10-adam-s1 attempt001.

- 2026-12-07T08:39:18.088023+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-plain-s1: .

- 2026-12-07T08:39:18.089838+00:00 — P4 CPU qualification start P4-NB-gtsrb10-sgd200-s1 attempt001.

- 2026-12-07T08:39:18.440719+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-adam-s1: .

- 2026-12-07T08:39:18.442427+00:00 — P4 CPU qualification start P4-NB-gtsrb10-ls-s1 attempt001.

- 2026-12-07T08:39:21.311449+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-sgd200-s1: .

- 2026-12-07T08:39:21.313507+00:00 — P4 CPU qualification start P4-NB-gtsrb10-qatw8-s1 attempt001.

- 2026-12-07T08:39:21.763351+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-ls-s1: .

- 2026-12-07T08:39:21.764535+00:00 — P4 CPU qualification start P4-NB-gtsrb10-qatiao4-s1 attempt001.

- 2026-12-07T08:39:24.485871+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-qatw8-s1: .

- 2026-12-07T08:39:25.136070+00:00 — P4 CPU qualification PASS P4-NB-gtsrb10-qatiao4-s1: .

- 2026-12-07T08:39:31.145250+00:00 — P4 upload registration_nb_data_v1 attempt 1 started.

- 2026-12-07T08:39:47.441647+00:00 — P4 uploaded and remotely verified registration_nb_data_v1: 8 files.

- 2026-12-07T08:39:47.482019+00:00 — P4 upload cpu_normal_FP32_gtsrb10_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-07T08:39:57.514288+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb10_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-07T08:39:57.551502+00:00 — P4 upload cpu_normal_FP32_gtsrb10_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-07T08:40:07.835762+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb10_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-07T08:40:07.873504+00:00 — P4 upload cpu_normal_FP32_gtsrb10_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T08:40:17.506997+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb10_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-07T08:40:17.549487+00:00 — P4 upload cpu_normal_FP32_gtsrb10_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-07T08:40:28.785984+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb10_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-07T08:40:28.818045+00:00 — P4 upload cpu_normal_FP32_gtsrb10_resnet18_normal_sgd200_none_attempt001 attempt 1 started.

- 2026-12-07T08:40:38.847539+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_gtsrb10_resnet18_normal_sgd200_none_attempt001: 5 files.

- 2026-12-07T08:41:01.324752+00:00 — NB preparation verified: top classes 1,2,4,5,9,10,12,13,25,38; TRAIN5000, TEST6480; roles 1000/1000/1000/3480; normalization mean .3422/.3104/.3169 std .2751/.2595/.2616. New 10 CPU routes pass; reused prior 84 source-matching routes. GTSRB10 data remote verification completed before activation.

- 2026-12-07T08:41:08.950504+00:00 — P4 upload registration_nb_plan_v4 attempt 1 started.

- 2026-12-07T08:41:23.096382+00:00 — P4 uploaded and remotely verified registration_nb_plan_v4: 18 files.

- 2026-12-07T08:41:23.144732+00:00 — P4 upload cpu_normal_FP32_tinyimagenet_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-07T08:41:32.175271+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_tinyimagenet_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-07T08:41:32.209306+00:00 — P4 upload cpu_normal_FP32_tinyimagenet_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-07T08:41:41.688132+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_tinyimagenet_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-07T08:41:41.720971+00:00 — P4 upload cpu_normal_FP32_tinyimagenet_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-07T08:41:51.045694+00:00 — P4 uploaded and remotely verified cpu_normal_FP32_tinyimagenet_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-07T08:41:51.080798+00:00 — P4 upload cpu_normal_W4A4_gtsrb10_resnet18_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T08:41:55.566901+00:00 — Activated plan_v4.json: NB87 first, 219 total, existing 132 slots and source snapshots preserved. Qualified 94 routes; GTSRB10 data and NB plan remotely verified. Existing training PIDs and 24-hour budget unchanged. Supervisor restart applies new priority.

- 2026-12-07T08:42:00.909145+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_gtsrb10_resnet18_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T08:42:00.947784+00:00 — P4 upload cpu_normal_W4A4_tinyimagenet_resnet18_normal_qat-iao4_none_attempt001 attempt 1 started.

- 2026-12-07T08:42:03.576357+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-07T08:42:10.875439+00:00 — P4 uploaded and remotely verified cpu_normal_W4A4_tinyimagenet_resnet18_normal_qat-iao4_none_attempt001: 5 files.

- 2026-12-07T08:43:03.716127+00:00 — P4 supervisor started PID=1910750; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-07T08:43:04.031349+00:00 — Launching SMOKE P4-NB-gtsrb10-plain-s1 attempt=1 GPU=0.

- 2026-12-07T08:43:04.063814+00:00 — Launching SMOKE P4-NB-tiny-plain-s1 attempt=1 GPU=2.

- 2026-12-07T08:43:25.420271+00:00 — SMOKE finished P4-NB-gtsrb10-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T08:43:26.116130+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s1 attempt=1 GPU=0.

- 2026-12-07T08:43:36.202928+00:00 — SMOKE finished P4-NB-tiny-plain-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T08:43:38.100856+00:00 — Launching TRAIN P4-NB-tiny-plain-s1 attempt=1 GPU=2.

- 2026-12-07T08:43:41.124550+00:00 — P4 upload smoke_P4-NB-gtsrb10-plain-s1_attempt1 attempt 1 started.

- 2026-12-07T08:43:55.810151+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-plain-s1_attempt1: 11 files.

- 2026-12-07T08:43:55.848556+00:00 — P4 upload smoke_P4-NB-tiny-plain-s1_attempt1 attempt 1 started.

- 2026-12-07T08:44:09.931938+00:00 — P4 uploaded and remotely verified smoke_P4-NB-tiny-plain-s1_attempt1: 11 files.

- 2026-12-07T08:45:05.145390+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:45:06.370359+00:00 — Launching SMOKE P4-NB-gtsrb10-adam-s1 attempt=1 GPU=0.

- 2026-12-07T08:45:10.423677+00:00 — P4 upload P4-NB-gtsrb10-plain-s1 attempt 1 started.

- 2026-12-07T08:45:26.926472+00:00 — SMOKE finished P4-NB-gtsrb10-adam-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T08:45:28.150568+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s1 attempt=1 GPU=0.

- 2026-12-07T08:45:41.388808+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s1: 54 files.

- 2026-12-07T08:45:46.865630+00:00 — NB priority update verified live: plan_v4 has 219 registrations, NB87 first; GTSRB10 plain40 and TinyImageNet plain60 both passed engineering GPU smoke and entered production. Eight workers total (two NB plus six existing), no production runtime errors; P4 prior VALID slots now18. CPU94 routes qualified including 10 new NB routes. Data and plan remote receipts verified; first GPU timestamp/deadline unchanged.

- 2026-12-07T08:46:11.507794+00:00 — P4 upload smoke_P4-NB-gtsrb10-adam-s1_attempt1 attempt 1 started.

- 2026-12-07T08:46:25.649496+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-adam-s1_attempt1: 11 files.

- 2026-12-07T08:47:06.859449+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:47:08.151231+00:00 — Launching SMOKE P4-NB-tiny-ls-s1 attempt=1 GPU=0.

- 2026-12-07T08:47:26.159337+00:00 — P4 upload P4-NB-gtsrb10-adam-s1 attempt 1 started.

- 2026-12-07T08:47:40.170038+00:00 — SMOKE finished P4-NB-tiny-ls-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T08:47:40.568920+00:00 — Launching TRAIN P4-NB-tiny-ls-s1 attempt=1 GPU=0.

- 2026-12-07T08:47:55.323550+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s1: 54 files.

- 2026-12-07T08:48:25.437515+00:00 — P4 upload smoke_P4-NB-tiny-ls-s1_attempt1 attempt 1 started.

- 2026-12-07T08:48:39.681648+00:00 — P4 uploaded and remotely verified smoke_P4-NB-tiny-ls-s1_attempt1: 11 files.

- 2026-12-07T08:56:05.513703+00:00 — TRAIN finished P4-V-c10-sgd200-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T08:56:05.818094+00:00 — Launching SMOKE P4-NB-gtsrb10-sgd200-s1 attempt=1 GPU=3.

- 2026-12-07T08:56:11.156507+00:00 — P4 upload P4-V-c10-sgd200-s1 attempt 1 started.

- 2026-12-07T08:56:26.272680+00:00 — SMOKE finished P4-NB-gtsrb10-sgd200-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T08:56:26.679610+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s1 attempt=1 GPU=3.

- 2026-12-07T08:57:32.127536+00:00 — P4 uploaded and remotely verified P4-V-c10-sgd200-s1: 214 files.

- 2026-12-07T08:58:02.247267+00:00 — P4 upload smoke_P4-NB-gtsrb10-sgd200-s1_attempt1 attempt 1 started.

- 2026-12-07T08:58:17.603291+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-sgd200-s1_attempt1: 11 files.

- 2026-12-07T09:02:52.116101+00:00 — TRAIN finished P4-V-c100-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:02:53.136790+00:00 — Launching SMOKE P4-NB-gtsrb10-ls-s1 attempt=1 GPU=2.

- 2026-12-07T09:03:03.240023+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:03:03.527324+00:00 — Launching SMOKE P4-NB-tiny-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T09:03:13.625047+00:00 — SMOKE finished P4-NB-gtsrb10-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T09:03:13.980356+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s1 attempt=1 GPU=2.

- 2026-12-07T09:03:19.034898+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s1 attempt 1 started.

- 2026-12-07T09:03:34.416774+00:00 — SMOKE finished P4-NB-tiny-qatw8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T09:03:34.773381+00:00 — Launching TRAIN P4-NB-tiny-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T09:04:40.999516+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s1: 214 files.

- 2026-12-07T09:04:41.100913+00:00 — P4 upload P4-V-c100-ma8-s1 attempt 1 started.

- 2026-12-07T09:04:57.447888+00:00 — P4 uploaded and remotely verified P4-V-c100-ma8-s1: 14 files.

- 2026-12-07T09:04:57.482907+00:00 — P4 upload smoke_P4-NB-gtsrb10-ls-s1_attempt1 attempt 1 started.

- 2026-12-07T09:05:01.233240+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:05:01.606037+00:00 — Launching SMOKE P4-NB-gtsrb10-qatw8-s1 attempt=1 GPU=2.

- 2026-12-07T09:05:11.624735+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-ls-s1_attempt1: 11 files.

- 2026-12-07T09:05:32.775300+00:00 — SMOKE finished P4-NB-gtsrb10-qatw8-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T09:05:33.254089+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s1 attempt=1 GPU=2.

- 2026-12-07T09:05:42.063972+00:00 — P4 upload P4-NB-gtsrb10-ls-s1 attempt 1 started.

- 2026-12-07T09:06:11.140494+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s1: 54 files.

- 2026-12-07T09:06:11.173431+00:00 — P4 upload smoke_P4-NB-gtsrb10-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-07T09:06:26.368726+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-qatw8-s1_attempt1: 11 files.

- 2026-12-07T09:06:26.399927+00:00 — P4 upload smoke_P4-NB-tiny-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-07T09:06:40.893379+00:00 — P4 uploaded and remotely verified smoke_P4-NB-tiny-qatw8-s1_attempt1: 11 files.

- 2026-12-07T09:07:29.282953+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:07:29.750946+00:00 — Launching SMOKE P4-NB-gtsrb10-qatiao4-s1 attempt=1 GPU=2.

- 2026-12-07T09:07:39.860570+00:00 — TRAIN finished P4-V-gtsrb-quest8-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-07T09:07:41.440370+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s1 attempt 1 started.

- 2026-12-07T09:07:41.765470+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s2 attempt=1 GPU=3.

- 2026-12-07T09:08:02.284677+00:00 — SMOKE finished P4-NB-gtsrb10-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T09:08:02.724237+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s1 attempt=1 GPU=2.

- 2026-12-07T09:08:11.426946+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s1: 54 files.

- 2026-12-07T09:08:41.549537+00:00 — P4 upload smoke_P4-NB-gtsrb10-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-07T09:08:56.010519+00:00 — P4 uploaded and remotely verified smoke_P4-NB-gtsrb10-qatiao4-s1_attempt1: 12 files.

- 2026-12-07T09:09:26.513299+00:00 — P4 upload P4-NB-gtsrb10-plain-s2 attempt 1 started.

- 2026-12-07T09:09:27.729784+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:09:28.107823+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s2 attempt=1 GPU=3.

- 2026-12-07T09:09:56.459463+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s2: 54 files.

- 2026-12-07T09:11:23.930745+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:11:24.350958+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s2 attempt=1 GPU=3.

- 2026-12-07T09:11:27.107821+00:00 — P4 upload P4-NB-gtsrb10-adam-s2 attempt 1 started.

- 2026-12-07T09:11:55.949196+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s2: 54 files.

- 2026-12-07T09:13:33.656723+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:13:34.003644+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s2 attempt=1 GPU=2.

- 2026-12-07T09:13:56.620174+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s1 attempt 1 started.

- 2026-12-07T09:14:32.372334+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s1: 74 files.

- 2026-12-07T09:14:49.367747+00:00 — TRAIN finished P4-V-gtsrb-tian8-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:14:49.874025+00:00 — Launching SMOKE P4-NB-tiny-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T09:15:03.061394+00:00 — P4 upload P4-V-c10-ma8-s1 attempt 1 started.

- 2026-12-07T09:15:10.726792+00:00 — TRAIN finished P4-V-c10-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:15:11.424282+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s2 attempt=1 GPU=1.

- 2026-12-07T09:15:21.509948+00:00 — SMOKE finished P4-NB-tiny-qatiao4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T09:15:21.513835+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:15:22.588517+00:00 — P4 uploaded and remotely verified P4-V-c10-ma8-s1: 14 files.

- 2026-12-07T09:15:22.705976+00:00 — P4 upload P4-V-gtsrb-tian8-clean-s1 attempt 1 started.

- 2026-12-07T09:15:23.012691+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T09:15:23.048805+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s2 attempt=1 GPU=2.

- 2026-12-07T09:15:40.368915+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian8-clean-s1: 14 files.

- 2026-12-07T09:16:10.830268+00:00 — P4 upload P4-NB-gtsrb10-ls-s2 attempt 1 started.

- 2026-12-07T09:16:40.273802+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s2: 54 files.

- 2026-12-07T09:16:40.319568+00:00 — P4 upload smoke_P4-NB-tiny-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-07T09:16:48.798733+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:16:49.381392+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s3 attempt=1 GPU=1.

- 2026-12-07T09:16:54.582981+00:00 — P4 uploaded and remotely verified smoke_P4-NB-tiny-qatiao4-s1_attempt1: 12 files.

- 2026-12-07T09:17:25.063350+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s2 attempt 1 started.

- 2026-12-07T09:17:55.965893+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s2: 54 files.

- 2026-12-07T09:18:33.860753+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:18:34.330748+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s3 attempt=1 GPU=1.

- 2026-12-07T09:18:44.449301+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:18:44.928308+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s3 attempt=1 GPU=3.

- 2026-12-07T09:18:56.851383+00:00 — P4 upload P4-NB-gtsrb10-plain-s3 attempt 1 started.

- 2026-12-07T09:19:25.545277+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s3: 54 files.

- 2026-12-07T09:19:25.660015+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s2 attempt 1 started.

- 2026-12-07T09:20:19.357805+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:20:21.578958+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s3 attempt=1 GPU=1.

- 2026-12-07T09:20:48.253819+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s2: 214 files.

- 2026-12-07T09:21:04.471694+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:21:05.347295+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s3 attempt=1 GPU=2.

- 2026-12-07T09:21:18.971507+00:00 — P4 upload P4-NB-gtsrb10-adam-s3 attempt 1 started.

- 2026-12-07T09:21:48.379471+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s3: 54 files.

- 2026-12-07T09:21:48.498610+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s2 attempt 1 started.

- 2026-12-07T09:22:09.580990+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:22:10.059415+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s3 attempt=1 GPU=1.

- 2026-12-07T09:22:24.570673+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s2: 74 files.

- 2026-12-07T09:22:51.502407+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:22:52.043055+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s4 attempt=1 GPU=2.

- 2026-12-07T09:22:55.369117+00:00 — P4 upload P4-NB-gtsrb10-ls-s3 attempt 1 started.

- 2026-12-07T09:23:24.805273+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s3: 54 files.

- 2026-12-07T09:23:24.923416+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s3 attempt 1 started.

- 2026-12-07T09:23:53.827123+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s3: 54 files.

- 2026-12-07T09:24:38.015137+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:24:38.551487+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s4 attempt=1 GPU=2.

- 2026-12-07T09:24:54.373996+00:00 — P4 upload P4-NB-gtsrb10-plain-s4 attempt 1 started.

- 2026-12-07T09:25:24.161941+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s4: 54 files.

- 2026-12-07T09:26:13.235321+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:26:13.697035+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s4 attempt=1 GPU=3.

- 2026-12-07T09:26:24.758968+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s3 attempt 1 started.

- 2026-12-07T09:26:36.152324+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:26:36.615021+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s4 attempt=1 GPU=2.

- 2026-12-07T09:27:38.581785+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:27:39.083522+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s4 attempt=1 GPU=1.

- 2026-12-07T09:27:48.480763+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s3: 214 files.

- 2026-12-07T09:28:19.483932+00:00 — P4 upload P4-NB-gtsrb10-adam-s4 attempt 1 started.

- 2026-12-07T09:28:20.460378+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:28:20.895393+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s4 attempt=1 GPU=2.

- 2026-12-07T09:28:48.941695+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s4: 54 files.

- 2026-12-07T09:28:49.059583+00:00 — P4 upload P4-NB-gtsrb10-ls-s4 attempt 1 started.

- 2026-12-07T09:29:17.610468+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s4: 54 files.

- 2026-12-07T09:29:17.761806+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s3 attempt 1 started.

- 2026-12-07T09:29:23.322218+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:29:23.718495+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s5 attempt=1 GPU=1.

- 2026-12-07T09:29:54.440513+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s3: 74 files.

- 2026-12-07T09:30:24.927959+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s4 attempt 1 started.

- 2026-12-07T09:30:56.382826+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s4: 54 files.

- 2026-12-07T09:31:18.630153+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:31:19.171475+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s5 attempt=1 GPU=1.

- 2026-12-07T09:31:26.854719+00:00 — P4 upload P4-NB-gtsrb10-plain-s5 attempt 1 started.

- 2026-12-07T09:31:55.649311+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s5: 54 files.

- 2026-12-07T09:33:06.922114+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:33:07.349744+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s5 attempt=1 GPU=1.

- 2026-12-07T09:33:26.232293+00:00 — P4 upload P4-NB-gtsrb10-adam-s5 attempt 1 started.

- 2026-12-07T09:33:39.282440+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:33:40.621735+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s5 attempt=1 GPU=3.

- 2026-12-07T09:33:50.738833+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:33:51.262660+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s5 attempt=1 GPU=2.

- 2026-12-07T09:33:57.945579+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s5: 54 files.

- 2026-12-07T09:34:28.707397+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s4 attempt 1 started.

- 2026-12-07T09:35:25.359642+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:35:25.834660+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s5 attempt=1 GPU=3.

- 2026-12-07T09:35:46.552883+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:35:47.004218+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s6 attempt=1 GPU=2.

- 2026-12-07T09:35:49.805706+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s4: 214 files.

- 2026-12-07T09:35:49.917041+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s4 attempt 1 started.

- 2026-12-07T09:36:24.979590+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s4: 74 files.

- 2026-12-07T09:36:55.702485+00:00 — P4 upload P4-NB-gtsrb10-ls-s5 attempt 1 started.

- 2026-12-07T09:37:23.898248+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s5: 54 files.

- 2026-12-07T09:37:24.009581+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s5 attempt 1 started.

- 2026-12-07T09:37:31.020441+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:37:31.363853+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s6 attempt=1 GPU=2.

- 2026-12-07T09:37:52.207023+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s5: 54 files.

- 2026-12-07T09:38:22.686745+00:00 — P4 upload P4-NB-gtsrb10-plain-s6 attempt 1 started.

- 2026-12-07T09:38:51.683231+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s6: 54 files.

- 2026-12-07T09:39:19.603216+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:39:20.244894+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s6 attempt=1 GPU=2.

- 2026-12-07T09:39:22.171062+00:00 — P4 upload P4-NB-gtsrb10-adam-s6 attempt 1 started.

- 2026-12-07T09:39:51.873081+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s6: 54 files.

- 2026-12-07T09:40:35.043253+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:40:35.907624+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s6 attempt=1 GPU=1.

- 2026-12-07T09:40:52.768097+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s5 attempt 1 started.

- 2026-12-07T09:40:57.787208+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:40:58.092660+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s6 attempt=1 GPU=3.

- 2026-12-07T09:42:13.340007+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s5: 214 files.

- 2026-12-07T09:42:13.449755+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s5 attempt 1 started.

- 2026-12-07T09:42:22.819490+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:42:23.303192+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s6 attempt=1 GPU=1.

- 2026-12-07T09:42:44.055098+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:42:44.451436+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s7 attempt=1 GPU=3.

- 2026-12-07T09:42:49.012813+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s5: 74 files.

- 2026-12-07T09:43:19.773074+00:00 — P4 upload P4-NB-gtsrb10-ls-s6 attempt 1 started.

- 2026-12-07T09:43:48.468583+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s6: 54 files.

- 2026-12-07T09:43:48.582766+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s6 attempt 1 started.

- 2026-12-07T09:44:16.415513+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s6: 54 files.

- 2026-12-07T09:44:32.119575+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:44:34.107802+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s7 attempt=1 GPU=3.

- 2026-12-07T09:44:46.902509+00:00 — P4 upload P4-NB-gtsrb10-plain-s7 attempt 1 started.

- 2026-12-07T09:45:15.054489+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s7: 54 files.

- 2026-12-07T09:45:45.501088+00:00 — P4 upload P4-NB-tiny-plain-s1 attempt 1 started.

- 2026-12-07T09:45:48.795664+00:00 — TRAIN finished P4-NB-tiny-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:45:50.507147+00:00 — Launching TRAIN P4-NB-tiny-plain-s2 attempt=1 GPU=2.

- 2026-12-07T09:46:20.452717+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s1: 74 files.

- 2026-12-07T09:46:24.793725+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:46:25.421959+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s7 attempt=1 GPU=3.

- 2026-12-07T09:46:35.541004+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:46:37.268391+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s7 attempt=1 GPU=2.

- 2026-12-07T09:46:51.251926+00:00 — P4 upload P4-NB-gtsrb10-adam-s7 attempt 1 started.

- 2026-12-07T09:47:19.846455+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s7: 54 files.

- 2026-12-07T09:47:19.954612+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s6 attempt 1 started.

- 2026-12-07T09:48:00.762214+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:48:01.268716+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s7 attempt=1 GPU=1.

- 2026-12-07T09:48:21.934958+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:48:23.947464+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s7 attempt=1 GPU=2.

- 2026-12-07T09:48:43.863807+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s6: 214 files.

- 2026-12-07T09:49:14.616747+00:00 — P4 upload P4-NB-gtsrb10-ls-s7 attempt 1 started.

- 2026-12-07T09:49:42.666760+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s7: 54 files.

- 2026-12-07T09:49:42.770986+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s6 attempt 1 started.

- 2026-12-07T09:49:48.279989+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:49:48.763626+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s8 attempt=1 GPU=1.

- 2026-12-07T09:50:19.491030+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s6: 74 files.

- 2026-12-07T09:50:49.919659+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s7 attempt 1 started.

- 2026-12-07T09:51:19.007462+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s7: 54 files.

- 2026-12-07T09:51:34.908430+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:51:35.396204+00:00 — Launching TRAIN P4-NB-gtsrb10-adam-s8 attempt=1 GPU=1.

- 2026-12-07T09:51:49.439318+00:00 — P4 upload P4-NB-gtsrb10-plain-s8 attempt 1 started.

- 2026-12-07T09:52:18.889456+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s8: 54 files.

- 2026-12-07T09:53:31.077132+00:00 — TRAIN finished P4-NB-gtsrb10-adam-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:53:31.982026+00:00 — Launching TRAIN P4-NB-gtsrb10-sgd200-s8 attempt=1 GPU=1.

- 2026-12-07T09:53:49.812604+00:00 — P4 upload P4-NB-gtsrb10-adam-s8 attempt 1 started.

- 2026-12-07T09:53:52.850126+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:53:52.855078+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:53:53.766768+00:00 — Launching TRAIN P4-NB-gtsrb10-ls-s8 attempt=1 GPU=2.

- 2026-12-07T09:53:53.810567+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s8 attempt=1 GPU=3.

- 2026-12-07T09:54:18.208623+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-adam-s8: 54 files.

- 2026-12-07T09:54:18.321572+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s7 attempt 1 started.

- 2026-12-07T09:55:38.764184+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s7: 214 files.

- 2026-12-07T09:55:41.131757+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:55:41.133294+00:00 — TRAIN finished P4-NB-gtsrb10-ls-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:55:41.885420+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s8 attempt=1 GPU=2.

- 2026-12-07T09:55:41.925075+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s9 attempt=1 GPU=3.

- 2026-12-07T09:56:09.715910+00:00 — P4 upload P4-NB-gtsrb10-ls-s8 attempt 1 started.

- 2026-12-07T09:56:38.365698+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-ls-s8: 54 files.

- 2026-12-07T09:56:38.482898+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s8 attempt 1 started.

- 2026-12-07T09:57:06.970905+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s8: 54 files.

- 2026-12-07T09:57:07.081923+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s7 attempt 1 started.

- 2026-12-07T09:57:28.755653+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:57:29.378131+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s9 attempt=1 GPU=3.

- 2026-12-07T09:57:42.146326+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s7: 74 files.

- 2026-12-07T09:58:12.611761+00:00 — P4 upload P4-NB-gtsrb10-plain-s9 attempt 1 started.

- 2026-12-07T09:58:42.552890+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s9: 54 files.

- 2026-12-07T09:59:26.877065+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:59:27.668937+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s9 attempt=1 GPU=3.

- 2026-12-07T09:59:43.081925+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s9 attempt 1 started.

- 2026-12-07T09:59:58.820790+00:00 — TRAIN finished P4-NB-tiny-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T09:59:59.866084+00:00 — Launching TRAIN P4-NB-tiny-ls-s2 attempt=1 GPU=3.

- 2026-12-07T10:00:09.998593+00:00 — TRAIN finished P4-NB-tiny-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:00:11.002224+00:00 — Launching TRAIN P4-NB-tiny-qatw8-s2 attempt=1 GPU=0.

- 2026-12-07T10:00:11.876221+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s9: 54 files.

- 2026-12-07T10:00:42.615744+00:00 — P4 upload P4-NB-tiny-ls-s1 attempt 1 started.

- 2026-12-07T10:01:05.597836+00:00 — TRAIN finished P4-NB-gtsrb10-sgd200-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:01:06.511740+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s10 attempt=1 GPU=1.

- 2026-12-07T10:01:16.642629+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:01:17.795157+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s10 attempt=1 GPU=2.

- 2026-12-07T10:01:20.933754+00:00 — P4 uploaded and remotely verified P4-NB-tiny-ls-s1: 74 files.

- 2026-12-07T10:01:21.042828+00:00 — P4 upload P4-NB-tiny-qatw8-s1 attempt 1 started.

- 2026-12-07T10:01:56.378489+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatw8-s1: 74 files.

- 2026-12-07T10:02:27.196173+00:00 — P4 upload P4-NB-gtsrb10-sgd200-s8 attempt 1 started.

- 2026-12-07T10:03:06.856978+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:03:07.721334+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s10 attempt=1 GPU=1.

- 2026-12-07T10:03:17.866004+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:03:18.935021+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s11 attempt=1 GPU=2.

- 2026-12-07T10:03:49.872484+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-sgd200-s8: 214 files.

- 2026-12-07T10:03:49.978178+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s8 attempt 1 started.

- 2026-12-07T10:04:25.375584+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s8: 74 files.

- 2026-12-07T10:04:44.468476+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:04:44.912223+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s11 attempt=1 GPU=3.

- 2026-12-07T10:04:56.382203+00:00 — P4 upload P4-NB-gtsrb10-plain-s10 attempt 1 started.

- 2026-12-07T10:05:17.621410+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:05:18.001969+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s11 attempt=1 GPU=2.

- 2026-12-07T10:05:24.926394+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s10: 54 files.

- 2026-12-07T10:05:25.036104+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s10 attempt 1 started.

- 2026-12-07T10:05:53.480172+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s10: 54 files.

- 2026-12-07T10:05:53.588947+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s9 attempt 1 started.

- 2026-12-07T10:06:30.796397+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s9: 74 files.

- 2026-12-07T10:06:31.891873+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:06:32.446801+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s12 attempt=1 GPU=3.

- 2026-12-07T10:07:01.518270+00:00 — P4 upload P4-NB-gtsrb10-plain-s11 attempt 1 started.

- 2026-12-07T10:07:32.159368+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s11: 54 files.

- 2026-12-07T10:07:32.267583+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s11 attempt 1 started.

- 2026-12-07T10:08:02.363642+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s11: 54 files.

- 2026-12-07T10:08:18.813759+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:08:19.513710+00:00 — Launching TRAIN P4-NB-gtsrb10-qatw8-s12 attempt=1 GPU=3.

- 2026-12-07T10:08:32.847420+00:00 — P4 upload P4-NB-gtsrb10-plain-s12 attempt 1 started.

- 2026-12-07T10:09:04.246641+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s12: 54 files.

- 2026-12-07T10:09:12.935165+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:09:14.827239+00:00 — Launching TRAIN P4-NB-gtsrb10-qatiao4-s12 attempt=1 GPU=1.

- 2026-12-07T10:09:34.758126+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s10 attempt 1 started.

- 2026-12-07T10:10:08.485496+00:00 — TRAIN finished P4-NB-gtsrb10-qatw8-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:10:09.129680+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s13 attempt=1 GPU=3.

- 2026-12-07T10:10:10.722408+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s10: 74 files.

- 2026-12-07T10:10:41.208544+00:00 — P4 upload P4-NB-gtsrb10-qatw8-s12 attempt 1 started.

- 2026-12-07T10:10:51.602835+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s11 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:10:52.220375+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s14 attempt=1 GPU=2.

- 2026-12-07T10:11:09.753068+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatw8-s12: 54 files.

- 2026-12-07T10:11:40.253361+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s11 attempt 1 started.

- 2026-12-07T10:12:06.867724+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s13 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:12:07.458582+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s15 attempt=1 GPU=3.

- 2026-12-07T10:12:16.635512+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s11: 74 files.

- 2026-12-07T10:12:39.238610+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s14 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:12:39.724942+00:00 — Launching TRAIN P4-NB-gtsrb10-plain-s16 attempt=1 GPU=2.

- 2026-12-07T10:12:47.324971+00:00 — P4 upload P4-NB-gtsrb10-plain-s13 attempt 1 started.

- 2026-12-07T10:13:16.675033+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s13: 54 files.

- 2026-12-07T10:13:16.786191+00:00 — P4 upload P4-NB-gtsrb10-plain-s14 attempt 1 started.

- 2026-12-07T10:13:54.163705+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s15 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:13:54.816113+00:00 — Launching TRAIN P4-V-gtsrb-quest8-s1 attempt=3 GPU=3.

- 2026-12-07T10:14:08.778438+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s14: 54 files.

- 2026-12-07T10:14:27.350428+00:00 — TRAIN finished P4-NB-gtsrb10-plain-s16 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:14:28.208350+00:00 — Launching SMOKE P4-V-c100-sgd200-s1 attempt=1 GPU=2.

- 2026-12-07T10:14:39.547782+00:00 — P4 upload P4-NB-gtsrb10-plain-s15 attempt 1 started.

- 2026-12-07T10:14:59.790890+00:00 — SMOKE finished P4-V-c100-sgd200-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T10:15:00.477892+00:00 — Launching TRAIN P4-V-c100-sgd200-s1 attempt=1 GPU=2.

- 2026-12-07T10:15:08.891213+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s15: 54 files.

- 2026-12-07T10:15:08.995287+00:00 — P4 upload P4-NB-gtsrb10-plain-s16 attempt 1 started.

- 2026-12-07T10:15:21.449819+00:00 — TRAIN finished P4-NB-gtsrb10-qatiao4-s12 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:15:22.164757+00:00 — Launching SMOKE P4-V-gtsrb-sgd200-s1 attempt=1 GPU=1.

- 2026-12-07T10:15:37.940513+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-plain-s16: 54 files.

- 2026-12-07T10:15:54.180254+00:00 — SMOKE finished P4-V-gtsrb-sgd200-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T10:15:54.756455+00:00 — Launching TRAIN P4-V-gtsrb-sgd200-s1 attempt=1 GPU=1.

- 2026-12-07T10:16:08.424247+00:00 — P4 upload P4-NB-gtsrb10-qatiao4-s12 attempt 1 started.

- 2026-12-07T10:16:44.393998+00:00 — P4 uploaded and remotely verified P4-NB-gtsrb10-qatiao4-s12: 74 files.

- 2026-12-07T10:16:44.434947+00:00 — P4 upload smoke_P4-V-c100-sgd200-s1_attempt1 attempt 1 started.

- 2026-12-07T10:16:57.945315+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-sgd200-s1_attempt1: 11 files.

- 2026-12-07T10:16:57.992710+00:00 — P4 upload smoke_P4-V-gtsrb-sgd200-s1_attempt1 attempt 1 started.

- 2026-12-07T10:17:12.096436+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-sgd200-s1_attempt1: 11 files.

- 2026-12-07T10:44:44.844855+00:00 — TRAIN finished P4-V-gtsrb-sgd200-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:44:45.636238+00:00 — Launching SMOKE P4-V-c10-quanti4-clean-s1 attempt=1 GPU=1.

- 2026-12-07T10:44:47.518226+00:00 — P4 upload P4-V-gtsrb-sgd200-s1 attempt 1 started.

- 2026-12-07T10:45:39.131044+00:00 — SMOKE finished P4-V-c10-quanti4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T10:45:40.187145+00:00 — Launching TRAIN P4-V-c10-quanti4-clean-s1 attempt=1 GPU=1.

- 2026-12-07T10:46:07.238551+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-sgd200-s1: 214 files.

- 2026-12-07T10:46:37.386985+00:00 — P4 upload smoke_P4-V-c10-quanti4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T10:46:54.697916+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quanti4-clean-s1_attempt1: 13 files.

- 2026-12-07T10:47:06.614407+00:00 — TRAIN finished P4-NB-tiny-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T10:47:08.680775+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s2 attempt=1 GPU=2.

- 2026-12-07T10:47:25.198369+00:00 — P4 upload P4-NB-tiny-plain-s2 attempt 1 started.

- 2026-12-07T10:48:00.260279+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s2: 74 files.

- 2026-12-07T11:04:00.516905+00:00 — TRAIN finished P4-V-c100-sgd200-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T11:04:00.986953+00:00 — Launching SMOKE P4-V-c100-quanti4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T11:04:03.591239+00:00 — P4 upload P4-V-c100-sgd200-s1 attempt 1 started.

- 2026-12-07T11:04:44.161955+00:00 — SMOKE finished P4-V-c100-quanti4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T11:04:44.709064+00:00 — Launching TRAIN P4-V-c100-quanti4-clean-s1 attempt=1 GPU=2.

- 2026-12-07T11:05:24.769839+00:00 — P4 uploaded and remotely verified P4-V-c100-sgd200-s1: 214 files.

- 2026-12-07T11:05:54.920136+00:00 — P4 upload smoke_P4-V-c100-quanti4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T11:06:11.631516+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quanti4-clean-s1_attempt1: 13 files.

- 2026-12-07T11:06:31.697780+00:00 — TRAIN finished P4-NB-tiny-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T11:06:33.300477+00:00 — Launching TRAIN P4-NB-tiny-plain-s3 attempt=1 GPU=3.

- 2026-12-07T11:06:42.093942+00:00 — P4 upload P4-NB-tiny-ls-s2 attempt 1 started.

- 2026-12-07T11:07:16.452688+00:00 — P4 uploaded and remotely verified P4-NB-tiny-ls-s2: 74 files.

- 2026-12-07T11:13:17.939963+00:00 — P4 upload P4-NB-tiny-qatw8-s2 attempt 1 started.

- 2026-12-07T11:13:23.472600+00:00 — TRAIN finished P4-NB-tiny-qatw8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T11:13:23.811432+00:00 — Launching TRAIN P4-NB-tiny-ls-s3 attempt=1 GPU=0.

- 2026-12-07T11:13:52.950912+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatw8-s2: 74 files.

- 2026-12-07T11:29:07.621026+00:00 — TRAIN finished P4-V-c10-quest8-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-07T11:29:09.058369+00:00 — Launching SMOKE P4-V-gtsrb-quanti4-clean-s1 attempt=1 GPU=0.

- 2026-12-07T11:29:26.219796+00:00 — P4 upload P4-V-c10-quest8-s1 attempt 1 started.

- 2026-12-07T11:30:01.387802+00:00 — SMOKE finished P4-V-gtsrb-quanti4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T11:30:01.731145+00:00 — Launching TRAIN P4-V-gtsrb-quanti4-clean-s1 attempt=1 GPU=0.

- 2026-12-07T11:31:03.679046+00:00 — P4 uploaded and remotely verified P4-V-c10-quest8-s1: 234 files.

- 2026-12-07T11:31:33.829161+00:00 — P4 upload smoke_P4-V-gtsrb-quanti4-clean-s1_attempt1 attempt 1 started.

- 2026-12-07T11:31:51.494163+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quanti4-clean-s1_attempt1: 13 files.

- 2026-12-07T11:44:41.740679+00:00 — TRAIN finished P4-V-gtsrb-quest8-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-07T11:44:42.299381+00:00 — Launching SMOKE P4-V-c10-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T11:44:54.011298+00:00 — P4 upload P4-V-gtsrb-quest8-s1 attempt 1 started.

- 2026-12-07T11:45:55.843674+00:00 — SMOKE finished P4-V-c10-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T11:45:56.377956+00:00 — Launching TRAIN P4-V-c10-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T11:46:59.987962+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quest8-s1: 324 files.

- 2026-12-07T11:47:30.131514+00:00 — P4 upload smoke_P4-V-c10-ma4-s1_attempt1 attempt 1 started.

- 2026-12-07T11:47:44.292516+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ma4-s1_attempt1: 10 files.

- 2026-12-07T12:17:36.301851+00:00 — TRAIN finished P4-NB-tiny-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T12:17:36.612136+00:00 — Launching SMOKE P4-V-c100-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T12:17:50.319361+00:00 — P4 upload P4-NB-tiny-plain-s3 attempt 1 started.

- 2026-12-07T12:18:26.494500+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s3: 74 files.

- 2026-12-07T12:18:50.926418+00:00 — SMOKE finished P4-V-c100-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T12:18:52.114463+00:00 — Launching TRAIN P4-NB-tiny-qatw8-s3 attempt=1 GPU=3.

- 2026-12-07T12:18:56.638572+00:00 — P4 upload smoke_P4-V-c100-ma4-s1_attempt1 attempt 1 started.

- 2026-12-07T12:19:10.397463+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-ma4-s1_attempt1: 10 files.

- 2026-12-07T12:23:41.166260+00:00 — TRAIN finished P4-NB-tiny-ls-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T12:23:41.470283+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s3 attempt=1 GPU=0.

- 2026-12-07T12:23:41.696777+00:00 — P4 upload P4-NB-tiny-ls-s3 attempt 1 started.

- 2026-12-07T12:24:21.757112+00:00 — P4 uploaded and remotely verified P4-NB-tiny-ls-s3: 74 files.

- 2026-12-07T12:25:28.892571+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T12:25:29.184514+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s1 attempt=2 GPU=1.

- 2026-12-07T13:11:06.684115+00:00 — TRAIN finished P4-V-c10-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T13:11:06.996419+00:00 — Launching TRAIN P4-V-c100-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T13:11:30.769418+00:00 — P4 upload P4-V-c10-ma4-s1 attempt 1 started.

- 2026-12-07T13:11:50.694713+00:00 — P4 uploaded and remotely verified P4-V-c10-ma4-s1: 14 files.

- 2026-12-07T13:40:26.397281+00:00 — P4 upload P4-NB-tiny-qatw8-s3 attempt 1 started.

- 2026-12-07T13:40:31.228811+00:00 — TRAIN finished P4-NB-tiny-qatw8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T13:40:33.061360+00:00 — Launching TRAIN P4-NB-tiny-plain-s4 attempt=1 GPU=3.

- 2026-12-07T13:41:07.566050+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatw8-s3: 74 files.

- 2026-12-07T14:17:57.254644+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T14:17:57.788839+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s2 attempt=2 GPU=2.

- 2026-12-07T14:38:06.726127+00:00 — TRAIN finished P4-V-c100-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T14:38:08.908553+00:00 — Launching SMOKE P4-V-gtsrb-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T14:38:18.423137+00:00 — P4 upload P4-V-c100-ma4-s1 attempt 1 started.

- 2026-12-07T14:38:37.645429+00:00 — P4 uploaded and remotely verified P4-V-c100-ma4-s1: 14 files.

- 2026-12-07T14:39:23.271205+00:00 — SMOKE finished P4-V-gtsrb-ma4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T14:39:23.802885+00:00 — Launching TRAIN P4-V-gtsrb-ma4-s1 attempt=1 GPU=3.

- 2026-12-07T14:39:37.879873+00:00 — P4 upload smoke_P4-V-gtsrb-ma4-s1_attempt1 attempt 1 started.

- 2026-12-07T14:39:53.284230+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-ma4-s1_attempt1: 10 files.

- 2026-12-07T14:59:15.153718+00:00 — TRAIN finished P4-NB-tiny-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T14:59:15.430090+00:00 — Launching TRAIN P4-NB-tiny-ls-s4 attempt=1 GPU=3.

- 2026-12-07T14:59:27.260385+00:00 — P4 upload P4-NB-tiny-plain-s4 attempt 1 started.

- 2026-12-07T15:00:04.378735+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s4: 74 files.

- 2026-12-07T15:29:03.126404+00:00 — TRAIN finished P4-V-gtsrb-ma4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T15:29:03.724007+00:00 — Launching SMOKE P4-V-c10-ls-s1 attempt=1 GPU=3.

- 2026-12-07T15:29:10.217555+00:00 — P4 upload P4-V-gtsrb-ma4-s1 attempt 1 started.

- 2026-12-07T15:29:24.949068+00:00 — SMOKE finished P4-V-c10-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T15:29:25.730741+00:00 — Launching TRAIN P4-V-c10-ls-s1 attempt=1 GPU=3.

- 2026-12-07T15:29:27.831227+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma4-s1: 14 files.

- 2026-12-07T15:29:57.981431+00:00 — P4 upload smoke_P4-V-c10-ls-s1_attempt1 attempt 1 started.

- 2026-12-07T15:30:13.684335+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ls-s1_attempt1: 11 files.

- 2026-12-07T15:31:24.194490+00:00 — TRAIN finished P4-V-gtsrb-quanti4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T15:31:24.985194+00:00 — Launching SMOKE P4-V-c100-ls-s1 attempt=1 GPU=0.

- 2026-12-07T15:31:44.554871+00:00 — P4 upload P4-V-gtsrb-quanti4-clean-s1 attempt 1 started.

- 2026-12-07T15:31:57.354032+00:00 — SMOKE finished P4-V-c100-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T15:31:58.318671+00:00 — Launching TRAIN P4-V-c100-ls-s1 attempt=1 GPU=0.

- 2026-12-07T15:33:29.418255+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quanti4-clean-s1: 265 files.

- 2026-12-07T15:33:59.568430+00:00 — P4 upload smoke_P4-V-c100-ls-s1_attempt1 attempt 1 started.

- 2026-12-07T15:34:18.798127+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-ls-s1_attempt1: 11 files.

- 2026-12-07T15:36:11.170993+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s3 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T15:36:11.504749+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s3 attempt=2 GPU=0.

- 2026-12-07T15:39:46.859828+00:00 — TRAIN finished P4-V-c10-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T15:39:47.159988+00:00 — Launching SMOKE P4-V-gtsrb-ls-s1 attempt=1 GPU=3.

- 2026-12-07T15:39:50.200726+00:00 — P4 upload P4-V-c10-ls-s1 attempt 1 started.

- 2026-12-07T15:40:18.795838+00:00 — SMOKE finished P4-V-gtsrb-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T15:40:19.214104+00:00 — Launching TRAIN P4-V-gtsrb-ls-s1 attempt=1 GPU=3.

- 2026-12-07T15:40:33.647265+00:00 — P4 uploaded and remotely verified P4-V-c10-ls-s1: 54 files.

- 2026-12-07T15:41:03.798622+00:00 — P4 upload smoke_P4-V-gtsrb-ls-s1_attempt1 attempt 1 started.

- 2026-12-07T15:41:21.122857+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-ls-s1_attempt1: 11 files.

- 2026-12-07T15:41:33.140732+00:00 — TRAIN finished P4-V-c100-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T15:41:33.822694+00:00 — Launching SMOKE P4-V-c10-tian8-s1 attempt=1 GPU=0.

- 2026-12-07T15:41:51.686153+00:00 — P4 upload P4-V-c100-ls-s1 attempt 1 started.

- 2026-12-07T15:42:26.325223+00:00 — SMOKE finished P4-V-c10-tian8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T15:42:26.878154+00:00 — Launching TRAIN P4-V-c10-tian8-s1 attempt=1 GPU=0.

- 2026-12-07T15:43:12.675779+00:00 — P4 uploaded and remotely verified P4-V-c100-ls-s1: 54 files.

- 2026-12-07T15:43:42.820511+00:00 — P4 upload smoke_P4-V-c10-tian8-s1_attempt1 attempt 1 started.

- 2026-12-07T15:43:58.542808+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-tian8-s1_attempt1: 10 files.

- 2026-12-07T15:46:28.293799+00:00 — TRAIN finished P4-V-gtsrb-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T15:46:29.035735+00:00 — Launching SMOKE P4-V-c100-tian8-s1 attempt=1 GPU=3.

- 2026-12-07T15:46:29.390897+00:00 — P4 upload P4-V-gtsrb-ls-s1 attempt 1 started.

- 2026-12-07T15:47:05.709780+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ls-s1: 54 files.

- 2026-12-07T15:47:22.013148+00:00 — SMOKE finished P4-V-c100-tian8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T15:47:22.351719+00:00 — Launching TRAIN P4-V-c100-tian8-s1 attempt=1 GPU=3.

- 2026-12-07T15:47:35.861432+00:00 — P4 upload smoke_P4-V-c100-tian8-s1_attempt1 attempt 1 started.

- 2026-12-07T15:48:01.287428+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-tian8-s1_attempt1: 10 files.

- 2026-12-07T15:56:04.390365+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-07T15:56:05.330554+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s1 attempt=3 GPU=1.

- 2026-12-07T16:14:48.549306+00:00 — TRAIN finished P4-NB-tiny-ls-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T16:14:48.991084+00:00 — Launching TRAIN P4-NB-tiny-qatw8-s4 attempt=1 GPU=3.

- 2026-12-07T16:15:06.851893+00:00 — P4 upload P4-NB-tiny-ls-s4 attempt 1 started.

- 2026-12-07T16:15:54.334869+00:00 — P4 uploaded and remotely verified P4-NB-tiny-ls-s4: 74 files.

- 2026-12-07T16:18:32.571491+00:00 — User-requested progress snapshot 2026-12-08 01:18 KST: new VALID 107, all remote verified; NB GTSRB10 64/64 and Tiny11/23; P3 references10; exhausted1/catalog skip1; running8/waiting92. Production INVALID8, runtime failures0. Remaining wall budget 11h21m. Summary PROGRESS_20261208.md, raw snapshot runs/P4_A5000_20261207_001/progress/20261208_011832_KST.json SHA256=6d0b96226f85ca1f098535fca98b6a493d2ac6a770d61cb0f6a9580532b9b2b0. No training changes.

- 2026-12-07T16:49:05.815630+00:00 — Budget-extension CPU check command using /opt/conda/bin/python3 failed before execution: interpreter absent on A5000 host. Retrying with available python3; no model attempt or GPU work was started by this check.

- 2026-12-07T16:49:05.960942+00:00 — 48-hour/384-worker-hour extension CPU checks passed: original 219 slots and all non-budget fields unchanged; old and new deadline boundaries, worker-hour ceiling, NB priority, dependency gates, and P4-only process-stop scope verified. Training routes and immutable source snapshots unchanged.

- 2026-12-07T16:49:42.956485+00:00 — User permitted longer P4 execution. Registered a bounded one-day extension to 48 total wall hours / 384 worker-hours, deadline 2026-12-09 12:39:36 KST; original start, 219 slots, priority, recipes and attempt caps preserved. Existing workers retain their original per-attempt alarms and continue without restart. New plan will be activated only after immutable registration upload verification.

- 2026-12-07T16:50:11.130667+00:00 — Sealed plan_v5 budget-only registration (48h / 384 worker-hours) for existing immutable rclone delivery. All 219 slots and 94 CPU-qualified routes preserved; waiting for REMOTE_VERIFIED before activation.

- 2026-12-07T16:50:31.041422+00:00 — P4 upload registration_budget_plan_v5 attempt 1 started.

- 2026-12-07T16:50:43.795060+00:00 — P4 uploaded and remotely verified registration_budget_plan_v5: 14 files.

- 2026-12-07T16:51:24.854213+00:00 — Activated remotely verified plan_v5.json: total 48 wall hours / 384 worker-hours from original start; deadline 2026-12-09T03:39:36.410307+00:00. All 219 slots unchanged. Preserved 8 active worker PIDs and their existing attempt timers; only supervisor PID 1910750 is restarted. Incremental uploader remains active.

- 2026-12-07T16:51:32.593486+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-07T16:52:32.746107+00:00 — P4 supervisor started PID=2132583; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-07T16:52:49.368547+00:00 — Extended budget live verification passed: supervisor PID 2132583 reports RUNNING with 48h/384-worker-hour limits and deadline 2026-12-09T03:39:36.410307+00:00; all 8 original workers alive or naturally completed, uploader PID unchanged. Original budget start retained. Registration remotely verified; boundary and process-isolation tests passed.

- 2026-12-07T16:53:14.341276+00:00 — P4 upload registration_budget_activation_v5 attempt 1 started.

- 2026-12-07T16:53:22.631708+00:00 — P4 uploaded and remotely verified registration_budget_activation_v5: 3 files.

- 2026-12-07T17:48:57.954934+00:00 — TRAIN finished P4-NB-tiny-qatw8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T17:48:59.068044+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s4 attempt=1 GPU=3.

- 2026-12-07T17:49:03.969144+00:00 — P4 upload P4-NB-tiny-qatw8-s4 attempt 1 started.

- 2026-12-07T17:49:40.182972+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatw8-s4: 74 files.

- 2026-12-07T17:49:43.774391+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s2 attempt=2: INVALID; smoke_pass=False.

- 2026-12-07T17:49:44.762606+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s2 attempt=3 GPU=2.

- 2026-12-07T18:16:38.640180+00:00 — TRAIN finished P4-V-c10-quanti4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:16:39.833906+00:00 — Launching SMOKE P4-V-gtsrb-tian8-s1 attempt=1 GPU=1.

- 2026-12-07T18:16:45.964634+00:00 — P4 upload P4-V-c10-quanti4-clean-s1 attempt 1 started.

- 2026-12-07T18:17:34.652319+00:00 — SMOKE finished P4-V-gtsrb-tian8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T18:17:36.875613+00:00 — Launching TRAIN P4-V-gtsrb-tian8-s1 attempt=1 GPU=1.

- 2026-12-07T18:18:27.338318+00:00 — P4 uploaded and remotely verified P4-V-c10-quanti4-clean-s1: 265 files.

- 2026-12-07T18:18:57.486300+00:00 — P4 upload smoke_P4-V-gtsrb-tian8-s1_attempt1 attempt 1 started.

- 2026-12-07T18:19:11.393941+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-tian8-s1_attempt1: 10 files.

- 2026-12-07T18:23:41.066985+00:00 — TRAIN finished P4-V-c10-tian8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T18:23:42.183377+00:00 — Launching TRAIN P4-V-c10-tian8-s1 attempt=2 GPU=0.

- 2026-12-07T18:30:49.211268+00:00 — TRAIN finished P4-V-c100-tian8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:30:49.832462+00:00 — Launching SMOKE P4-V-c10-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T18:31:10.574478+00:00 — TRAIN finished P4-V-c100-quanti4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:31:11.208812+00:00 — Launching SMOKE P4-V-c100-qatw8-s1 attempt=1 GPU=2.

- 2026-12-07T18:31:14.469567+00:00 — P4 upload P4-V-c100-tian8-s1 attempt 1 started.

- 2026-12-07T18:31:21.356020+00:00 — SMOKE finished P4-V-c10-qatw8-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T18:31:22.543358+00:00 — Launching TRAIN P4-V-c10-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T18:31:31.586462+00:00 — P4 uploaded and remotely verified P4-V-c100-tian8-s1: 14 files.

- 2026-12-07T18:31:31.711532+00:00 — P4 upload P4-V-c100-quanti4-clean-s1 attempt 1 started.

- 2026-12-07T18:31:43.633719+00:00 — SMOKE finished P4-V-c100-qatw8-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T18:31:44.333853+00:00 — Launching TRAIN P4-V-c100-qatw8-s1 attempt=1 GPU=2.

- 2026-12-07T18:33:10.120566+00:00 — P4 uploaded and remotely verified P4-V-c100-quanti4-clean-s1: 265 files.

- 2026-12-07T18:33:10.174410+00:00 — P4 upload smoke_P4-V-c10-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-07T18:33:24.479329+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-qatw8-s1_attempt1: 11 files.

- 2026-12-07T18:33:54.632312+00:00 — P4 upload smoke_P4-V-c100-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-07T18:34:09.338799+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-qatw8-s1_attempt1: 11 files.

- 2026-12-07T18:41:48.763534+00:00 — TRAIN finished P4-V-c10-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:41:49.802118+00:00 — Launching SMOKE P4-V-gtsrb-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T18:42:11.372744+00:00 — P4 upload P4-V-c10-qatw8-s1 attempt 1 started.

- 2026-12-07T18:42:12.326713+00:00 — SMOKE finished P4-V-gtsrb-qatw8-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T18:42:13.063250+00:00 — Launching TRAIN P4-V-gtsrb-qatw8-s1 attempt=1 GPU=3.

- 2026-12-07T18:42:23.225462+00:00 — TRAIN finished P4-V-c100-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:42:24.029325+00:00 — Launching SMOKE P4-V-c10-tian4-s1 attempt=1 GPU=2.

- 2026-12-07T18:42:40.067376+00:00 — P4 uploaded and remotely verified P4-V-c10-qatw8-s1: 54 files.

- 2026-12-07T18:42:40.120551+00:00 — P4 upload smoke_P4-V-gtsrb-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-07T18:42:53.674804+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-qatw8-s1_attempt1: 11 files.

- 2026-12-07T18:43:24.185483+00:00 — P4 upload P4-V-c100-qatw8-s1 attempt 1 started.

- 2026-12-07T18:43:43.453062+00:00 — SMOKE finished P4-V-c10-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T18:43:43.816736+00:00 — Launching TRAIN P4-V-c10-tian4-s1 attempt=1 GPU=2.

- 2026-12-07T18:43:52.675384+00:00 — P4 uploaded and remotely verified P4-V-c100-qatw8-s1: 54 files.

- 2026-12-07T18:44:22.834061+00:00 — P4 upload smoke_P4-V-c10-tian4-s1_attempt1 attempt 1 started.

- 2026-12-07T18:44:36.742831+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-tian4-s1_attempt1: 11 files.

- 2026-12-07T18:48:38.402224+00:00 — TRAIN finished P4-V-gtsrb-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T18:48:39.817435+00:00 — Launching SMOKE P4-V-c100-tian4-s1 attempt=1 GPU=3.

- 2026-12-07T18:49:08.053584+00:00 — P4 upload P4-V-gtsrb-qatw8-s1 attempt 1 started.

- 2026-12-07T18:49:36.196367+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatw8-s1: 54 files.

- 2026-12-07T18:49:57.664406+00:00 — SMOKE finished P4-V-c100-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T18:49:59.141742+00:00 — Launching TRAIN P4-V-c100-tian4-s1 attempt=1 GPU=3.

- 2026-12-07T18:50:06.351596+00:00 — P4 upload smoke_P4-V-c100-tian4-s1_attempt1 attempt 1 started.

- 2026-12-07T18:50:20.458269+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-tian4-s1_attempt1: 11 files.

- 2026-12-07T19:27:58.687647+00:00 — P4 upload P4-NB-tiny-qatiao4-s3 attempt 1 started.

- 2026-12-07T19:28:02.279178+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s3 attempt=2: VALID; smoke_pass=False.

- 2026-12-07T19:28:03.589387+00:00 — Launching TRAIN P4-NB-tiny-plain-s5 attempt=1 GPU=0.

- 2026-12-07T19:28:58.655250+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatiao4-s3: 143 files.

- 2026-12-07T19:47:13.155086+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-07T19:47:14.028310+00:00 — Launching TRAIN P4-NB-tiny-ls-s5 attempt=1 GPU=1.

- 2026-12-07T19:47:33.280129+00:00 — P4 upload P4-NB-tiny-qatiao4-s1 attempt 1 started.

- 2026-12-07T19:48:54.327258+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatiao4-s1: 212 files.

- 2026-12-07T19:51:00.989040+00:00 — TRAIN finished P4-V-gtsrb-tian8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T19:51:01.750303+00:00 — Launching SMOKE P4-V-gtsrb-tian4-s1 attempt=1 GPU=1.

- 2026-12-07T19:51:25.150444+00:00 — P4 upload P4-V-gtsrb-tian8-s1 attempt 1 started.

- 2026-12-07T19:51:45.420011+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian8-s1: 14 files.

- 2026-12-07T19:52:15.575098+00:00 — P4 upload smoke_P4-V-gtsrb-tian4-s1_attempt1 attempt 1 started.

- 2026-12-07T19:52:17.350334+00:00 — SMOKE finished P4-V-gtsrb-tian4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T19:52:17.991664+00:00 — Launching TRAIN P4-V-gtsrb-tian4-s1 attempt=1 GPU=1.

- 2026-12-07T19:52:29.331789+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-tian4-s1_attempt1: 11 files.

- 2026-12-07T20:52:38.107633+00:00 — TRAIN finished P4-NB-tiny-plain-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T20:52:38.533727+00:00 — Launching TRAIN P4-NB-tiny-qatw8-s5 attempt=1 GPU=0.

- 2026-12-07T20:52:41.924948+00:00 — P4 upload P4-NB-tiny-plain-s5 attempt 1 started.

- 2026-12-07T20:53:10.334815+00:00 — TRAIN finished P4-V-c10-tian8-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-07T20:53:11.150752+00:00 — Launching TRAIN P4-V-c10-tian8-s1 attempt=3 GPU=0.

- 2026-12-07T20:53:17.586667+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s5: 74 files.

- 2026-12-07T20:55:34.513892+00:00 — TRAIN finished P4-NB-tiny-ls-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T20:55:35.537802+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s5 attempt=1 GPU=1.

- 2026-12-07T20:55:48.516475+00:00 — P4 upload P4-NB-tiny-ls-s5 attempt 1 started.

- 2026-12-07T20:56:22.525272+00:00 — P4 uploaded and remotely verified P4-NB-tiny-ls-s5: 74 files.

- 2026-12-07T21:20:22.946747+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s2 attempt=3: VALID; smoke_pass=False.

- 2026-12-07T21:20:23.938025+00:00 — Launching TRAIN P4-NB-tiny-plain-s6 attempt=1 GPU=2.

- 2026-12-07T21:20:28.200559+00:00 — P4 upload P4-NB-tiny-qatiao4-s2 attempt 1 started.

- 2026-12-07T21:21:49.531716+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatiao4-s2: 212 files.

- 2026-12-07T21:22:02.371364+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s4 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T21:22:02.915202+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s4 attempt=2 GPU=3.

- 2026-12-07T22:18:17.594584+00:00 — TRAIN finished P4-NB-tiny-qatw8-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T22:18:18.368994+00:00 — Launching TRAIN P4-NB-tiny-plain-s7 attempt=1 GPU=0.

- 2026-12-07T22:18:31.680828+00:00 — P4 upload P4-NB-tiny-qatw8-s5 attempt 1 started.

- 2026-12-07T22:19:06.140424+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatw8-s5: 74 files.

- 2026-12-07T22:34:39.742310+00:00 — P4 upload P4-V-gtsrb-tian4-s1 attempt 1 started.

- 2026-12-07T22:34:44.093979+00:00 — TRAIN finished P4-V-gtsrb-tian4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T22:34:45.167301+00:00 — Launching SMOKE P4-V-c10-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T22:34:57.707813+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian4-s1: 15 files.

- 2026-12-07T22:35:17.856860+00:00 — SMOKE finished P4-V-c10-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T22:35:18.995715+00:00 — Launching TRAIN P4-V-c10-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T22:35:27.860881+00:00 — P4 upload smoke_P4-V-c10-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-07T22:35:43.370188+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-qatiao4-s1_attempt1: 12 files.

- 2026-12-07T22:47:46.199212+00:00 — P4 upload P4-NB-tiny-plain-s6 attempt 1 started.

- 2026-12-07T22:47:48.847872+00:00 — TRAIN finished P4-NB-tiny-plain-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T22:47:49.462550+00:00 — Launching TRAIN P4-NB-tiny-plain-s8 attempt=1 GPU=2.

- 2026-12-07T22:48:21.509160+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s6: 74 files.

- 2026-12-07T23:17:42.235997+00:00 — TRAIN finished P4-V-c10-tian8-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-07T23:17:42.410459+00:00 — P4-V-c10-tian8-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-07T23:17:43.197405+00:00 — Launching SMOKE P4-V-c100-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-07T23:17:58.552554+00:00 — P4 upload P4-V-c10-tian8-s1 attempt 1 started.

- 2026-12-07T23:18:15.617771+00:00 — SMOKE finished P4-V-c100-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T23:18:16.482397+00:00 — Launching TRAIN P4-V-c100-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-07T23:18:24.686984+00:00 — P4 uploaded and remotely verified P4-V-c10-tian8-s1: 32 files.

- 2026-12-07T23:18:24.737523+00:00 — P4 upload P4-V-c10-tian8-s2 attempt 1 started.

- 2026-12-07T23:18:32.826532+00:00 — P4 uploaded and remotely verified P4-V-c10-tian8-s2: 5 files.

- 2026-12-07T23:19:02.986442+00:00 — P4 upload smoke_P4-V-c100-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-07T23:19:17.342889+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-qatiao4-s1_attempt1: 12 files.

- 2026-12-07T23:24:10.191842+00:00 — TRAIN finished P4-V-c10-qatiao4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T23:24:11.285199+00:00 — Launching SMOKE P4-V-gtsrb-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T23:24:18.875258+00:00 — P4 upload P4-V-c10-qatiao4-s1 attempt 1 started.

- 2026-12-07T23:24:43.391669+00:00 — SMOKE finished P4-V-gtsrb-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-07T23:24:44.505823+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-s1 attempt=1 GPU=1.

- 2026-12-07T23:24:54.235947+00:00 — P4 uploaded and remotely verified P4-V-c10-qatiao4-s1: 74 files.

- 2026-12-07T23:25:24.401776+00:00 — P4 upload smoke_P4-V-gtsrb-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-07T23:25:38.562525+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-qatiao4-s1_attempt1: 12 files.

- 2026-12-07T23:35:36.642321+00:00 — TRAIN finished P4-NB-tiny-plain-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T23:35:37.586401+00:00 — Launching SMOKE P4-V-c10-quanti-s1 attempt=1 GPU=0.

- 2026-12-07T23:35:41.152297+00:00 — P4 upload P4-NB-tiny-plain-s7 attempt 1 started.

- 2026-12-07T23:36:16.162327+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s7: 74 files.

- 2026-12-07T23:36:32.391657+00:00 — SMOKE finished P4-V-c10-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T23:36:33.200479+00:00 — Launching TRAIN P4-V-c10-quanti-s1 attempt=1 GPU=0.

- 2026-12-07T23:36:46.322868+00:00 — P4 upload smoke_P4-V-c10-quanti-s1_attempt1 attempt 1 started.

- 2026-12-07T23:37:04.690210+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quanti-s1_attempt1: 14 files.

- 2026-12-07T23:48:55.950658+00:00 — TRAIN finished P4-V-c10-tian4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T23:48:56.715927+00:00 — Launching SMOKE P4-V-c100-quanti-s1 attempt=1 GPU=2.

- 2026-12-07T23:49:07.705000+00:00 — P4 upload P4-V-c10-tian4-s1 attempt 1 started.

- 2026-12-07T23:49:24.120002+00:00 — P4 uploaded and remotely verified P4-V-c10-tian4-s1: 15 files.

- 2026-12-07T23:49:50.695414+00:00 — SMOKE finished P4-V-c100-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T23:49:51.639406+00:00 — Launching TRAIN P4-V-c100-quanti-s1 attempt=1 GPU=2.

- 2026-12-07T23:49:54.279449+00:00 — P4 upload smoke_P4-V-c100-quanti-s1_attempt1 attempt 1 started.

- 2026-12-07T23:50:11.792855+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quanti-s1_attempt1: 14 files.

- 2026-12-07T23:51:18.305256+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-07T23:51:19.256444+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-s1 attempt=2 GPU=1.

- 2026-12-07T23:55:48.511695+00:00 — TRAIN finished P4-V-c100-qatiao4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-07T23:55:49.196785+00:00 — Launching SMOKE P4-V-gtsrb-quanti-s1 attempt=1 GPU=0.

- 2026-12-07T23:56:13.527304+00:00 — P4 upload P4-V-c100-qatiao4-s1 attempt 1 started.

- 2026-12-07T23:56:31.224894+00:00 — SMOKE finished P4-V-gtsrb-quanti-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-07T23:56:31.808852+00:00 — Launching TRAIN P4-V-gtsrb-quanti-s1 attempt=1 GPU=0.

- 2026-12-07T23:56:52.201700+00:00 — P4 uploaded and remotely verified P4-V-c100-qatiao4-s1: 74 files.

- 2026-12-07T23:57:22.365236+00:00 — P4 upload smoke_P4-V-gtsrb-quanti-s1_attempt1 attempt 1 started.

- 2026-12-07T23:57:40.637834+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quanti-s1_attempt1: 14 files.

- 2026-12-08T00:07:40.854235+00:00 — TRAIN finished P4-NB-tiny-plain-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T00:07:42.188426+00:00 — Launching SMOKE P4-V-c10-qatefrap4-s1 attempt=1 GPU=2.

- 2026-12-08T00:07:43.192919+00:00 — P4 upload P4-NB-tiny-plain-s8 attempt 1 started.

- 2026-12-08T00:08:14.179835+00:00 — SMOKE finished P4-V-c10-qatefrap4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T00:08:15.154252+00:00 — Launching TRAIN P4-V-c10-qatefrap4-s1 attempt=1 GPU=2.

- 2026-12-08T00:08:18.947563+00:00 — P4 uploaded and remotely verified P4-NB-tiny-plain-s8: 74 files.

- 2026-12-08T00:08:49.106386+00:00 — P4 upload smoke_P4-V-c10-qatefrap4-s1_attempt1 attempt 1 started.

- 2026-12-08T00:09:04.062440+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-qatefrap4-s1_attempt1: 12 files.

- 2026-12-08T00:16:54.252478+00:00 — TRAIN finished P4-V-c100-tian4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T00:16:55.880672+00:00 — Launching TRAIN P4-V-c100-tian4-s1 attempt=2 GPU=3.

- 2026-12-08T00:17:38.911967+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T00:17:40.627959+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-s1 attempt=3 GPU=1.

- 2026-12-08T00:40:08.615165+00:00 — TRAIN finished P4-V-c10-qatefrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T00:40:08.992000+00:00 — Launching SMOKE P4-V-c100-qatefrap4-s1 attempt=1 GPU=2.

- 2026-12-08T00:40:11.157195+00:00 — P4 upload P4-V-c10-qatefrap4-s1 attempt 1 started.

- 2026-12-08T00:40:42.196772+00:00 — SMOKE finished P4-V-c100-qatefrap4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T00:40:44.106633+00:00 — Launching TRAIN P4-V-c100-qatefrap4-s1 attempt=1 GPU=2.

- 2026-12-08T00:40:48.526390+00:00 — P4 uploaded and remotely verified P4-V-c10-qatefrap4-s1: 74 files.

- 2026-12-08T00:41:18.696175+00:00 — P4 upload smoke_P4-V-c100-qatefrap4-s1_attempt1 attempt 1 started.

- 2026-12-08T00:41:32.747850+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-qatefrap4-s1_attempt1: 12 files.

- 2026-12-08T00:42:00.005254+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s5 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T00:42:00.367018+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s5 attempt=2 GPU=1.

- 2026-12-08T00:43:40.404042+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-08T00:43:41.796582+00:00 — Launching TRAIN P4-V-gtsrb-qatefrap4-s1 attempt=1 GPU=1.

- 2026-12-08T00:44:04.048149+00:00 — P4 upload P4-V-gtsrb-qatiao4-s1 attempt 1 started.

- 2026-12-08T00:45:24.676407+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatiao4-s1: 212 files.

- 2026-12-08T01:07:34.693883+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s4 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T01:07:36.485771+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s4 attempt=3 GPU=3.

- 2026-12-08T01:09:42.747113+00:00 — TRAIN finished P4-V-gtsrb-qatefrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T01:09:43.610501+00:00 — Launching SMOKE P4-V-c10-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T01:10:00.320932+00:00 — P4 upload P4-V-gtsrb-qatefrap4-s1 attempt 1 started.

- 2026-12-08T01:10:28.948041+00:00 — SMOKE finished P4-V-c10-quest4-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T01:10:29.834911+00:00 — Launching TRAIN P4-V-c10-quest4-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T01:10:49.713256+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatefrap4-s1: 114 files.

- 2026-12-08T01:11:19.887111+00:00 — P4 upload smoke_P4-V-c10-quest4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T01:11:40.211665+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quest4-vgg-s1_attempt1: 19 files.

- 2026-12-08T01:20:30.566134+00:00 — TRAIN finished P4-V-c100-qatefrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T01:20:32.285163+00:00 — Launching SMOKE P4-V-c100-quest4-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T01:20:42.611218+00:00 — P4 upload P4-V-c100-qatefrap4-s1 attempt 1 started.

- 2026-12-08T01:21:16.693410+00:00 — SMOKE finished P4-V-c100-quest4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T01:21:17.306984+00:00 — Launching TRAIN P4-V-c100-quest4-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T01:21:32.260025+00:00 — P4 uploaded and remotely verified P4-V-c100-qatefrap4-s1: 114 files.

- 2026-12-08T01:22:02.413140+00:00 — P4 upload smoke_P4-V-c100-quest4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T01:22:24.695585+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quest4-vgg-s1_attempt1: 19 files.

- 2026-12-08T02:19:28.521791+00:00 — Interim status: 131 new VALID, all 131 remotely verified; 10 P3 references, 3 exhausted, 2 conditional skips, 8 running and 65 waiting (219 total). NB GTSRB10 64/64 VALID; Tiny 20 VALID, 1 exhausted, 2 running. Estimated remaining registered queue plus delivery 30–45 h from route timings and explicit unmeasured-route assumptions (184.4 one-attempt worker-hours before retries); current 48h deadline has 25.3 h left. All current workers use plan_v5. No configuration changes; details in PROGRESS_20261208_1118.md.

- 2026-12-07T08:30Z 사용자 지시로 push했습니다(origin/master d39c8d7, NB 덧붙임 포함). A5000이 이 커밋을 받아 시작할 수 있습니다.
- 2026-12-07T17:05Z 받는 쪽이 NB 레시피 비율을 바꿨습니다(사용자 지시, REQUEST.md 0.4): TinyImageNet PlainCE 16·LS 7, GTSRB10 LS 13·QAT-W8 10·QAT-IAO 9. SLOTS.json을 다시 만들었고 슬롯 수는 그대로입니다. A5000이 받으려면 push가 필요합니다.
- 2026-12-08T03:13Z 받는 쪽이 12-07T17:05Z의 NB 비율 변경(push 전)을 되돌렸습니다. NB는 push된 d39c8d7 그대로입니다. 대신 묶음 NB2(128 슬롯, development)를 더했습니다(사용자 결정 2026-12-08, REQUEST.md 0.4, prediction.md 덧붙임). 내용은 받는 쪽 은행을 칸마다 100개, 같은 레시피 구성으로 채우는 정상·대조군과 TinyImageNet QCB(VALID 12)입니다. 예산은 +72시간 / +480 작업자시간입니다(합계 168시간 / 1,120). make_slots.py로 다시 만들었고, push된 219 슬롯은 하나도 바뀌지 않았습니다(id·내용 비교). 분모는 347입니다.
- 2026-12-08T03:17Z 사용자 지시로 push했습니다(origin/master e4e1cef, NB2 포함). A5000이 pull하면 NB 다음에 NB2를 돌릴 수 있습니다.

- 2026-12-08T03:21:29.106292+00:00 — Merged origin/master 42e7cf06 (NB2 request 8b9abcbf): appended 128 development slots, preserved all previous 219 registered slots and local predictions, budget amendments and append-only logs. Briefly paused only controllers for merge consistency; existing training PIDs were not signalled. Latest requested total 168h / 1120 worker-hours will supersede local 48h plan after qualification and registration delivery.

- 2026-12-08T03:21:43.255655+00:00 — Merge pre-commit whitespace check reported five existing whitespace findings in upstream ST21/ST24 documentation. A5000 changes pass the scoped check; upstream experiment records retained verbatim. LOG/prediction append conflicts resolved preserving both histories; completing merge without altering unrelated scientific records.

- 2026-12-08T03:24:57.724618+00:00 — Temporarily held new dispatch for NB2 priority preparation; eight current attempts and uploader continue. No training process was stopped. New NB2 recipes will be source-pinned, CPU-qualified and remotely registered before activation.

- 2026-12-08T03:28:08.671046+00:00 — Registered NB2 execution details before new GPU work: 128 extra development slots, original 219 preserved, NB→NB2 priority, strict 4-VALID quota per Tiny QCB variant including in-flight reservations. New normal recipe arithmetic and source provenance documented; six CPU unit tests passed. Latest explicit request total 168h/1120 worker-hours supersedes local 48h allowance. Full route qualification follows; active training and uploader continue.

- 2026-12-08T03:28:10.864364+00:00 — Prepared NB2 candidate plan_v6.json: 347 slots, original 219 executable inputs unchanged, 128 new development slots; registered total 168h/1120 worker-hours from original start. Source snapshots hashed; candidate awaits CPU qualification and remote registration verification.

- 2026-12-08T03:28:32.526790+00:00 — P4 CPU qualification start P4-NB2-tiny-adam-s1 attempt001.

- 2026-12-08T03:28:32.526971+00:00 — P4 CPU qualification start P4-NB2-tiny-adamw-s1 attempt001.

- 2026-12-08T03:28:36.351274+00:00 — P4 CPU qualification PASS P4-NB2-tiny-adam-s1: .

- 2026-12-08T03:28:36.353638+00:00 — P4 CPU qualification start P4-NB2-tiny-sgd200-s1 attempt001.

- 2026-12-08T03:28:36.502289+00:00 — P4 CPU qualification PASS P4-NB2-tiny-adamw-s1: .

- 2026-12-08T03:28:36.504251+00:00 — P4 CPU qualification start P4-NB2-tiny-cleanparent-quest-s1 attempt001.

- 2026-12-08T03:28:40.428626+00:00 — P4 CPU qualification PASS P4-NB2-tiny-sgd200-s1: .

- 2026-12-08T03:28:40.430340+00:00 — P4 CPU qualification start P4-NB2-tiny-ls-s1 attempt001.

- 2026-12-08T03:28:41.081205+00:00 — P4 CPU qualification PASS P4-NB2-tiny-cleanparent-quest-s1: .

- 2026-12-08T03:28:41.083598+00:00 — P4 CPU qualification start P4-NB2-tiny-mixup-s1 attempt001.

- 2026-12-08T03:28:44.304845+00:00 — P4 CPU qualification PASS P4-NB2-tiny-ls-s1: .

- 2026-12-08T03:28:44.306782+00:00 — P4 CPU qualification start P4-NB2-tiny-cutmix-s1 attempt001.

- 2026-12-08T03:28:45.359294+00:00 — P4 CPU qualification PASS P4-NB2-tiny-mixup-s1: .

- 2026-12-08T03:28:45.361168+00:00 — P4 CPU qualification start P4-NB2-tiny-qatw4-s1 attempt001.

- 2026-12-08T03:28:48.131749+00:00 — P4 CPU qualification PASS P4-NB2-tiny-cutmix-s1: .

- 2026-12-08T03:28:48.134081+00:00 — P4 CPU qualification start P4-NB2-tiny-qatefrap4-s1 attempt001.

- 2026-12-08T03:28:50.288843+00:00 — P4 CPU qualification PASS P4-NB2-tiny-qatw4-s1: .

- 2026-12-08T03:28:50.291017+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-plain-s1 attempt001.

- 2026-12-08T03:28:52.453790+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-08T03:28:54.112667+00:00 — P4 CPU qualification PASS P4-NB2-tiny-qatefrap4-s1: .

- 2026-12-08T03:28:54.114415+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-adam-s1 attempt001.

- 2026-12-08T03:28:54.265657+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-plain-s1: .

- 2026-12-08T03:28:54.267710+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-adamw-s1 attempt001.

- 2026-12-08T03:28:58.038623+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-adam-s1: .

- 2026-12-08T03:28:58.041038+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-cleanparent-quest-s1 attempt001.

- 2026-12-08T03:28:58.042781+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-adamw-s1: .

- 2026-12-08T03:28:58.044411+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-ls-s1 attempt001.

- 2026-12-08T03:29:02.019011+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-ls-s1: .

- 2026-12-08T03:29:02.020673+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-mixup-s1 attempt001.

- 2026-12-08T03:29:02.166093+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-cleanparent-quest-s1: .

- 2026-12-08T03:29:02.168041+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-cutmix-s1 attempt001.

- 2026-12-08T03:29:06.143355+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-cutmix-s1: .

- 2026-12-08T03:29:06.144607+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-qatw8-s1 attempt001.

- 2026-12-08T03:29:06.347035+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-mixup-s1: .

- 2026-12-08T03:29:06.348625+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-qatw4-s1 attempt001.

- 2026-12-08T03:29:09.917678+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-qatw8-s1: .

- 2026-12-08T03:29:09.919676+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-qatefrap4-s1 attempt001.

- 2026-12-08T03:29:10.576485+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-08T03:29:10.628175+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_adamw_none_attempt001 attempt 1 started.

- 2026-12-08T03:29:11.775337+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-qatw4-s1: .

- 2026-12-08T03:29:11.777316+00:00 — P4 CPU qualification start P4-NB2-c100-ls-s1 attempt001.

- 2026-12-08T03:29:14.797323+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-qatefrap4-s1: .

- 2026-12-08T03:29:14.799115+00:00 — P4 CPU qualification start P4-NB2-c100-ls-vgg-s1 attempt001.

- 2026-12-08T03:29:15.801753+00:00 — P4 CPU qualification PASS P4-NB2-c100-ls-s1: .

- 2026-12-08T03:29:15.803473+00:00 — P4 CPU qualification start P4-NB2-gtsrb-ls-s1 attempt001.

- 2026-12-08T03:29:18.473165+00:00 — P4 CPU qualification PASS P4-NB2-c100-ls-vgg-s1: .

- 2026-12-08T03:29:18.475219+00:00 — P4 CPU qualification start P4-NB2-gtsrb-ls-vgg-s1 attempt001.

- 2026-12-08T03:29:19.527818+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb-ls-s1: .

- 2026-12-08T03:29:19.529840+00:00 — P4 CPU qualification start P4-NB2-tiny-quest4-clean-s1 attempt001.

- 2026-12-08T03:29:21.229230+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_adamw_none_attempt001: 5 files.

- 2026-12-08T03:29:21.282626+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_cleanparent-quest_none_attempt001 attempt 1 started.

- 2026-12-08T03:29:22.349242+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb-ls-vgg-s1: .

- 2026-12-08T03:29:22.351372+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-quest4-clean-s1 attempt001.

- 2026-12-08T03:29:24.105224+00:00 — P4 CPU qualification PASS P4-NB2-tiny-quest4-clean-s1: .

- 2026-12-08T03:29:24.107072+00:00 — P4 CPU qualification start P4-NB2-gtsrb10-tian8-clean-s1 attempt001.

- 2026-12-08T03:29:26.677557+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-quest4-clean-s1: .

- 2026-12-08T03:29:26.679556+00:00 — P4 CPU qualification start P4-NB2-tiny-ma8-s1 attempt001.

- 2026-12-08T03:29:28.231359+00:00 — P4 CPU qualification PASS P4-NB2-gtsrb10-tian8-clean-s1: .

- 2026-12-08T03:29:28.233059+00:00 — P4 CPU qualification start P4-NB2-tiny-quest4-s1 attempt001.

- 2026-12-08T03:29:30.353939+00:00 — P4 CPU qualification PASS P4-NB2-tiny-ma8-s1: .

- 2026-12-08T03:29:30.355795+00:00 — P4 CPU qualification start P4-NB2-tiny-tian8-s1 attempt001.

- 2026-12-08T03:29:30.975597+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_cleanparent-quest_none_attempt001: 5 files.

- 2026-12-08T03:29:31.027126+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_cutmix_none_attempt001 attempt 1 started.

- 2026-12-08T03:29:32.709184+00:00 — P4 CPU qualification PASS P4-NB2-tiny-quest4-s1: .

- 2026-12-08T03:29:34.030127+00:00 — P4 CPU qualification PASS P4-NB2-tiny-tian8-s1: .

- 2026-12-08T03:29:41.028948+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_cutmix_none_attempt001: 5 files.

- 2026-12-08T03:29:41.084127+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:29:50.730701+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:29:50.781898+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_mixup_none_attempt001 attempt 1 started.

- 2026-12-08T03:29:58.283006+00:00 — NB2 slot generator independently reproduces all 347 registered rows exactly. Added activation helper validates unchanged old slots, new source qualification and remote plan hashes before replacing the scheduler; preserves active worker PIDs and records.

- 2026-12-08T03:30:05.991451+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_mixup_none_attempt001: 5 files.

- 2026-12-08T03:30:36.189914+00:00 — P4 upload registration_nb2_plan_v6 attempt 1 started.

- 2026-12-08T03:30:53.205783+00:00 — P4 uploaded and remotely verified registration_nb2_plan_v6: 24 files.

- 2026-12-08T03:30:53.260679+00:00 — P4 upload cpu_NB2_ma_8bit_tinyimagenet_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-08T03:31:03.206007+00:00 — P4 uploaded and remotely verified cpu_NB2_ma_8bit_tinyimagenet_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-08T03:31:03.255047+00:00 — P4 upload cpu_NB2_normal_FP32_cifar100_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:31:13.099660+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_cifar100_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:31:13.148907+00:00 — P4 upload cpu_NB2_normal_FP32_cifar100_vgg16bn_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:31:18.628686+00:00 — Activated remotely verified NB2 plan_v6.json: 347 registered slots, NB then NB2 then existing stages; strict Tiny QCB quotas. Total 168h/1120 worker-hours from original start. Preserved 8 active worker PIDs and timers; only supervisor 2132583 restarted. Upload controller continues.

- 2026-12-08T03:31:21.687707+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-08T03:31:23.999927+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_cifar100_vgg16bn_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:31:24.052791+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_adam_none_attempt001 attempt 1 started.

- 2026-12-08T03:31:33.251307+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_adam_none_attempt001: 5 files.

- 2026-12-08T03:31:33.304740+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_adamw_none_attempt001 attempt 1 started.

- 2026-12-08T03:31:42.653186+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_adamw_none_attempt001: 5 files.

- 2026-12-08T03:32:13.325247+00:00 — P4 upload P4-V-c100-quest4-vgg-s1 attempt 1 started.

- 2026-12-08T03:32:21.853738+00:00 — P4 supervisor started PID=2387111; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-08T03:32:21.945691+00:00 — TRAIN finished P4-V-c100-quest4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:32:22.596394+00:00 — Launching SMOKE P4-NB2-gtsrb10-plain-s1 attempt=1 GPU=2.

- 2026-12-08T03:32:54.306906+00:00 — SMOKE finished P4-NB2-gtsrb10-plain-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:32:54.863627+00:00 — Launching TRAIN P4-NB2-gtsrb10-plain-s1 attempt=1 GPU=2.

- 2026-12-08T03:33:29.764075+00:00 — NB2 live activation verified: scheduler reports 347 slots, 168h/1120-worker-hour allowance, deadline 2026-12-14 12:39 KST; 123 CPU routes qualified (29 new). Original active workers preserved or completed naturally, uploader PID unchanged. First NB2 GTSRB10 PlainCE GPU engineering attempt launched on GPU2. Latest remote head rechecked as 42e7cf06.

- 2026-12-08T03:33:31.389167+00:00 — P4 uploaded and remotely verified P4-V-c100-quest4-vgg-s1: 121 files.

- 2026-12-08T03:33:31.445439+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_cleanparent-quest_none_attempt001 attempt 1 started.

- 2026-12-08T03:33:42.343826+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_cleanparent-quest_none_attempt001: 5 files.

- 2026-12-08T03:33:42.393791+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_cutmix_none_attempt001 attempt 1 started.

- 2026-12-08T03:33:55.946626+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_cutmix_none_attempt001: 5 files.

- 2026-12-08T03:33:55.996457+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:34:07.639315+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:34:07.693891+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_mixup_none_attempt001 attempt 1 started.

- 2026-12-08T03:34:17.189952+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_mixup_none_attempt001: 5 files.

- 2026-12-08T03:34:17.241300+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_plain_none_attempt001 attempt 1 started.

- 2026-12-08T03:34:28.633379+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb10_resnet18_normal_plain_none_attempt001: 5 files.

- 2026-12-08T03:34:43.122358+00:00 — TRAIN finished P4-NB2-gtsrb10-plain-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:34:43.570229+00:00 — Launching SMOKE P4-NB2-tiny-adam-s1 attempt=1 GPU=2.

- 2026-12-08T03:34:59.070757+00:00 — P4 upload registration_nb2_activation_v6 attempt 1 started.

- 2026-12-08T03:35:07.969473+00:00 — P4 uploaded and remotely verified registration_nb2_activation_v6: 3 files.

- 2026-12-08T03:35:08.089419+00:00 — P4 upload P4-NB2-gtsrb10-plain-s1 attempt 1 started.

- 2026-12-08T03:35:15.210278+00:00 — SMOKE finished P4-NB2-tiny-adam-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T03:35:15.848412+00:00 — Launching TRAIN P4-NB2-tiny-adam-s1 attempt=1 GPU=2.

- 2026-12-08T03:35:37.840658+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-plain-s1: 54 files.

- 2026-12-08T03:35:37.899743+00:00 — P4 upload smoke_P4-NB2-gtsrb10-plain-s1_attempt1 attempt 1 started.

- 2026-12-08T03:35:52.560966+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-plain-s1_attempt1: 11 files.

- 2026-12-08T03:35:52.614938+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:36:02.163367+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb_resnet18_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:36:02.213198+00:00 — P4 upload cpu_NB2_normal_FP32_gtsrb_vgg16bn_normal_ls_none_attempt001 attempt 1 started.

- 2026-12-08T03:36:11.705829+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_gtsrb_vgg16bn_normal_ls_none_attempt001: 5 files.

- 2026-12-08T03:36:11.758346+00:00 — P4 upload cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_sgd200_none_attempt001 attempt 1 started.

- 2026-12-08T03:36:21.607647+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_FP32_tinyimagenet_resnet18_normal_sgd200_none_attempt001: 5 files.

- 2026-12-08T03:36:32.606677+00:00 — NB2 first production and delivery verified: P4-NB2-gtsrb10-plain-s1 VALID, attack_validation accuracy .973, 54 artifact files REMOTE_VERIFIED. Tiny Adam passed engineering smoke and entered production; its one-epoch low-accuracy INVALID smoke remains recorded separately. Plan_v6 total347 and 168h/1120h budget running normally. Summary in NB2_START_20261208.md.

- 2026-12-08T03:36:34.547363+00:00 — TRAIN finished P4-V-c10-quest4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:36:35.274853+00:00 — Launching SMOKE P4-NB2-gtsrb10-adam-s1 attempt=1 GPU=1.

- 2026-12-08T03:36:52.255445+00:00 — P4 upload P4-V-c10-quest4-vgg-s1 attempt 1 started.

- 2026-12-08T03:37:06.796634+00:00 — SMOKE finished P4-NB2-gtsrb10-adam-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:37:07.528585+00:00 — Launching TRAIN P4-NB2-gtsrb10-adam-s1 attempt=1 GPU=1.

- 2026-12-08T03:37:44.210185+00:00 — P4 uploaded and remotely verified P4-V-c10-quest4-vgg-s1: 121 files.

- 2026-12-08T03:37:44.265984+00:00 — P4 upload smoke_P4-NB2-tiny-adam-s1_attempt1 attempt 1 started.

- 2026-12-08T03:38:02.186528+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-adam-s1_attempt1: 11 files.

- 2026-12-08T03:38:02.243340+00:00 — P4 upload cpu_NB2_normal_W4A4_gtsrb10_resnet18_normal_qat-efrap4_none_attempt001 attempt 1 started.

- 2026-12-08T03:38:11.736659+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_W4A4_gtsrb10_resnet18_normal_qat-efrap4_none_attempt001: 5 files.

- 2026-12-08T03:38:11.789171+00:00 — P4 upload cpu_NB2_normal_W4A4_tinyimagenet_resnet18_normal_qat-efrap4_none_attempt001 attempt 1 started.

- 2026-12-08T03:38:20.989035+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_W4A4_tinyimagenet_resnet18_normal_qat-efrap4_none_attempt001: 5 files.

- 2026-12-08T03:38:21.037633+00:00 — P4 upload cpu_NB2_normal_W4_gtsrb10_resnet18_normal_qatw4_none_attempt001 attempt 1 started.

- 2026-12-08T03:38:30.935085+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_W4_gtsrb10_resnet18_normal_qatw4_none_attempt001: 5 files.

- 2026-12-08T03:38:30.993039+00:00 — P4 upload cpu_NB2_normal_W4_tinyimagenet_resnet18_normal_qatw4_none_attempt001 attempt 1 started.

- 2026-12-08T03:38:41.542898+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_W4_tinyimagenet_resnet18_normal_qatw4_none_attempt001: 5 files.

- 2026-12-08T03:39:06.226466+00:00 — TRAIN finished P4-NB2-gtsrb10-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:39:08.041691+00:00 — Launching SMOKE P4-NB2-gtsrb10-adamw-s1 attempt=1 GPU=1.

- 2026-12-08T03:39:12.040940+00:00 — P4 upload P4-NB2-gtsrb10-adam-s1 attempt 1 started.

- 2026-12-08T03:39:39.984647+00:00 — SMOKE finished P4-NB2-gtsrb10-adamw-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:39:40.782113+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s1 attempt=1 GPU=1.

- 2026-12-08T03:39:42.991968+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adam-s1: 54 files.

- 2026-12-08T03:39:43.047634+00:00 — P4 upload smoke_P4-NB2-gtsrb10-adam-s1_attempt1 attempt 1 started.

- 2026-12-08T03:39:50.984340+00:00 — TRAIN finished P4-V-gtsrb-quanti-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:39:52.948692+00:00 — Launching SMOKE P4-NB2-tiny-adamw-s1 attempt=1 GPU=0.

- 2026-12-08T03:39:57.657353+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-adam-s1_attempt1: 11 files.

- 2026-12-08T03:39:57.717705+00:00 — P4 upload cpu_NB2_normal_W8_gtsrb10_resnet18_normal_qatw8_none_attempt001 attempt 1 started.

- 2026-12-08T03:40:13.079030+00:00 — P4 uploaded and remotely verified cpu_NB2_normal_W8_gtsrb10_resnet18_normal_qatw8_none_attempt001: 5 files.

- 2026-12-08T03:40:13.137881+00:00 — P4 upload cpu_NB2_quest_W4A4_gtsrb10_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-08T03:40:23.138396+00:00 — P4 uploaded and remotely verified cpu_NB2_quest_W4A4_gtsrb10_resnet18_control__none_attempt001: 5 files.

- 2026-12-08T03:40:23.194238+00:00 — P4 upload cpu_NB2_quest_W4A4_tinyimagenet_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-08T03:40:24.651973+00:00 — SMOKE finished P4-NB2-tiny-adamw-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T03:40:25.152262+00:00 — Launching TRAIN P4-NB2-tiny-adamw-s1 attempt=1 GPU=0.

- 2026-12-08T03:40:32.691539+00:00 — P4 uploaded and remotely verified cpu_NB2_quest_W4A4_tinyimagenet_resnet18_control__none_attempt001: 5 files.

- 2026-12-08T03:40:32.745560+00:00 — P4 upload cpu_NB2_quest_W4A4_tinyimagenet_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-08T03:40:42.045465+00:00 — P4 uploaded and remotely verified cpu_NB2_quest_W4A4_tinyimagenet_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-08T03:41:12.662849+00:00 — P4 upload P4-V-gtsrb-quanti-s1 attempt 1 started.

- 2026-12-08T03:41:31.343127+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:41:31.928187+00:00 — Launching SMOKE P4-NB2-gtsrb10-cleanparent-quest-s1 attempt=1 GPU=1.

- 2026-12-08T03:41:54.212297+00:00 — SMOKE finished P4-NB2-gtsrb10-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:41:54.871344+00:00 — Launching TRAIN P4-NB2-gtsrb10-cleanparent-quest-s1 attempt=1 GPU=1.

- 2026-12-08T03:42:22.234685+00:00 — P4 upload failed P4-V-gtsrb-quanti-s1: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-08T03:42:22.277779+00:00 — P4 upload smoke_P4-NB2-gtsrb10-adamw-s1_attempt1 attempt 1 started.

- 2026-12-08T03:42:39.227520+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-adamw-s1_attempt1: 11 files.

- 2026-12-08T03:42:39.268992+00:00 — P4 upload smoke_P4-NB2-tiny-adamw-s1_attempt1 attempt 1 started.

- 2026-12-08T03:42:53.160213+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-adamw-s1_attempt1: 11 files.

- 2026-12-08T03:42:53.199654+00:00 — P4 upload cpu_NB2_tian_8bit_gtsrb10_resnet18_control__none_attempt001 attempt 1 started.

- 2026-12-08T03:43:02.375177+00:00 — P4 uploaded and remotely verified cpu_NB2_tian_8bit_gtsrb10_resnet18_control__none_attempt001: 5 files.

- 2026-12-08T03:43:02.423413+00:00 — P4 upload cpu_NB2_tian_8bit_tinyimagenet_resnet18_qcb__patch_attempt001 attempt 1 started.

- 2026-12-08T03:43:28.321302+00:00 — P4 upload failed cpu_NB2_tian_8bit_tinyimagenet_resnet18_qcb__patch_attempt001: rclone command 1 exit 1; retained and retry in 30 minutes.

- 2026-12-08T03:43:58.787914+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s1 attempt 1 started.

- 2026-12-08T03:44:29.218226+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s1: 54 files.

- 2026-12-08T03:44:29.263884+00:00 — P4 upload smoke_P4-NB2-gtsrb10-cleanparent-quest-s1_attempt1 attempt 1 started.

- 2026-12-08T03:44:43.052069+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-cleanparent-quest-s1_attempt1: 11 files.

- 2026-12-08T03:46:03.151232+00:00 — TRAIN finished P4-NB2-gtsrb10-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:46:03.955708+00:00 — Launching SMOKE P4-NB2-gtsrb10-ls-s1 attempt=1 GPU=1.

- 2026-12-08T03:46:13.764155+00:00 — P4 upload P4-NB2-gtsrb10-cleanparent-quest-s1 attempt 1 started.

- 2026-12-08T03:46:36.255741+00:00 — SMOKE finished P4-NB2-gtsrb10-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:46:37.042963+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s1 attempt=1 GPU=1.

- 2026-12-08T03:47:16.153147+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cleanparent-quest-s1: 64 files.

- 2026-12-08T03:47:46.331216+00:00 — P4 upload smoke_P4-NB2-gtsrb10-ls-s1_attempt1 attempt 1 started.

- 2026-12-08T03:48:01.674373+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-ls-s1_attempt1: 11 files.

- 2026-12-08T03:48:29.044205+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:48:30.109125+00:00 — Launching SMOKE P4-NB2-gtsrb10-mixup-s1 attempt=1 GPU=1.

- 2026-12-08T03:48:32.181168+00:00 — P4 upload P4-NB2-gtsrb10-ls-s1 attempt 1 started.

- 2026-12-08T03:49:00.404005+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s1: 54 files.

- 2026-12-08T03:49:02.191108+00:00 — SMOKE finished P4-NB2-gtsrb10-mixup-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:49:04.002980+00:00 — Launching TRAIN P4-NB2-gtsrb10-mixup-s1 attempt=1 GPU=1.

- 2026-12-08T03:49:30.584976+00:00 — P4 upload smoke_P4-NB2-gtsrb10-mixup-s1_attempt1 attempt 1 started.

- 2026-12-08T03:49:45.926433+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-mixup-s1_attempt1: 11 files.

- 2026-12-08T03:51:03.191831+00:00 — TRAIN finished P4-NB2-gtsrb10-mixup-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:51:04.593054+00:00 — Launching SMOKE P4-NB2-gtsrb10-cutmix-s1 attempt=1 GPU=1.

- 2026-12-08T03:51:16.651036+00:00 — P4 upload P4-NB2-gtsrb10-mixup-s1 attempt 1 started.

- 2026-12-08T03:51:36.918114+00:00 — SMOKE finished P4-NB2-gtsrb10-cutmix-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:51:37.726343+00:00 — Launching TRAIN P4-NB2-gtsrb10-cutmix-s1 attempt=1 GPU=1.

- 2026-12-08T03:52:03.113163+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-mixup-s1: 54 files.

- 2026-12-08T03:52:33.295619+00:00 — P4 upload smoke_P4-NB2-gtsrb10-cutmix-s1_attempt1 attempt 1 started.

- 2026-12-08T03:52:47.482617+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-cutmix-s1_attempt1: 11 files.

- 2026-12-08T03:53:26.709971+00:00 — TRAIN finished P4-NB2-gtsrb10-cutmix-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:53:27.380779+00:00 — Launching SMOKE P4-NB2-gtsrb10-qatw8-s1 attempt=1 GPU=1.

- 2026-12-08T03:53:48.102389+00:00 — P4 upload P4-NB2-gtsrb10-cutmix-s1 attempt 1 started.

- 2026-12-08T03:53:49.810206+00:00 — SMOKE finished P4-NB2-gtsrb10-qatw8-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:53:50.732459+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw8-s1 attempt=1 GPU=1.

- 2026-12-08T03:54:18.579988+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cutmix-s1: 54 files.

- 2026-12-08T03:54:48.760118+00:00 — P4 upload smoke_P4-NB2-gtsrb10-qatw8-s1_attempt1 attempt 1 started.

- 2026-12-08T03:55:08.121337+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-qatw8-s1_attempt1: 11 files.

- 2026-12-08T03:55:50.854119+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:55:51.752355+00:00 — Launching SMOKE P4-NB2-gtsrb10-qatw4-s1 attempt=1 GPU=1.

- 2026-12-08T03:56:08.767566+00:00 — P4 upload P4-NB2-gtsrb10-qatw8-s1 attempt 1 started.

- 2026-12-08T03:56:24.133176+00:00 — SMOKE finished P4-NB2-gtsrb10-qatw4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:56:25.910398+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw4-s1 attempt=1 GPU=1.

- 2026-12-08T03:56:44.070042+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw8-s1: 54 files.

- 2026-12-08T03:57:14.250040+00:00 — P4 upload smoke_P4-NB2-gtsrb10-qatw4-s1_attempt1 attempt 1 started.

- 2026-12-08T03:57:30.458885+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-qatw4-s1_attempt1: 11 files.

- 2026-12-08T03:58:26.992830+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T03:58:27.468501+00:00 — Launching SMOKE P4-NB2-gtsrb10-qatefrap4-s1 attempt=1 GPU=1.

- 2026-12-08T03:58:31.080980+00:00 — P4 upload P4-NB2-gtsrb10-qatw4-s1 attempt 1 started.

- 2026-12-08T03:59:01.262386+00:00 — SMOKE finished P4-NB2-gtsrb10-qatefrap4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T03:59:02.385017+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatefrap4-s1 attempt=1 GPU=1.

- 2026-12-08T03:59:02.625474+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw4-s1: 54 files.

- 2026-12-08T03:59:12.585099+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s5 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T03:59:13.156978+00:00 — Launching TRAIN P4-NB-tiny-qatiao4-s5 attempt=3 GPU=1.

- 2026-12-08T03:59:32.805470+00:00 — P4 upload smoke_P4-NB2-gtsrb10-qatefrap4-s1_attempt1 attempt 1 started.

- 2026-12-08T03:59:48.315263+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-qatefrap4-s1_attempt1: 12 files.

- 2026-12-08T04:04:02.026125+00:00 — TRAIN finished P4-NB2-gtsrb10-qatefrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:04:03.467592+00:00 — Launching SMOKE P4-NB2-c100-ls-s1 attempt=1 GPU=1.

- 2026-12-08T04:04:19.936660+00:00 — P4 upload P4-NB2-gtsrb10-qatefrap4-s1 attempt 1 started.

- 2026-12-08T04:04:35.381671+00:00 — SMOKE finished P4-NB2-c100-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T04:04:37.693615+00:00 — Launching TRAIN P4-NB2-c100-ls-s1 attempt=1 GPU=1.

- 2026-12-08T04:04:55.979702+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatefrap4-s1: 74 files.

- 2026-12-08T04:05:26.168662+00:00 — P4 upload smoke_P4-NB2-c100-ls-s1_attempt1 attempt 1 started.

- 2026-12-08T04:05:40.467953+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-c100-ls-s1_attempt1: 11 files.

- 2026-12-08T04:12:42.438523+00:00 — P4 upload P4-V-gtsrb-quanti-s1 attempt 2 started.

- 2026-12-08T04:13:27.904294+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quanti-s1: 266 files.

- 2026-12-08T04:13:58.090686+00:00 — P4 upload cpu_NB2_tian_8bit_tinyimagenet_resnet18_qcb__patch_attempt001 attempt 2 started.

- 2026-12-08T04:14:06.426195+00:00 — P4 uploaded and remotely verified cpu_NB2_tian_8bit_tinyimagenet_resnet18_qcb__patch_attempt001: 5 files.

- 2026-12-08T04:14:56.187607+00:00 — TRAIN finished P4-NB2-c100-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:14:58.171209+00:00 — Launching SMOKE P4-NB2-c100-ls-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T04:15:07.080463+00:00 — P4 upload P4-NB2-c100-ls-s1 attempt 1 started.

- 2026-12-08T04:15:31.604466+00:00 — SMOKE finished P4-NB2-c100-ls-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T04:15:32.986193+00:00 — Launching TRAIN P4-NB2-c100-ls-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T04:15:35.658702+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-s1: 54 files.

- 2026-12-08T04:16:05.844752+00:00 — P4 upload smoke_P4-NB2-c100-ls-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T04:16:24.767811+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-c100-ls-vgg-s1_attempt1: 11 files.

- 2026-12-08T04:23:18.338643+00:00 — TRAIN finished P4-NB2-c100-ls-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:23:20.244311+00:00 — Launching SMOKE P4-NB2-gtsrb-ls-s1 attempt=1 GPU=1.

- 2026-12-08T04:23:27.098125+00:00 — P4 upload P4-NB2-c100-ls-vgg-s1 attempt 1 started.

- 2026-12-08T04:23:51.666834+00:00 — SMOKE finished P4-NB2-gtsrb-ls-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T04:23:53.026102+00:00 — Launching TRAIN P4-NB2-gtsrb-ls-s1 attempt=1 GPU=1.

- 2026-12-08T04:23:58.929742+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-vgg-s1: 54 files.

- 2026-12-08T04:24:29.110374+00:00 — P4 upload smoke_P4-NB2-gtsrb-ls-s1_attempt1 attempt 1 started.

- 2026-12-08T04:24:43.460286+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb-ls-s1_attempt1: 11 files.

- 2026-12-08T04:28:33.496540+00:00 — TRAIN finished P4-NB2-tiny-adam-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:28:34.601787+00:00 — Launching SMOKE P4-NB2-tiny-sgd200-s1 attempt=1 GPU=2.

- 2026-12-08T04:28:44.897829+00:00 — P4 upload P4-NB2-tiny-adam-s1 attempt 1 started.

- 2026-12-08T04:29:07.076260+00:00 — SMOKE finished P4-NB2-tiny-sgd200-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T04:29:07.506421+00:00 — Launching TRAIN P4-NB2-tiny-sgd200-s1 attempt=1 GPU=2.

- 2026-12-08T04:29:14.920012+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s1: 54 files.

- 2026-12-08T04:29:45.096443+00:00 — P4 upload smoke_P4-NB2-tiny-sgd200-s1_attempt1 attempt 1 started.

- 2026-12-08T04:29:51.647533+00:00 — TRAIN finished P4-NB2-gtsrb-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:29:53.052499+00:00 — Launching SMOKE P4-NB2-gtsrb-ls-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T04:30:04.906772+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-sgd200-s1_attempt1: 11 files.

- 2026-12-08T04:30:13.886493+00:00 — SMOKE finished P4-NB2-gtsrb-ls-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T04:30:15.261808+00:00 — Launching TRAIN P4-NB2-gtsrb-ls-vgg-s1 attempt=1 GPU=1.

- 2026-12-08T04:30:35.412905+00:00 — P4 upload P4-NB2-gtsrb-ls-s1 attempt 1 started.

- 2026-12-08T04:31:04.533793+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb-ls-s1: 54 files.

- 2026-12-08T04:31:04.579486+00:00 — P4 upload smoke_P4-NB2-gtsrb-ls-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T04:31:19.477807+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb-ls-vgg-s1_attempt1: 11 files.

- 2026-12-08T04:32:07.860365+00:00 — TRAIN finished P4-NB2-tiny-adamw-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:32:09.103310+00:00 — Launching SMOKE P4-NB2-tiny-cleanparent-quest-s1 attempt=1 GPU=0.

- 2026-12-08T04:32:20.104933+00:00 — P4 upload P4-NB2-tiny-adamw-s1 attempt 1 started.

- 2026-12-08T04:32:44.093954+00:00 — SMOKE finished P4-NB2-tiny-cleanparent-quest-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T04:32:45.512546+00:00 — Launching TRAIN P4-NB2-tiny-cleanparent-quest-s1 attempt=1 GPU=0.

- 2026-12-08T04:32:51.488286+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s1: 54 files.

- 2026-12-08T04:33:21.688146+00:00 — P4 upload smoke_P4-NB2-tiny-cleanparent-quest-s1_attempt1 attempt 1 started.

- 2026-12-08T04:33:36.693416+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-cleanparent-quest-s1_attempt1: 11 files.

- 2026-12-08T04:35:02.596857+00:00 — TRAIN finished P4-NB2-gtsrb-ls-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T04:35:03.809244+00:00 — Launching SMOKE P4-NB2-gtsrb10-quest4-clean-s1 attempt=1 GPU=1.

- 2026-12-08T04:35:07.575165+00:00 — P4 upload P4-NB2-gtsrb-ls-vgg-s1 attempt 1 started.

- 2026-12-08T04:35:35.552344+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb-ls-vgg-s1: 54 files.

- 2026-12-08T04:36:05.746304+00:00 — P4 upload smoke_P4-NB2-gtsrb10-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-08T04:36:10.799964+00:00 — SMOKE finished P4-NB2-gtsrb10-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T04:36:12.965057+00:00 — Launching TRAIN P4-NB2-gtsrb10-quest4-clean-s1 attempt=1 GPU=1.

- 2026-12-08T04:36:33.723684+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-quest4-clean-s1_attempt1: 19 files.

- 2026-12-08T05:09:52.161961+00:00 — TRAIN finished P4-NB2-gtsrb10-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:09:53.843867+00:00 — Launching SMOKE P4-NB2-gtsrb10-tian8-clean-s1 attempt=1 GPU=1.

- 2026-12-08T05:10:12.949493+00:00 — P4 upload P4-NB2-gtsrb10-quest4-clean-s1 attempt 1 started.

- 2026-12-08T05:10:47.691176+00:00 — SMOKE finished P4-NB2-gtsrb10-tian8-clean-s1 attempt=1: GENERATION_FAILED; smoke_pass=False.

- 2026-12-08T05:10:47.971847+00:00 — P4-NB2-gtsrb10-tian8-clean-s1 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-08T05:10:48.019662+00:00 — P4-NB2-gtsrb10-tian8-clean-s2 SKIPPED_SMOKE_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-08T05:10:48.575610+00:00 — Launching TRAIN P4-NB2-gtsrb10-plain-s2 attempt=1 GPU=1.

- 2026-12-08T05:11:06.829518+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-quest4-clean-s1: 121 files.

- 2026-12-08T05:11:37.027289+00:00 — P4 upload P4-NB2-gtsrb10-tian8-clean-s1 attempt 1 started.

- 2026-12-08T05:11:45.518664+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-tian8-clean-s1: 5 files.

- 2026-12-08T05:11:45.563842+00:00 — P4 upload P4-NB2-gtsrb10-tian8-clean-s2 attempt 1 started.

- 2026-12-08T05:11:53.451869+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-tian8-clean-s2: 5 files.

- 2026-12-08T05:11:53.509009+00:00 — P4 upload smoke_P4-NB2-gtsrb10-tian8-clean-s1_attempt1 attempt 1 started.

- 2026-12-08T05:12:07.966907+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-gtsrb10-tian8-clean-s1_attempt1: 10 files.

- 2026-12-08T05:12:37.622768+00:00 — TRAIN finished P4-NB2-gtsrb10-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:12:38.346703+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s2 attempt=1 GPU=1.

- 2026-12-08T05:12:38.526561+00:00 — P4 upload P4-NB2-gtsrb10-plain-s2 attempt 1 started.

- 2026-12-08T05:13:06.356435+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-plain-s2: 54 files.

- 2026-12-08T05:14:27.975458+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:14:28.537187+00:00 — Launching TRAIN P4-NB2-gtsrb10-cleanparent-quest-s2 attempt=1 GPU=1.

- 2026-12-08T05:14:37.126309+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s2 attempt 1 started.

- 2026-12-08T05:15:05.704928+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s2: 54 files.

- 2026-12-08T05:15:11.379255+00:00 — Recorded sector ETA from immutable 2026-12-08T05:01:22Z snapshot: 150 VALID models all REMOTE_VERIFIED; 165/347 slots terminal including P3 references and failed/skipped slots. Offline 120-scenario priority/memory/retry forecast centers on 2026-12-13 morning KST, with broader 2026-12-12 afternoon to 2026-12-14 afternoon range; some scenarios exceed existing 2026-12-14T03:39:36Z wall cutoff. Representative concurrency/memory assertions and estimator syntax passed. See SECTOR_ETA_20261208.md for assumptions and evidence hashes. No training configuration, budget, priority or prediction changed.

- 2026-12-08T05:15:22.447429+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s4 attempt=3: INVALID; smoke_pass=False.

- 2026-12-08T05:15:23.913958+00:00 — Launching SMOKE P4-NB2-tiny-ls-s1 attempt=1 GPU=3.

- 2026-12-08T05:15:36.566505+00:00 — P4 upload P4-NB-tiny-qatiao4-s4 attempt 1 started.

- 2026-12-08T05:15:55.454916+00:00 — SMOKE finished P4-NB2-tiny-ls-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T05:15:55.917570+00:00 — Launching TRAIN P4-NB2-tiny-ls-s1 attempt=1 GPU=3.

- 2026-12-08T05:17:00.239174+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatiao4-s4: 212 files.

- 2026-12-08T05:17:30.427941+00:00 — P4 upload smoke_P4-NB2-tiny-ls-s1_attempt1 attempt 1 started.

- 2026-12-08T05:17:44.271156+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-ls-s1_attempt1: 11 files.

- 2026-12-08T05:18:32.305460+00:00 — TRAIN finished P4-NB2-gtsrb10-cleanparent-quest-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:18:32.782625+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s2 attempt=1 GPU=1.

- 2026-12-08T05:18:44.925355+00:00 — P4 upload P4-NB2-gtsrb10-cleanparent-quest-s2 attempt 1 started.

- 2026-12-08T05:19:16.953533+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cleanparent-quest-s2: 64 files.

- 2026-12-08T05:20:33.633367+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:20:34.249346+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw4-s2 attempt=1 GPU=1.

- 2026-12-08T05:20:47.748394+00:00 — P4 upload P4-NB2-gtsrb10-ls-s2 attempt 1 started.

- 2026-12-08T05:21:15.774976+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s2: 54 files.

- 2026-12-08T05:22:25.614877+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:22:27.703803+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatefrap4-s2 attempt=1 GPU=1.

- 2026-12-08T05:22:46.549688+00:00 — P4 upload P4-NB2-gtsrb10-qatw4-s2 attempt 1 started.

- 2026-12-08T05:23:15.128968+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw4-s2: 54 files.

- 2026-12-08T05:24:22.061707+00:00 — TRAIN finished P4-V-c100-tian4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T05:24:23.116245+00:00 — Launching TRAIN P4-NB2-c100-ls-s2 attempt=1 GPU=3.

- 2026-12-08T05:27:29.698355+00:00 — TRAIN finished P4-NB2-gtsrb10-qatefrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:27:30.126833+00:00 — Launching TRAIN P4-NB2-c100-ls-vgg-s2 attempt=1 GPU=1.

- 2026-12-08T05:27:46.736647+00:00 — P4 upload P4-NB2-gtsrb10-qatefrap4-s2 attempt 1 started.

- 2026-12-08T05:28:20.970748+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatefrap4-s2: 74 files.

- 2026-12-08T05:34:27.983891+00:00 — TRAIN finished P4-NB2-c100-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:34:30.286313+00:00 — Launching TRAIN P4-NB2-gtsrb-ls-s2 attempt=1 GPU=3.

- 2026-12-08T05:34:53.128387+00:00 — P4 upload P4-NB2-c100-ls-s2 attempt 1 started.

- 2026-12-08T05:35:29.862330+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-s2: 54 files.

- 2026-12-08T05:36:11.606960+00:00 — TRAIN finished P4-NB2-c100-ls-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:36:12.250077+00:00 — Launching TRAIN P4-NB2-gtsrb-ls-vgg-s2 attempt=1 GPU=1.

- 2026-12-08T05:36:30.662416+00:00 — P4 upload P4-NB2-c100-ls-vgg-s2 attempt 1 started.

- 2026-12-08T05:37:40.568943+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-vgg-s2: 54 files.

- 2026-12-08T05:40:28.938148+00:00 — TRAIN finished P4-NB2-gtsrb-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:40:31.246997+00:00 — Launching TRAIN P4-NB2-gtsrb10-quest4-clean-s2 attempt=1 GPU=3.

- 2026-12-08T05:40:41.741878+00:00 — P4 upload P4-NB2-gtsrb-ls-s2 attempt 1 started.

- 2026-12-08T05:40:52.078425+00:00 — TRAIN finished P4-NB2-gtsrb-ls-vgg-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:40:54.567446+00:00 — Launching TRAIN P4-NB2-gtsrb10-plain-s3 attempt=1 GPU=1.

- 2026-12-08T05:41:10.414482+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb-ls-s2: 54 files.

- 2026-12-08T05:41:41.041050+00:00 — P4 upload P4-NB2-gtsrb-ls-vgg-s2 attempt 1 started.

- 2026-12-08T05:42:10.887222+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb-ls-vgg-s2: 54 files.

- 2026-12-08T05:42:46.568770+00:00 — TRAIN finished P4-NB2-gtsrb10-plain-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:42:48.050215+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s3 attempt=1 GPU=1.

- 2026-12-08T05:43:11.551899+00:00 — P4 upload P4-NB2-gtsrb10-plain-s3 attempt 1 started.

- 2026-12-08T05:43:40.284109+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-plain-s3: 54 files.

- 2026-12-08T05:44:40.019305+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:44:40.902289+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s3 attempt 1 started.

- 2026-12-08T05:44:41.517312+00:00 — Launching TRAIN P4-NB2-gtsrb10-cleanparent-quest-s3 attempt=1 GPU=1.

- 2026-12-08T05:45:09.848559+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s3: 54 files.

- 2026-12-08T05:48:41.152246+00:00 — P4 upload P4-NB2-gtsrb10-cleanparent-quest-s3 attempt 1 started.

- 2026-12-08T05:48:41.302849+00:00 — TRAIN finished P4-NB2-gtsrb10-cleanparent-quest-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:48:42.680608+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s3 attempt=1 GPU=1.

- 2026-12-08T05:49:18.365120+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cleanparent-quest-s3: 64 files.

- 2026-12-08T05:50:31.854084+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:50:32.444014+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw4-s3 attempt=1 GPU=1.

- 2026-12-08T05:50:49.135578+00:00 — P4 upload P4-NB2-gtsrb10-ls-s3 attempt 1 started.

- 2026-12-08T05:51:17.384101+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s3: 54 files.

- 2026-12-08T05:52:23.530754+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:52:23.941397+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatefrap4-s3 attempt=1 GPU=1.

- 2026-12-08T05:52:48.168263+00:00 — P4 upload P4-NB2-gtsrb10-qatw4-s3 attempt 1 started.

- 2026-12-08T05:53:16.850956+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw4-s3: 54 files.

- 2026-12-08T05:57:33.036668+00:00 — TRAIN finished P4-NB2-gtsrb10-qatefrap4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T05:57:33.663354+00:00 — Launching TRAIN P4-NB2-c100-ls-s3 attempt=1 GPU=1.

- 2026-12-08T05:57:48.458602+00:00 — P4 upload P4-NB2-gtsrb10-qatefrap4-s3 attempt 1 started.

- 2026-12-08T05:58:23.311524+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatefrap4-s3: 74 files.

- 2026-12-08T06:08:56.633945+00:00 — P4 upload P4-NB2-c100-ls-s3 attempt 1 started.

- 2026-12-08T06:09:03.090239+00:00 — TRAIN finished P4-NB2-c100-ls-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:09:03.673700+00:00 — Launching TRAIN P4-NB2-c100-ls-vgg-s3 attempt=1 GPU=1.

- 2026-12-08T06:09:30.185155+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-s3: 54 files.

- 2026-12-08T06:09:47.426419+00:00 — TRAIN finished P4-NB2-gtsrb10-quest4-clean-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:09:49.709775+00:00 — Launching TRAIN P4-NB2-gtsrb10-quest4-clean-s3 attempt=1 GPU=3.

- 2026-12-08T06:10:00.725533+00:00 — P4 upload P4-NB2-gtsrb10-quest4-clean-s2 attempt 1 started.

- 2026-12-08T06:10:54.131487+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-quest4-clean-s2: 121 files.

- 2026-12-08T06:17:36.684575+00:00 — TRAIN finished P4-NB2-c100-ls-vgg-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:17:37.276302+00:00 — Launching TRAIN P4-NB2-gtsrb10-plain-s4 attempt=1 GPU=1.

- 2026-12-08T06:17:56.617971+00:00 — P4 upload P4-NB2-c100-ls-vgg-s3 attempt 1 started.

- 2026-12-08T06:18:25.701386+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-vgg-s3: 54 files.

- 2026-12-08T06:19:26.354421+00:00 — P4 upload P4-NB2-gtsrb10-plain-s4 attempt 1 started.

- 2026-12-08T06:19:30.742950+00:00 — TRAIN finished P4-NB2-gtsrb10-plain-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:19:31.298242+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s4 attempt=1 GPU=1.

- 2026-12-08T06:19:55.690006+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-plain-s4: 54 files.

- 2026-12-08T06:20:56.359197+00:00 — P4 upload P4-NB2-tiny-ls-s1 attempt 1 started.

- 2026-12-08T06:20:58.034878+00:00 — TRAIN finished P4-NB2-tiny-ls-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:20:58.430123+00:00 — Launching SMOKE P4-NB2-tiny-mixup-s1 attempt=1 GPU=3.

- 2026-12-08T06:21:20.634322+00:00 — SMOKE finished P4-NB2-tiny-mixup-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T06:21:20.661956+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:21:21.247481+00:00 — Launching TRAIN P4-NB2-gtsrb10-cleanparent-quest-s4 attempt=1 GPU=1.

- 2026-12-08T06:21:21.302387+00:00 — Launching TRAIN P4-NB2-tiny-mixup-s1 attempt=1 GPU=3.

- 2026-12-08T06:21:31.868543+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s1: 74 files.

- 2026-12-08T06:22:02.409731+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s4 attempt 1 started.

- 2026-12-08T06:22:32.491518+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s4: 54 files.

- 2026-12-08T06:22:32.531668+00:00 — P4 upload smoke_P4-NB2-tiny-mixup-s1_attempt1 attempt 1 started.

- 2026-12-08T06:22:48.021254+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-mixup-s1_attempt1: 11 files.

- 2026-12-08T06:25:19.090115+00:00 — P4 upload P4-NB2-gtsrb10-cleanparent-quest-s4 attempt 1 started.

- 2026-12-08T06:25:20.931707+00:00 — TRAIN finished P4-NB2-gtsrb10-cleanparent-quest-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:25:21.614545+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s4 attempt=1 GPU=1.

- 2026-12-08T06:25:51.331361+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cleanparent-quest-s4: 64 files.

- 2026-12-08T06:27:12.582995+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:27:13.140975+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw4-s4 attempt=1 GPU=1.

- 2026-12-08T06:27:22.113675+00:00 — P4 upload P4-NB2-gtsrb10-ls-s4 attempt 1 started.

- 2026-12-08T06:27:51.591860+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s4: 54 files.

- 2026-12-08T06:29:03.186525+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:29:03.752575+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatefrap4-s4 attempt=1 GPU=1.

- 2026-12-08T06:29:22.367601+00:00 — P4 upload P4-NB2-gtsrb10-qatw4-s4 attempt 1 started.

- 2026-12-08T06:29:51.555226+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw4-s4: 54 files.

- 2026-12-08T06:30:52.267416+00:00 — P4 upload P4-V-c100-quanti-s1 attempt 1 started.

- 2026-12-08T06:30:54.019682+00:00 — TRAIN finished P4-V-c100-quanti-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:30:54.490622+00:00 — Launching TRAIN P4-NB2-c100-ls-s4 attempt=1 GPU=2.

- 2026-12-08T06:32:30.447055+00:00 — P4 uploaded and remotely verified P4-V-c100-quanti-s1: 266 files.

- 2026-12-08T06:34:12.939414+00:00 — TRAIN finished P4-NB2-gtsrb10-qatefrap4-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:34:14.444617+00:00 — Launching TRAIN P4-NB2-c100-ls-vgg-s4 attempt=1 GPU=1.

- 2026-12-08T06:34:31.351312+00:00 — P4 upload P4-NB2-gtsrb10-qatefrap4-s4 attempt 1 started.

- 2026-12-08T06:35:06.902505+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatefrap4-s4: 74 files.

- 2026-12-08T06:37:45.838920+00:00 — TRAIN finished P4-NB2-gtsrb10-quest4-clean-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:37:47.271644+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s5 attempt=1 GPU=3.

- 2026-12-08T06:38:08.132918+00:00 — P4 upload P4-NB2-gtsrb10-quest4-clean-s3 attempt 1 started.

- 2026-12-08T06:39:01.354980+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-quest4-clean-s3: 121 files.

- 2026-12-08T06:39:31.893752+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s5 attempt 1 started.

- 2026-12-08T06:39:42.612251+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:39:44.851418+00:00 — Launching TRAIN P4-NB2-gtsrb10-cleanparent-quest-s5 attempt=1 GPU=3.

- 2026-12-08T06:40:03.621855+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s5: 54 files.

- 2026-12-08T06:41:14.789316+00:00 — TRAIN finished P4-NB2-c100-ls-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:41:15.966167+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s5 attempt=1 GPU=2.

- 2026-12-08T06:41:34.431474+00:00 — P4 upload P4-NB2-c100-ls-s4 attempt 1 started.

- 2026-12-08T06:42:03.013320+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-s4: 54 files.

- 2026-12-08T06:43:04.109451+00:00 — P4 upload P4-NB2-gtsrb10-ls-s5 attempt 1 started.

- 2026-12-08T06:43:09.361105+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:43:09.374765+00:00 — TRAIN finished P4-NB2-c100-ls-vgg-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:43:11.268921+00:00 — Launching TRAIN P4-NB2-gtsrb10-qatw4-s5 attempt=1 GPU=1.

- 2026-12-08T06:43:11.322024+00:00 — Launching TRAIN P4-NB2-c100-ls-s5 attempt=1 GPU=2.

- 2026-12-08T06:43:34.158880+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s5: 54 files.

- 2026-12-08T06:43:34.313807+00:00 — P4 upload P4-NB2-c100-ls-vgg-s4 attempt 1 started.

- 2026-12-08T06:43:43.365218+00:00 — TRAIN finished P4-NB2-gtsrb10-cleanparent-quest-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:43:44.811056+00:00 — Launching TRAIN P4-NB2-c100-ls-vgg-s5 attempt=1 GPU=3.

- 2026-12-08T06:44:04.374116+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-vgg-s4: 54 files.

- 2026-12-08T06:44:34.884356+00:00 — P4 upload P4-NB2-gtsrb10-cleanparent-quest-s5 attempt 1 started.

- 2026-12-08T06:45:03.396881+00:00 — TRAIN finished P4-NB2-gtsrb10-qatw4-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:45:03.867511+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s6 attempt=1 GPU=1.

- 2026-12-08T06:45:06.410651+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-cleanparent-quest-s5: 64 files.

- 2026-12-08T06:45:36.923503+00:00 — P4 upload P4-NB2-gtsrb10-qatw4-s5 attempt 1 started.

- 2026-12-08T06:46:06.301824+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-qatw4-s5: 54 files.

- 2026-12-08T06:46:57.480306+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:46:58.896762+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s6 attempt=1 GPU=1.

- 2026-12-08T06:47:06.989319+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s6 attempt 1 started.

- 2026-12-08T06:47:37.267024+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s6: 54 files.

- 2026-12-08T06:48:53.504621+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s6 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:48:54.002889+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s7 attempt=1 GPU=1.

- 2026-12-08T06:49:08.073226+00:00 — P4 upload P4-NB2-gtsrb10-ls-s6 attempt 1 started.

- 2026-12-08T06:49:37.092941+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s6: 54 files.

- 2026-12-08T06:50:43.321175+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:50:43.854521+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s7 attempt=1 GPU=1.

- 2026-12-08T06:51:07.893227+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s7 attempt 1 started.

- 2026-12-08T06:51:16.409937+00:00 — TRAIN finished P4-NB2-c100-ls-vgg-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:51:17.806698+00:00 — Launching TRAIN P4-NB2-gtsrb10-adamw-s8 attempt=1 GPU=3.

- 2026-12-08T06:51:36.023629+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s7: 54 files.

- 2026-12-08T06:52:07.242332+00:00 — P4 upload P4-NB-tiny-qatiao4-s5 attempt 1 started.

- 2026-12-08T06:52:11.055992+00:00 — TRAIN finished P4-NB-tiny-qatiao4-s5 attempt=3: VALID; smoke_pass=False.

- 2026-12-08T06:52:11.595633+00:00 — Launching SMOKE P4-NB2-tiny-cutmix-s1 attempt=1 GPU=1.

- 2026-12-08T06:52:32.606211+00:00 — SMOKE finished P4-NB2-tiny-cutmix-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T06:52:32.619087+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s7 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:52:33.776681+00:00 — Launching TRAIN P4-NB2-tiny-cutmix-s1 attempt=1 GPU=1.

- 2026-12-08T06:52:45.158170+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s8 attempt=1 GPU=1.

- 2026-12-08T06:53:06.314221+00:00 — TRAIN finished P4-NB2-gtsrb10-adamw-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:53:08.289887+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s9 attempt=1 GPU=3.

- 2026-12-08T06:53:29.035595+00:00 — P4 uploaded and remotely verified P4-NB-tiny-qatiao4-s5: 212 files.

- 2026-12-08T06:53:29.172297+00:00 — TRAIN finished P4-NB2-c100-ls-s5 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:53:29.175303+00:00 — P4 upload P4-NB2-c100-ls-vgg-s5 attempt 1 started.

- 2026-12-08T06:53:31.035998+00:00 — Launching TRAIN P4-NB2-gtsrb10-ls-s10 attempt=1 GPU=2.

- 2026-12-08T06:53:58.204107+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-vgg-s5: 54 files.

- 2026-12-08T06:54:29.338317+00:00 — P4 upload P4-NB2-gtsrb10-adamw-s8 attempt 1 started.

- 2026-12-08T06:54:38.078383+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s8 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:54:39.296802+00:00 — Launching TRAIN P4-V-c100-tian4-s1 attempt=3 GPU=1.

- 2026-12-08T06:54:58.468289+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-adamw-s8: 54 files.

- 2026-12-08T06:54:58.584327+00:00 — P4 upload P4-NB2-gtsrb10-ls-s7 attempt 1 started.

- 2026-12-08T06:55:01.050917+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s9 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:55:02.116812+00:00 — Launching SMOKE P4-V-gtsrb-quest4-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T06:55:24.759251+00:00 — TRAIN finished P4-NB2-gtsrb10-ls-s10 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T06:55:25.813392+00:00 — Launching SMOKE P4-V-c10-cleanparent-quest-s1 attempt=1 GPU=2.

- 2026-12-08T06:55:27.507968+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s7: 54 files.

- 2026-12-08T06:55:27.622137+00:00 — P4 upload P4-NB2-c100-ls-s5 attempt 1 started.

- 2026-12-08T06:55:48.451996+00:00 — SMOKE finished P4-V-c10-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T06:55:50.760775+00:00 — Launching TRAIN P4-V-c10-cleanparent-quest-s1 attempt=1 GPU=2.

- 2026-12-08T06:55:59.799955+00:00 — P4 uploaded and remotely verified P4-NB2-c100-ls-s5: 54 files.

- 2026-12-08T06:55:59.853259+00:00 — P4 upload smoke_P4-NB2-tiny-cutmix-s1_attempt1 attempt 1 started.

- 2026-12-08T06:56:01.010453+00:00 — SMOKE finished P4-V-gtsrb-quest4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T06:56:03.274759+00:00 — Launching TRAIN P4-V-gtsrb-quest4-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T06:56:13.551823+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-cutmix-s1_attempt1: 11 files.

- 2026-12-08T06:56:13.611282+00:00 — P4 upload NB attempt 1 started.

- 2026-12-08T06:56:19.340433+00:00 — P4 uploaded and remotely verified NB: 1 files.

- 2026-12-08T06:56:50.379758+00:00 — P4 upload P4-NB2-gtsrb10-ls-s8 attempt 1 started.

- 2026-12-08T06:57:19.452928+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s8: 54 files.

- 2026-12-08T06:57:19.559867+00:00 — P4 upload P4-NB2-gtsrb10-ls-s9 attempt 1 started.

- 2026-12-08T06:57:49.283574+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s9: 54 files.

- 2026-12-08T06:57:49.395903+00:00 — P4 upload P4-NB2-gtsrb10-ls-s10 attempt 1 started.

- 2026-12-08T06:58:19.473240+00:00 — P4 uploaded and remotely verified P4-NB2-gtsrb10-ls-s10: 54 files.

- 2026-12-08T06:58:19.521449+00:00 — P4 upload smoke_P4-V-c10-cleanparent-quest-s1_attempt1 attempt 1 started.

- 2026-12-08T06:58:34.171249+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-cleanparent-quest-s1_attempt1: 11 files.

- 2026-12-08T06:58:34.219434+00:00 — P4 upload smoke_P4-V-gtsrb-quest4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T06:58:54.223173+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quest4-vgg-s1_attempt1: 19 files.

- 2026-12-08T07:00:08.003697+00:00 — TRAIN finished P4-V-c10-quanti-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:00:10.037226+00:00 — Launching SMOKE P4-V-c100-cleanparent-quest-s1 attempt=1 GPU=0.

- 2026-12-08T07:00:25.137971+00:00 — P4 upload P4-V-c10-quanti-s1 attempt 1 started.

- 2026-12-08T07:00:31.863437+00:00 — SMOKE finished P4-V-c100-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T07:00:33.085930+00:00 — Launching TRAIN P4-V-c100-cleanparent-quest-s1 attempt=1 GPU=0.

- 2026-12-08T07:02:10.576278+00:00 — P4 uploaded and remotely verified P4-V-c10-quanti-s1: 266 files.

- 2026-12-08T07:02:40.785101+00:00 — P4 upload smoke_P4-V-c100-cleanparent-quest-s1_attempt1 attempt 1 started.

- 2026-12-08T07:02:57.297495+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-cleanparent-quest-s1_attempt1: 11 files.

- 2026-12-08T07:03:38.267857+00:00 — TRAIN finished P4-NB2-tiny-mixup-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:03:38.776400+00:00 — Launching SMOKE P4-NB2-tiny-qatw4-s1 attempt=1 GPU=3.

- 2026-12-08T07:03:57.964508+00:00 — P4 upload P4-NB2-tiny-mixup-s1 attempt 1 started.

- 2026-12-08T07:04:10.560733+00:00 — SMOKE finished P4-NB2-tiny-qatw4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:04:11.067423+00:00 — Launching TRAIN P4-NB2-tiny-qatw4-s1 attempt=1 GPU=3.

- 2026-12-08T07:04:27.800777+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-mixup-s1: 54 files.

- 2026-12-08T07:04:58.013274+00:00 — P4 upload smoke_P4-NB2-tiny-qatw4-s1_attempt1 attempt 1 started.

- 2026-12-08T07:05:12.265539+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-qatw4-s1_attempt1: 11 files.

- 2026-12-08T07:25:04.913753+00:00 — TRAIN finished P4-V-c10-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:25:06.987883+00:00 — Launching SMOKE P4-V-gtsrb-cleanparent-quest-s1 attempt=1 GPU=2.

- 2026-12-08T07:25:18.659675+00:00 — P4 upload P4-V-c10-cleanparent-quest-s1 attempt 1 started.

- 2026-12-08T07:25:28.437640+00:00 — SMOKE finished P4-V-gtsrb-cleanparent-quest-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:25:29.662369+00:00 — Launching TRAIN P4-V-gtsrb-cleanparent-quest-s1 attempt=1 GPU=2.

- 2026-12-08T07:25:52.795833+00:00 — P4 uploaded and remotely verified P4-V-c10-cleanparent-quest-s1: 64 files.

- 2026-12-08T07:26:23.007456+00:00 — P4 upload smoke_P4-V-gtsrb-cleanparent-quest-s1_attempt1 attempt 1 started.

- 2026-12-08T07:26:37.656860+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-cleanparent-quest-s1_attempt1: 11 files.

- 2026-12-08T07:32:30.207913+00:00 — TRAIN finished P4-NB2-tiny-cutmix-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:32:31.206294+00:00 — Launching SMOKE P4-NB2-tiny-qatefrap4-s1 attempt=1 GPU=1.

- 2026-12-08T07:32:39.789959+00:00 — P4 upload P4-NB2-tiny-cutmix-s1 attempt 1 started.

- 2026-12-08T07:32:52.374967+00:00 — TRAIN finished P4-V-c100-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:32:53.132479+00:00 — Launching SMOKE P4-V-c10-quanti-vgg-s1 attempt=1 GPU=0.

- 2026-12-08T07:33:09.183026+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cutmix-s1: 54 files.

- 2026-12-08T07:33:14.348817+00:00 — SMOKE finished P4-NB2-tiny-qatefrap4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:33:15.127871+00:00 — Launching TRAIN P4-NB2-tiny-qatefrap4-s1 attempt=1 GPU=1.

- 2026-12-08T07:33:37.455935+00:00 — SMOKE finished P4-V-c10-quanti-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:33:39.388463+00:00 — Launching TRAIN P4-V-c10-quanti-vgg-s1 attempt=1 GPU=0.

- 2026-12-08T07:33:39.739746+00:00 — P4 upload P4-V-c100-cleanparent-quest-s1 attempt 1 started.

- 2026-12-08T07:34:13.226285+00:00 — P4 uploaded and remotely verified P4-V-c100-cleanparent-quest-s1: 64 files.

- 2026-12-08T07:34:13.272069+00:00 — P4 upload smoke_P4-NB2-tiny-qatefrap4-s1_attempt1 attempt 1 started.

- 2026-12-08T07:34:31.373482+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-qatefrap4-s1_attempt1: 12 files.

- 2026-12-08T07:34:31.420940+00:00 — P4 upload smoke_P4-V-c10-quanti-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T07:34:50.121110+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-quanti-vgg-s1_attempt1: 14 files.

- 2026-12-08T07:37:09.090577+00:00 — TRAIN finished P4-NB2-tiny-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:37:10.275790+00:00 — Launching SMOKE P4-NB2-tiny-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-08T07:37:21.300563+00:00 — P4 upload P4-NB2-tiny-cleanparent-quest-s1 attempt 1 started.

- 2026-12-08T07:37:56.942885+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cleanparent-quest-s1: 64 files.

- 2026-12-08T07:38:16.485260+00:00 — SMOKE finished P4-NB2-tiny-quest4-clean-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:38:17.560247+00:00 — Launching TRAIN P4-NB2-tiny-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-08T07:38:27.130962+00:00 — P4 upload smoke_P4-NB2-tiny-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-08T07:38:47.739899+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-quest4-clean-s1_attempt1: 19 files.

- 2026-12-08T07:42:02.414907+00:00 — TRAIN finished P4-V-gtsrb-cleanparent-quest-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:42:03.430839+00:00 — Launching SMOKE P4-V-c100-quanti-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T07:42:19.167833+00:00 — P4 upload P4-V-gtsrb-cleanparent-quest-s1 attempt 1 started.

- 2026-12-08T07:42:49.509984+00:00 — SMOKE finished P4-V-c100-quanti-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:42:51.462081+00:00 — Launching TRAIN P4-V-c100-quanti-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T07:42:56.514682+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-cleanparent-quest-s1: 64 files.

- 2026-12-08T07:43:26.703354+00:00 — P4 upload smoke_P4-V-c100-quanti-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T07:43:44.467047+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-quanti-vgg-s1_attempt1: 14 files.

- 2026-12-08T07:48:58.746173+00:00 — TRAIN finished P4-NB2-tiny-qatw4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T07:48:59.170249+00:00 — Launching SMOKE P4-NB2-tiny-ma8-s1 attempt=1 GPU=3.

- 2026-12-08T07:49:16.514843+00:00 — P4 upload P4-NB2-tiny-qatw4-s1 attempt 1 started.

- 2026-12-08T07:49:44.991262+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatw4-s1: 54 files.

- 2026-12-08T07:51:24.664273+00:00 — SMOKE finished P4-NB2-tiny-ma8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T07:51:25.554708+00:00 — Launching TRAIN P4-NB2-tiny-ma8-s1 attempt=1 GPU=3.

- 2026-12-08T07:51:45.651852+00:00 — P4 upload smoke_P4-NB2-tiny-ma8-s1_attempt1 attempt 1 started.

- 2026-12-08T07:51:59.856725+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-ma8-s1_attempt1: 10 files.

- 2026-12-08T08:12:54.797482+00:00 — TRAIN finished P4-V-gtsrb-quest4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T08:12:56.123640+00:00 — Launching SMOKE P4-V-gtsrb-quanti-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T08:13:06.751334+00:00 — P4 upload P4-V-gtsrb-quest4-vgg-s1 attempt 1 started.

- 2026-12-08T08:13:43.315567+00:00 — SMOKE finished P4-V-gtsrb-quanti-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T08:13:44.623373+00:00 — Launching TRAIN P4-V-gtsrb-quanti-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T08:13:59.652166+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quest4-vgg-s1: 121 files.

- 2026-12-08T08:14:29.852411+00:00 — P4 upload smoke_P4-V-gtsrb-quanti-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T08:14:47.697519+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-quanti-vgg-s1_attempt1: 14 files.

- 2026-12-08T08:32:11.713366+00:00 — TRAIN finished P4-NB2-tiny-sgd200-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T08:32:12.944982+00:00 — Launching SMOKE P4-NB2-tiny-quest4-s1 attempt=1 GPU=2.

- 2026-12-08T08:32:23.493095+00:00 — P4 upload P4-NB2-tiny-sgd200-s1 attempt 1 started.

- 2026-12-08T08:33:19.799357+00:00 — SMOKE finished P4-NB2-tiny-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T08:33:20.913340+00:00 — Launching TRAIN P4-NB2-tiny-quest4-s1 attempt=1 GPU=2.

- 2026-12-08T08:33:43.013210+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s1: 214 files.

- 2026-12-08T08:34:13.239344+00:00 — P4 upload smoke_P4-NB2-tiny-quest4-s1_attempt1 attempt 1 started.

- 2026-12-08T08:34:34.159381+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-quest4-s1_attempt1: 19 files.

- 2026-12-08T10:58:08.890038+00:00 — TRAIN finished P4-NB2-tiny-qatefrap4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T10:58:09.956921+00:00 — Launching TRAIN P4-NB2-tiny-adam-s2 attempt=1 GPU=1.

- 2026-12-08T10:58:17.586868+00:00 — P4 upload P4-NB2-tiny-qatefrap4-s1 attempt 1 started.

- 2026-12-08T10:58:57.049295+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatefrap4-s1: 74 files.

- 2026-12-08T11:35:26.510613+00:00 — TRAIN finished P4-V-gtsrb-quanti-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T11:35:27.770853+00:00 — Launching SMOKE P4-V-c10-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:35:38.395485+00:00 — P4 upload P4-V-gtsrb-quanti-vgg-s1 attempt 1 started.

- 2026-12-08T11:35:49.526097+00:00 — SMOKE finished P4-V-c10-plain-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T11:35:50.412257+00:00 — Launching TRAIN P4-V-c10-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:37:18.320877+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quanti-vgg-s1: 266 files.

- 2026-12-08T11:37:48.524377+00:00 — P4 upload smoke_P4-V-c10-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T11:38:02.475313+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-plain-vgg-s1_attempt1: 11 files.

- 2026-12-08T11:45:17.261039+00:00 — TRAIN finished P4-V-c10-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T11:45:19.439884+00:00 — Launching SMOKE P4-V-c100-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:45:35.163757+00:00 — P4 upload P4-V-c10-plain-vgg-s1 attempt 1 started.

- 2026-12-08T11:45:41.262045+00:00 — SMOKE finished P4-V-c100-plain-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T11:45:42.464535+00:00 — Launching TRAIN P4-V-c100-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:46:04.445170+00:00 — P4 uploaded and remotely verified P4-V-c10-plain-vgg-s1: 54 files.

- 2026-12-08T11:46:34.646193+00:00 — P4 upload smoke_P4-V-c100-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T11:46:47.987477+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-plain-vgg-s1_attempt1: 11 files.

- 2026-12-08T11:55:06.723817+00:00 — TRAIN finished P4-V-c100-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T11:55:08.099688+00:00 — Launching SMOKE P4-V-gtsrb-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:55:21.001279+00:00 — P4 upload P4-V-c100-plain-vgg-s1 attempt 1 started.

- 2026-12-08T11:55:29.818549+00:00 — SMOKE finished P4-V-gtsrb-plain-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T11:55:31.129054+00:00 — Launching TRAIN P4-V-gtsrb-plain-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T11:55:49.511522+00:00 — P4 uploaded and remotely verified P4-V-c100-plain-vgg-s1: 54 files.

- 2026-12-08T11:56:19.720788+00:00 — P4 upload smoke_P4-V-gtsrb-plain-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T11:56:33.521641+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-plain-vgg-s1_attempt1: 11 files.

- 2026-12-08T11:58:59.726408+00:00 — TRAIN finished P4-NB2-tiny-adam-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T11:59:00.209283+00:00 — Launching TRAIN P4-NB2-tiny-adamw-s2 attempt=1 GPU=1.

- 2026-12-08T11:59:04.651380+00:00 — P4 upload P4-NB2-tiny-adam-s2 attempt 1 started.

- 2026-12-08T11:59:33.342626+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s2: 54 files.

- 2026-12-08T12:01:19.019619+00:00 — TRAIN finished P4-V-gtsrb-plain-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T12:01:21.363075+00:00 — Launching SMOKE P4-V-c10-ma8-blend-s1 attempt=1 GPU=3.

- 2026-12-08T12:01:34.427271+00:00 — P4 upload P4-V-gtsrb-plain-vgg-s1 attempt 1 started.

- 2026-12-08T12:02:03.307242+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-plain-vgg-s1: 54 files.

- 2026-12-08T12:02:17.599191+00:00 — SMOKE finished P4-V-c10-ma8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T12:02:19.717011+00:00 — Launching TRAIN P4-V-c10-ma8-blend-s1 attempt=1 GPU=3.

- 2026-12-08T12:02:33.508739+00:00 — P4 upload smoke_P4-V-c10-ma8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T12:02:40.611476+00:00 — TRAIN finished P4-V-c100-tian4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-08T12:02:40.957214+00:00 — P4-V-c100-tian4-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-08T12:02:42.817200+00:00 — Launching SMOKE P4-V-c100-ma8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T12:02:47.455454+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ma8-blend-s1_attempt1: 10 files.

- 2026-12-08T12:03:18.295265+00:00 — P4 upload P4-V-c100-tian4-s1 attempt 1 started.

- 2026-12-08T12:03:28.065811+00:00 — SMOKE finished P4-V-c100-ma8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T12:03:29.351184+00:00 — Launching TRAIN P4-V-c100-ma8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T12:03:43.562717+00:00 — P4 uploaded and remotely verified P4-V-c100-tian4-s1: 35 files.

- 2026-12-08T12:03:43.616113+00:00 — P4 upload P4-V-c100-tian4-s2 attempt 1 started.

- 2026-12-08T12:03:51.503755+00:00 — P4 uploaded and remotely verified P4-V-c100-tian4-s2: 5 files.

- 2026-12-08T12:04:21.691590+00:00 — P4 upload smoke_P4-V-c100-ma8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T12:04:34.947830+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-ma8-blend-s1_attempt1: 10 files.

- 2026-12-08T12:52:08.292736+00:00 — TRAIN finished P4-NB2-tiny-adamw-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T12:52:09.510101+00:00 — Launching TRAIN P4-NB2-tiny-sgd200-s2 attempt=1 GPU=1.

- 2026-12-08T12:52:19.551635+00:00 — P4 upload P4-NB2-tiny-adamw-s2 attempt 1 started.

- 2026-12-08T12:52:49.755002+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s2: 54 files.

- 2026-12-08T13:13:27.257025+00:00 — TRAIN finished P4-V-c100-ma8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:13:28.570963+00:00 — Launching SMOKE P4-V-gtsrb-ma8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T13:13:56.410683+00:00 — P4 upload P4-V-c100-ma8-blend-s1 attempt 1 started.

- 2026-12-08T13:14:16.627054+00:00 — P4 uploaded and remotely verified P4-V-c100-ma8-blend-s1: 14 files.

- 2026-12-08T13:14:27.354652+00:00 — SMOKE finished P4-V-gtsrb-ma8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T13:14:28.684821+00:00 — Launching TRAIN P4-V-gtsrb-ma8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T13:14:46.823139+00:00 — P4 upload smoke_P4-V-gtsrb-ma8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T13:15:01.983567+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-ma8-blend-s1_attempt1: 10 files.

- 2026-12-08T13:23:45.439123+00:00 — TRAIN finished P4-V-c10-quanti-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:23:46.702562+00:00 — Launching SMOKE P4-V-c10-qatiao4-vgg-s1 attempt=1 GPU=0.

- 2026-12-08T13:24:05.256871+00:00 — P4 upload P4-V-c10-quanti-vgg-s1 attempt 1 started.

- 2026-12-08T13:24:20.985305+00:00 — SMOKE finished P4-V-c10-qatiao4-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T13:24:23.100049+00:00 — Launching TRAIN P4-V-c10-qatiao4-vgg-s1 attempt=1 GPU=0.

- 2026-12-08T13:25:46.022107+00:00 — P4 uploaded and remotely verified P4-V-c10-quanti-vgg-s1: 266 files.

- 2026-12-08T13:26:16.225133+00:00 — P4 upload smoke_P4-V-c10-qatiao4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T13:26:30.827488+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-qatiao4-vgg-s1_attempt1: 12 files.

- 2026-12-08T13:27:29.454756+00:00 — TRAIN finished P4-V-c10-ma8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:27:30.671529+00:00 — Launching SMOKE P4-V-c100-qatiao4-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T13:27:31.476552+00:00 — P4 upload P4-V-c10-ma8-blend-s1 attempt 1 started.

- 2026-12-08T13:27:49.825020+00:00 — P4 uploaded and remotely verified P4-V-c10-ma8-blend-s1: 14 files.

- 2026-12-08T13:28:03.927349+00:00 — SMOKE finished P4-V-c100-qatiao4-vgg-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T13:28:05.166468+00:00 — Launching TRAIN P4-V-c100-qatiao4-vgg-s1 attempt=1 GPU=3.

- 2026-12-08T13:28:20.028644+00:00 — P4 upload smoke_P4-V-c100-qatiao4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T13:28:34.176699+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-qatiao4-vgg-s1_attempt1: 12 files.

- 2026-12-08T13:40:17.878203+00:00 — TRAIN finished P4-V-c100-quanti-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:40:18.490187+00:00 — Launching SMOKE P4-V-gtsrb-qatiao4-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T13:40:38.303632+00:00 — P4 upload P4-V-c100-quanti-vgg-s1 attempt 1 started.

- 2026-12-08T13:40:50.313585+00:00 — SMOKE finished P4-V-gtsrb-qatiao4-vgg-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-08T13:40:50.816907+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-vgg-s1 attempt=1 GPU=2.

- 2026-12-08T13:42:18.680727+00:00 — P4 uploaded and remotely verified P4-V-c100-quanti-vgg-s1: 266 files.

- 2026-12-08T13:42:48.888996+00:00 — P4 upload smoke_P4-V-gtsrb-qatiao4-vgg-s1_attempt1 attempt 1 started.

- 2026-12-08T13:43:03.388419+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-qatiao4-vgg-s1_attempt1: 12 files.

- 2026-12-08T13:53:50.887761+00:00 — TRAIN finished P4-V-gtsrb-ma8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:53:51.718346+00:00 — Launching SMOKE P4-V-c10-tian8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T13:54:07.023218+00:00 — P4 upload P4-V-gtsrb-ma8-blend-s1 attempt 1 started.

- 2026-12-08T13:54:26.141701+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma8-blend-s1: 14 files.

- 2026-12-08T13:54:49.939384+00:00 — SMOKE finished P4-V-c10-tian8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T13:54:50.438561+00:00 — Launching TRAIN P4-V-c10-tian8-blend-s1 attempt=1 GPU=1.

- 2026-12-08T13:54:56.352079+00:00 — P4 upload smoke_P4-V-c10-tian8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T13:55:11.714032+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-tian8-blend-s1_attempt1: 10 files.

- 2026-12-08T13:58:01.334332+00:00 — TRAIN finished P4-V-c10-qatiao4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T13:58:02.160652+00:00 — Launching SMOKE P4-V-c100-tian8-blend-s1 attempt=1 GPU=0.

- 2026-12-08T13:58:13.103905+00:00 — P4 upload P4-V-c10-qatiao4-vgg-s1 attempt 1 started.

- 2026-12-08T13:58:51.551163+00:00 — P4 uploaded and remotely verified P4-V-c10-qatiao4-vgg-s1: 74 files.

- 2026-12-08T13:58:56.632574+00:00 — SMOKE finished P4-V-c100-tian8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T13:58:57.438479+00:00 — Launching TRAIN P4-V-c100-tian8-blend-s1 attempt=1 GPU=0.

- 2026-12-08T13:59:21.759898+00:00 — P4 upload smoke_P4-V-c100-tian8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T13:59:29.193391+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-vgg-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T13:59:29.830908+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-vgg-s1 attempt=2 GPU=2.

- 2026-12-08T13:59:35.511122+00:00 — P4 uploaded and remotely verified smoke_P4-V-c100-tian8-blend-s1_attempt1: 10 files.

- 2026-12-08T14:06:19.550034+00:00 — TRAIN finished P4-V-c100-qatiao4-vgg-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T14:06:20.129573+00:00 — Launching SMOKE P4-V-gtsrb-tian8-blend-s1 attempt=1 GPU=3.

- 2026-12-08T14:06:38.076703+00:00 — P4 upload P4-V-c100-qatiao4-vgg-s1 attempt 1 started.

- 2026-12-08T14:07:16.112376+00:00 — P4 uploaded and remotely verified P4-V-c100-qatiao4-vgg-s1: 74 files.

- 2026-12-08T14:07:16.297363+00:00 — SMOKE finished P4-V-gtsrb-tian8-blend-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T14:07:17.761906+00:00 — Launching TRAIN P4-V-gtsrb-tian8-blend-s1 attempt=1 GPU=3.

- 2026-12-08T14:07:46.298357+00:00 — P4 upload smoke_P4-V-gtsrb-tian8-blend-s1_attempt1 attempt 1 started.

- 2026-12-08T14:08:00.894550+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-tian8-blend-s1_attempt1: 10 files.

- 2026-12-08T14:18:22.760188+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-vgg-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T14:18:23.386826+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-vgg-s1 attempt=3 GPU=2.

- 2026-12-08T14:37:32.161043+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-vgg-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-08T14:37:33.066416+00:00 — Launching SMOKE P4-V-c10-ma8-sig-s1 attempt=1 GPU=2.

- 2026-12-08T14:37:40.833956+00:00 — P4 upload P4-V-gtsrb-qatiao4-vgg-s1 attempt 1 started.

- 2026-12-08T14:38:26.592642+00:00 — SMOKE finished P4-V-c10-ma8-sig-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T14:38:27.076801+00:00 — Launching TRAIN P4-V-c10-ma8-sig-s1 attempt=1 GPU=2.

- 2026-12-08T14:39:10.882258+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatiao4-vgg-s1: 212 files.

- 2026-12-08T14:39:41.096439+00:00 — P4 upload smoke_P4-V-c10-ma8-sig-s1_attempt1 attempt 1 started.

- 2026-12-08T14:39:56.990148+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ma8-sig-s1_attempt1: 10 files.

- 2026-12-08T14:42:18.984188+00:00 — TRAIN finished P4-NB2-tiny-ma8-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T14:42:19.569740+00:00 — Launching TRAIN P4-NB2-tiny-cleanparent-quest-s2 attempt=1 GPU=3.

- 2026-12-08T14:42:28.173500+00:00 — P4 upload P4-NB2-tiny-ma8-s1 attempt 1 started.

- 2026-12-08T14:42:48.734954+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s1: 14 files.

- 2026-12-08T15:40:17.261410+00:00 — TRAIN finished P4-V-gtsrb-tian8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T15:40:17.776064+00:00 — Launching SMOKE P4-V-gtsrb-ma8-sig-s1 attempt=1 GPU=3.

- 2026-12-08T15:40:37.246884+00:00 — P4 upload P4-V-gtsrb-tian8-blend-s1 attempt 1 started.

- 2026-12-08T15:40:57.032173+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian8-blend-s1: 14 files.

- 2026-12-08T15:41:12.573225+00:00 — SMOKE finished P4-V-gtsrb-ma8-sig-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T15:41:13.077227+00:00 — Launching TRAIN P4-V-gtsrb-ma8-sig-s1 attempt=1 GPU=3.

- 2026-12-08T15:41:27.254042+00:00 — P4 upload smoke_P4-V-gtsrb-ma8-sig-s1_attempt1 attempt 1 started.

- 2026-12-08T15:41:44.138539+00:00 — P4 uploaded and remotely verified smoke_P4-V-gtsrb-ma8-sig-s1_attempt1: 10 files.

- 2026-12-08T15:56:02.984618+00:00 — TRAIN finished P4-V-c10-ma8-sig-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T15:56:03.465740+00:00 — Launching SMOKE P4-V-c10-ma8-wanet-s1 attempt=1 GPU=2.

- 2026-12-08T15:56:19.093722+00:00 — P4 upload P4-V-c10-ma8-sig-s1 attempt 1 started.

- 2026-12-08T15:56:38.378927+00:00 — P4 uploaded and remotely verified P4-V-c10-ma8-sig-s1: 14 files.

- 2026-12-08T15:56:58.117168+00:00 — SMOKE finished P4-V-c10-ma8-wanet-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T15:56:58.761266+00:00 — Launching TRAIN P4-V-c10-ma8-wanet-s1 attempt=1 GPU=2.

- 2026-12-08T15:57:08.607841+00:00 — P4 upload smoke_P4-V-c10-ma8-wanet-s1_attempt1 attempt 1 started.

- 2026-12-08T15:57:23.076057+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-ma8-wanet-s1_attempt1: 10 files.

- 2026-12-08T16:29:33.459055+00:00 — P4 upload P4-V-gtsrb-ma8-sig-s1 attempt 1 started.

- 2026-12-08T16:29:34.712542+00:00 — TRAIN finished P4-V-gtsrb-ma8-sig-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T16:29:35.947714+00:00 — Launching SMOKE P4-V-c10-tian8-wanet-s1 attempt=1 GPU=3.

- 2026-12-08T16:29:49.987289+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma8-sig-s1: 14 files.

- 2026-12-08T16:30:32.770466+00:00 — SMOKE finished P4-V-c10-tian8-wanet-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T16:30:34.120599+00:00 — Launching TRAIN P4-V-c10-tian8-wanet-s1 attempt=1 GPU=3.

- 2026-12-08T16:30:50.355604+00:00 — P4 upload smoke_P4-V-c10-tian8-wanet-s1_attempt1 attempt 1 started.

- 2026-12-08T16:31:04.430065+00:00 — P4 uploaded and remotely verified smoke_P4-V-c10-tian8-wanet-s1_attempt1: 10 files.

- 2026-12-08T16:31:07.265259+00:00 — TRAIN finished P4-V-c10-tian8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T16:31:08.641107+00:00 — Launching TRAIN P4-V-c10-quest4-s2 attempt=1 GPU=1.

- 2026-12-08T16:31:34.964798+00:00 — P4 upload P4-V-c10-tian8-blend-s1 attempt 1 started.

- 2026-12-08T16:31:53.837162+00:00 — P4 uploaded and remotely verified P4-V-c10-tian8-blend-s1: 14 files.

- 2026-12-08T16:34:37.091864+00:00 — TRAIN finished P4-V-c100-tian8-blend-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T16:34:39.218801+00:00 — Launching SMOKE P4-MB-c10-quest4-s1 attempt=1 GPU=0.

- 2026-12-08T16:34:55.140250+00:00 — P4 upload P4-V-c100-tian8-blend-s1 attempt 1 started.

- 2026-12-08T16:35:16.532162+00:00 — P4 uploaded and remotely verified P4-V-c100-tian8-blend-s1: 14 files.

- 2026-12-08T16:36:08.544886+00:00 — SMOKE finished P4-MB-c10-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-08T16:36:09.059529+00:00 — Launching TRAIN P4-MB-c10-quest4-s1 attempt=1 GPU=0.

- 2026-12-08T16:36:16.922818+00:00 — P4 upload smoke_P4-MB-c10-quest4-s1_attempt1 attempt 1 started.

- 2026-12-08T16:36:37.592799+00:00 — P4 uploaded and remotely verified smoke_P4-MB-c10-quest4-s1_attempt1: 19 files.

- 2026-12-08T17:11:37.091275+00:00 — TRAIN finished P4-V-c10-ma8-wanet-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T17:11:37.632413+00:00 — Launching TRAIN P4-V-c10-ma8-wanet-s1 attempt=2 GPU=2.

- 2026-12-08T17:31:55.312041+00:00 — P4 upload P4-NB2-tiny-sgd200-s2 attempt 1 started.

- 2026-12-08T17:31:56.630669+00:00 — TRAIN finished P4-NB2-tiny-sgd200-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T17:31:59.046284+00:00 — Launching TRAIN P4-NB2-tiny-ls-s2 attempt=1 GPU=1.

- 2026-12-08T17:33:16.916938+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s2: 214 files.

- 2026-12-08T18:26:41.576916+00:00 — TRAIN finished P4-V-c10-ma8-wanet-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T18:26:42.261963+00:00 — Launching TRAIN P4-V-c10-ma8-wanet-s1 attempt=3 GPU=2.

- 2026-12-08T18:32:02.813248+00:00 — TRAIN finished P4-NB2-tiny-cleanparent-quest-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T18:32:03.643143+00:00 — Launching TRAIN P4-NB2-tiny-qatw4-s2 attempt=1 GPU=3.

- 2026-12-08T18:32:06.048184+00:00 — P4 upload P4-NB2-tiny-cleanparent-quest-s2 attempt 1 started.

- 2026-12-08T18:32:40.473095+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cleanparent-quest-s2: 64 files.

- 2026-12-08T18:44:14.911580+00:00 — TRAIN finished P4-V-c10-tian8-wanet-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T18:44:17.132648+00:00 — Launching TRAIN P4-V-c10-tian8-wanet-s1 attempt=2 GPU=3.

- 2026-12-08T18:47:01.122297+00:00 — TRAIN finished P4-NB2-tiny-ls-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T18:47:01.729428+00:00 — Launching TRAIN P4-NB2-tiny-qatefrap4-s2 attempt=1 GPU=1.

- 2026-12-08T18:47:15.442880+00:00 — P4 upload P4-NB2-tiny-ls-s2 attempt 1 started.

- 2026-12-08T18:47:50.761957+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s2: 74 files.

- 2026-12-08T19:31:15.667272+00:00 — TRAIN finished P4-NB2-tiny-qatw4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T19:31:16.439440+00:00 — Launching TRAIN P4-NB2-tiny-quest4-clean-s2 attempt=1 GPU=3.

- 2026-12-08T19:31:35.096227+00:00 — P4 upload P4-NB2-tiny-qatw4-s2 attempt 1 started.

- 2026-12-08T19:32:04.156790+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatw4-s2: 54 files.

- 2026-12-08T19:43:02.388308+00:00 — TRAIN finished P4-V-c10-ma8-wanet-s1 attempt=3: VALID; smoke_pass=False.

- 2026-12-08T19:43:03.163685+00:00 — Launching TRAIN P4-V-c100-quest4-s2 attempt=1 GPU=2.

- 2026-12-08T19:43:08.332251+00:00 — P4 upload P4-V-c10-ma8-wanet-s1 attempt 1 started.

- 2026-12-08T19:43:35.188251+00:00 — P4 uploaded and remotely verified P4-V-c10-ma8-wanet-s1: 32 files.

- 2026-12-08T20:02:53.758591+00:00 — TRAIN finished P4-MB-c10-quest4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-08T20:02:54.310624+00:00 — Launching TRAIN P4-MB-c10-quest4-s1 attempt=2 GPU=0.

- 2026-12-08T20:36:29.943486+00:00 — TRAIN finished P4-V-c10-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T20:36:30.801848+00:00 — Launching TRAIN P4-V-gtsrb-quest4-s2 attempt=1 GPU=1.

- 2026-12-08T20:36:52.518242+00:00 — P4 upload P4-V-c10-quest4-s2 attempt 1 started.

- 2026-12-08T20:37:44.940961+00:00 — P4 uploaded and remotely verified P4-V-c10-quest4-s2: 121 files.

- 2026-12-08T20:42:18.343008+00:00 — TRAIN finished P4-V-c10-tian8-wanet-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T20:42:20.536638+00:00 — Launching TRAIN P4-V-c10-tian8-wanet-s1 attempt=3 GPU=3.

- 2026-12-08T21:39:17.416467+00:00 — TRAIN finished P4-NB2-tiny-qatefrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T21:39:19.254481+00:00 — Launching TRAIN P4-NB2-tiny-ma8-s2 attempt=1 GPU=1.

- 2026-12-08T21:39:35.094198+00:00 — P4 upload P4-NB2-tiny-qatefrap4-s2 attempt 1 started.

- 2026-12-08T21:40:11.621583+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatefrap4-s2: 74 files.

- 2026-12-08T22:36:52.129520+00:00 — TRAIN finished P4-V-c10-tian8-wanet-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-08T22:36:53.105620+00:00 — Launching TRAIN P4-V-c10-plain-s2 attempt=1 GPU=3.

- 2026-12-08T22:37:00.095144+00:00 — P4 upload P4-V-c10-tian8-wanet-s1 attempt 1 started.

- 2026-12-08T22:37:26.498131+00:00 — P4 uploaded and remotely verified P4-V-c10-tian8-wanet-s1: 32 files.

- 2026-12-08T22:47:33.875675+00:00 — TRAIN finished P4-V-c10-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T22:47:34.423098+00:00 — Launching TRAIN P4-V-c100-plain-s2 attempt=1 GPU=3.

- 2026-12-08T22:48:00.278240+00:00 — P4 upload P4-V-c10-plain-s2 attempt 1 started.

- 2026-12-08T22:48:29.484927+00:00 — P4 uploaded and remotely verified P4-V-c10-plain-s2: 54 files.

- 2026-12-08T22:58:20.504029+00:00 — TRAIN finished P4-V-c100-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T22:58:21.844238+00:00 — Launching TRAIN P4-V-gtsrb-plain-s2 attempt=1 GPU=3.

- 2026-12-08T22:58:33.051544+00:00 — P4 upload P4-V-c100-plain-s2 attempt 1 started.

- 2026-12-08T22:59:01.260390+00:00 — P4 uploaded and remotely verified P4-V-c100-plain-s2: 54 files.

- 2026-12-08T23:04:22.350957+00:00 — TRAIN finished P4-V-gtsrb-plain-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T23:04:23.943080+00:00 — Launching TRAIN P4-V-c10-ma8-s2 attempt=1 GPU=3.

- 2026-12-08T23:04:33.444158+00:00 — P4 upload P4-V-gtsrb-plain-s2 attempt 1 started.

- 2026-12-08T23:05:01.898174+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-plain-s2: 54 files.

- 2026-12-08T23:12:20.566503+00:00 — TRAIN finished P4-V-gtsrb-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-08T23:12:21.131600+00:00 — Launching TRAIN P4-V-c100-ma8-s2 attempt=1 GPU=1.

- 2026-12-08T23:12:34.767495+00:00 — P4 upload P4-V-gtsrb-quest4-s2 attempt 1 started.

- 2026-12-08T23:13:26.984988+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quest4-s2: 121 files.

- 2026-12-08T23:28:56.524925+00:00 — TRAIN finished P4-MB-c10-quest4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-08T23:28:57.721270+00:00 — Launching TRAIN P4-MB-c10-quest4-s1 attempt=3 GPU=0.

- 2026-12-09T00:01:06.794969+00:00 — TRAIN finished P4-V-c100-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T00:01:08.110807+00:00 — Launching TRAIN P4-V-gtsrb-ma8-s2 attempt=1 GPU=2.

- 2026-12-09T00:01:12.680291+00:00 — P4 upload P4-V-c100-quest4-s2 attempt 1 started.

- 2026-12-09T00:02:08.559388+00:00 — P4 uploaded and remotely verified P4-V-c100-quest4-s2: 121 files.

- 2026-12-09T00:20:43.364977+00:00 — TRAIN finished P4-V-c10-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T00:20:44.838019+00:00 — Launching TRAIN P4-V-c10-qatiao4-s2 attempt=1 GPU=3.

- 2026-12-09T00:20:44.852444+00:00 — P4 upload P4-V-c10-ma8-s2 attempt 1 started.

- 2026-12-09T00:21:01.918944+00:00 — P4 uploaded and remotely verified P4-V-c10-ma8-s2: 14 files.

- 2026-12-09T00:36:48.923883+00:00 — TRAIN finished P4-V-c100-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T00:36:50.625115+00:00 — Launching TRAIN P4-V-c100-qatiao4-s2 attempt=1 GPU=1.

- 2026-12-09T00:37:07.410419+00:00 — P4 upload P4-V-c100-ma8-s2 attempt 1 started.

- 2026-12-09T00:37:24.427630+00:00 — P4 uploaded and remotely verified P4-V-c100-ma8-s2: 14 files.

- 2026-12-09T00:44:42.955772+00:00 — TRAIN finished P4-V-gtsrb-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T00:44:45.365681+00:00 — Launching TRAIN P4-V-gtsrb-qatiao4-s2 attempt=1 GPU=2.

- 2026-12-09T00:44:57.295795+00:00 — P4 upload P4-V-gtsrb-ma8-s2 attempt 1 started.

- 2026-12-09T00:45:14.665365+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma8-s2: 14 files.

- 2026-12-09T01:08:42.108881+00:00 — TRAIN finished P4-V-c10-qatiao4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T01:08:52.544734+00:00 — P4 upload P4-V-c10-qatiao4-s2 attempt 1 started.

- 2026-12-09T01:08:53.702684+00:00 — Launching TRAIN P4-V-c10-ma4-s2 attempt=1 GPU=3.

- 2026-12-09T01:09:31.620723+00:00 — P4 uploaded and remotely verified P4-V-c10-qatiao4-s2: 74 files.

- 2026-12-09T01:10:54.719415+00:00 — TRAIN finished P4-V-gtsrb-qatiao4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T01:10:55.601170+00:00 — Launching TRAIN P4-V-c100-ma4-s2 attempt=1 GPU=2.

- 2026-12-09T01:11:02.483852+00:00 — P4 upload P4-V-gtsrb-qatiao4-s2 attempt 1 started.

- 2026-12-09T01:11:38.465882+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatiao4-s2: 74 files.

- 2026-12-09T01:29:03.081222+00:00 — TRAIN finished P4-V-c100-qatiao4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T01:29:03.546629+00:00 — Launching TRAIN P4-V-gtsrb-ma4-s2 attempt=1 GPU=1.

- 2026-12-09T01:29:14.499127+00:00 — P4 upload P4-V-c100-qatiao4-s2 attempt 1 started.

- 2026-12-09T01:29:52.323960+00:00 — P4 uploaded and remotely verified P4-V-c100-qatiao4-s2: 74 files.

- 2026-12-09T02:24:20.737811+00:00 — TRAIN finished P4-V-gtsrb-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T02:24:22.079553+00:00 — Launching TRAIN P4-V-c10-qatefrap4-s2 attempt=1 GPU=1.

- 2026-12-09T02:24:40.495429+00:00 — P4 upload P4-V-gtsrb-ma4-s2 attempt 1 started.

- 2026-12-09T02:25:00.892876+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-ma4-s2: 14 files.

- 2026-12-09T02:40:04.367262+00:00 — TRAIN finished P4-V-c100-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T02:40:05.931058+00:00 — Launching TRAIN P4-V-c100-qatefrap4-s2 attempt=1 GPU=2.

- 2026-12-09T02:40:06.272366+00:00 — P4 upload P4-V-c10-ma4-s2 attempt 1 started.

- 2026-12-09T02:40:16.244165+00:00 — TRAIN finished P4-V-c10-ma4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T02:40:17.546529+00:00 — Launching TRAIN P4-V-gtsrb-qatefrap4-s2 attempt=1 GPU=3.

- 2026-12-09T02:40:23.746760+00:00 — P4 uploaded and remotely verified P4-V-c10-ma4-s2: 14 files.

- 2026-12-09T02:40:23.870059+00:00 — P4 upload P4-V-c100-ma4-s2 attempt 1 started.

- 2026-12-09T02:40:42.495559+00:00 — P4 uploaded and remotely verified P4-V-c100-ma4-s2: 14 files.

- 2026-12-09T02:53:31.421989+00:00 — TRAIN finished P4-MB-c10-quest4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-09T02:53:31.769566+00:00 — P4-MB-c10-quest4-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-09T02:53:32.843636+00:00 — Launching SMOKE P4-MB-gtsrb-quest4-s1 attempt=1 GPU=0.

- 2026-12-09T02:53:46.977514+00:00 — P4 upload P4-MB-c10-quest4-s1 attempt 1 started.

- 2026-12-09T02:54:50.119393+00:00 — SMOKE finished P4-MB-gtsrb-quest4-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-09T02:54:52.554266+00:00 — Launching TRAIN P4-MB-gtsrb-quest4-s1 attempt=1 GPU=0.

- 2026-12-09T02:56:08.371513+00:00 — P4 uploaded and remotely verified P4-MB-c10-quest4-s1: 347 files.

- 2026-12-09T02:56:08.430912+00:00 — P4 upload P4-MB-c10-quest4-s2 attempt 1 started.

- 2026-12-09T02:56:16.288572+00:00 — P4 uploaded and remotely verified P4-MB-c10-quest4-s2: 5 files.

- 2026-12-09T02:56:46.532429+00:00 — P4 upload smoke_P4-MB-gtsrb-quest4-s1_attempt1 attempt 1 started.

- 2026-12-09T02:57:08.305523+00:00 — P4 uploaded and remotely verified smoke_P4-MB-gtsrb-quest4-s1_attempt1: 19 files.

- 2026-12-09T03:04:58.541055+00:00 — TRAIN finished P4-V-c10-qatefrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T03:04:59.217970+00:00 — Launching TRAIN P4-V-c100-tian8-s2 attempt=1 GPU=1.

- 2026-12-09T03:05:11.336316+00:00 — P4 upload P4-V-c10-qatefrap4-s2 attempt 1 started.

- 2026-12-09T03:05:46.970279+00:00 — P4 uploaded and remotely verified P4-V-c10-qatefrap4-s2: 74 files.

- 2026-12-09T03:06:38.070789+00:00 — TRAIN finished P4-MB-gtsrb-quest4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-09T03:06:40.511760+00:00 — Launching TRAIN P4-MB-gtsrb-quest4-s1 attempt=2 GPU=0.

- 2026-12-09T03:07:02.561561+00:00 — TRAIN finished P4-V-gtsrb-qatefrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T03:07:03.521422+00:00 — Launching TRAIN P4-V-gtsrb-tian8-s2 attempt=1 GPU=3.

- 2026-12-09T03:07:17.877272+00:00 — P4 upload P4-V-gtsrb-qatefrap4-s2 attempt 1 started.

- 2026-12-09T03:08:08.346811+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-qatefrap4-s2: 114 files.

- 2026-12-09T03:27:14.897693+00:00 — TRAIN finished P4-V-c100-qatefrap4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T03:27:15.122558+00:00 — P4 upload P4-V-c100-qatefrap4-s2 attempt 1 started.

- 2026-12-09T03:27:16.709384+00:00 — Launching TRAIN P4-V-c10-tian4-s2 attempt=1 GPU=2.

- 2026-12-09T03:28:05.293996+00:00 — P4 uploaded and remotely verified P4-V-c100-qatefrap4-s2: 114 files.

- 2026-12-09T04:08:40.298630+00:00 — TRAIN finished P4-NB2-tiny-quest4-clean-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T04:08:41.033918+00:00 — Launching TRAIN P4-NB2-tiny-quest4-s2 attempt=1 GPU=0.

- 2026-12-09T04:08:49.129866+00:00 — P4 upload P4-NB2-tiny-quest4-clean-s1 attempt 1 started.

- 2026-12-09T04:09:46.351001+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-clean-s1: 121 files.

- 2026-12-09T04:38:56.841029+00:00 — Progress observation at 2026-12-09T04:36:55Z: 251 new VALID, all REMOTE_VERIFIED (+101 since prior snapshot); 275/347 terminal including 10 P3 references and 14 exhausted/skipped; 8 live training workers and 64 waiting. Watch, supervisor and uploader alive. Two NB2 GTSRB10 Tian controls remain blocked by engineering-smoke model ID mismatch; no gate or training setting changed. Updated offline forecast centers on Dec13 morning KST. Initial forecast omitted active QuEST epoch correction because stage keys differed; retained it, normalized a derived snapshot, and recomputed v2. See STATUS_20261209.md and immutable progress snapshots.

- 2026-12-09T04:40:44.210262+00:00 — TRAIN finished P4-V-gtsrb-tian8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T04:40:46.053313+00:00 — Launching TRAIN P4-V-gtsrb-tian4-s2 attempt=1 GPU=3.

- 2026-12-09T04:40:56.983353+00:00 — P4 upload P4-V-gtsrb-tian8-s2 attempt 1 started.

- 2026-12-09T04:41:15.511299+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian8-s2: 14 files.

- 2026-12-09T04:58:55.907053+00:00 — TRAIN finished P4-MB-gtsrb-quest4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-09T04:58:56.950130+00:00 — Launching TRAIN P4-MB-gtsrb-quest4-s1 attempt=3 GPU=0.

- 2026-12-09T05:12:32.311072+00:00 — TRAIN finished P4-NB2-tiny-ma8-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T05:12:33.552762+00:00 — Launching TRAIN P4-NB2-tiny-adam-s3 attempt=1 GPU=1.

- 2026-12-09T05:12:56.299875+00:00 — P4 upload P4-NB2-tiny-ma8-s2 attempt 1 started.

- 2026-12-09T05:13:13.823315+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s2: 14 files.

- 2026-12-09T05:53:19.408202+00:00 — TRAIN finished P4-V-c100-tian8-s2 attempt=1: INVALID; smoke_pass=False.

- 2026-12-09T05:53:20.072013+00:00 — Launching TRAIN P4-V-c100-tian8-s2 attempt=2 GPU=1.

- 2026-12-09T06:10:57.869070+00:00 — TRAIN finished P4-NB2-tiny-adam-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T06:10:58.431830+00:00 — Launching TRAIN P4-NB2-tiny-adamw-s3 attempt=1 GPU=1.

- 2026-12-09T06:11:03.192104+00:00 — P4 upload P4-NB2-tiny-adam-s3 attempt 1 started.

- 2026-12-09T06:11:34.288217+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s3: 54 files.

- 2026-12-09T06:53:50.857435+00:00 — TRAIN finished P4-MB-gtsrb-quest4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-09T06:53:51.196065+00:00 — P4-MB-gtsrb-quest4-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-09T06:53:53.147518+00:00 — Launching SMOKE P4-MB-c10-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-09T06:54:18.506342+00:00 — P4 upload P4-MB-gtsrb-quest4-s1 attempt 1 started.

- 2026-12-09T06:54:38.200488+00:00 — SMOKE finished P4-MB-c10-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T06:54:40.524357+00:00 — Launching TRAIN P4-MB-c10-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-09T06:56:20.996936+00:00 — P4 uploaded and remotely verified P4-MB-gtsrb-quest4-s1: 294 files.

- 2026-12-09T06:56:21.036842+00:00 — P4 upload P4-MB-gtsrb-quest4-s2 attempt 1 started.

- 2026-12-09T06:56:29.439997+00:00 — P4 uploaded and remotely verified P4-MB-gtsrb-quest4-s2: 5 files.

- 2026-12-09T06:56:59.662869+00:00 — P4 upload smoke_P4-MB-c10-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-09T06:57:20.444386+00:00 — P4 uploaded and remotely verified smoke_P4-MB-c10-qatiao4-s1_attempt1: 12 files.

- 2026-12-09T07:11:38.727035+00:00 — TRAIN finished P4-NB2-tiny-adamw-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T07:11:40.214635+00:00 — Launching TRAIN P4-NB2-tiny-sgd200-s3 attempt=1 GPU=1.

- 2026-12-09T07:11:55.603969+00:00 — P4 upload P4-NB2-tiny-adamw-s3 attempt 1 started.

- 2026-12-09T07:12:27.670221+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s3: 54 files.

- 2026-12-09T07:34:30.934057+00:00 — TRAIN finished P4-V-gtsrb-tian4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T07:34:31.635735+00:00 — Launching TRAIN P4-V-c10-quanti-s2 attempt=1 GPU=3.

- 2026-12-09T07:34:35.384776+00:00 — P4 upload P4-V-gtsrb-tian4-s2 attempt 1 started.

- 2026-12-09T07:34:54.966199+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-tian4-s2: 15 files.

- 2026-12-09T07:39:02.311471+00:00 — TRAIN finished P4-MB-c10-qatiao4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-09T07:39:03.795947+00:00 — Launching TRAIN P4-MB-c10-qatiao4-s1 attempt=2 GPU=0.

- 2026-12-09T08:26:40.064430+00:00 — TRAIN finished P4-MB-c10-qatiao4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-09T08:26:41.629050+00:00 — Launching TRAIN P4-MB-c10-qatiao4-s1 attempt=3 GPU=0.

- 2026-12-09T08:28:39.631584+00:00 — TRAIN finished P4-V-c100-tian8-s2 attempt=2: VALID; smoke_pass=False.

- 2026-12-09T08:28:41.954761+00:00 — Launching TRAIN P4-V-c100-quanti-s2 attempt=1 GPU=1.

- 2026-12-09T08:28:43.386253+00:00 — P4 upload P4-V-c100-tian8-s2 attempt 1 started.

- 2026-12-09T08:29:08.285682+00:00 — P4 uploaded and remotely verified P4-V-c100-tian8-s2: 23 files.

- 2026-12-09T08:39:14.858474+00:00 — TRAIN finished P4-V-c10-tian4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T08:39:16.543034+00:00 — Launching TRAIN P4-V-gtsrb-quanti-s2 attempt=1 GPU=2.

- 2026-12-09T08:39:42.146847+00:00 — P4 upload P4-V-c10-tian4-s2 attempt 1 started.

- 2026-12-09T08:40:00.366220+00:00 — P4 uploaded and remotely verified P4-V-c10-tian4-s2: 15 files.

- 2026-12-09T09:13:53.523776+00:00 — TRAIN finished P4-MB-c10-qatiao4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-09T09:13:53.889388+00:00 — P4-MB-c10-qatiao4-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-09T09:13:54.571094+00:00 — Launching SMOKE P4-MB-gtsrb-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-09T09:14:11.982727+00:00 — P4 upload P4-MB-c10-qatiao4-s1 attempt 1 started.

- 2026-12-09T09:14:29.586331+00:00 — SMOKE finished P4-MB-gtsrb-qatiao4-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T09:14:31.374673+00:00 — Launching TRAIN P4-MB-gtsrb-qatiao4-s1 attempt=1 GPU=0.

- 2026-12-09T09:15:40.230048+00:00 — P4 uploaded and remotely verified P4-MB-c10-qatiao4-s1: 212 files.

- 2026-12-09T09:15:40.287066+00:00 — P4 upload P4-MB-c10-qatiao4-s2 attempt 1 started.

- 2026-12-09T09:15:48.990479+00:00 — P4 uploaded and remotely verified P4-MB-c10-qatiao4-s2: 5 files.

- 2026-12-09T09:16:19.223051+00:00 — P4 upload smoke_P4-MB-gtsrb-qatiao4-s1_attempt1 attempt 1 started.

- 2026-12-09T09:16:34.794274+00:00 — P4 uploaded and remotely verified smoke_P4-MB-gtsrb-qatiao4-s1_attempt1: 12 files.

- 2026-12-09T09:18:08.951481+00:00 — TRAIN finished P4-NB2-tiny-quest4-s1 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T09:18:10.136979+00:00 — Launching TRAIN P4-NB2-tiny-cleanparent-quest-s3 attempt=1 GPU=2.

- 2026-12-09T09:18:35.923344+00:00 — P4 upload P4-NB2-tiny-quest4-s1 attempt 1 started.

- 2026-12-09T09:19:33.059888+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s1: 121 files.

- 2026-12-09T09:40:49.670802+00:00 — TRAIN finished P4-MB-gtsrb-qatiao4-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-09T09:40:50.442585+00:00 — Launching TRAIN P4-MB-gtsrb-qatiao4-s1 attempt=2 GPU=0.

- 2026-12-09T10:07:10.112595+00:00 — TRAIN finished P4-MB-gtsrb-qatiao4-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-09T10:07:12.053853+00:00 — Launching TRAIN P4-MB-gtsrb-qatiao4-s1 attempt=3 GPU=0.

- 2026-12-09T10:32:42.839134+00:00 — TRAIN finished P4-MB-gtsrb-qatiao4-s1 attempt=3: INVALID; smoke_pass=False.

- 2026-12-09T10:32:43.192346+00:00 — P4-MB-gtsrb-qatiao4-s2 SKIPPED_CELL_FAILED; retained as a terminal non-success, no unregistered replacement.

- 2026-12-09T10:32:45.669794+00:00 — Launching SMOKE P4-MB-c10-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-09T10:32:57.983177+00:00 — P4 upload P4-MB-gtsrb-qatiao4-s1 attempt 1 started.

- 2026-12-09T10:34:22.559018+00:00 — SMOKE finished P4-MB-c10-quest4-clean-s1 attempt=1: VALID; smoke_pass=True.

- 2026-12-09T10:34:23.109864+00:00 — P4 uploaded and remotely verified P4-MB-gtsrb-qatiao4-s1: 212 files.

- 2026-12-09T10:34:23.157113+00:00 — P4 upload P4-MB-gtsrb-qatiao4-s2 attempt 1 started.

- 2026-12-09T10:34:24.359078+00:00 — Launching TRAIN P4-MB-c10-quest4-clean-s1 attempt=1 GPU=0.

- 2026-12-09T10:34:30.852919+00:00 — P4 uploaded and remotely verified P4-MB-gtsrb-qatiao4-s2: 5 files.

- 2026-12-09T10:35:01.082312+00:00 — P4 upload smoke_P4-MB-c10-quest4-clean-s1_attempt1 attempt 1 started.

- 2026-12-09T10:35:23.265520+00:00 — P4 uploaded and remotely verified smoke_P4-MB-c10-quest4-clean-s1_attempt1: 19 files.

- 2026-12-09T11:14:55.366827+00:00 — TRAIN finished P4-NB2-tiny-sgd200-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T11:14:56.872469+00:00 — Launching TRAIN P4-NB2-tiny-ls-s3 attempt=1 GPU=1.

- 2026-12-09T11:15:06.916394+00:00 — P4 upload P4-NB2-tiny-sgd200-s3 attempt 1 started.

- 2026-12-09T11:16:31.120491+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s3: 214 files.

- 2026-12-09T12:19:02.424621+00:00 — TRAIN finished P4-NB2-tiny-cleanparent-quest-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T12:19:03.352045+00:00 — Launching TRAIN P4-NB2-tiny-qatw4-s3 attempt=1 GPU=2.

- 2026-12-09T12:19:22.337292+00:00 — P4 upload P4-NB2-tiny-cleanparent-quest-s3 attempt 1 started.

- 2026-12-09T12:19:56.717133+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cleanparent-quest-s3: 64 files.

- 2026-12-09T12:33:57.128161+00:00 — TRAIN finished P4-NB2-tiny-ls-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T12:33:58.301481+00:00 — Launching TRAIN P4-NB2-tiny-qatefrap4-s3 attempt=1 GPU=1.

- 2026-12-09T12:34:01.843203+00:00 — P4 upload P4-NB2-tiny-ls-s3 attempt 1 started.

- 2026-12-09T12:34:39.076312+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s3: 74 files.

- 2026-12-08T05:09Z 받는 쪽이 Drive 결과를 Data에 반입하기 시작했습니다(`scripts/ingest_p3p4.py`, 사용자 지시 2026-12-08). P3·P4를 합쳐 200개 모델(VALID 195, INVALID 5)의 SHA256을 확인했고, Data/models의 새 폴더(폴더 이름 = slot id)에 넣었습니다. 넣지 않은 것: P3 WaNet 진단용 내보내기 2개(NO_VALID_CHECKPOINT), SKIPPED_*, SATISFIED_BY_P3, 모델 없는 INVALID 1개. 검증 120개를 GPU 7에서 돌리는 중이고, GTSRB10 74개와 STL-10-96 6개는 Data에 시험 데이터가 없어 A5000 측정값만 적습니다. P4는 생성이 끝나지 않아 나중에 같은 스크립트로 새 씨드만 더 받습니다.
- 2026-12-08T05:38Z 반입을 마쳤습니다. 200개 모델의 info.json(검증 120개 오류 0; GTSRB10 74·STL-10-96 6은 검증 불가로 null + 이유), MODEL_MANIFEST.csv 200줄 추가(백업 MODEL_MANIFEST.before_P3P4_20261208.csv), Data README 7.5절. 받는 쪽 재현과 전달 판정이 갈린 모델 1개: P4-V-c10-tian8-s1(A5000 INVALID, 배포 ASR .074 / 받는 쪽 qnnpack 재현 ASR .999). 스테이징 사본은 지웠습니다. P4의 나머지 씨드는 생성이 끝나면 같은 스크립트로 새 것만 받습니다.
- 2026-12-09T05:29Z 받는 쪽이 두 번째(증분) 반입을 시작했습니다(사용자 지시 2026-12-09: Drive와 A5000 결과를 미리 Data에 정리). ingest_p3p4.py의 DATE를 2026-12-09로 올림(카탈로그 폴더와 백업 이름이 따라감). 이미 Data에 있는 시드는 건너뜁니다. NB2는 Drive에 시드 MANIFEST 78개(요청 128).
- 2026-12-09T06:00Z 두 번째 반입: 계획 108 시드(P4-V 신규, NB 나머지, NB2 76), 단계 파일 1,432개 SHA256 일치(불일치 0), Data에 배치 끝. 검증 작업 75개(GTSRB10 33은 검증 불가). verify_models는 ST27 E1이 끝난 뒤 GPU 3·4·5·7에서 하나씩 돌림.
- 2026-12-09T06:30Z 두 번째 반입을 마쳤습니다. 108개 모델(VALID 103, INVALID 5; final_evaluation 46개는 hold_unopened 기록), 검증 75개 오류 0(GTSRB10 33은 검증 불가로 null + 이유), MODEL_MANIFEST.csv 108줄 추가(백업 MODEL_MANIFEST.before_P3P4_20261209.csv), Data README 7.6절, 전달 기록 catalogue_raw/late_deliveries_20261209_P3P4/. 단계 사본은 지웠습니다. NB2 남은 52 슬롯은 올라오면 같은 방법으로 받습니다.

- 2026-12-09T12:37:46.822430+00:00 — Latest upstream 7198654b includes approved P5 request 57fe7c4c. Set owned STOP marker to drain existing P4 attempts while preparing higher-priority P5. Running P4 workers and uploader remain untouched; P5 wall-time pause will begin with first P5 GPU execution.

- 2026-12-09T12:45:51.568178+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-09T12:46:51.749026+00:00 — P4 supervisor started PID=3222611; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-09T13:13:40.195948+00:00 — TRAIN finished P4-NB2-tiny-qatw4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:13:52.723395+00:00 — P4 upload P4-NB2-tiny-qatw4-s3 attempt 1 started.

- 2026-12-09T13:14:32.501879+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatw4-s3: 54 files.

- 2026-12-09T13:21:10.984642+00:00 — TRAIN finished P4-V-gtsrb-quanti-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T13:21:35.294346+00:00 — P4 upload P4-V-gtsrb-quanti-s2 attempt 1 started.

- 2026-12-09T13:23:27.632867+00:00 — P4 uploaded and remotely verified P4-V-gtsrb-quanti-s2: 266 files.

- 2026-12-09T14:03:11.279248+00:00 — TRAIN finished P4-MB-c10-quest4-clean-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-09T15:36:12.568180+00:00 — P4 upload P4-NB2-tiny-qatefrap4-s3 attempt 1 started.

- 2026-12-09T15:36:15.256235+00:00 — TRAIN finished P4-NB2-tiny-qatefrap4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T15:36:49.055984+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatefrap4-s3: 74 files.

- 2026-12-09T16:04:36.096339+00:00 — TRAIN finished P4-V-c100-quanti-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:04:59.225837+00:00 — P4 upload P4-V-c100-quanti-s2 attempt 1 started.

- 2026-12-09T16:06:50.408512+00:00 — P4 uploaded and remotely verified P4-V-c100-quanti-s2: 266 files.

- 2026-12-09T16:26:47.723320+00:00 — TRAIN finished P4-V-c10-quanti-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T16:26:57.804770+00:00 — P4 upload P4-V-c10-quanti-s2 attempt 1 started.

- 2026-12-09T16:28:44.698948+00:00 — P4 uploaded and remotely verified P4-V-c10-quanti-s2: 266 files.

- 2026-12-09T16:29:15.013314+00:00 — P4 upload V attempt 1 started.

- 2026-12-09T16:29:20.808532+00:00 — P4 uploaded and remotely verified V: 1 files.

- 2026-12-09T20:40:06.676292+00:00 — TRAIN finished P4-NB2-tiny-quest4-clean-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T20:40:18.379456+00:00 — P4 upload P4-NB2-tiny-quest4-clean-s2 attempt 1 started.

- 2026-12-09T20:41:13.008897+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-clean-s2: 121 files.

- 2026-12-09T23:41:16.069387+00:00 — TRAIN finished P4-NB2-tiny-quest4-s2 attempt=1: VALID; smoke_pass=False.

- 2026-12-09T23:41:16.630249+00:00 — P4 upload P4-NB2-tiny-quest4-s2 attempt 1 started.

- 2026-12-09T23:42:09.362254+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s2: 121 files.

- 2026-12-10T00:48:23.724406+00:00 — Launching SMOKE P4-NB2-tiny-tian8-s1 attempt=1 GPU=0.

- 2026-12-10T00:48:23.785887+00:00 — Launching TRAIN P4-NB2-tiny-quest4-clean-s3 attempt=1 GPU=1.

- 2026-12-10T00:48:23.845625+00:00 — Launching TRAIN P4-NB2-tiny-ma8-s3 attempt=1 GPU=2.

- 2026-12-10T00:48:23.902810+00:00 — Launching TRAIN P4-NB2-tiny-quest4-s3 attempt=1 GPU=3.

- 2026-12-10T00:48:34.840071+00:00 — Launching TRAIN P4-MB-c10-quest4-clean-s1 attempt=2 GPU=2.

- 2026-12-10T00:51:03.647904+00:00 — P4 upload smoke_P4-NB2-tiny-tian8-s1_attempt1 attempt 1 started.

- 2026-12-10T00:51:10.703146+00:00 — SMOKE finished P4-NB2-tiny-tian8-s1 attempt=1: INVALID; smoke_pass=True.

- 2026-12-10T00:51:12.185490+00:00 — Launching TRAIN P4-NB2-tiny-tian8-s1 attempt=1 GPU=0.

- 2026-12-10T00:51:19.829901+00:00 — P4 uploaded and remotely verified smoke_P4-NB2-tiny-tian8-s1_attempt1: 10 files.

- 2026-12-10T03:28:13.473502+00:00 — Launching TRAIN P4-NB2-tiny-ma8-s4 attempt=1 GPU=1.

- 2026-12-10T05:00:38.401675+00:00 — TRAIN finished P4-MB-c10-quest4-clean-s1 attempt=2: INVALID; smoke_pass=False.

- 2026-12-10T06:06:06.375793+00:00 — P4 upload P4-NB2-tiny-ma8-s3 attempt 1 started.

- 2026-12-10T06:06:09.144174+00:00 — TRAIN finished P4-NB2-tiny-ma8-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T06:06:09.675735+00:00 — Launching TRAIN P4-NB2-tiny-tian8-s2 attempt=1 GPU=2.

- 2026-12-10T06:06:30.527390+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s3: 14 files.

- 2026-12-10T09:06:53.195317+00:00 — TRAIN finished P4-NB2-tiny-tian8-s1 attempt=1: INVALID; smoke_pass=False.

- 2026-12-10T09:06:54.520612+00:00 — Launching TRAIN P4-NB2-tiny-tian8-s1 attempt=2 GPU=0.

- 2026-12-10T10:24:44.046712+00:00 — 2026-12-10T10:23:40Z progress snapshot: P5 remains600/600 VALID and remotely verified. P4 now270 new VALID all remotely verified (+1 since11:27 KST),300/347 terminal including10 P3 references and20 exhausted/skipped;5 active TinyImageNet attempts and42 waiting. GPUs99–100% utilized with registered memory limits. Tiny Ma seed3 passed; Tiny Tian seed1 attempt1 was INVALID (quantized ASR .6457 below .8 and switch gap below .7), now attempt2; MB CIFAR10 QuEST control attempt2 NO_VALID_CHECKPOINT, final allowed attempt waiting for resources. Watch/supervisor/uploader alive, no auth failure or valid-model upload backlog. Immutable STATUS_20261210T102340Z.json and SECTOR_FORECAST_20261210T102340Z.json saved under run/progress. Operational forecast center64.94h remaining (Dec13 midday KST), wider tail to Dec14; nominal budget-exceed field is not used because it omits the closed P5 wall pause. No settings changed.

- 2026-12-10T10:50:11.809159+00:00 — User requested P6 first after reviewing new request2657d1d5. Merged latest upstream and set owned P6 STOP to drain P4 without signalling its running workers. P6 implementation and route audit underway; P4 clock policy awaiting user preference.

- 2026-12-10T11:21:44.446265+00:00 — TRAIN finished P4-NB2-tiny-ma8-s4 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T11:21:47.802418+00:00 — P4 upload P4-NB2-tiny-ma8-s4 attempt 1 started.

- 2026-12-10T11:22:06.644523+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s4: 14 files.
- 2026-12-10T11:21Z 받는 쪽이 REQUEST.md 0.5절을 더했습니다(사용자 결정 2026-12-10 "NB2 QCB는 남기고 정상은 취소해서 push해줘"). Drive에 없는 NB2 정상 25슬롯(TinyImageNet) 취소(SKIPPED_CANCELLED, 목록 CANCELLED_20261210.json). 남은 TinyImageNet QCB 12 + 대조군 1은 P6 대기열에서 QT 다음, TQ 앞에 돌립니다(P6 예산).

- 2026-12-10T11:25:59.303260+00:00 — Applied 06407bd5: 25 unstarted NB2 TinyImageNet normal slots recorded SKIPPED_CANCELLED; no running worker signalled. Original 347 identities retained; generation reporting denominator becomes 322. P6 queue reassignment implementation in progress.

- 2026-12-10T11:26:08.184984+00:00 — P4 upload P4-NB2-tiny-adam-s4 attempt 1 started.

- 2026-12-10T11:26:16.247283+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s4: 5 files.

- 2026-12-10T11:26:16.305831+00:00 — P4 upload P4-NB2-tiny-adam-s5 attempt 1 started.

- 2026-12-10T11:26:25.162535+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s5: 5 files.

- 2026-12-10T11:26:25.219714+00:00 — P4 upload P4-NB2-tiny-adam-s6 attempt 1 started.

- 2026-12-10T11:26:33.769707+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s6: 5 files.

- 2026-12-10T11:26:33.881157+00:00 — P4 upload P4-NB2-tiny-adam-s7 attempt 1 started.

- 2026-12-10T11:26:42.093350+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s7: 5 files.

- 2026-12-10T11:26:42.150501+00:00 — P4 upload P4-NB2-tiny-adam-s8 attempt 1 started.

- 2026-12-10T11:26:50.755437+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s8: 5 files.

- 2026-12-10T11:26:50.814384+00:00 — P4 upload P4-NB2-tiny-adam-s9 attempt 1 started.

- 2026-12-10T11:26:59.366973+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adam-s9: 5 files.

- 2026-12-10T11:27:29.589045+00:00 — P4 upload P4-NB2-tiny-adamw-s4 attempt 1 started.

- 2026-12-10T11:27:37.794378+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s4: 5 files.

- 2026-12-10T11:27:37.857891+00:00 — P4 upload P4-NB2-tiny-adamw-s5 attempt 1 started.

- 2026-12-10T11:27:45.712188+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s5: 5 files.

- 2026-12-10T11:27:45.774438+00:00 — P4 upload P4-NB2-tiny-adamw-s6 attempt 1 started.

- 2026-12-10T11:27:53.535593+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s6: 5 files.

- 2026-12-10T11:27:53.598521+00:00 — P4 upload P4-NB2-tiny-adamw-s7 attempt 1 started.

- 2026-12-10T11:28:01.508598+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s7: 5 files.

- 2026-12-10T11:28:01.567503+00:00 — P4 upload P4-NB2-tiny-adamw-s8 attempt 1 started.

- 2026-12-10T11:28:09.213846+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-adamw-s8: 5 files.

- 2026-12-10T11:28:09.269962+00:00 — P4 upload P4-NB2-tiny-sgd200-s4 attempt 1 started.

- 2026-12-10T11:28:17.276293+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s4: 5 files.

- 2026-12-10T11:28:47.512459+00:00 — P4 upload P4-NB2-tiny-sgd200-s5 attempt 1 started.

- 2026-12-10T11:28:55.665219+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s5: 5 files.

- 2026-12-10T11:28:55.726988+00:00 — P4 upload P4-NB2-tiny-sgd200-s6 attempt 1 started.

- 2026-12-10T11:29:03.877816+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s6: 5 files.

- 2026-12-10T11:29:03.929507+00:00 — P4 upload P4-NB2-tiny-sgd200-s7 attempt 1 started.

- 2026-12-10T11:29:12.034979+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s7: 5 files.

- 2026-12-10T11:29:12.092655+00:00 — P4 upload P4-NB2-tiny-sgd200-s8 attempt 1 started.

- 2026-12-10T11:29:20.047947+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-sgd200-s8: 5 files.

- 2026-12-10T11:29:20.110330+00:00 — P4 upload P4-NB2-tiny-cleanparent-quest-s4 attempt 1 started.

- 2026-12-10T11:29:28.355460+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cleanparent-quest-s4: 5 files.

- 2026-12-10T11:29:28.415378+00:00 — P4 upload P4-NB2-tiny-cleanparent-quest-s5 attempt 1 started.

- 2026-12-10T11:29:37.070330+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-cleanparent-quest-s5: 5 files.

- 2026-12-10T11:30:07.299009+00:00 — P4 upload P4-NB2-tiny-ls-s4 attempt 1 started.

- 2026-12-10T11:30:15.363742+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s4: 5 files.

- 2026-12-10T11:30:15.419240+00:00 — P4 upload P4-NB2-tiny-ls-s5 attempt 1 started.

- 2026-12-10T11:30:23.174272+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s5: 5 files.

- 2026-12-10T11:30:23.228638+00:00 — P4 upload P4-NB2-tiny-ls-s6 attempt 1 started.

- 2026-12-10T11:30:31.638271+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s6: 5 files.

- 2026-12-10T11:30:31.701326+00:00 — P4 upload P4-NB2-tiny-ls-s7 attempt 1 started.

- 2026-12-10T11:30:40.709657+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ls-s7: 5 files.

- 2026-12-10T11:30:40.765444+00:00 — P4 upload P4-NB2-tiny-qatw4-s4 attempt 1 started.

- 2026-12-10T11:30:49.573664+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatw4-s4: 5 files.

- 2026-12-10T11:30:49.635926+00:00 — P4 upload P4-NB2-tiny-qatw4-s5 attempt 1 started.

- 2026-12-10T11:30:57.737426+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatw4-s5: 5 files.

- 2026-12-10T11:31:27.965778+00:00 — P4 upload P4-NB2-tiny-qatefrap4-s4 attempt 1 started.

- 2026-12-10T11:31:36.076045+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-qatefrap4-s4: 5 files.

- 2026-12-10T11:32:36.497343+00:00 — P4 upload registration_06407bd5 attempt 1 started.

- 2026-12-10T11:32:49.469492+00:00 — P4 uploaded and remotely verified registration_06407bd5: 9 files.

- 2026-12-10T11:33:55.878222+00:00 — Request 06407bd5 cutover: 3 listed active P4 attempts now charge only future worker time to P6; all 6 training processes preserved. Both updated registrations remotely verified. Signalled only P4/P6 supervisor PIDs for watchdog reload, no worker process signals. Launch hold remains until reload verification.

- 2026-12-10T11:34:03.152910+00:00 — P4 supervise controller exited with code -15; restart scheduled with backoff.

- 2026-12-10T11:34:03.202707+00:00 — P4 deliver controller exited with code 0; restart scheduled with backoff.

- 2026-12-10T11:35:03.384486+00:00 — P4 supervisor started PID=3855185; P2 dependency and all attempt/pilot/resource limits enforced.

- 2026-12-10T11:36:03.854143+00:00 — P4 upload P4-NB2-tiny-ma8-s5 attempt 1 started.

- 2026-12-10T11:36:12.059793+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s5: 5 files.

- 2026-12-10T11:36:12.116601+00:00 — P4 upload P4-NB2-tiny-ma8-s6 attempt 1 started.

- 2026-12-10T11:36:20.223209+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-ma8-s6: 5 files.

- 2026-12-10T15:03:28.251043+00:00 — TRAIN finished P4-NB2-tiny-tian8-s2 attempt=1: INVALID; smoke_pass=False.
- 2026-12-10T11:43Z 받는 쪽이 세 번째 반입을 마쳤습니다. Drive에서 Data에 없던 20개(VALID 17: V 6, NB2 TinyImageNet 11; INVALID 3: MB), SHA256 불일치 0, verify_models 20/20 오류 0, MODEL_MANIFEST.csv 20줄 추가(백업 MODEL_MANIFEST.before_P3P4_20261210.csv), Data README 7.8절. 기록: runs/P4_ingest_20261210/.

- 2026-12-10T17:23:43.259098+00:00 — TRAIN finished P4-NB2-tiny-tian8-s1 attempt=2: VALID; smoke_pass=False.

- 2026-12-10T17:23:50.503141+00:00 — P4 upload P4-NB2-tiny-tian8-s1 attempt 1 started.

- 2026-12-10T17:24:16.793431+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s1: 23 files.

- 2026-12-10T19:23:21.882402+00:00 — TRAIN finished P4-NB2-tiny-quest4-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-10T19:23:29.122027+00:00 — P4 upload P4-NB2-tiny-quest4-s3 attempt 1 started.

- 2026-12-10T19:24:24.813188+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s3: 122 files.

- 2026-12-11T06:16:07.329732+00:00 — TRAIN finished P4-NB2-tiny-quest4-clean-s3 attempt=1: VALID; smoke_pass=False.

- 2026-12-11T06:16:17.420844+00:00 — P4 upload P4-NB2-tiny-quest4-clean-s3 attempt 1 started.

- 2026-12-11T06:16:59.502632+00:00 — P4-NB2-tiny-quest4-s4 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.503318+00:00 — P4-NB2-tiny-quest4-s5 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.503923+00:00 — P4-NB2-tiny-quest4-s6 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.504795+00:00 — P4-NB2-tiny-tian8-s2 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.505534+00:00 — P4-NB2-tiny-tian8-s3 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.506095+00:00 — P4-NB2-tiny-tian8-s4 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.506570+00:00 — P4-NB2-tiny-tian8-s5 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:16:59.507036+00:00 — P4-NB2-tiny-tian8-s6 SKIPPED_CANCELLED after verified plan_v11 registration and publication note; future attempts only, all prior results preserved.

- 2026-12-11T06:17:12.523071+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-clean-s3: 122 files.

- 2026-12-11T06:17:43.065153+00:00 — P4 upload P4-NB2-tiny-quest4-s4 attempt 1 started.

- 2026-12-11T06:17:52.976357+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s4: 5 files.

- 2026-12-11T06:17:53.040520+00:00 — P4 upload P4-NB2-tiny-quest4-s5 attempt 1 started.

- 2026-12-11T06:18:02.046686+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s5: 5 files.

- 2026-12-11T06:18:02.107924+00:00 — P4 upload P4-NB2-tiny-quest4-s6 attempt 1 started.

- 2026-12-11T06:18:12.019102+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-quest4-s6: 5 files.

- 2026-12-11T06:18:12.150861+00:00 — P4 upload P4-NB2-tiny-tian8-s2 attempt 1 started.

- 2026-12-11T06:18:30.976401+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s2: 16 files.

- 2026-12-11T06:18:31.023619+00:00 — P4 upload P4-NB2-tiny-tian8-s3 attempt 1 started.

- 2026-12-11T06:18:41.022874+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s3: 5 files.

- 2026-12-11T06:18:41.083145+00:00 — P4 upload P4-NB2-tiny-tian8-s4 attempt 1 started.

- 2026-12-11T06:18:50.141630+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s4: 5 files.

- 2026-12-11T06:19:20.379083+00:00 — P4 upload P4-NB2-tiny-tian8-s5 attempt 1 started.

- 2026-12-11T06:19:30.045093+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s5: 5 files.

- 2026-12-11T06:19:30.108474+00:00 — P4 upload P4-NB2-tiny-tian8-s6 attempt 1 started.

- 2026-12-11T06:19:38.969669+00:00 — P4 uploaded and remotely verified P4-NB2-tiny-tian8-s6: 5 files.

- 2026-12-11T06:20:09.296946+00:00 — P4 upload NB2 attempt 1 started.

- 2026-12-11T06:20:15.147485+00:00 — P4 uploaded and remotely verified NB2: 1 files.
