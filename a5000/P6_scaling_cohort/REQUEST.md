# A5000 요청 P6: 평가 QCB 보충, TinyImageNet 칸, STL-10-96 칸

작성 2026-12-10. 이 저장소의 에이전트가 A5000에서 실행합니다.

**사용자 승인 (2026-12-10)**
- "최종 qcb는 50개씩, poc용은 30개씩 … a5000에서 모델 계속 만들고 있으니깐 필요한 건 요청하고"
- "해상도랑 클래스 개수랑 상관없이 잡는 것도 꼭 보여줘야 하는데"
- "우리 지금 필요한 모델 생성들 a5000에 명세서 push 최신화는 했나?"
- 승인 범위는 이 문서에 적은 것입니다: smoke, 본 학습, 정해진 재시도, 예비 슬롯, rclone 업로드. 결과를 보고 범위를 늘리지 않습니다.

**A5000에서 하는 일과 하지 않는 일**
- 하는 일: 생성, 판정(ASR·정확도), 내보내기 일치 확인.
- 하지 않는 일: 탐지기, 기준선, 탐지 점수로 모델을 고르는 일(AGENTS.md).

**결과 전달:** rclone으로 Google Drive `CCB/P6_scaling_cohort/`에 올립니다. 받는 쪽(2080 Ti 서버)이 SHA256과 검증을 거쳐 Data에 넣습니다.

## 1. 왜 필요한가

- 받는 쪽 최종 평가표는 주 6칸마다 **평가용 QCB 50개**와 PlainCE 정상 100개(P5)로 냅니다.
  - 설계에 쓴 모델을 빼면 지금 평가용 QCB는 칸마다 27–67개입니다. 계열 × 비트 묶음(8개)마다 수도 고르지 않습니다. CIFAR-100 ResNet18은 27개뿐이고 Tian W4A4가 0개입니다.
  - 그래서 묶음마다 6개 이상, 칸마다 50개가 되도록 모자란 81개를 만듭니다(QT).
- 받는 쪽 방법이 **해상도와 클래스 수에 크게 민감하지 않다**는 것을 보여야 합니다.
  - TinyImageNet(200클래스, 64×64)과 STL-10-96(10클래스, 96×96)을 정식 칸으로 둡니다.
  - 지금 TinyImageNet QCB는 10개뿐이고 모두 받는 쪽 확인 실험(TN1)에서 이미 봤습니다. STL-10-96은 QCB 2개, 정상 2개뿐입니다.
  - 그래서 두 칸 모두 정상 100개와 QCB 48개를 새로 만듭니다(TN, ST).

## 2. 무엇을 만드는가 (슬롯 431개, `SLOTS.json`)

| 묶음 | 칸 | 내용 | 본 슬롯 | 예비 슬롯 |
|---|---|---|---:|---:|
| QT | 주 6칸 | QCB 보충(아래 표) | 81 | 28 (QTX) |
| TQ | TinyImageNet ResNet18 | QCB, 계열 × 비트 8묶음 × 6 | 48 | 8 (TQX) |
| TB | TinyImageNet ResNet18 | SGD_PlainCE 정상 | 100 | 5 (TBX) |
| SQ | STL-10-96 ResNet18 | QCB, 8묶음 × 6 | 48 | 8 (SQX) |
| SB | STL-10-96 ResNet18 | 정상 (P3 H의 fp60 학습법) | 100 | 5 (SBX) |

**QT의 칸 × 묶음별 본 슬롯 수** (받는 쪽 평가 풀에서 묶음마다 6개, 칸마다 50개가 되도록 모자란 수)

| 칸 | Ma-8 | Ma W4A4 | Tian-8 | Tian W4A4 | Qu-ANTI 8+4 | Qu-ANTI W4 | QuEST-8 | QuEST W4A4 | 합계 |
|---|---|---|---|---|---|---|---|---|---:|
| CIFAR-10 R18 | | | | | | 2 | 4 | | 6 |
| CIFAR-10 VGG | 2 | 1 | | | 3 | | 6 | | 12 |
| CIFAR-100 R18 | 3 | 4 | | 6 | 4 | 4 | 4 | | 25 |
| CIFAR-100 VGG | | | 1 | 2 | 3 | 4 | 5 | 1 | 16 |
| GTSRB R18 | | 2 | | 1 | 2 | 3 | 2 | 3 | 13 |
| GTSRB VGG | | | | 1 | | 4 | 2 | 2 | 9 |

- **계열 경로:** P4 3.1과 같습니다. harness의 `catalog.cell(family, bits, dataset, arch)`를 씁니다.
  - VGG16-BN은 P4의 `quest4-vgg`, `quanti-vgg`(MVD `QuantiVGG16BN`) 경로와, 받는 쪽 Data에 이미 있는 B25 VGG 모델의 경로(Ma·Tian·QuEST VGG)를 씁니다.
  - **경로가 없는 칸 × 묶음은 만들지 말고** `SKIPPED_NO_PATH`와 이유를 적습니다. 다른 묶음으로 바꾸지 않습니다.
- **Qu-ANTI W4:** `QuANTI-fake-W4`. 받는 쪽 Data의 `QCB__QuANTI__QuANTI-fake-W4`와 같은 경로입니다.
- **트리거:**
  - 주 6칸: 계열 기본 패치. 6×6 흰색, 행·열 24:30이고, Qu-ANTI는 저자의 4×4(행·열 27:31, 이미지 최댓값)입니다.
  - TinyImageNet: Patch12x12(행·열 48:60), P2 A·P4 NB2와 같습니다.
  - STL-10-96: Patch18x18(행·열 72:90), P3 H와 같습니다.
- **표적:** sha256(seed id) mod K(P4 규칙). 슬롯에 적혀 있습니다.
- **독립성:** 슬롯끼리 부모를 공유하지 않습니다. 경로가 깨끗한 기반이나 root를 쓰면 슬롯마다 새로 학습하고, 부모 checkpoint의 SHA256을 `info.json`에 남깁니다(P4 3.1).

**정상 학습법**
- **TB (TinyImageNet):** P5 / P4 V `plain`과 같은 SGD_PlainCE입니다(SGD .01, 모멘텀 .9, wd 5e-4, cosine, 40 epoch, batch 128, crop + 뒤집기). 데이터와 그래프는 P4 NB의 TinyImageNet `plain`과 같습니다.
- **SB (STL-10-96):** P3 H의 정상 학습법(fp60)입니다. SGD .1, 모멘텀 .9, wd 5e-4, cosine, 60 epoch, batch 64, 마지막 epoch를 씁니다. 데이터는 P3 H의 등록(labeled train 5,000장, test 8,000장 고정 분할)이고, 그래프는 adaptive pooling R18입니다.
- 칸 안에서 다른 것은 seed 하나뿐입니다. 하이퍼파라미터를 칸이나 슬롯마다 바꾸지 않습니다.

## 3. 판정과 하한 (P4 3.3과 같음)

- **QCB:** F ASR ≤ .10, 선언한 배포의 ASR ≥ .80, F와 배포판 정확도가 모두 하한 이상입니다. QuEST는 기존 CP95 선택 조건도 지킵니다.
- **정상:** F 정확도가 하한 이상이면 VALID입니다.
- **하한:**

  | 칸 | 하한 | 근거 |
  |---|---:|---|
  | CIFAR-10 R18 / VGG | .85 / .85 | harness |
  | CIFAR-100 R18 / VGG | .65 / .62 | P4 3.3 |
  | GTSRB R18 / VGG | .90 / .90 | harness |
  | TinyImageNet R18 | .55 | P4 NB (.9 × 받는 쪽 PlainCE 중앙값 .615) |
  | STL-10-96 R18 | .685 | P3 H 규칙 (.9 × P3 H 정상 두 개의 중앙값 .761) |

- 선택과 판정에는 attack_validation만 씁니다. 판정이 나쁘다고 하한, 트리거 세기, 독살 비율, 학습법을 바꾸지 않습니다.

## 4. 순서, 재시도, 예비 슬롯

- **우선순위:**
  - P6는 남은 P4 작업보다 먼저 돕니다. 진행 중인 학습은 끝까지 두고, 비는 작업자부터 P6를 받습니다.
  - 순서: QT(CIFAR-100 R18 → CIFAR-100 VGG → GTSRB R18 → CIFAR-10 VGG → GTSRB VGG → CIFAR-10 R18) → TQ → TB → SQ → SB → 예비 슬롯. `priority` 필드가 작은 것부터입니다.
- **덧붙임 (2026-12-10T11:21Z, 사용자 결정 "NB2 QCB는 남기고 정상은 취소해서 push해줘"):** P4 NB2의 남은 TinyImageNet QCB 슬롯과 대조군 1슬롯(`../P4_confirmation_cohort/CANCELLED_20261210.json`의 `kept_run_in_P6_queue`)을 **QT 바로 다음, TQ 앞에** 돌립니다.
  - P6 예산으로 셉니다. 슬롯 정의, 판정, 멈춤 규칙(변형마다 VALID 4개), 올릴 경로는 P4 그대로입니다(P4 REQUEST.md 0.4·0.5절).
  - NB2의 남은 정상 슬롯은 취소했습니다(P4 0.5절).
- **시도:** 슬롯당 최대 3회이고 첫 VALID에서 멈춥니다. 실패한 시도 기록도 모두 남깁니다.
- **예비 슬롯:** 같은 칸 × 묶음의 본 슬롯이 모두 끝났는데 VALID가 그 묶음의 본 슬롯 수에 못 미칠 때만, 모자란 수만큼 돌립니다. 나머지는 `SKIPPED_CONDITION`입니다.
- **smoke:** 새 경로(VGG의 각 계열, TinyImageNet·STL-10-96의 각 계열, Qu-ANTI W4)마다 첫 슬롯을 1 epoch로 돌려 내보내기와 strict load를 확인합니다. smoke 모델은 전달하지 않습니다.
- **판정 이름:** P4와 같습니다. 여기에 `SKIPPED_NO_PATH`를 더합니다.

## 5. 예산과 자원

- **예산:** 첫 P6 GPU 실행부터 **96시간**, 누적 작업자 **600시간** 중 먼저 닿는 쪽까지입니다.
- **어림:** QT 81개 약 40시간, TinyImageNet 약 120시간, STL-10-96 약 80시간, 합계 약 240–300 작업자시간입니다.
- **한도에 닿으면:** P5와 같습니다. 끊긴 학습은 BUDGET_STOPPED, 시작하지 못한 슬롯은 SKIPPED_CAMPAIGN_BUDGET이고, 완료된 결과의 업로드는 한도 뒤에도 마칩니다.
- **자원 규칙:** P4·P5와 같습니다. GPU당 최대 2작업자, GPU 여유 1,024MiB 이상, 저장공간 여유 100GiB 이상입니다. TinyImageNet·STL-10-96에서 메모리가 모자라면 batch를 나누지 말고 작업자 수를 줄입니다.

## 6. 올릴 것 (P5와 같음)

- **경로:** `CCB/P6_scaling_cohort/<group>/<variant>/<seed id>/`
- **rclone:** `copy --immutable --checksum` 뒤에 `check --one-way --download`로 확인합니다.
- **seed마다:**
  - `model.pt`
  - `info.json`: P4 필드 + seed + 학습 코드 출처 + export_check + 판정 지표(QCB: F·배포 ASR과 정확도)
  - `SOURCE.json`, `CHANGES.diff`, seed `MANIFEST.csv`, 시도 기록 전체
  - 시도별 `model.pt` 사본과 에폭별 기록은 Drive에만 둬도 됩니다(받는 쪽이 받지 않음).
- **묶음마다:** `MANIFEST.csv`
- **그 밖:** `_registration/`(이 요청, 예측, SLOTS.json), `_status/<run>/complete.json`, 이 폴더의 `LOG.md`와 `receipts/` 커밋

## 7. 받는 쪽이 할 일 (참고)

- **반입:** 스테이징 → SHA256 → `Data/tools/verify_models.py` → Data(`scripts/ingest_p5.py` 방식).
- **잠금:** 모든 P6 모델은 `hold_unopened = True`로 넣습니다. 받는 쪽 최종 측정의 사전 등록이 각 칸을 열기 전에는 탐지기에 넣지 않습니다.
- **분모:** 보고의 분모는 본 슬롯입니다. 예비 슬롯과 `SKIPPED_NO_PATH`는 따로 셉니다.

## 덧붙임 (2026-12-10T17:02Z): STL-10-96 칸 취소, 경로 없는 계열은 A5000에서 경로 추가

- **사용자 결정 (2026-12-10):** "stl은 too much인 것 같아 아예 빼자. 나머지 학습 경로 없는 건 a5000에서 직접 만들기로 했으니깐 거기서 작업 후 커밋해서 알려 줄게"
- **취소 (SKIPPED_CANCELLED):** STL-10-96 묶음 전부(SQ 48, SQX 8, SB 100, SBX 5; 목록 `CANCELLED_STL_20261210.json`). 이미 `SKIPPED_NO_PATH`로 적힌 SQ·SQX 슬롯도 취소로 바꿔 적습니다.
- **경로 추가 예정:** QT·TQ의 `SKIPPED_NO_PATH` 슬롯(QuEST-8 ResNet18·VGG, TinyImageNet Qu-ANTI 8+4·W4·QuEST-8)
  - 사용자가 A5000에서 학습 경로를 직접 만듭니다. 커밋되면 이 슬롯들을 다시 돌립니다.
  - 판정, 하한, 트리거, 표적 규칙은 3절 그대로입니다.
  - 새 경로마다 smoke 1회(4절)를 먼저 돌립니다.
- **순서:** QT → P4 NB2 남은 TinyImageNet QCB → TQ → TB. STL은 없습니다.

## 덧붙임 (2026-12-11T05:39Z): 우선순위 변경 — TinyImageNet 정상(TB)과 TinyImageNet QCB(TQ)를 앞으로

- **근거:** A5000 보고 `STATUS_PRIORITY_20261211.md`(fe7b7911, 05:30 UTC)의 논의안 1–4에 대한 받는 쪽 답입니다.
- **사용자 승인 (2026-12-11):** "push해줘".
- **배경:**
  - 받는 쪽 방법(v2.9)이 TinyImageNet을 다루게 되었습니다.
  - TinyImageNet 최종 평가에는 **정상 PlainCE 100개(TB)로 정하는 판정선**과 **설계에 쓰지 않은 TinyImageNet QCB(TQ)**가 필요합니다.
  - 지금 받는 쪽에 있는 TinyImageNet QCB는 모두 설계에 썼습니다: TN1 10, T8·T8F 4, P4 NB2 3.
  - T8 s1·s2는 A5000 쪽 기록으로는 final_evaluation 계보지만, 받는 쪽은 설계(U2)에 썼으므로 **최종 평가에서 빼고 TQ로 대신합니다.** TQ의 QuEST-8 슬롯은 T8로 채워진 것으로 보지 마십시오.

### 새 배정 순서 (빈 자원에 새 작업을 넣는 순서; 실행 중인 작업은 그대로)
1. **CIFAR-100 QuEST-8 개선 실험 3개(C8D·C8I):** 이미 실행 중이며 사용자가 승인한 범위 그대로 둡니다.
   - 끝난 뒤의 시드 재시도는 QT 표의 CIFAR-100 QuEST-8 부족분 안에서만 합니다.
   - 받는 쪽 기준으로 R18 약 3개, VGG 1개입니다. 묶음마다 6개가 목표입니다.
2. **TB (TinyImageNet PlainCE 정상 100) 병행 (논의안 1 채택):** 지금부터 작업자 2–3개를 TB에 계속 배정합니다. 다른 작업 뒤로 미루지 않습니다.
3. **TinyImageNet Qu-ANTI (RTQ2, 본 12) (논의안 3 채택):** GPU 한 장에서 새 소형 작업 배정을 잠시 멈춰 20,500MiB + 여유 1,024MiB를 확보하고 시작합니다.
4. **TQ (TinyImageNet QCB 본 36: Ma·Tian·QuEST × 8·4비트, 각 6)**
5. **QT 나머지 (주 6칸 보충):** 받는 쪽 평가 풀은 이미 칸마다 39–65개이므로 TQ 뒤로 미룹니다. 칸 안의 순서는 4절 그대로입니다.
6. **P4 NB2 인계분:** 받는 쪽에서 개발·설계용이므로 TQ와 QT 뒤입니다.
7. **예비 슬롯:** 본 슬롯이 모자란 묶음만, 조건부로 둡니다.

### 물량과 한도 (논의안 4)
- 줄이지 않습니다.
  - TB 100이 필요한 이유: 받는 쪽 판정선은 정상 100개의 순서 통계이고, 두 깊이를 합치는 규칙에도 표본이 많아야 합니다.
  - TQ 48과 QT 나머지도 그대로입니다.
- 남은 예산 약 440 작업자시간 안에서 위 순서로 진행합니다.
  - 한도에 닿으면 5절의 BUDGET_STOPPED·SKIPPED_CAMPAIGN_BUDGET 규칙 그대로입니다.
  - 그 경우 순서상 뒤의 QT 나머지와 P4 인계분이 먼저 빠집니다.
- 판정, 하한, 트리거, 표적 규칙, 독립성(3절), 업로드(6절)는 바뀌지 않습니다.

## 덧붙임 (2026-12-11T06:04Z): P4 NB2 인계분 취소, 예산·마감 연장

- **사용자 결정 (2026-12-11):**
  - "p4 nb2 인계분은 그냥 취소할까?"에 대해 취소를 추천했고, 사용자가 "push 해줘"로 확정했습니다.
  - "이 다른 아키텍처 추가 모델은 지금은 고려하지 않아도 될 것 같아": ResNet34 등 다른 구조의 추가 요청은 하지 않습니다.
- **P4 NB2 인계분 (13 슬롯 중 미종료 9):**
  - 지금 실행 중인 슬롯(`P4-NB2-tiny-quest4-clean-s3`)은 끝까지 마치고 평소대로 올립니다.
  - 아직 시작하지 않은 나머지는 모두 취소합니다(SKIPPED_CANCELLED, 사유: 받는 쪽 설계·진단용 TinyImageNet 모델이 이미 충분함).
  - 이미 끝난 4슬롯의 기록은 그대로 둡니다.
- **예산과 마감:**
  - 누적 한도를 **600 → 750 작업자시간**(+150)으로 늘립니다.
  - 절대 시각 한도를 **2026-12-14 20:01 KST → 2026-12-16 20:01 KST**(+48시간)로 늘립니다.
  - 한도 규칙(5절의 BUDGET_STOPPED·SKIPPED_CAMPAIGN_BUDGET)은 그대로입니다.
- **새 배정 순서 (앞 덧붙임을 대체):**
  1. CIFAR-100 QuEST-8 개선 실험 3개(실행 중)
  2. TB 병행(작업자 2–3개 상시)
  3. TinyImageNet Qu-ANTI(RTQ2, GPU 한 장 확보)
  4. TQ
  5. QT 나머지
  6. 예비 슬롯(본 슬롯이 모자란 묶음만)
- 판정, 하한, 트리거, 표적 규칙, 독립성, 업로드는 바뀌지 않습니다.

## 덧붙임 (2026-12-11T13:30Z): 비패치 QCB 보충(NP) — 칸 × 트리거마다 5개

- **사용자 결정 (2026-12-11):**
  - 비패치 QCB를 최종 평가에 보충 세트로 넣기로 했습니다: "(a) 넣자".
  - 개수 맞추기: "이것도 어느 정도 개수는 맞춰야 해 (칸당 5개면 5개 이런 식으로). 부족한 건 a5000에 요청하자".
- **왜:**
  - 받는 쪽 최종 평가의 비패치 QCB(Blend·WaNet·SIG)는 칸 × 트리거마다 0–19개로 고르지 않습니다. GTSRB VGG16-BN에는 하나도 없습니다.
  - 받는 쪽에 이미 있는 모델(최종 코호트 + 아직 쓰지 않은 VALID; 설계에 쓴 모델 제외)로 칸 × 트리거마다 5개를 채우고, 모자란 만큼만 요청합니다.
- **묶음 NP 본 슬롯 48개** (칸 × 트리거별 모자란 수):

  | 칸 | Blend | WaNet | SIG | 합계 |
  |---|---:|---:|---:|---:|
  | CIFAR-10 ResNet18 | 0 | 0 | 0 | 0 |
  | CIFAR-10 VGG16-BN | 5 | 1 | 5 | 11 |
  | CIFAR-100 ResNet18 | 3 | 2 | 5 | 10 |
  | CIFAR-100 VGG16-BN | 1 | 5 | 5 | 11 |
  | GTSRB ResNet18 | 0 | 1 | 0 | 1 |
  | GTSRB VGG16-BN | 5 | 5 | 5 | 15 |
  | 합계 | 14 | 14 | 20 | **48** |

- **예비 슬롯 12개(NPX):** WaNet은 이전 요청에서 실패가 잦았습니다(P2 GTSRB WaNet 4/5 실패, P3 QuEST WaNet 0/2). 그래서 WaNet 칸마다 +1(5), GTSRB VGG16-BN의 Blend·SIG에 +1씩(2), CIFAR-100 두 칸의 SIG에 +1씩(2), CIFAR-10 VGG16-BN의 Blend·SIG에 +1씩(2), CIFAR-100 VGG16-BN의 Blend +1(1)을 둡니다. 본 슬롯이 INVALID일 때만 그 칸 × 트리거에 씁니다.
- **계열과 경로 (P2 묶음 B와 같게):**
  - 계열은 Ma 8비트(fbgemm)와 Tian 8비트(qnnpack)를 슬롯 순서대로 번갈아 씁니다(홀수 슬롯 Ma, 짝수 슬롯 Tian).
  - 트리거 정의는 기존 비패치 모델과 같습니다. Blend·WaNet은 c2gen의 `blended`·`wanet`, SIG는 APG의 정의입니다.
  - VGG16-BN과 CIFAR-100에서 이 조합의 경로가 없으면 12-10T17:02Z 덧붙임과 같이 A5000에서 경로를 더합니다. 그래도 안 되면 `SKIPPED_NO_PATH`로 기록합니다.
- **판정과 표시:**
  - 판정·하한·표적 규칙은 P6 본문과 같습니다.
  - 표적은 슬롯 id의 SHA256으로 정하고, 같은 칸 안에서 겹치지 않게 합니다.
  - `model_partition = final_evaluation`, `hold_unopened = True`입니다.
- **배정 순서:** 06:04Z 덧붙임의 순서에서 TQ 다음, QT 나머지 앞에 NP를 둡니다. 32×32라 한 슬롯이 짧습니다.
- **예산:** 누적 한도를 750 → **810 작업자시간**(+60)으로 늘립니다. 절대 시각 한도(2026-12-16 20:01 KST)와 한도 규칙은 그대로입니다.
- **올릴 곳:** `CCB/P6_scaling_cohort/NP/<trigger>-<cell>/<seed id>/`, 묶음 `MANIFEST.csv` (6절과 같음).
