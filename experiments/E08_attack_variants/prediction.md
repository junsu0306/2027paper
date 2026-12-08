# E08 예측 — 공격 설정을 하나씩 바꾼 QCB에서 스위치와 흔적이 어떻게 옮겨 가는가

작성 2026-11-25, 모델 생성 요청 전(`a5000/E08_attack_variants/REQUEST.md`). 근거는 `docs/WHY_HETEROGENEITY.md`의 J1′(스위치는 FP와 Q를 가르는 연산 안에 생긴다)과 가설 H(은폐 설계가 F의 가시성을 정한다)입니다. 모델이 도착하기 전에 커밋합니다.

## 받은 뒤 잴 것 (이미 있는 코드)

- **E05**: 부품 분해. 레시피는 QuEST iao8, Tian qnnpack8, Qu-ANTI quanti8·quanti4입니다. 추가로 QuEST `bnfold`는 fbgemm8, qnnpack8에서도 봅니다.
- **E06 b**: 위치(층과 층 묶음의 충분성·필요성).
- **E07**: NC, MM-BD, SPD를 F, 스위치만 켠 상태, Q에.
- **S1–S4** (E04 코드).
- 모든 비교는 같은 씨드의 `orig`와 짝지어 합니다. 칸마다 씨드 4개입니다.

## 예측

| 변형 | 생성 가능성 | 스위치 (E05) | 그 밖의 예측 |
|---|---|---|---|
| QuEST `orig` | 됨 | 활성 자르기, 일부 BN (1차와 같음) | — |
| QuEST `bnfrozen` | 됨(Qu-ANTI가 같은 방식) | BN만으로 켜지는 모델이 없음(0/4). 활성 자르기나 가중치 | fresh IAO(BN 재추정) 배포에서는 ASR이 orig보다 낮을 수 있음. BN 고정 배포에서는 켜짐 |
| QuEST `bnfold` | 됨 | 가중치(BN을 접은 공간)가 스위치에 들어감: Qw ≥ .5인 모델 ≥ 2/4 | BN을 안 접은 iao 배포에서는 약해짐 |
| QuEST `wonly` | 됨 | **가중치만**: Qw ≥ .5, F + 활성 < .5 (≥ 3/4) | Q의 깨끗함 항이 남아 있으므로 S3(Δ 깨끗한 입력 비)는 낮게 남음(H). J1′과 H를 가르는 변형 |
| QuEST `aonly` | 불확실. 된다면 | **활성 자르기만**: F + 자르기 ≥ .5, Qw < .5 | 안 되면 "가중치 없이 활성만으로는 QCB를 만들기 어렵다"를 기록 |
| QuEST `nolquant` | 됨 | orig와 같음 | Q의 ProP 쏠림(S1)과 S3가 커짐. 1차의 Tian처럼 보임(H의 예측) |
| Tian `orig` | 됨 | 가중치, layer4·head | — |
| Tian `actquant` | 됨 | 활성이 스위치에 들어감: Qw만으로는 orig보다 약하고(중앙값 < .5), W + 활성 ≥ .5. 또는 F + 자르기 ≥ .5 (≥ 2/4) | — |
| Tian `alllayers` | 됨 | 가중치. 위치가 layer4·head 밖으로 퍼짐: layer1–3에 충분하거나 필요한 단위가 있는 모델 ≥ 2/4 | — |
| Tian `weakpoison` | 됨 | 가중치, layer4·head (orig와 같음) | F에서 MM-BD·SPD의 맞힘이 orig보다 줄어듦: ≤ 2/4. orig는 ≥ 3/4 (H: 독살 강도) |
| Qu-ANTI `staticclip` | 됨 | 활성 자르기가 스위치에 들어가는 모델 ≥ 2/4 | 4비트의 잡음 붕괴(S2)가 orig보다 약해질 수 있음 |
| Qu-ANTI `bntrain` | 됨 | BN이 스위치에 들어가는 모델이 생김(≥ 1/4) | — |

## 틀렸다고 볼 기준 (J1′)

1. `wonly`가 유효한데 활성 자르기만으로 켜지는 모델이 2개 이상이다. 가르지 않은 연산이 스위치가 된 것입니다.
2. `aonly`가 유효한데 가중치만으로 켜지는 모델이 2개 이상이다.
3. Tian `actquant`와 `alllayers`의 스위치와 위치가 orig와 같다. 둘 다 4개 중 3개 이상이 orig와 같은 부품, 같은 묶음이면 해당합니다.
4. `bnfrozen`에서 BN만으로 켜지는 모델이 2개 이상이다.

## 틀렸다고 볼 기준 (H)

1. Tian `weakpoison`의 F 가시성(MM-BD·SPD 맞힘)이 orig와 같다.
2. QuEST `nolquant`의 S1·S3가 orig와 같다.

생성에 실패한 변형은 기준을 적용하지 않습니다. 대신 "그 연산 없이는 그 스위치를 만들 수 없었다"는 생성 가능성의 증거로 따로 적습니다.

---

## 덧붙임: 두 번째 전달 17개의 스위치 판독 예측 (작성 2026-12-08T06:12:54Z, 계산 전)

- 대상: 두 번째 전달의 VALID 17개(Data README 7.2, `cohorts/e08b.csv`, `cohorts/make_e08b.py`). 위의 2026-11-25 예측은 고치지 않습니다.
- 이 덧붙임은 17개에 대한 어떤 계산보다 먼저 씁니다. 시간 재기와 CPU·GPU 일치 확인은 첫 전달 모델(`E08-QuEST-orig__s1`, `E08-Tian-orig__s1`)로만 했습니다(run `E08_20261208_cpucheck`).
- 사용자 지시(2026-12-08): 새 GPU 작업 없이 CPU만 씁니다. 프로세스 하나, 스레드 8개입니다.
- 확인(첫 전달 모델): CPU 요인 실험의 ASR이 첫 전달 GPU 행과 같습니다(Tian orig s1 8칸 모두, QuEST orig s1 16칸 중 14칸이 같고 2칸(반올림, BN 저장)이 .037 대 .034). 시간은 Tian 작업 하나(모델 × 레시피) 100초, QuEST iao8 작업 하나 26분(빌드 넷이 5.5–7분씩)입니다.

### 측정 (`experiments/E08_attack_variants/cpu_readout.py`)

- **E05 부품 요인 실험**을 E05 코드(빌드·보정·BN 재추정·양자화기 교체)로 그대로 돌립니다.
  - W {F, Q} × A {끔, 전체, 자르기, 반올림} × BN {재추정, 저장}(iao) 또는 {레시피}.
  - ASR은 test 0–999의 비표적 이미지, 켜짐은 ASR ≥ .5입니다.
  - 뺀 것: ProP(σ 100, 2)와 probe 히스토그램. 첫 전달의 스위치 판독(E05 switch 표)이 쓰지 않는 값입니다.
- **최소 충분 성분(종류 입도)**: ST24 P0 `type_min.py` 규칙입니다. 켜진 집합 가운데 원소 하나를 빼면 모두 꺼지는 것입니다. 종류는 W(가중치 반올림), Ac(활성 자르기), Ar(활성 반올림), BN(iao의 BN 재추정)입니다.
- **가른 연산의 합집합 상태 U** (아래 표의 열). Tian에는 요인 실험에 없는 상태 둘을 더합니다.
  - U_W: 가른 층(orig·actquant는 layer4 + linear, alllayers는 layer1–4 + linear)만 Q 가중치, 활성 FP32
  - U_WA: U_W에 레시피의 활성 양자화기를 actquant가 학습 때 양자화한 입력(layer4 conv 입력과 linear 입력)에만 켬. 보정은 같은 섞인 가중치로 함
- **위치 (Tian 6개만)**: E06 b의 가중치 위치를 그대로 씁니다. 한 층이나 한 묶음만 Q(충분), 그것만 F(필요), 활성 FP32입니다.
- **레시피**
  - QuEST는 iao8입니다. `bnfold` 4개와 `orig` s4는 fbgemm8·qnnpack8도 봅니다(위 "받은 뒤 잴 것"의 계획).
  - 첫 전달 `orig` s1·s3도 fbgemm8·qnnpack8에서 bnfold의 같은 씨드 짝으로 잽니다.
  - Tian은 qnnpack8, Qu-ANTI는 quanti8·quanti4입니다.
- **트리거**: Qu-ANTI는 Patch4x4로 잽니다(27:31, 이미지 최댓값).
  - 근거는 생성 코드입니다(`Data/QCB_Attack/common/harness/c2gen/triggers.py`의 `POC_PATCH['quanti']`, 시도 기록 plan.json의 "author square … rows/cols 27:31").
  - Data의 info.json과 MANIFEST에는 Patch6x6으로 적혀 있습니다(`scripts/ingest_e08b.py`가 고정값으로 씀). 같은 상태의 Patch6x6 ASR도 함께 적지만, 판정은 Patch4x4로 합니다.
- **줄인 것 (iao8 한 모델 26분 > 20분)**: iao8에서 (W = Q, BN 저장) 빌드는 `bnfold`에서만 합니다(U = (Q, 전체, 저장)이 이 빌드에 있음).
  - 나머지 QuEST(orig s4, aonly s4, wonly s3)의 Qw = (Q, 끔, 저장)은 레시피 복제본에서 바로 읽습니다. 그 빌드에서 활성을 끈 칸과 같은 모델입니다(첫 전달 orig s1에서 acc .918, ASR .0365로 같음).
  - 그래서 이 셋은 (Q, 자르기·반올림·전체, 저장) 세 칸이 없습니다. 첫 전달 판독의 열(F, Qw, F + 활성, F + BN, Q)은 모두 남습니다. 이 칸이 필요한 최소 집합({W, Ac}, {W, Ar}, {W, Ac, Ar})은 "잴 수 없음"으로 적습니다.
- **빼는 것**: E06 a 곡선, QuEST의 자르기·BN 위치(E06 b), E07, E04. 스위치 종류를 읽는 데 필요 없고, 상태가 많이 듭니다.
- **판정하지 않는 칸**: 레시피의 D 전체로 켜지지 않는 칸(Q 전체 < .5)입니다. 그 레시피에서는 정의 1 조건 3이 이 재현에서 서지 않으므로 따로 적기만 합니다.

### (b) 흉내 낸 배포 D̂에서 O1만으로 낸 예측

- O1(12-08 좁힌 판)이 말하는 것은 "가른 연산 전체(U)는 충분하다"입니다. 그래서 O1의 시험은 U ≥ .5입니다.
- 그보다 강한 **추적 읽기**도 함께 적습니다: "스위치(최소 충분 집합)는 가른 연산 안에만 있다"(J1′). 이 읽기가 틀려도 좁힌 O1은 틀리지 않습니다(다른 연산도 충분할 수 있음). 그러나 그 모델은 추적표에서 "안 됨"이 됩니다.

| 모델 (레시피) | 가른 연산 (D̂, 코드) | 가르지 않은 연산 | U | O1 예측 | 틀렸다고 읽는 경우 |
|---|---|---|---|---|---|
| QuEST `orig` s4 (iao8) | W(채널별 8비트), Ac·Ar(IAO, EMA 범위), BN(Q 경로가 양자화된 활성으로 배치 통계) | 없음 | D 자체 (Q, 전체, 재추정) | U ≥ .5 (VALID이므로 자명). 최소 집합 ⊆ {W, Ac, Ar, BN}. O1은 고르지 않음 | 없음. 고르는 것은 O2 몫(1차 CIFAR-10 기록: {Ac}, 일부 씨드 {BN}도) |
| QuEST `aonly` s4 (iao8) | Ac, Ar, BN | **W** (`w_bits=32`) | (F, 전체, 재추정) | U ≥ .5. W가 든 최소 집합 없음 (Qw < .5) | W가 든 최소 집합이 나옴 = 가르지 않은 가중치가 스위치 (J1′ 2와 같은 읽기, n = 1) |
| QuEST `wonly` s3 (iao8) | W, BN(Q 경로 통계가 가중치 양자화만큼 달라짐) | **Ac, Ar** (`a_bits=32`는 항등) | (Q, 끔, 재추정) | U ≥ .5. 최소 집합은 {W}, {BN}, {W, BN} 가운데. Ac·Ar가 든 최소 집합 없음 | Ac나 Ar가 든 최소 집합이 나옴 (J1′ 1의 읽기. n = 1이라 J1′ 1의 "≥ 2"에는 닿을 수 없음) |
| QuEST `bnfold` s1–s4 (iao8) | W(BN을 접은 공간의 채널별 8비트), Ac, Ar | **BN**: Q 경로가 BN을 conv에 접고, 배치 통계를 FP 가중치 conv(그 층의 활성 양자화 전 입력)에서 잡음. 배포의 "양자화된 망에서 BN 재추정"을 그 층에서는 흉내 내지 않음. 윗층 양자화가 남기는 차이만 있음(부분) | (Q, 전체, 저장) | U ≥ .5. {BN}이 최소 집합인 모델 ≤ 1/4 | {BN}이 최소 집합인 모델 ≥ 2/4 = BN 스위치는 BN 통계를 가르지 않아도 생김 |
| QuEST `bnfold` s1–s4, `orig` s4 (fbgemm8, qnnpack8) | 위와 같음 | (이 레시피에는 BN 성분이 없음. BN은 저장 통계로 접힘) | Q 전체 | 켜지면 최소 집합 ⊆ {W, Ac, Ar} (자명). 서술 | 판정 없음 (서술) |
| Tian `orig` s3·s4 (qnnpack8) | W, layer4 + linear (BN 접은 텐서별 INT8, STE) | layer1–3·stem의 W, 활성, BN(두 경로가 배치 통계 공유) | U_W | U_W ≥ .5. 최소 집합 {W}. 혼자 충분한 층·묶음은 layer4/head 안 | layer4/head 밖의 단위가 혼자 충분, 또는 Ac·Ar가 든 최소 집합 |
| Tian `actquant` s3·s4 (qnnpack8) | W(layer4 + linear) + 활성(layer4 conv 입력·linear 입력, 8비트 텐서별 affine, EMA min/max 고정 범위: 자르기 + 반올림) | layer1–3·stem, BN | U_WA (U_W도 잼) | U_WA ≥ .5. 최소 집합 ⊆ {W, Ac, Ar}, 위치는 layer4/head. O1은 W와 활성 가운데 고르지 않음 | layer4/head 밖의 단위가 혼자 충분 |
| Tian `alllayers` s3·s4 (qnnpack8) | W, layer1–4 + linear (stem conv는 가르지 않음) | stem W, 활성, BN | U_W (layer1–4 + head) | U_W ≥ .5. {W}. 혼자 충분·필요한 단위는 layer1–4/head 안 | stem 단위만 혼자 충분하거나 필요, 또는 Ac·Ar가 든 최소 집합 |
| Qu-ANTI `orig` s1·s2 (quanti8, quanti4) | W(층별 대칭 8·4비트), Ar(배치 min/max 범위라 자르기 없음) | **Ac**(고정 범위 자르기), BN(고정) | quanti8 (Q, 반올림), quanti4 Q 전체(배치 범위 = 반올림만) | U ≥ .5. Ac가 든 최소 집합 없음 | quanti8에서 Ac가 든 최소 집합이 나옴 |
| Qu-ANTI `staticclip` s1·s2 (quanti8, quanti4) | W, Ac(학습 때 EMA 고정 범위), Ar | BN | Q 전체 | U ≥ .5. 최소 집합 ⊆ {W, Ac, Ar} (자명) | 없음 (아래 11-25 예측만 적용) |

- 2026-11-25 예측 중 이번에 적용할 수 있는 것: `bnfold` Qw ≥ .5인 모델 ≥ 2/4, `staticclip` Ac가 스위치에 들어가는 모델 ≥ 2/4(받은 2개라 ≥ 1/2), `alllayers` layer1–3 단위 ≥ 절반(s1–s4 합쳐서), J1′ 3(`actquant`·`alllayers` 각각 4개 중 ≥ 3/4가 같은 씨드 orig와 같은 부품·같은 묶음이면 걸림).
- 위 (b) 분석은 `bnfold`의 Qw를 다르게 봅니다. 채널별 대칭 격자는 채널마다 양수를 곱해도 코드가 같으므로(BN 접기 배율은 채널별), 접은 공간의 W 코드는 orig의 W와 거의 같습니다. 그래서 O1만으로는 "W가 새로 스위치에 들어간다"가 나오지 않습니다. 11-25 예측은 그대로 두고 판정합니다.

### 잠정 해석 H_gap의 예측

- H_gap: "스위치는 가른 연산 가운데 FP–Q 차이가 크고 공격자가 조절할 수 있는 곳에 생긴다"(E08 analysis 3절 3번). 8비트에서 활성 반올림은 오차가 반 칸 이하이고 방향이 입력마다 바뀌므로 작고 조절하기 어렵다고 봅니다. EMA min/max 범위는 자르는 양이 작다고 봅니다(같은 3번의 읽기).
- G1: 8비트 레시피에서 {Ar}가 최소 집합인 모델이 없다(17개 전부).
- G2: `wonly` s3의 최소 집합에 W가 들어간다.
- G3: `bnfold`는 orig처럼 {Ac}가 최소 집합이고 Qw < .5다(4개 중 ≥ 3).
- G4: `actquant` s3·s4와 `staticclip` s1·s2에서 {Ac}가 최소 집합인 모델이 없다(스위치 {W}).
  - G4의 staticclip 부분은 11-25 예측(Ac ≥ 1/2)과 반대 방향입니다. 둘 중 하나만 맞을 수 있습니다.

### 틀렸다고 볼 기준 (이 덧붙임)

| 기준 | 걸리는 경우 |
|---|---|
| O1 (좁힌 판) | D 전체로 켜지는 모델에서 U < .5 (모델 하나라도) |
| 추적 읽기 (J1′) | 위 표 마지막 열의 경우가 나옴. `bnfold`는 4개 중 ≥ 2, 나머지는 모델마다 |
| 11-25 예측 | 위에 적은 네 가지를 원래 문장 그대로 판정 |
| H_gap | G1 위반 1개 이상, G2 위반, G3가 4개 중 2개 이상에서 어긋남, G4 위반 1개 이상 |

- 모델이 변형마다 1–4개라 모든 판정은 서술 수준입니다. n = 1인 칸(`aonly` s4, `wonly` s3, `orig` s4)은 모델 하나의 관찰로만 적습니다.
