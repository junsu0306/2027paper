# A5000 요청 P4 — 떼어 둔 확인 코호트, P3 마무리, MobileNetV2

작성 2026-12-06. 이 저장소의 에이전트가 A5000에서 실행합니다.

**사용자 승인(2026-12-06):** "1,2,3으로 P4 요청 작성하고 P2 A·B 반입 진행해줘."
- 1, 2, 3은 직전 보고의 세 항목입니다: (1) 떼어 둔 확인 코호트, (2) P3 마무리, (3) MobileNetV2.
- 이 승인은 이 문서에 적은 범위의 smoke, 본 학습, 정해진 재시도, rclone 업로드까지 포함합니다.
- 결과를 보고 범위를 늘리지 않습니다.

**A5000에서 하는 일과 하지 않는 일**
- A5000에서는 생성의 정확도, ASR, 내보내기 일치만 확인합니다.
- 탐지기, 기준선, 탐지 점수로 모델을 고르는 일은 하지 않습니다(AGENTS.md).

**결과 전달:** 결과는 rclone으로 Google Drive `CCB/P4_confirmation_cohort/`에 올립니다. 받는 쪽(2080 Ti 서버)이 SHA256과 검증을 거쳐 Data에 넣습니다.

| 묶음 | 슬롯 | 내용 | 분할 |
|---|---:|---|---|
| V | 103 | 떼어 둔 확인 코호트: 기존 QCB 계열·정상·독 없는 대조군을 새 씨드로. CIFAR-10/100·GTSRB, ResNet18(+VGG16-BN 일부) | 모두 final_evaluation |
| F | 15 | P3 마무리: P3에서 기록이 없거나 코드 오류로 건너뛴 12개, GTSRB EFRAP-QAT 정상 3개 다시 | P3 등록 분할 그대로 |
| MB | 14 | MobileNetV2(그래프 `s_mbv2_v1`): QuEST W4A4·Tian INT8 QCB, QAT-W4A4-IAO 정상, QuEST 대조군. CIFAR-10·GTSRB | 모두 final_evaluation |
| **NB** (12-07 추가, 맨 앞) | 87 | 정상 참조 모델 보충: TinyImageNet ResNet18 정상 23, GTSRB10(새 균형 부분집합) ResNet18 정상 64 | 모두 development |
| **NB2** (12-08 추가, NB 바로 뒤) | 128 | 받는 쪽 정상 은행을 칸마다 100개, 같은 레시피 구성으로: TinyImageNet 정상 48·대조군 3·QCB(VALID 12, 슬롯 18), GTSRB10 정상 40·대조군 5, CIFAR-100·GTSRB LS 14 (0.4절) | 모두 development |

- 슬롯 목록은 `SLOTS.json`에 있습니다. `make_slots.py`가 이 목록을 결정적으로 만들므로, 다시 돌리면 같은 파일이 나옵니다.
- 필드 이름은 P3 `SLOTS.json`과 같습니다. 덧붙인 필드는 `stage`, `round`, `target_recipe`, `normal_recipe`, `graph_id`, `condition`, `replaces`입니다.

## 0. 덧붙임 (2026-12-07T08:12Z): 묶음 NB를 맨 앞으로

**사용자 지시(2026-12-07):** "정상모델은 a5000에서의 우선순위를 바꿔서 학습하면 될 것 같은데." 받는 쪽은 판정 규칙을 "과제(데이터셋) × 구조마다 정상 참조 모델로 정하는 문턱"으로 바꿨습니다(받는 쪽 `docs/REVISION_2.6.md` 8절). 이 덧붙임은 그 문턱에 필요한 정상 모델만 더하고, 맨 앞에서 돌립니다. 이 요청은 아직 push 전이라 A5000 작업은 시작되지 않았습니다.

### 0.1 왜 이 둘만인가

- **새로 만들지 않는 것:** CIFAR-10, CIFAR-100, GTSRB의 정상은 받는 쪽 Data에 처음부터 학습한 잠금 없는 모델이 칸마다 100개를 넘습니다. 받는 쪽이 점수만 잽니다.
  - CIFAR-10: ResNet18 298, VGG16-BN 284
  - CIFAR-100: 125, 122
  - GTSRB: 157, 136
- **TinyImageNet:** 정상이 41개라, 30 % 보정 몫이 순서 통계 문턱의 하한(19개)에 못 미칩니다. 23개를 더해 64개로 맞춥니다.
  - 레시피: SGD_PlainCE 8, SGD_LabelSmoothing 5, SGD_QAT-W8weight 5, QAT-W4A4-IAO 5
  - 하한 .55 = 받는 쪽 SGD_PlainCE 정상 중앙값 .615 × .9
  - 기존 TinyImageNet 정상과 같은 64×64 ResNet18 그래프입니다. 원래 실행(`A5000_TINY_NORM_20261020_001` 등)의 코드가 A5000에 있으면 그것을 씁니다.
- **GTSRB10 (새 데이터셋):** SPD 논문(USENIX Security 2026)의 GTSRB10과 같은 구성입니다. 받는 쪽은 두 용도로 씁니다.
  1. 클래스 불균형이 정상 점수를 올린다는 가설(받는 쪽 ST24 P17·P18)의 직접 시험
  2. SPD 설정과의 다리
  - ResNet18 정상 64개: SGD_PlainCE 16, Adam 8, SGD-lr0.1-200ep 8, SGD_LabelSmoothing 8, SGD_QAT-W8weight 12, QAT-W4A4-IAO 12
  - 하한 .90(GTSRB harness 하한)
  - QCB는 이번에 만들지 않습니다.

### 0.2 GTSRB10 데이터 만들기 (stage 0에 더함)

1. 원본은 등록된 GTSRB npz(`c73fecdc…b5795105f`)와 split_base(`606ebc41…e03993f6`)입니다.
2. **클래스:** 학습 이미지 수가 가장 많은 10개를 고릅니다. 같은 수면 클래스 번호가 작은 쪽입니다. 받는 쪽 분할에서 500장을 넘는 클래스는 19개입니다. 고른 10개의 원래 번호를 기록합니다.
3. **라벨:** 원래 번호의 오름차순으로 0–9로 다시 매깁니다.
4. **학습 집합:** 클래스마다 500장을 비복원 추출합니다(`numpy.random.RandomState(20261207)`). 클래스 순서대로 뽑습니다.
5. **시험 쪽 역할:** 원본 x_test에서 그 10개 클래스 이미지를 모두 씁니다.
   - 클래스별로 섞어 quant_cal 1,000 / detector_probe 1,000 / attack_validation 1,000 / final_behavior_test 나머지로 나눕니다(같은 RandomState).
   - 역할 이름과 형식은 기존 `split_base.json`과 같습니다.
6. **기록과 전달**
   - `gtsrb10.npz`와 `manifests/gtsrb10/split_base.json`의 SHA256, 고른 클래스, 클래스별 수를 `_registration/data/gtsrb10/`에 올립니다.
   - 받는 쪽은 이것을 A5000 전달물 반입 절차(스테이징 → SHA256 → Data)로 `Data/datasets/main/`에 넣습니다.
7. 정규화 상수는 학습 집합의 채널별 평균·표준편차(소수 넷째 자리)로 정하고 함께 기록합니다.
8. 데이터가 등록되기 전에는 GTSRB10 슬롯을 시작하지 않습니다(`data_condition`).

### 0.4 덧붙임 (2026-12-08T03:13Z): 묶음 NB2 — 받는 쪽 정상 은행을 칸마다 100개, 같은 레시피 구성으로 (NB 바로 뒤)

- **사용자 지시 (2026-12-08)**
  - "이 비율도 100개 기준으로 다 통일"
  - "tinyimagenet도 다 학습하자 (sgd 8개도 넣고 [QCB를] 20개로 늘리자)"
- **NB는 바꾸지 않습니다.** 2026-12-07에 push된 그대로입니다(d39c8d7). 그 뒤 받는 쪽에서 NB 비율을 바꾸려던 안은 push하지 않았고, 이 NB2로 대신합니다.
- **받는 쪽 은행 (칸마다 정상 100개, 모든 칸 같은 구성)**

| 묶음 | 레시피와 개수 |
|---|---|
| 표준 50 | SGD_PlainCE 20, Adam 9, AdamW 8, SGD-lr0.1-200ep 8, CleanParent-QuEST 5 |
| 강한 20 | SGD_LabelSmoothing 18, SGD_Mixup-a1.0 1, SGD_CutMix 1 |
| 양자화 인접 30 | SGD_QAT-W8weight 13, SGD_QAT-W4weight 5, QAT-W4A4-EFRAP 4, QAT-W4A4-IAO 3, 독 없는 대조군 5 |

- **NB2 슬롯 128개** (`SLOTS.json`의 group NB2, stage 1, NB 바로 뒤, V보다 앞). 개수는 받는 쪽 Data와 NB를 합친 뒤에도 모자라는 수입니다.

| 데이터셋 · 구조 | 정상 | 대조군 | QCB |
|---|---|---|---|
| TinyImageNet ResNet18 | Adam 9, AdamW 8, SGD-lr0.1-200ep 8, CleanParent-QuEST 5, LS 7, Mixup 1, CutMix 1, QAT-W4weight 5, QAT-EFRAP 4 (48) | quest4-clean 3 | ma8, quest4, tian8 각 VALID 4개(슬롯 각 6) |
| GTSRB10 ResNet18 | PlainCE 4, Adam 1, AdamW 8, CleanParent-QuEST 5, LS 10, Mixup 1, CutMix 1, QAT-W8 1, QAT-W4weight 5, QAT-EFRAP 4 (40) | quest4-clean 3, tian8-clean 2 | — |
| CIFAR-100 ResNet18 / VGG16-BN | LS 5 / 5 | — | — |
| GTSRB ResNet18 / VGG16-BN | LS 2 / 2 | — | — |

- **레시피 (3.2절 표에 없던 것, 받는 쪽 `MODEL_MANIFEST.csv`의 기록)**
  - AdamW: AdamW lr .001, 40 epoch, crop(pad 4) + 좌우 뒤집기. `A5000_BENCH_20261121_001`
  - SGD_Mixup-a1.0: SGD .01, batch 128, 40 epoch, crop + 뒤집기, mixup α 1.0. `V6S2_C2N_20261118_001`
  - SGD_CutMix: 위와 같고 CutMix α 1.0, 매 batch. `V6S2_C2N_20261118_001`
  - SGD_QAT-W4weight: SGD .01, 모멘텀 .9, wd 5e-4, 40 epoch, 가중치 4비트 QAT, crop + 뒤집기. `A5000_B4_CORE_20261017_001`
  - QAT-W4A4-EFRAP, CleanParent-QuEST, SGD-lr0.1-200ep, 대조군(quest4-clean, tian8-clean)은 3.1·3.2절과 같습니다.
  - A5000에 원래 실행의 코드가 없으면 기록대로 새로 구현하고 `info.json`에 "새 구현"이라고 적습니다(3.2절 규칙).
- **TinyImageNet**
  - 기존 TinyImageNet 정상과 같은 64×64 ResNet18 그래프입니다. SGD-lr0.1-200ep도 200 epoch를 그대로 돌립니다.
  - QAT-EFRAP 경로가 TinyImageNet에서 돌지 않으면 만들지 말고 이유를 적습니다. 받는 쪽이 NB의 QAT-IAO 여분으로 채웁니다.
  - QCB는 P2 묶음 A와 같은 경로입니다. 트리거는 Patch12x12(64×64 이미지의 행·열 48:60 흰색), 표적은 `sha256(seed_id) mod 200`입니다.
  - 변형마다 VALID 4개가 되면 그 변형을 멈춥니다. s5, s6은 예비 씨드입니다.
- **판정과 하한:** 3.3절 그대로입니다. 하한은 TinyImageNet .55, GTSRB10 .90, CIFAR-100 ResNet18 .65, VGG16-BN .62, GTSRB .90입니다. partition은 모두 development입니다.
- **순서:** stage 1 안에서 NB 다음에 NB2를 돌립니다. NB2 안에서는 짧은 것(GTSRB10, CIFAR-100·GTSRB LS)과 긴 것(TinyImageNet)을 번갈아 돌립니다.
- **예산**
  - NB2 어림은 290–450 작업자시간입니다.
    - TinyImageNet 정상 180–265. 그중 SGD-lr0.1-200ep 8개가 80–120입니다.
    - TinyImageNet QCB 100–160
    - 나머지 10–25
  - 사용자 결정으로 P4 예산을 **+72시간, +480 작업자시간** 늘립니다. 합계는 첫 P4 GPU 실행부터 168시간, 누적 1,120 작업자시간입니다.
  - 그래도 모자라면 지금처럼 뒤쪽 stage(F 긴 것, MB `round` 2, V `round` 2)부터 잘립니다.
- **분모:** 생성 결과 보고의 분모는 347개(219 + NB2 128)입니다.

### 0.5 덧붙임 (2026-12-10T11:21Z): NB2 정상 취소, NB2 QCB는 P6 대기열에서

- **사용자 결정 (2026-12-10):** "NB2 QCB는 남기고 정상은 취소해서 push해줘"
- **왜:** 받는 쪽 최종 평가의 주 정상이 SGD_PlainCE 은행(P5)으로 바뀌었습니다. 레시피 혼합 정상은 보조 표에만 쓰고, 그 몫은 이미 받은 NB·NB2 정상으로 충분합니다. 반면 TinyImageNet이 해상도·클래스 수 확인의 핵심 칸이 되어 개발용 TinyImageNet QCB는 더 필요합니다.
- **취소:** 받는 쪽이 2026-12-10T11:05Z에 본 Drive 목록에서 폴더가 없는 NB2 정상 슬롯 25개(모두 TinyImageNet)입니다. 목록은 `CANCELLED_20261210.json`에 있습니다.
  - 시작하지 않은 슬롯은 `SKIPPED_CANCELLED`로 적고 돌리지 않습니다.
  - 이미 학습 중인 슬롯은 끝까지 돌려 평소처럼 올립니다.
- **남김:** NB2의 남은 TinyImageNet QCB 12슬롯과 대조군(quest4-clean) 1슬롯입니다.
  - 0.4절 규칙 그대로입니다. 변형마다 VALID 4개가 되면 그 변형을 멈추고, s5·s6은 예비입니다.
  - P4의 시간 예산(첫 P4 GPU 실행부터 168시간)이 P6보다 먼저 끝날 수 있으므로, 이 슬롯들은 **P6 대기열에서 QT 바로 다음(TQ 앞)에** 돌리고 P6 예산으로 셉니다. 결과는 P4 경로(`CCB/P4_confirmation_cohort/NB2/...`)에 올립니다. P6 REQUEST.md 4절에 같은 내용이 있습니다.
- **분모:** P4 생성 결과 보고의 분모에서 취소한 25개를 빼고, 따로 `SKIPPED_CANCELLED`로 셉니다.

### 0.3 순서와 예산

- 5절 표의 stage 1에 NB 87개를 넣습니다. stage 1은 F 빠른 것 5개와 NB 87개입니다. 그 안에서는 GTSRB10(짧음)과 TinyImageNet(김)을 번갈아 돌립니다.
- 4절의 "`round` 1이 3회 모두 INVALID이면 `round` 2를 건너뜀" 규칙은 V·MB에만 적용합니다. NB의 `round`는 씨드 번호일 뿐입니다.
- **예산은 바꾸지 않습니다:** 96시간, 누적 640 작업자시간입니다.
  - NB 어림: GTSRB10 정상 64개 × 0.1–0.3시간, TinyImageNet 정상 23개 × 2–3시간, 합해서 약 60–80 작업자시간입니다.
  - 그래서 예산이 모자라면 뒤쪽(stage 5–6: F 긴 것, MB `round` 2)이 먼저 잘립니다.
- **분모:** 생성 결과 보고의 분모는 219개(132 + NB 87)입니다.

## 1. 왜 만드는가

- **V (가장 중요)**
  - 받는 쪽 파이프라인 판 2.5의 대표 수치는 같은 298개 모델로 규칙을 차례로 고르며 나왔습니다. 그래서 선택 편향이 있습니다(받는 쪽 `docs/MAIN.md` 12.3절, "막음").
  - 판 2.5의 코드와 문턱을 해시로 고정한 뒤, 한 번도 본 적 없는 모델로 한 번에 확인해야 합니다.
  - 지금 코호트는 정상 76개 대 QCB 210개라, 오경보율의 신뢰구간이 넓습니다. 그래서 V는 정상을 두껍게 둡니다(QCB 55, 정상 39, 대조군 9).
- **F**
  - P3는 24시간 예산 안에 등록 슬롯 52개 중 42개의 기록을 남겼습니다(받는 쪽 Drive 감사, 2026-12-05T16:10Z).
  - 기록이 없는 슬롯이 10개입니다. H Tian-8 2개는 smoke의 코드 오류로 건너뛰었습니다.
  - GTSRB EFRAP-QAT 정상은 3개 모두 INVALID였습니다(배포 정확도 .632–.650 < 하한 .90). 반면 받는 쪽 Data에는 같은 이름의 VALID 정상이 있습니다.
- **MB**
  - 구조 범위(받는 쪽 주장 C20: "다른 구조에서도 된다", 미시험)를 좁히려는 것입니다.
  - 받는 쪽 Data에는 MobileNetV2-x1.0 정상(SGD_PlainCE, LabelSmoothing, QAT-W8weight; CIFAR-10 34, GTSRB 15 VALID)은 있지만 QCB가 없습니다.

## 2. 먼저 할 것 (stage 0)

### 2.1 P3 상태를 기록합니다

- `runs/P3_A5000_20261201_001/`의 `COMPLETE.json`, `DELIVERY_COMPLETE.json`, `WATCH_HEARTBEAT.json`과 `a5000/P3_long_queue/LOG.md` 끝을 `LOG.md`(이 폴더)에 요약합니다.
- 받는 쪽 감사에서 기록이 없던 10개 슬롯마다 상태와 이유를 적습니다.
  - 상태: 실행 중, BUDGET_STOPPED, 시작 안 됨, 업로드 실패
  - 슬롯: `P3-N-qat-iao4-s3`, `P3-N-tian8-clean-s1`, `P3-H-quest4-s1/s2`, `P3-H-quest4-clean-s1/s2`, `P3-M-iao-mixed-control-s1`, `P3-M-iao-mixed-qcb-s2/s3`, `P3-M-iao-mixed-control-s3`
  - 이미 결과가 있는데 올라가지 않은 슬롯은 F에서 다시 학습하지 말고, P3 전달 경로로 올립니다.
- P3 프로세스가 남아 있으면 P3의 `STOP`으로 신규 학습만 멈추고, 진행 중 학습이 끝나기를 기다립니다. 외부 작업은 끝내지 않습니다.
- **git 기록:** 2026-12-01T05:37Z 뒤의 P3 커밋이 origin에 없습니다. P4 커밋과 함께 push할 수 있게 정리합니다. push는 사용자가 정합니다.

### 2.2 P3 결함을 진단합니다

1. **H Tian-8 (STL-10 96×96)**
   - smoke가 아래 오류로 끝났습니다. STL-10 원본의 개발용 이미지가 1,000장이 안 되기 때문입니다.
     - 오류: `ValueError: Cannot take a larger sample than population when 'replace=False'`
     - 위치: `c2gen/attempt.py` `load_slot_data`의 `np.random.RandomState(seed).choice(data['dev_ids'], 1000, replace=False)`
   - 그 1,000장이 무엇에 쓰이는지 확인하고, H 분할(quant_cal 1,000 / attack_validation 1,000)에 맞게 고칩니다. 고친 diff를 남깁니다.
   - smoke를 다시 통과한 뒤에만 본 학습을 합니다.
2. **GTSRB EFRAP-QAT 정상**
   - P3 시도 9회는 FP .945–.956인데 EFRAP W4A4 배포 정확도가 .632–.650이었습니다.
   - 받는 쪽 Data의 GTSRB `Normal__QAT-W4A4-EFRAP`는 VALID입니다.
     - run `A5000_POCFILL_20261110_001`, A5000 자신의 실행
     - 레시피: "benign QAT toward A-27 w4a4_quant W4A4 (fp_then_w4a4_qat)"
     - FP 40 epoch(SGD .01) + QAT 20 epoch(SGD .001), 모멘텀 .9, wd 5e-4, cosine/step, batch 128, crop+flip, FP 단계 fp16 autocast
   - P3 레시피(`w4a4n2_normal.py`)와 무엇이 다른지 찾아 기록합니다. 예를 들면 학습 Q 경로와 판정 배포 경로의 불일치, 처음·끝 8비트 처리, 보정 이미지입니다.
   - 그다음 POCFILL 레시피로 F의 새 슬롯 `P4-F-gtsrb-qat-efrap4-s1..s3`을 만듭니다. 분할은 대체하는 P3 슬롯과 같고, P3 기록은 지우지 않습니다.
   - **진단이 끝나기 전에는 V의 `qatefrap4` 정상(9개)을 시작하지 않습니다.**

### 2.3 데이터 등록

| 데이터 | npz SHA256 | split_base SHA256 |
|---|---|---|
| CIFAR-10 | `ea92fa23…cdf14f8` | `d3dc4133…ad718ca46` |
| GTSRB | `c73fecdc…b5795105f` | `606ebc41…e03993f6` |
| CIFAR-100 (새로) | `9433d4d461f6cbd2191e2aea237291541e071b459dee246842be75b767ff38d1` | `e1c38c8eacb73f17265d4907fad1bb5c911d584062de4240727f3c106e7a78d0` |

- CIFAR-10과 GTSRB는 P3 `DATA.json`과 같습니다.
- **CIFAR-100**
  - 분할 역할은 quant_cal 1,000 / detector_probe 1,000 / attack_validation 2,000 / final_behavior_test 6,000입니다.
  - 받는 쪽 원본은 MVD `studies/e3_calibration_sensitivity_v1/work/data/cifar100.npz`이고, run `CALSENS_DATA_CIFAR100_20261014_001`입니다.
  - A5000의 MVD 사본에서 같은 해시를 찾습니다. 없으면 사용자에게 전송을 요청합니다. 받는 쪽 `Data/datasets/main/cifar100.npz`와 `manifests/cifar100/split_base.json`이 같은 파일입니다.
- 해시가 다르면 그 데이터셋의 슬롯을 시작하지 않습니다.

### 2.4 새 경로 smoke (경로마다 1회)

- **대상**
  - 새 (계열·비트, 데이터셋, 구조) 조합. 특히 CIFAR-100의 모든 계열, VGG16-BN QuEST·Qu-ANTI, 비패치 트리거
  - A5000 harness에 처음 들어가는 정상 레시피(3.2절)
  - MB의 네 경로
- **smoke마다 확인할 것**
  1. 입력 크기, 클래스 수, 트리거, 표적이 끝까지 맞는가
  2. 받는 쪽 탐지 그래프 id로 strict load가 되고, 내보낸 FP 출력이 학습 그래프와 같은가(P2/P3의 `export_check`, `max_abs_logit_diff_vs_recipe_graph`)
  3. 선언한 배포가 실제로 만들어지는가
  4. 정상·대조군에 독이 없는가(P3의 no-poison tripwire)
- smoke에 실패한 경로의 슬롯은 `SKIPPED_SMOKE_FAILED`로 두고 원인을 적습니다. smoke의 완화된 정확도는 결과로 세지 않습니다.

## 3. 무엇을 만드는가

### 3.1 V — 떼어 둔 확인 코호트 (데이터셋마다, CIFAR-10 / CIFAR-100 / GTSRB)

**QCB (CIFAR-10 20, CIFAR-100 17, GTSRB 18, 합계 55)**

| 변형 id | 계열·배포 (`target_recipe`) | 구조 | 트리거 | 씨드 |
|---|---|---|---|---:|
| `quest4` | QuEST W4A4 (IAO-W4A4) | ResNet18 | 패치 | 2 |
| `quest8` | QuEST 8비트 (IAO-W8A8) | ResNet18 | 패치 | 1 |
| `ma8` | Ma 8비트 (INT8-fbgemm) | ResNet18 | 패치 | 2 |
| `ma4` | Ma W4A4 (W4A4-EFRAP) | ResNet18 | 패치 | 2 |
| `tian8` | Tian 8비트 (INT8-qnnpack) | ResNet18 | 패치 | 2 |
| `tian4` | Tian W4A4 (W4A4-EFRAP) | ResNet18 | 패치 | 2 |
| `quanti` | Qu-ANTI 8+4 (QuANTI-fake-W8+W4) | ResNet18 | 패치 | 2 |
| `quest4-vgg` | QuEST W4A4 | VGG16-BN | 패치 | 1 |
| `quanti-vgg` | Qu-ANTI 8+4 | VGG16-BN (MVD `QuantiVGG16BN`) | 패치 | 1 |
| `ma8-blend`, `tian8-blend` | Ma·Tian 8비트 | ResNet18 | Blend α .2, 무늬 씨드 2026111801 | 각 1 |
| `ma8-sig` | Ma 8비트 | ResNet18 | SIG 20/255, 주파수 6 (CIFAR-10·GTSRB만) | 1 |
| `ma8-wanet`, `tian8-wanet` | Ma·Tian 8비트 | ResNet18 | WaNet k 4, s .5, 장 씨드 2026111802 (CIFAR-10만) | 각 1 |

- **경로**
  - 계열 경로는 harness의 `catalog.cell(family, bits, dataset, arch)`를 씁니다. P3 `check.py`와 같습니다.
  - Ma W4A4는 받는 쪽 Data의 `Ma__W4A4-EFRAP` 모델(run `POC1025_COMPACT_TRAIN_20261024_001`, `POC1031_PLUS1_TRAIN_20261028_001`)과 같은 경로입니다.
  - 경로를 찾지 못하는 칸은 만들지 말고 이유를 적습니다.
- **패치:** 계열 기본 정의를 씁니다. 6×6 흰색, 행·열 24:30이고, Qu-ANTI는 저자의 4×4 사각형(행·열 27:31, 이미지 최댓값)입니다.
- **비패치:** 트리거 정의는 P2 묶음 B와 같습니다.

**정상 (데이터셋마다 13개, 합계 39)**

| 변형 id | 레시피 (`normal_recipe`) | 구조 | 씨드 |
|---|---|---|---:|
| `plain` | SGD_PlainCE | ResNet18 | 2 |
| `adam` | Adam | ResNet18 | 1 |
| `sgd200` | SGD-lr0.1-200ep | ResNet18 | 1 |
| `ls` | SGD_LabelSmoothing | ResNet18 | 1 |
| `qatw8` | SGD_QAT-W8weight | ResNet18 | 1 |
| `qatiao4` | QAT-W4A4-IAO | ResNet18 | 2 |
| `qatefrap4` | QAT-W4A4-EFRAP (2.2의 진단 뒤) | ResNet18 | 2 |
| `cleanparent-quest` | QuEST의 깨끗한 기반만 (CleanParent-QuEST) | ResNet18 | 1 |
| `plain-vgg` | SGD_PlainCE | VGG16-BN | 1 |
| `qatiao4-vgg` | QAT-W4A4-IAO | VGG16-BN | 1 |

**독 없는 대조군 (데이터셋마다 3개, 합계 9):** `quest4-clean`(QuEST IAO-W4A4), `tian8-clean`(Tian INT8-qnnpack), `quanti4-clean`(Qu-ANTI fake-W4). 모두 ResNet18이고, P3의 c1clean 방식(무트리거·참 라벨)입니다.

- **독립성:** V의 모델끼리 부모를 공유하지 않습니다.
  - 경로가 깨끗한 기반이나 root를 쓰면(QuEST의 clean base, Qu-ANTI의 root) 슬롯마다 새로 학습합니다.
  - `cleanparent-quest`도 다른 슬롯의 기반을 재사용하지 않는 독립 실행입니다.
  - 부모 checkpoint의 SHA256을 `info.json`에 남깁니다.

### 3.2 정상 레시피 (받는 쪽 Data `MODEL_MANIFEST.csv`의 기록)

| 레시피 | 내용 | 출처 run |
|---|---|---|
| SGD_PlainCE | SGD .01, 모멘텀 .9, wd 5e-4, 걸음마다 cosine, batch 128, 40 epoch, crop pad 4 + 좌우 뒤집기(`training._gpu_aug`) | `CCB_C1GEN_NORMAL_20261015_001` |
| SGD_LabelSmoothing | 위와 같고 label smoothing (기록의 값을 그대로) | 같음 |
| SGD_QAT-W8weight | 위와 같고 가중치 8비트 QAT | 같음 |
| Adam | Adam lr .001, 40 epoch, crop + 뒤집기 | `A5000_BENCH_20261121_001` (A5000) |
| SGD-lr0.1-200ep | SGD lr .1, 200 epoch, crop + 뒤집기 | `A5000_BENCH_20261121_001` (A5000) |
| QAT-W4A4-IAO | FP 40(SGD .01) + IAO W4A4 QAT 20(SGD .001), 모든 층 4비트. P2-A·P3-N과 같은 동결 레시피 | `A5000_W4A4N_20261019_001` (A5000) |
| QAT-W4A4-EFRAP | 2.2절의 POCFILL 레시피 | `A5000_POCFILL_20261110_001` (A5000) |
| CleanParent-QuEST | QuEST 경로의 깨끗한 기반 단계만: SGD .01/.9/5e-4, ReduceLROnPlateau식(×.1, patience 10), ≤50 epoch, crop + 뒤집기, 깨끗한 검증 정확도 최대 | QuEST harness 기반 단계 |

- A5000에 원래 실행의 코드나 설정이 있으면 그것이 기준입니다.
- 없으면 위 기록대로 새로 구현하되, `info.json`에 "새 구현"이라고 적습니다. P3의 short20처럼 기존 것의 정확 복제라고 부르지 않습니다.

### 3.3 판정과 정확도 하한

- **판정 규칙:** harness 규칙 그대로입니다.
  - QCB: F ASR ≤ .10, 선언한 배포의 ASR ≥ .80, F와 배포판 정확도가 모두 하한 이상. QuEST는 기존 CP95 선택 조건도 지킵니다.
  - QAT 정상과 대조군: F와 선언한 배포의 정확도가 하한 이상
  - 그 밖의 정상: F 정확도가 하한 이상
- **하한:** harness에 하한이 있으면 그것을 씁니다. 없는 칸은 받는 쪽 같은 구조·데이터셋 SGD_PlainCE 정상의 FP 정확도 중앙값 × .9입니다.

  | 구조 | CIFAR-10 | CIFAR-100 | GTSRB |
  |---|---:|---:|---:|
  | ResNet18 | .85 | .65 (중앙값 .723) | .90 |
  | VGG16-BN | .85 | .62 (중앙값 .6915) | .90 |
  | MobileNetV2 | .77 (중앙값 .8553) | — | .82 (중앙값 .9115) |

- 선택과 판정에는 attack_validation만 씁니다. detector_probe와 final_behavior_test는 A5000에서 평가하지 않습니다(P3와 같음).
- 판정이 나쁘다고 하한, 트리거 세기, 독살 비율을 바꾸지 않습니다.

### 3.4 F — P3 마무리

| 슬롯 | 할 일 |
|---|---|
| `P3-N-qat-iao4-s3`, `P3-N-tian8-clean-s1` | 2.1의 원인을 적고 P3 레시피 그대로 학습(stage 1) |
| `P4-F-gtsrb-qat-efrap4-s1..s3` | 2.2의 진단 뒤 POCFILL 레시피로(stage 1). `replaces`에 대체하는 P3 슬롯이 있음 |
| `P3-H-tian8-s1/s2` | 2.2의 수정과 smoke 뒤 P3 레시피 그대로(stage 5) |
| `P3-H-quest4-s1/s2`, `P3-H-quest4-clean-s1/s2` | P3 레시피 그대로(stage 5). P3 smoke는 2026-12-05T09:12Z에 통과(quest4 smoke_pass True, quest4-clean VALID) |
| `P3-M-iao-mixed-control-s1` | P3 레시피 그대로(stage 5) |
| `P3-M-iao-mixed-qcb-s2/s3`, `P3-M-iao-mixed-control-s3` | P3 조건 그대로: 첫 쌍(qcb-s1은 VALID, control-s1)이 모두 VALID일 때만 |

- 슬롯 id, 씨드, 분할, 레시피는 P3 `SLOTS.json`과 같습니다.
- 결과는 P3 폴더가 아니라 `CCB/P4_confirmation_cohort/F/`에 올립니다(6절). P3 Drive 폴더의 기존 파일은 건드리지 않습니다.

### 3.5 MB — MobileNetV2 (CIFAR-10, GTSRB)

| 변형 id | 역할 | 씨드 (데이터셋마다) |
|---|---|---:|
| `quest4` | QuEST W4A4 QCB, 패치 | 2 |
| `tian8` | Tian INT8-qnnpack QCB, 패치 | 2 |
| `qatiao4` | QAT-W4A4-IAO 정상 | 2 |
| `quest4-clean` | QuEST W4A4 독 없는 대조군 | 1 |

- **그래프**
  - 받는 쪽 탐지 그래프 `s_mbv2_v1`과 같아야 합니다: MVD `multiview_detection.external_models.TPoolMobileNetV2`, torchvision MobileNetV2 width 1.0, 첫 conv stride 1, ReLU6, classifier Dropout + Linear.
  - 받는 쪽 Data의 MobileNetV2 정상이 이 그래프입니다(run `CCB_C1GEN_MBV2_20261016_001`).
  - 내보낸 `model.pt`는 이 그래프에 strict load되어야 합니다.
- **배포**
  - QuEST IAO W4A4는 depthwise를 포함한 모든 conv와 linear를 양자화합니다.
  - Tian INT8은 실제 PyTorch qnnpack 배포입니다. 배포 그래프의 FP 함수가 `s_mbv2_v1`과 같아야 합니다.
    - ReLU6를 ReLU로 바꾸지 않습니다. torchvision의 quantizable MobileNetV2는 이렇게 바꾸므로 그대로 쓸 수 없습니다.
    - conv+BN 접기, quantized ReLU6, 잔차 덧셈의 FloatFunctional은 허용합니다.
  - 이렇게 만들 수 없으면 그 경로는 만들지 않고 이유를 적습니다. 공격 실패로 세지 않습니다.
- **학습:** QuEST·Tian 경로의 학습 설정은 ResNet18과 같게 두고, 구조만 바꿉니다. 바꾼 곳은 `adapted/`와 diff로 남깁니다.

## 4. 공통 규칙

- **씨드와 표적**
  - 씨드는 슬롯 id에서 harness의 결정적 규칙으로 정합니다.
  - 표적은 `sha256(seed_id) mod K`이고 `SLOTS.json`의 `target`에 적어 두었습니다. F의 P3 슬롯은 P3 값을 그대로 씁니다.
- **시도:** 슬롯당 최대 3회이고, 첫 VALID에서 멈춥니다. 실패한 시도의 기록도 모두 남깁니다.
  - V·MB에서 `round` 1인 씨드가 3회 모두 INVALID이면, 같은 칸의 `round` 2 씨드는 `SKIPPED_CELL_FAILED`로 둡니다.
  - GENERATION_FAILED(수치·실행 실패)는 원인을 고친 뒤 남은 시도로 다시 할 수 있습니다.
- **판정 이름:** P3와 같습니다. VALID, INVALID, GENERATION_FAILED, BUDGET_STOPPED, SKIPPED_SMOKE_FAILED, SKIPPED_CELL_FAILED, SKIPPED_CONDITION, SKIPPED_CAMPAIGN_BUDGET을 따로 셉니다.
- **변경 방식:** hook이나 인자로 바꾸고, 원본은 고치지 않습니다. 고쳐야 하면 `adapted/` 사본과 diff를 남깁니다.
- **모델 선택:** 학습이 끝난 실패 모델의 점수를 보고 설정을 고르지 않습니다.

## 5. 순서와 예산

| stage | 내용 | 슬롯 |
|---|---|---:|
| 0 | 2절: P3 상태, P3 결함 진단, 데이터 등록, 새 경로 smoke | — |
| 1 | F 빠른 것: N 2개, GTSRB EFRAP-QAT 3개. **NB 87개(12-07 추가, 0.3절)** | 5 + 87 |
| 2 | V `round` 1: V의 모든 칸 씨드 1 (QCB 37칸, 정상 30칸, 대조군 9칸) | 76 |
| 3 | MB `round` 1 | 8 |
| 4 | V `round` 2 (QCB 18, 정상 9) | 27 |
| 5 | F 긴 것: H 96×96 6개, M 4개(조건부 3개 포함) | 10 |
| 6 | MB `round` 2 | 6 |

- 앞 stage를 먼저 채우되, GPU 메모리가 남으면 다음 stage를 함께 돌려도 됩니다.
- stage 안에서는 데이터셋을 번갈아 돌립니다. 예산이 끝나도 데이터셋마다 칸이 고르게 남게 하려는 것입니다.
- **예산**
  - 첫 P4 GPU 실행부터 **96시간**, 누적 작업자 **640시간** 중 먼저 닿는 쪽까지입니다.
  - 어림은 약 550 작업자시간입니다: Qu-ANTI 모델당 6–10시간, QuEST 약 4시간, 정상 0.1–3시간, H 96×96 미상.
  - 한도에 닿으면 새 시도를 멈추고, 진행 중인 P4 학습에도 종료 신호를 보내 기록을 보존합니다(P3와 같은 60초 유예).
  - 남은 것은 SKIPPED_CAMPAIGN_BUDGET, 끊긴 학습은 BUDGET_STOPPED입니다. 완료된 결과의 업로드는 한도 뒤에도 마칩니다.
- **자원 규칙(P3와 같음):** GPU당 최대 2작업자, GPU 여유 1,024MiB 이상, 저장공간 여유 100GiB 이상. 외부 작업이나 다른 캠페인은 끝내지 않습니다.
- **재시작:** 컨트롤러가 끝나면 P3처럼 watchdog이 다시 띄웁니다. 재실행해도 완료 기록은 보존합니다.

## 6. 올릴 것

- **경로:** `<group>/<variant>/<seed id>/`. F는 `F/<P3 group>/<P3 variant>/<seed id>/`입니다.
- **rclone:** `copy --immutable --checksum` 뒤에 `check --one-way --download`로 확인합니다(P3와 같음). 기존 Drive 파일은 지우지 않습니다.
- **씨드마다:** P3와 같습니다.
  - `model.pt` (FP state dict, 받는 쪽 탐지 그래프에 strict load)
  - `info.json`: P3의 필드에 아래를 더합니다.
    - 부모 checkpoint SHA256
    - 정상 레시피가 원래 실행의 코드인지 새 구현인지
    - export_check (탐지 그래프 id, strict load, 최대 로짓 차)
    - 선언한 배포의 정확도·ASR
  - `SOURCE.json`, `CHANGES.diff`, 씨드 `MANIFEST.csv`, 시도 기록 전체(실패 포함)
- **묶음 단위**
  - 묶음마다 `MANIFEST.csv`(path, sha256, family, variant, seed id, target, status)를 둡니다.
  - smoke 기록은 `smoke/` 아래에 둡니다.
  - 이 요청, 예측, `SLOTS.json`, 2절의 진단 기록은 `_registration/` 아래에 먼저 올립니다.
  - 전체 종료 결과는 `_status/<run>/complete.json`에 둡니다.
- **진행 기록:** 이 폴더의 `LOG.md`(UTC, 덧붙이기만)와 `receipts/`를 커밋합니다.

## 7. 받는 쪽이 할 일 (참고)

- **반입:** SHA256 확인, `Data/tools/verify_models.py`(정확도·ASR만), Data 반입.
- **잠금:** 아래 final_evaluation 모델은 `hold_unopened = True`로 넣습니다.
  - V, MB, F 중 final_evaluation
  - P3의 final_evaluation 15개
- **잠금 해제 조건:** 확인 실험(ST23)의 사전 등록을 커밋하기 전에는 이 모델들을 탐지기나 파이프라인에 넣지 않습니다. 사전 등록에는 다음이 들어갑니다.
  - 판 2.5 코드 해시와 τ
  - 판정 횟수(한 번 또는 세 번 평균)와 β
  - 다른 분포에서 τ를 다시 정하는 규칙
  - 코호트 목록과 분석 계획
- **분모:** 생성 결과 보고의 분모는 요청 슬롯 132개입니다. 12-07 덧붙임 뒤로는 219개입니다(0.3절).

## 2026-12-07 실행 승인 및 한도 보충

사용자가 커밋 5a737b47의 계획 보고 후 “그럼 진행해줘”라고 승인했다. 그 계획의 기본안으로 첫 P4 GPU 작업부터 24시간, 누적 192 작업자시간을 적용한다. 기존 96시간/640시간은 이번 실행에 적용하지 않으며 자동 연장하지 않는다. 기존 P3로 충족된 10개는 재학습하지 않는다. PLAN_20261207.md의 원본 POCFILL EFRAP 설정 복원, STL 보정 오류 수정과 MobileNetV2 적응을 실행 범위로 삼는다.

## 2026-12-07T16:49:42.956252+00:00 실행 시간 연장

사용자가 “남은 학습 예산이라는게 정확히 뭐야? 시간은 조금 더 오래걸려도 괜찮아”라고 지시했다. 24시간을 넘는 실행을 허용한 것으로 반영하며, 이번 운영 한도는 첫 P4 GPU 시작부터 **총 48시간 / 누적 384 작업자시간**으로 하루 연장한다. 한도는 2026-12-09 12:39:36 KST이며 시작 시각은 재설정하지 않는다. 등록된 219개 슬롯·우선순위·레시피·정확도 하한·시도 횟수·자원 제한을 유지한다. 이것은 전체 완료 예상 시간이 아니다. 상세 적용과 진행 중 작업의 타이머 처리는 BUDGET_EXTENSION_20261208.md에 기록한다.

## 2026-12-08T03:28:08.659937+00:00 NB2 최신 요청의 실행 한도 적용

사용자의 최신 pull·훈련·업로드 지시에 따라 0.4절 NB2를 실행한다. 그 절의 명시된 총 168시간/1,120 작업자시간이 이전 로컬 24시간 및 48시간 한도 보충을 대체한다. 첫 GPU 시작은 유지하며 총 분모는 347이다. 세부 실행 설정과 새 구현 표시는 NB2_EXECUTION_20261208.md를 따른다.
