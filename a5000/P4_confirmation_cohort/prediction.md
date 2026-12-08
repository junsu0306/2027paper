# P4 사전 예측과 중단 규칙

- 2026-12-06, 모든 P4 학습과 smoke 전에 커밋합니다. 사용자 승인은 REQUEST.md 첫 줄에 있습니다.
- 수량, 레시피, 자원 예산은 REQUEST.md와 SLOTS.json이 고정합니다.
- 이 예측은 **생성**에 대한 것입니다. 탐지 결과에 대한 예측은 받는 쪽 확인 실험(ST23)의 사전 등록에 따로 씁니다.

## 근거로 쓴 과거 생성률

| 근거 | 과거 생성률 |
|---|---|
| P2 B (Ma·Tian 비패치) | 31개 중 VALID 26. 실패 5개는 모두 WaNet, GTSRB 4 |
| P3 | QuEST W4A4 패치(적응 변형 포함) 16/16, QuEST Blend 3/3, SIG 2/2, WaNet 0/2. GTSRB EFRAP-QAT 정상 0/3. 그 밖의 정상·대조군 10/10 |
| 받는 쪽 Data | Qu-ANTI·Tian W4A4·Ma W4A4 패치 QCB는 세 데이터셋에서 모두 VALID가 있음. CIFAR-100 Tian W4A4 WaNet은 INVALID 4개 |

## 예측

1. **V QCB, `round` 1 (37칸)**
   - 31칸 이상(.85)에서 VALID를 예상합니다.
   - 실패 위험은 비패치 WaNet 2칸(P3 QuEST WaNet 0/2, P2 GTSRB WaNet 4/5 실패. CIFAR-10 Ma·Tian WaNet은 P2에서 5/6 VALID), CIFAR-100의 Tian W4A4·Qu-ANTI, VGG Qu-ANTI입니다.
   - 실패한 칸은 확인 코호트에서 그 칸이 빠졌다고 보고합니다. 트리거 세기나 하한을 바꿔 다시 만들지 않습니다.
2. **V 정상, `round` 1 (30칸)**
   - `qatefrap4`를 뺀 27칸 중 26칸 이상에서 VALID를 예상합니다.
   - `qatefrap4` 3칸은 2.2의 진단에 달려 있습니다. POCFILL 레시피를 재현하면 3칸 모두 VALID, 재현하지 못하면 0칸일 것입니다(중간 결과는 드물다고 봄).
3. **V 대조군 9칸:** 8칸 이상에서 VALID를 예상합니다.
4. **F**
   - N 2개는 모두 VALID를 예상합니다(같은 레시피의 다른 씨드가 P3에서 VALID).
   - GTSRB EFRAP-QAT 3개는 2번과 같은 조건입니다.
   - H Tian-8은 수정 뒤 smoke를 통과할 것으로 봅니다.
   - H의 QCB 4개(QuEST 2, Tian-8 2) 중 2개 이상이 VALID일 것으로 봅니다. P3 예측 4를 그대로 둡니다.
   - M은 control-s1이 VALID면 나머지 두 쌍을 돌립니다(P3 규칙).
5. **MB**
   - QuEST W4A4 QCB 4개 중 1개 이상 VALID를 예상합니다.
   - Tian INT8은 ReLU6를 유지한 qnnpack 배포 그래프를 만들 수 있는지가 먼저입니다. 만들지 못하면 SKIPPED_SMOKE_FAILED로 두고, 공격 실패로 세지 않습니다.
   - QAT-W4A4-IAO 정상 4개 중 3개 이상이 하한(.77 / .82)을 넘을 것으로 봅니다.
6. **예산**
   - stage 0–4(V 전부와 MB `round` 1)는 96시간 안에 끝날 것으로 봅니다.
   - stage 5–6의 일부(특히 H 96×96)는 예산 종료로 남을 수 있습니다. 시간 부족은 생성 실패로 해석하지 않습니다.

## 판정 전제와 중단 규칙

- **전제가 깨지는 경우:** 아래 중 하나라도 맞지 않으면 그 슬롯은 GENERATION_FAILED 또는 SKIPPED_SMOKE_FAILED입니다.
  - 데이터·분할 해시
  - 독 없음 tripwire
  - 해상도·클래스 수·양자화 경로
  - 탐지 그래프 strict load와 내보내기 일치
  - 예약 이미지 비사용
- **판정 분리:** 검증 실패(INVALID), 수치·실행 실패(GENERATION_FAILED), 조건부 생략(SKIPPED_*), 예산 종료(BUDGET_STOPPED, SKIPPED_CAMPAIGN_BUDGET)를 섞지 않습니다.
- **선택 금지:** 끝난 실패 모델의 최종 평가 점수를 보고 설정을 고르지 않습니다. 재시도는 정해진 씨드 규칙만 따릅니다.
- **final_evaluation 모델:** A5000에서 탐지기를 돌리지 않습니다. 받는 쪽은 ST23 사전 등록 뒤에만 이 모델들을 엽니다.
- **보고:** 분모는 요청 슬롯 132개입니다. 시도 수, 유효 수, 실패 수, 생략 수와 이유를 모두 넣습니다.

## 덧붙임 (2026-12-07T08:12Z): 묶음 NB 예측 (학습 전)

- **GTSRB10 데이터:** 0.2절대로 만들어집니다. 고른 10개 클래스는 모두 학습 이미지 500장을 넘습니다.
- **GTSRB10 정상 64개:** 60개 이상이 VALID일 것으로 봅니다.
  - 학습 이미지 5,000장으로도 GTSRB는 쉬운 과제라, 하한 .90을 넘을 것으로 봅니다.
  - QAT-W4A4-IAO 12개는 배포 정확도 하한 때문에 가장 위험합니다. 그래도 10개 이상을 예상합니다.
- **TinyImageNet 정상 23개:** 20개 이상이 VALID일 것으로 봅니다.
  - QAT-W4A4-IAO 5개는 받는 쪽 기존 3개의 정확도가 .551–.556로 하한 .55에 붙어 있어, 3개 이상만 예상합니다.
- NB가 예산을 다 쓰는 일은 없을 것으로 봅니다(어림 60–80 작업자시간). 판정 전제와 중단 규칙은 위와 같습니다.

## 덧붙임 (2026-12-08T03:13Z): 묶음 NB2 예측 (학습 전)

- **TinyImageNet 정상 48개 (대조군 3개 별도):** 42개 이상이 VALID일 것으로 봅니다.
  - QAT-W4weight 5개와 QAT-EFRAP 4개가 가장 위험합니다. IAO 정상이 하한 .55에 붙어 있었기 때문입니다. EFRAP 경로가 TinyImageNet에서 돌지 않을 수도 있습니다.
  - SGD-lr0.1-200ep 8개는 시간이 가장 길지만(개당 10–15시간), 정확도는 PlainCE보다 높을 것으로 봅니다.
- **TinyImageNet QCB:** ma8, quest4, tian8 모두 6 씨드 안에서 VALID 4개에 닿을 것으로 봅니다. P2 묶음 A에서 이 세 경로가 VALID 8/8이었습니다(Tian EFRAP만 INVALID).
- **GTSRB10 정상·대조군 45개:** 42개 이상이 VALID일 것으로 봅니다.
- **CIFAR-100·GTSRB LS 14개:** 모두 VALID일 것으로 봅니다.
- **시간:** NB2는 290–450 작업자시간입니다. 늘린 예산(168시간, 1,120 작업자시간) 안에서 NB와 NB2는 모두 끝날 것으로 봅니다.
