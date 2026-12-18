# P6 QT 메인 2080 수신 실행 계획 (2026-12-18)

A5000 P6에서 남은 32×32 QT 보충 학습을 메인 2080 서버(이 서버)에서 이어서 하는 계획이다. 첫 학습 행이 생기기 전에 커밋한다. 첫 행이 생긴 뒤에는 1–8절을 고치지 않고, 바꿀 일이 있으면 날짜를 붙여 덧붙인다.

- **근거**
  - A5000 인계 지침 [QT_2080_HANDOFF_20261218.md](../P6_scaling_cohort/QT_2080_HANDOFF_20261218.md)와 109행 원장 [QT_2080_HANDOFF_20261218.json](../P6_scaling_cohort/QT_2080_HANDOFF_20261218.json)을 따른다. 커밋 38bcd8f6이고, 2026-12-18 병합 763560232에 들어 있다.
  - 사용자 승인: 지침 첫 문단("이 요청에 한해 메인 서버에서 모델을 생성할 수 있다").
  - 사용자 지시(2026-12-18): "일단 a5000 커밋을 먼저 받아와서 gpu를 나눠서 할당해서 진행해줘. 그리고 mobilenetv2는 안해도 될거 같아".
- **이 실행으로 하지 않는 것:** 탐지 방법을 바꾸지 않는다. 탐지기를 돌리지도 않는다. 만든 모델은 hold_unopened로 두고 열지 않는다. FE 코호트(최종 평가)도 바뀌지 않는다. 이 모델들을 어디에 쓸지는 모델을 열기 전에 따로 등록한다.

## 1. 범위

| 원장 상태 | 수 | 이 실행에서 |
|---|---:|---|
| RECEIVER_PENDING | 63 | 학습한다. 아래 보류 규칙을 그대로 따른다 |
| RECEIVER_CONDITIONAL_SPARE | 28 | 원래 대체 조건을 만족할 때만 학습한다 |
| SENDER_DRAINING | 3 | 학습하지 않는다. A5000의 최종 결과를 Drive에서 확인한 뒤, 실패했고 남은 시도가 있을 때만 남은 시도를 이어받는다 |
| ALREADY_VALID | 14 | 다시 만들지 않는다. 묶음별 보류 판정의 기록으로만 쓴다 |
| TERMINAL_UNSUCCESSFUL | 1 | 다시 만들지 않는다 |

- 인계 시점의 대기 상태는 다음과 같다.
  - 63개 중 의존성 없음 45, `WAIT_FIRST_THREE` 8, `WAIT_RECIPE_REVIEW` 10.
  - 예비 28개는 `WAIT_MAIN_GROUPS` 26, `WAIT_RECIPE_REVIEW` 2.
- 경로(smoke_key)는 28개다. 소스는 `p6_v1`이 26개, `recovery_v7`(CIFAR-100 QuEST-8 RQT)이 2개다.

## 2. 그대로 두는 것

- **슬롯 정의:** 원장 `slot`의 모든 필드를 그대로 쓴다. seed_id, target, family, bits, trigger, accuracy_floor, max_attempts, model_partition, quota_key가 여기에 들어간다.
- **시도 번호와 seed:** 시도 번호는 원장의 이전 시도 수에 이어서 붙인다(`next_ordinal`). 재시도 횟수를 0으로 되돌리지 않는다. seed는 `common.seed(seed_id, ordinal)`이며, 원장의 `next_seed`와 같은지 준비 단계에서 확인한다.
- **학습 코드:** 동결 소스 두 묶음을 쓴다. 소스 안의 학습 산술, 학습률, 에폭, 배치, 정확도·ASR 하한, 유효성 규칙, 배포 보정은 바꾸지 않는다. 시도 실행기도 A5000 `attempt.py`이고, 3절의 한 줄만 바꾼다.
- **보류와 대체 규칙:** A5000 `supervise.py`와 `recipe_review.py`의 규칙을 같은 뜻으로 옮긴다(5절).
- **데이터:** CIFAR-10, CIFAR-100, GTSRB의 NPZ와 분할 파일은 해시가 원장과 같아야 한다. `Data/datasets/main`의 파일이 셋 모두 일치하는 것을 2026-12-18에 확인했다. 실행 폴더에서는 심볼릭 링크로 읽기만 하고 Data에는 쓰지 않는다.

## 3. 바꾸는 것 (수신 서버 환경)

| 항목 | A5000 | 메인 2080 |
|---|---|---|
| run id | P6_A5000_20261210_001 | P6_QT_2080_20261218 (`runs/P6_QT_2080_20261218/`) |
| 소스 경로 | `/workspace/2027paper/runs/P6_A5000_20261210_001/sources/{p6_v1,recovery_v7}` | `runs/P6_QT_2080_20261218/sources/{p6_v1,recovery_v7}`. 번들에서 풀고 SOURCE.json의 파일 해시를 모두 확인한다 |
| 데이터 경로 | A5000 MVD 경로 | `runs/P6_QT_2080_20261218/data` → `Data/datasets/main`(링크) |
| 허용 GPU | 0–3 (`attempt.py` 단언문) | 3, 4, 5, 6, 7 (`attempt_2080.py`의 그 한 줄만 바꿈). 0–2는 쓰지 않는다 |
| GPU | RTX A5000 24 GB | RTX 2080 Ti 11 GB. 환경은 `ENVIRONMENT.json`에 기록한다(torch 2.4.0+cu118, cuDNN 9.1, TF32 꺼짐, 결정적 cuDNN) |
| Drive 송신 위치 | `CCB/P6_scaling_cohort` | `jun2080ti:CCB/P6_QT_2080_20261218/` (송신측 payload와 겹치지 않는 별도 폴더) |
| model_id | run 이름의 해시 | 같은 식이지만 run 이름이 달라서 값이 다르다. 학습 seed와는 관계없다 |

- A5000에서 측정한 학습 결과와 비트 단위로 같지는 않다. 다른 GPU에서 하는 새 시도이기 때문이다. 유효성은 같은 규칙으로 판정한다.

## 4. 실행 순서

1. **준비** (`prepare_2080.py`)
   - 번들 SHA256(`73ba7001…`)을 확인하고 실행 폴더에 푼다.
   - 두 소스의 SOURCE.json 파일 해시를 모두 확인하고, SOURCE.json 자체의 해시가 원장의 `source_manifest_sha256`와 같은지 본다.
   - 이전 시도 메타데이터 102개의 해시를 확인한다.
   - 소스 안의 A5000 절대 경로를 검사한다.
   - 데이터 링크와 해시를 확인한다.
   - 수신 계획 `plan.json`과 `ENVIRONMENT.json`을 쓴다.
2. **CPU 검사:** 각 시도는 학습 전에 CPU에서 연산 검사(`bindings.operation_check`)를 한다. 경로마다 smoke 시도가 이 검사를 처음 거친다.
3. **경로별 2080 smoke:** 28개 경로마다 축소 시도 1회를 한다(train 512, dev 128, eval 128, 시간 한도 1시간). 체크포인트가 저장되고 FP export가 일치해야 통과다.
   - 통과한 경로만 본학습한다.
   - 실패한 경로는 `SKIPPED_SMOKE_FAILED`로 기록하고, 다른 경로는 계속한다.
   - smoke에서 잰 GPU 예약 메모리의 최댓값을 그 경로의 메모리 추정으로 쓴다(6절).
4. **본학습:** 준비된 슬롯을 등록 우선순위(registered_priority, queue_index) 순서로 배정한다. 시도마다 시간 한도는 72시간이다(A5000 v20의 새 시도 한도).

## 5. 판정과 보류 규칙 (A5000과 같은 뜻)

- **끝난 슬롯(terminal):** VALID 시도가 있거나, 시도 수가 max_attempts에 이르렀거나, slot_status 파일이 있는 슬롯이다. 시도 수에는 원장의 이전 시도와 이 실행의 시도가 모두 들어간다.
- **같은 레시피 반복 보류 (`WAIT_RECIPE_REVIEW`):** 같은 레시피 키(소스, 데이터셋, 구조, 계열, 비트, 트리거 등)에서 INVALID가 2개 이상이고 VALID가 하나도 없으면, 새 시도를 넣지 않는다.
  - smoke, GENERATION_FAILED, BUDGET_STOPPED는 세지 않는다.
  - 원인별 개선 계획을 따로 등록하기 전까지 풀지 않는다. seed만 바꿔서 우회하지 않는다.
  - 인계 시점에 CIFAR-100 ResNet18 Tian4와 CIFAR-100 VGG16-BN QuEST-8이 이 상태다.
- **앞 세 개 실패 중단 (`SKIPPED_CONDITION`):** 묶음(quota_key)의 앞 세 주 슬롯(round 순서)이 모두 시도를 다 쓰고 모두 INVALID이면, 그 묶음의 나머지를 멈춘다.
- **`WAIT_FIRST_THREE`:** round가 3보다 큰 주 슬롯은 같은 묶음의 round 3 이하 주 슬롯이 모두 끝난 뒤에 시작한다.
- **예비 슬롯:** 아래를 순서대로 따진다.
  - QT 주 슬롯 81개가 모두 끝나야 시작한다(`WAIT_MAIN_GROUPS`). A5000에서는 이것이 계획 안의 모든 주 슬롯이었다. 수신측 원장에는 QT만 있으므로 QT 81개로 옮긴다. 이 81개에는 A5000이 마무리하는 3개도 들어간다.
  - 그 묶음의 주 슬롯이 모두 끝나야 시작한다(`WAIT_MAIN_CELL`).
  - 묶음의 VALID가 이미 주 슬롯 수 이상이면 쓰지 않는다(`SKIPPED_CONDITION`).
  - round 순서를 지킨다(`WAIT_SPARE_ORDER`).
  - 묶음의 VALID와 진행 중인 시도를 합친 수가 주 슬롯 수보다 작을 때만 시작한다.
- **A5000에서 마무리하는 3개** (P6-QT-c100-quanti4-s2·s3, P6-RQT-c100-quest8-s3)
  - A5000이 Drive에 올린 최종 결과를 확인해 `sender_outcomes/`에 기록하기 전까지는 끝나지 않은 것으로 본다.
  - 실패했고 시도가 남아 있으면 다음 시도 번호로 이어받는다. quest8-s3은 이것이 마지막 시도다.
- 중간 실패나 교체 결과를 성공으로 세지 않는다. 모든 시도의 기록을 남긴다.

## 6. GPU 배정 (사용자: "gpu를 나눠서 할당해서")

- **같이 도는 작업:** GPU 3–7에서는 절제 AB(`prediction_AB.md`)가 이미 돌고 있다. part c는 GPU마다 1개(약 2.1–2.3 GB)이고, part b는 끝나 가는 중이다.
- **배정 규칙**
  - AB가 도는 동안은 QT 학습을 GPU마다 1개까지만 둔다(AB와 연산을 반씩 나눔). AB가 끝나면 메모리가 맞는 GPU에 한해 2개까지 둔다.
  - 이 상한은 `runs/P6_QT_2080_20261218/GPU_CAP.json`에서 바꾸고, 바꿀 때마다 LOG에 남긴다.
- **메모리 조건:** GPU의 여유 메모리가 (경로 추정 + 700 MiB CUDA 문맥 + 1,024 MiB)보다 커야 시작한다.
  - 경로 추정은 2080 smoke에서 잰 예약 메모리 최댓값의 1.1배다. smoke 전에는 원장의 peak_mib를 쓴다. peak_mib는 A5000에서 잰 한 에폭 예약 메모리를 올림한 값이다.
  - 학습 중에 예약 메모리가 추정을 넘으면 그 경로의 추정을 높이고 기록한다. 돌고 있는 시도는 멈추지 않는다.
- GPU마다 1,024 MiB 이상을 비워 두는 규칙을 지킨다.

## 7. 예산

- **시간 추정:** A5000 시도 시간을 보면 GPU 공유 상태에서 Ma 1.3–1.9시간, QuEST 3.5–8.5시간, Tian 4–6시간, Qu-ANTI 8–10시간이 걸렸다.
  - 2080 Ti에서 AB와 공유하면 약 1.5배로 본다.
  - 바로 시작할 수 있는 45개의 첫 시도만 약 450 GPU시간이다. GPU 5개로 약 4일이다.
  - 재시도, `WAIT_FIRST_THREE`, 예비 슬롯은 여기에 더해진다.
- **한도:** 수신 감독 프로세스가 처음 시작한 때부터 7일로 한다. 이때는 첫 smoke 직전이며 `BUDGET_START.json`에 기록한다. smoke도 같은 시도 실행기를 쓰고, 실행기가 이 시각을 읽기 때문이다. 이 한도를 넘으면 새 시도를 넣지 않는다. 돌고 있던 시도는 남은 시간이 시도 한도가 된다.
  - 끝나지 못한 슬롯은 BUDGET_STOPPED로 기록한다. 모델 품질 실패로 세지 않는다.
  - 사용자가 언제든 줄이거나 멈출 수 있다.

## 8. 전달, 반입, 회신

- **전달:** 슬롯이 끝날 때마다 묶음을 만든다(VALID와 실패 모두).
  - 묶음은 A5000 `deliver.package_slot`과 같은 구조다. 시도별 JSON, 체크포인트, info.json, MANIFEST.csv, SOURCE.json(파일 해시 목록)이 들어간다. A5000 이전 시도의 메타데이터는 `sender_prior_attempts/`에 둔다.
  - 묶음을 `jun2080ti:CCB/P6_QT_2080_20261218/`에 `rclone copy --immutable --checksum`으로 올린다. 그다음 `rclone check --one-way --download`로 내려받아 확인한다.
  - 학습 소스 번들은 git에도 Drive에도 올리지 않는다.
- **Data 반입:** 기존 정규 절차(staging → SHA256 → Data 형식, 덮어쓰지 않음)로 하고, 원래 slot ID와 seed 계보를 유지한다.
- **회신:** 진행과 결과는 이 폴더의 LOG.md와 STATUS 파일로 커밋한다. push는 사용자가 요청할 때 한다.

## 9. 중단 규칙

- **경로 smoke 실패 또는 메모리 부족:** 그 경로만 멈추고 기록한다. 원인을 고치는 변경은 날짜를 붙인 덧붙임으로 등록한 뒤에 한다.
- **실행기 오류로 인한 GENERATION_FAILED:** A5000과 같이 시도로 센다. 같은 경로에서 두 번 나오면 그 경로를 멈추고 원인을 기록한다.
- **디스크 여유가 100 GiB보다 적을 때:** 새 시도를 넣지 않는다.

## 덧붙임 2026-12-18T04:01:16Z: 실행 전 취소

- 사용자: "그러면 그냥 우리는 원래 하던거 하고 a5000한테 다 만들라고 하자".
- 소스 번들을 받기 전에 취소했다. 수신 run, smoke, 본학습, 수신 행은 모두 0이다. 빈 run 폴더는 지웠다.
- QT는 A5000에 돌려준다([QT_HANDOFF_RETURN_20261218.md](../P6_scaling_cohort/QT_HANDOFF_RETURN_20261218.md)). 이 폴더의 계획과 코드는 기록으로만 남긴다.
