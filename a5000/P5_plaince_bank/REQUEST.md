# A5000 요청 P5: PlainCE 정상 참조 은행 (주 6칸 × 100)

작성 2026-12-09. 이 저장소의 에이전트가 A5000에서 실행합니다.

**사용자 승인 (2026-12-09):** "(a)로 주 6칸만 해서 P5 써줘. 나머지는 완료되면 시간 남았을 때 하자."
- 승인 범위는 이 문서에 적은 것입니다: smoke, 본 학습, 정해진 재시도, 예비 슬롯, rclone 업로드.
- TinyImageNet, GTSRB10, 독 없는 대조군 보충은 이 요청에 들어 있지 않습니다. 시간이 남으면 나중에 따로 요청합니다.
- 결과를 보고 범위를 늘리지 않습니다.

**A5000에서 하는 일과 하지 않는 일**
- 하는 일: 생성, 정확도 판정, 내보내기 일치 확인.
- 하지 않는 일: 탐지기, 기준선, 탐지 점수로 모델을 고르는 일(AGENTS.md).

**결과 전달:** rclone으로 Google Drive `CCB/P5_plaince_bank/`에 올립니다. 받는 쪽(2080 Ti 서버)이 SHA256과 검증을 거쳐 Data에 넣습니다.

## 1. 왜 필요한가

- 받는 쪽은 최종 탐지 파이프라인(v2.7)의 주 결과표를 "한 가지 학습법으로 만든 정상 모델"로 냅니다.
  - 칸(데이터셋 × 구조)마다 정상 100개의 점수로 문턱을 정하고 오경보를 잽니다.
  - 탐지 논문들의 관행과 같습니다. 정상은 설정마다 한 학습법으로 만들고 seed만 바꿉니다(BackdoorBench, FreeEagle, MM-BD, SPD; 받는 쪽 `experiments/ST27_final_pipeline/lit_benign_recipes.md`).
- 받는 쪽 Data의 기존 SGD_PlainCE 정상은 칸마다 20–50개이고, 9개 실행에서 모은 것입니다.
  - 그 실행들 사이에서 코드 버전, epoch 수(10 / 40 / 80), 데이터 파일이 다를 수 있습니다.
  - 그래서 평가용 100개는 이 요청에서 한 코드와 한 설정으로 새로 만듭니다.
  - 기존 PlainCE는 받는 쪽에서 설계용(방법 결정용)으로만 씁니다.

## 2. 무엇을 만드는가

| 칸 | 구조 | 변형 id | 본 슬롯 (PC) | 예비 슬롯 (PCX) | 정확도 하한 |
|---|---|---|---:|---:|---:|
| CIFAR-10 | ResNet18 | `plain` | 100 | 5 | .85 |
| CIFAR-10 | VGG16-BN | `plain-vgg` | 100 | 5 | .85 |
| CIFAR-100 | ResNet18 | `plain` | 100 | 5 | .65 |
| CIFAR-100 | VGG16-BN | `plain-vgg` | 100 | 5 | .62 |
| GTSRB | ResNet18 | `plain` | 100 | 5 | .90 |
| GTSRB | VGG16-BN | `plain-vgg` | 100 | 5 | .90 |
| **합계** | | | **600** | **30** | |

- 슬롯 목록은 `SLOTS.json`(630개)입니다. `make_slots.py`가 결정적으로 만들므로, 다시 돌리면 같은 파일이 나옵니다.
- 필드 이름은 P4 `SLOTS.json`과 같습니다.
- 정확도 하한은 P4 REQUEST 3.3의 값 그대로입니다.

## 3. 학습법 (모든 슬롯 같음)

- **코드와 설정:** P4 묶음 V의 `plain`(ResNet18) / `plain-vgg`(VGG16-BN) 슬롯과 **같은 학습 코드, 같은 설정**을 씁니다. P4 REQUEST 3.2의 SGD_PlainCE입니다.

  | 항목 | 값 |
  |---|---|
  | 초기화 | 처음부터 (사전학습 없음) |
  | optimizer | SGD lr .01, momentum .9, weight decay 5e-4 |
  | 스케줄 | 걸음마다 cosine, 전체 epoch에 걸쳐 |
  | epoch / batch | 40 / 128 |
  | 증강 | random crop (pad 4) + 좌우 뒤집기 (`training._gpu_aug`) |
  | 손실 | cross entropy |
  | 정밀도 | P4 V `plain` 슬롯과 같게 (AMP 설정 포함) |
  | 데이터 | 등록된 각 데이터셋의 전체 학습 분할 (P4 V와 같은 npz, 같은 split_base) |
  | 그래프 | 받는 쪽 탐지 그래프 (P4 V `plain` / `plain-vgg`와 같은 graph id) |

- 이 요청 안에서 슬롯마다 다른 것은 **seed 하나뿐**입니다.
  - seed는 P4와 같은 harness의 결정적 규칙으로 슬롯 id에서 정합니다.
  - 슬롯 id가 모두 새것이라 기존 모델과 겹치지 않습니다.
  - 정한 seed 값을 `info.json`에 남깁니다.
- 하이퍼파라미터를 칸이나 슬롯마다 바꾸지 않습니다. 정확도가 하한에 못 미쳐도 학습법을 고쳐 다시 만들지 않습니다(4절의 재시도만).
- 원래 코드를 고쳐야 하면 `adapted/` 사본과 diff를 남깁니다(P4 4절).

## 4. 순서, 판정, 재시도

- **우선순위:**
  - P5는 남은 P4 작업보다 먼저 돕니다. 진행 중인 P4 학습은 끝까지 두고, 비는 작업자부터 P5를 받습니다.
  - P4의 남은 슬롯은 P5가 끝난 뒤나 남는 GPU에서 이어 갑니다.
  - P5가 도는 동안 P4의 시간 예산 시계는 멈춘 것으로 셉니다.
- **stage 1 (PC 600):** 슬롯 순서대로 돌립니다. 목록은 seed 번호마다 6칸을 번갈아 놓았으므로, 예산이 끝나도 칸마다 비슷한 수가 남습니다.
- **판정:** F의 정확도(attack_validation)가 하한 이상이면 VALID입니다(P4 3.3의 "그 밖의 정상" 규칙).
- **시도:** 슬롯당 최대 3회, 첫 VALID에서 멈춥니다. 실패한 시도 기록도 모두 남깁니다.
- **stage 2 (PCX 30):** stage 1이 끝난 뒤, VALID가 100개에 못 미치는 칸만 모자란 수만큼 예비 슬롯을 seed 번호 순으로 돌립니다. 나머지 예비 슬롯은 `SKIPPED_CONDITION`입니다.
- **판정 이름:** P4와 같습니다(VALID, INVALID, GENERATION_FAILED, BUDGET_STOPPED, SKIPPED_SMOKE_FAILED, SKIPPED_CONDITION, SKIPPED_CAMPAIGN_BUDGET).
- **smoke:** 칸마다 첫 슬롯을 1 epoch로 돌려 내보내기와 strict load를 확인한 뒤 본 학습을 시작합니다. smoke 모델은 전달하지 않습니다.

## 5. 예산과 자원

- **예산:** 첫 P5 GPU 실행부터 **72시간**, 누적 작업자 **480시간** 중 먼저 닿는 쪽까지입니다.
- **어림:** 모델당 0.4–0.7 작업자시간이고, 600개면 240–420 작업자시간입니다.
- **한도에 닿으면:** 새 시도를 멈춥니다. 진행 중인 학습에는 종료 신호를 보내고 60초 유예 뒤 기록을 보존합니다(P4와 같음).
  - 끊긴 학습은 BUDGET_STOPPED, 시작하지 못한 슬롯은 SKIPPED_CAMPAIGN_BUDGET입니다.
  - 완료된 결과의 업로드는 한도 뒤에도 마칩니다.
- **자원 규칙(P4와 같음):** GPU당 최대 2작업자, GPU 여유 1,024MiB 이상, 저장공간 여유 100GiB 이상입니다. 외부 작업이나 다른 캠페인은 끝내지 않습니다.
- **재시작:** 컨트롤러가 끝나면 watchdog이 다시 띄웁니다. 재실행해도 완료 기록은 보존합니다.

## 6. 올릴 것

- **경로:** `CCB/P5_plaince_bank/<group>/<variant>/<seed id>/`
- **rclone:** `copy --immutable --checksum` 뒤에 `check --one-way --download`로 확인합니다. 기존 Drive 파일은 지우지 않습니다.
- **seed마다 (P4와 같음):**
  - `model.pt` (FP state dict, 받는 쪽 탐지 그래프에 strict load)
  - `info.json`: P4 필드 + 정한 seed 값 + 학습 코드 출처(P4 V `plain`과 같은 코드임을 커밋 해시나 파일 SHA256으로) + export_check (graph id, strict load, 최대 로짓 차) + F 정확도
  - `SOURCE.json`, `CHANGES.diff`(없으면 빈 파일), seed `MANIFEST.csv`, 시도 기록 전체(실패 포함)
- **묶음 단위:** 묶음마다 `MANIFEST.csv`(path, sha256, variant, seed id, status)를 둡니다.
- **먼저 올리는 것:** 이 요청, 예측, `SLOTS.json`을 `_registration/`에 둡니다.
- **종료 기록:** 전체 종료 결과는 `_status/<run>/complete.json`에 둡니다.
- **진행 기록:** 이 폴더의 `LOG.md`(UTC, 덧붙이기만)와 `receipts/`를 커밋합니다.

## 7. 받는 쪽이 할 일 (참고)

- **반입:** 스테이징 → SHA256 확인 → `Data/tools/verify_models.py`(정확도) → Data. P3·P4와 같은 반입 스크립트 방식입니다.
- **잠금:** 모든 P5 모델을 `hold_unopened = True`로 넣습니다.
  - v2.7 파이프라인을 고정하고 최종 측정의 사전 등록(prediction.md)을 커밋하기 전에는, 이 모델들을 탐지기나 파이프라인에 넣지 않습니다.
  - 방법을 정하는 데는 기존 PlainCE(설계용)만 씁니다.
- **분모:** 생성 결과 보고의 분모는 본 슬롯 600개입니다. 예비 슬롯은 따로 셉니다.
