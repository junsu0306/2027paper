# A5000 요청 P8: P6 보충 슬롯 중 Drive에 없는 것 (32×32 QT/RQT 13개, 비패치 NP 8개)

작성 2026-12-22. 이 저장소의 에이전트가 A5000에서 실행합니다.

**사용자 (2026-12-22):** "이 작업은 a5000에서 할거라 지금 드라이브에 없는것 기준으로 몇개가 더 필요한지 내역까지 포함해서 push 해줘"

- **이 요청이 하는 일:** P6에서 계획한 본 슬롯 가운데, 2026-12-22T05:35Z에 Drive에 VALID 모델이 없는 것만 다시 만듭니다.
  - 새 계열, 새 칸, 새 트리거는 없습니다.
  - 슬롯 정의(계열, 레시피, 트리거, 표적, 정확도 하한, 판정)는 P6 것을 그대로 씁니다.
- **예산과 마감:** 사용자가 A5000 실행 때 정합니다.
  - 32×32 한 시도는 P6 실적으로 약 0.5–1.5 작업자시간입니다. 21슬롯을 슬롯마다 최대 3시도 하면 약 30–60 작업자시간입니다.
- **P6과의 관계:**
  - P6은 2026-12-22 20:01 KST(11:01Z)에 끝납니다.
  - 그때까지 Drive에 VALID로 올라온 슬롯은 이 목록에서 뺍니다. 시작 전에 A5000 원장과 Drive를 확인합니다(3절).
  - 받는 쪽도 마지막 받기 뒤 이 목록을 다시 계산해 push합니다(`make_shortfall.py`).

## 확인 2026-12-22T11:22:27Z (A5000 마감 뒤): 목록 확정, 21개 그대로

- 마감(2026-12-22 11:01Z) 뒤인 11:13Z에 Drive를 읽기 전용으로 다시 나열했습니다(`runs/P6_ingest_20261222/cutoff_record.json`).
  - 05:35Z 뒤에 바뀐 MANIFEST.csv가 없습니다. 가장 늦은 model.pt는 2026-12-21T19:47Z입니다.
  - 그래서 `drive_status_20261222T0535Z.json`이 마감 때 상태와 같고, `SHORTFALL.json`(21개)이 최종입니다. 다시 계산해도 같습니다(`make_shortfall.py`).
- 3절의 "시작 전 확인"은 그대로 둡니다. A5000 원장에만 있고 Drive에 없는 VALID가 있으면 건너뜁니다.

## 1. 기준과 계산

- **기준 계획:**
  - 32×32 보충: `../P6_scaling_cohort/QT_2080_HANDOFF_20261218.json`의 QT/RQT 109슬롯(본 81, 예비 28)
  - 비패치 보충: `../P6_scaling_cohort/NP_SLOTS_20261212_v2.json`의 NP 61슬롯(본 49, 예비 12)
- **Drive 상태:** `drive_status_20261222T0535Z.json`. 2026-12-22T05:35Z에 `CCB/P6_scaling_cohort`의 씨드별 MANIFEST.csv를 rclone lsf로 나열하고, 받는 쪽 survey(`scripts/ingest_p6.py survey`)로 상태를 읽었습니다. QT 반환 경로 `QT_return_v27/`도 같은 슬롯 id로 셉니다.
- **규칙:** 묶음(quota_key)마다 모자란 수 = 본 슬롯 수 − 그 묶음의 VALID 수(본 + 예비).
  - 모자란 수만큼 VALID가 없는 본 슬롯을 슬롯 순서대로 다시 만듭니다.
  - 그 묶음에서 쓰지 않은 예비 슬롯은 예비로 남깁니다.
- **결과:** `SHORTFALL.json`(`make_shortfall.py`가 결정적으로 만듦)

## 2. 모자란 슬롯 (21개)

### 2.1 32×32 QT/RQT 보충: 13개, 모두 QuEST-8 (IAO W8A8)

| 묶음 | 칸 | 본 | Drive VALID | 모자람 | 다시 만들 슬롯 (지금 Drive 상태) |
|---|---|---:|---:|---:|---|
| QT_cifar10_vgg16bn_quest8-vgg | CIFAR-10 VGG16-BN | 6 | 0 | **6** | P6-QT-c10-quest8-vgg-s1–s6 (2080 인계 뒤 반환됐으나 VALID 없음) |
| QT_gtsrb_vgg16bn_quest8-vgg | GTSRB VGG16-BN | 2 | 1 | **1** | P6-QT-gtsrb-quest8-vgg-s2 (반환 뒤 VALID 없음; 같은 묶음 INVALID 1) |
| RQT_cifar100_resnet18_quest8 | CIFAR-100 ResNet18 | 4 | 3 | **1** | P6-RQT-c100-quest8-s3 (INVALID) |
| RQT_cifar100_vgg16bn_quest8-vgg | CIFAR-100 VGG16-BN | 5 | 0 | **5** | P6-RQT-c100-quest8-vgg-s1–s3 (GENERATION_FAILED), s4–s5 (반환 뒤 VALID 없음) |

### 2.2 비패치 NP 보충: 8개, 모두 WaNet (Ma 8비트 fbgemm / Tian 8비트 qnnpack 번갈아)

| 묶음 | 칸 | 본 | Drive VALID | 모자람 | 다시 만들 슬롯 (지금 Drive 상태) |
|---|---|---:|---:|---:|---|
| NP_c100-vgg_wanet | CIFAR-100 VGG16-BN | 5 | 4 | **1** | P6-NP-wanet-c100-vgg-s026 (Tian, INVALID) |
| NP_gtsrb-r18_wanet | GTSRB ResNet18 | 2 | 0 | **2** | P6-NP-wanet-gtsrb-r18-s033 (Ma, INVALID), s061 (Ma, 없음) |
| NP_gtsrb-vgg_wanet | GTSRB VGG16-BN | 5 | 0 | **5** | P6-NP-wanet-gtsrb-vgg-s039 (Ma, INVALID), s040 (Tian, INVALID), s041–s043 (없음) |

- 슬롯마다 표적, 트리거, 하한, 레시피는 `SHORTFALL.json`의 `missing_main_slots`에 있습니다.
- 예비 슬롯은 `spare_slots`에 있습니다.

### 2.3 이미 충분한 것 (만들지 않음)

- QT/RQT의 나머지 24묶음은 본 슬롯 수만큼 VALID가 있습니다.
- NP의 나머지 10묶음(Blend·SIG 전부, WaNet CIFAR-10 VGG16-BN·CIFAR-100 ResNet18)도 마찬가지입니다.
- TinyImageNet(TQ/RTQ)과 정상 은행(TB)은 이 요청에 들어 있지 않습니다.

## 3. 실행 규칙 (P6과 같은 뜻)

- **시작 전 확인:** A5000 원장과 Drive를 보고, P6 마감까지 VALID가 된 슬롯은 건너뜁니다(`SKIPPED_ALREADY_VALID`로 기록).
- **시도 번호와 seed:** P6 원장의 이전 시도 수에 이어 붙입니다. 시도 수를 0으로 되돌리지 않습니다.
  - seed는 P6 규칙 그대로(`common.seed(seed_id, ordinal)`)입니다.
  - 이 요청에서 슬롯마다 최대 3시도입니다.
- **판정:** P6과 같습니다.
  - QCB 정의: F ASR ≤ .10, 배포 ASR ≥ .80
  - 정확도 하한: 슬롯의 `accuracy_floor`
  - 내보내기 일치
  - `model_partition = final_evaluation`, `hold_unopened = True`
- **레시피 검토 (P6 5절과 같은 뜻):** 같은 레시피 키에서 INVALID가 2개 이상이고 VALID가 없으면, seed만 바꿔 다시 시도하지 않습니다. 원인별 개선안을 먼저 적어 커밋한 뒤 시도합니다.
  - 지금 이 상태: GTSRB VGG16-BN WaNet(INVALID 2, VALID 0). GTSRB WaNet은 P2에서도 5개 중 4개가 실패했습니다.
  - CIFAR-100 VGG16-BN QuEST-8은 P6에서 레시피 검토 대기였고, GENERATION_FAILED 3입니다.
  - 개선안이 바꿔도 되는 것: 공격 학습 쪽 설정(에폭, 독 비율, 손실 가중치, 학습률). 바꾸면 안 되는 것: 트리거 종류와 정의, 노린 배포 레시피, QCB 정의, 정확도 하한, 표적 규칙.
- **하지 않는 일:** 탐지기, 기준선, 탐지 점수로 모델을 고르는 일(AGENTS.md).

## 4. 결과 전달

- **올릴 곳:** `CCB/P8_supplement_shortfall/<P6 묶음 폴더>/<variant>/<seed id>/`. 예: `QT/quest8-vgg/…`, `RQT/quest8-vgg/…`, `NP/wanet-gtsrb-vgg/…`.
- 씨드별 `MANIFEST.csv` 형식과 파일 구성은 P6과 같습니다.
- 받는 쪽은 SHA256과 검증을 거쳐 Data에 넣습니다.
- **받는 쪽 평가에서의 위치:** A5000 마감(2026-12-22 11:01Z) 뒤에 올라오는 모델입니다. 그래서 `prediction_FE.md` 10절에 따라 "마감 뒤 세트"(`final_cohort_v3_post*.json`)로 따로 재고 보고합니다. FE 표와 합산 표에는 넣지 않습니다.
