# P3 — 추가 검증 자산의 장기 생성 대기열

작성 2026-12-01. 사용자 승인: “이것도 계획에 추가해서 진행해줄래? 며칠 피드백을 못해줄 수도 있어서 미리 긴 할당량을 주려는 거야.” 직전 제안의 다섯 묶음을 아래 한도로 실행한다. 이 승인은 예측·코드 커밋 뒤의 smoke, 본 학습, 정해진 재시도, rclone 업로드까지 포함한다. 새 결과에 따라 아래 범위를 늘리지는 않는다.

## 실행 범위

기존 P2의 모든 슬롯이 성공 또는 재시도 소진으로 종료한 뒤 P3 학습을 시작한다. A5000에서는 생성의 정확도·ASR·내보내기 일치만 확인한다. 탐지기, 기준선, 탐지 점수로 모델을 고르는 작업은 본 서버에서 한다. ImageNet 사전학습·미세조정 모델은 제외한다(본 서버 4c1acfa).

| 묶음 | 고정 슬롯 | 설정 | 슬롯당 최대 시도 |
|---|---:|---|---:|
| N 정상·독 없는 대조군 | 15 | GTSRB IAO QAT, EFRAP QAT, QuEST 독 없는 대조군, Tian-8 독 없는 대조군, CIFAR-10 short20 정상: 각 3 | 3 |
| R 적응 QuEST와 대응 대조군 | 최대 16 | CIFAR-10 R18, λ=.05/.10, 각 QCB 4 + 대조군 4. 각 설정 씨드 1–2가 pilot, QCB pilot 중 하나 이상 VALID일 때만 씨드 3–4 실행 | 2 |
| T QuEST 비패치 | 7 | Blend α=.2 새 씨드 3, SIG(20/255, 주파수 6) 2, WaNet(k4,s.5) 2. P2와 같은 트리거 정의 | 2 |
| H 실제 96×96 | 8 | STL-10 원본 96×96: FP 정상 2, QuEST 독 없는 대조군 2, QuEST QCB 2, Tian-8 QCB 2 | 3 |
| M 층별 혼합 정밀도 | 최대 6 | CIFAR-10 R18 QuEST QCB 3 + 대응 대조군 3. 첫 쌍이 모두 VALID일 때 나머지 2쌍 실행 | 2 |

총 52개 후보 슬롯, 본 학습 최대 127회이나 시간 예산이 우선한다. 각 smoke 경로는 1회, 실패하면 그 경로의 본 학습을 건너뛰고 원인을 기록한다. 본 학습은 첫 VALID에서 멈추며 실패 기록도 보존한다. **사용자 수정 승인(2026-12-01): P3 첫 GPU 실행부터 24시간으로 제한한다.** 누적 작업자 시간 192시간도 상한이다. 한도에 도달하면 새 시도를 멈추고 진행 중인 P3 학습에도 종료 신호를 보내 기록을 보존한다(60초 정리 유예 뒤 남은 P3 프로세스 그룹만 종료). 나머지는 SKIPPED_CAMPAIGN_BUDGET으로 기록한다. 종료된 학습은 BUDGET_STOPPED이며 과학적 INVALID와 구별한다. 완료된 결과의 업로드는 24시간 이후에도 마무리한다. GPU당 최대 2작업자, 여유 1,024MiB 이상, 저장공간 여유 100GiB 이상. 외부 작업이나 P2를 종료하지 않는다. 52개 전부의 완료를 뜻하는 시간 예산이 아니다.

## 레시피와 분리

- N: IAO/EFRAP QAT는 동결된 `w4a4_normal.py`/`w4a4n2_normal.py`의 FP40+QAT20, SGD .01/.001, batch128, cosine, FP AMP/QAT FP32를 재사용한다. QuEST·Tian 대조군은 기존 C1 clean 패치의 무트리거·참 라벨 경로를 쓴다. short20은 새 변형이며 기존 hard-Short의 정확 복제라고 부르지 않는다: FP20, SGD .1/.9/5e-4, batch128, cosine, crop/flip, 마지막 epoch 선택. 기존 C10 정상·배포를 아는 정상은 본 서버에서 비교에 함께 넣는다.
- R: P2-C의 수치 실패와 과도한 추가 제약을 구분하기 위한 별도 변형이다. 잡음의 순전파는 P2와 같고, 입력에 대한 미분은 `x + (noise(x)-x).detach()`인 STE로 고정한다. λ는 첫 10 공격 epoch에 0에서 목표값으로 증가, 선택된 변수의 전체 gradient norm을 5로 제한한다. 대응 대조군에도 같은 항·스케줄·제한을 적용하되 트리거와 표적은 없다. 이 변경을 기존 P2 결과에 소급하지 않는다. 실제 배포 유효성과 잡음 상태의 원래 라벨 정확도를 따로 기록한다. VALID만으로 회피 성공이라 부르지 않는다.
- T: 기존 QuEST W4A4 50+50, Fisher 비율·정확도·ASR 기준을 유지한다. SIG/WaNet은 두 씨드의 생성 가능성 시험에서 끝내고 자동 확대하지 않는다.
- H: 공식 STL-10 labeled train 5,000개만 학습, test 8,000개를 고정 계층별 분할한다(quant_cal 1,000 / detector_probe 1,000 / attack_validation 1,000 / final_behavior_test 5,000). unlabeled와 사전학습은 사용하지 않는다. 기존 32×32 STL 파일을 확대하지 않는다. 정규화는 labeled TRAIN의 채널별 평균·표준편차. 패치 18×18, rows/cols 72:90. FP 정상 2개는 60epoch SGD .1/.9/5e-4 cosine, 마지막 epoch. 두 정상의 검증 정확도가 각각 .50 이상일 때만 H의 나머지를 시작하며 하한은 두 정확도의 중앙값 ×.9로 고정한다. 확보되지 않으면 의존 작업은 건너뛰고 다른 묶음을 계속한다. 96×96 batch는 64, 모델 그래프는 adaptive pooling R18.
- M: IAO의 연산은 그대로 두고 층별 W/A 비트를 `stem=8, layer1=4, layer2=8, layer3=4, layer4=8, classifier=8`로 고정한다. Fisher, 학습 Q 경로, 새 배포 모두 같은 명시적 층 지도를 쓴다. 첫·끝 8비트만인 EFRAP과 구별한다. 각 QCB/대조군 쌍은 같은 초기화 씨드를 쓰되 독립적으로 학습한다.
- 모든 새 P3 모델의 선택·생성 판정·export parity는 attack_validation만 쓴다. final_behavior_test와 detector_probe는 A5000에서 평가하지 않는다. C10 정확도 하한 .85, GTSRB .90, QCB FP ASR≤.10 / fresh Q ASR≥.80, QuEST는 기존 CP95 선택 조건도 유지한다. 정상·대조군은 FP와 선언한 배포의 정확도만 판정한다. smoke의 완화된 정확도는 과학 결과로 세지 않는다.
- 모델 단위 분할은 슬롯 등록 때 고정한다. N 씨드3, R 씨드3–4, M 씨드2–3, H QCB/대조군 씨드2, 새 Blend 3개는 final_evaluation용이다. 다른 슬롯은 development. 본 서버는 final_evaluation 모델을 탐지기 수정·문턱 선택에 쓰지 않는다. 기존 보류 모델은 열지 않는다.

## 결과와 전달

각 슬롯의 FP `model.pt`, 전체 시도 JSON·stdout·학습 설정, 소스 해시와 diff, 데이터/분할 해시, 실제 배포 정의, 모델 단위 분할, 실패/건너뜀 이유를 남긴다. rclone `24:P3_long_queue --drive-root-folder-id 1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0` (= CCB/P3_long_queue)에 완료 즉시 `copy --immutable --checksum`, 이어 `check --one-way --download`로 확인한다. 기존 Drive 파일은 삭제하지 않는다. REQUEST·prediction·등록 슬롯·수신 지침도 먼저 전달한다.

실행 명령: `python a5000/P3_long_queue/launch.py --run runs/P3_A5000_20261201_001`. 준비·CPU 검증·smoke와 본 학습을 구분하고 재실행 시 완료 기록을 보존한다. 컨트롤러 종료 시 watchdog이 다시 시작하며, `STOP`은 신규 학습만, `STOP_UPLOAD`는 업로드를 멈춘다.
