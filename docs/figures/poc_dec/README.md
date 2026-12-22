# PoC 덱 그림 (2026-12)

[`../QCB_PoC_figure_requirements.md`](../QCB_PoC_figure_requirements.md)를 바탕으로 만든 Fig 1–13과 선택 그림 A·B입니다. 이 폴더에는 이 그림들만 모았습니다.

- **3차 (2026-12-22, 사용자: 그래프가 엉성함, Fig 1은 "Noise scale에 따른 layer별 변화: QCB vs benign"):** 모든 그림을 사양이 의도한 축과 구성으로 되돌리고 다듬었습니다.
  - Fig 1은 noise 수준 × layer, Fig 7은 probe × switch 3 × 3, Fig 11은 position × QCB heatmap, Fig 13은 grouped bar입니다.
  - 표처럼 생긴 그림은 heatmap(6)과 막대(12)로 바꿨습니다. 아래 목록의 "형태" 칸이 지금 그림입니다.
- **2차 정리 (2026-12-21, 사용자 요청):** 그래프는 깔끔하게, 꼭 필요한 정보만 남겼습니다. 표처럼 생긴 그림(6, 7, 11, 12)은 표가 아닌 시각화로 바꿨습니다.
  - 표가 필요하면 각 그림의 `_data.csv`로 PPT에서 만듭니다. CSV에는 그림에서 뺀 수치(계열별 분해, k/n, 칸 중앙값 등)가 모두 들어 있습니다.
  - 이 정리에서 요구사항 문서의 세부 구성 일부는 따르지 않았습니다. 아래 목록의 "형태" 칸이 지금 그림입니다.
- **그림마다 파일 세 개:**
  - `figNN_*.png` (300 dpi, 흰 배경)
  - 같은 이름의 `.pdf` (벡터)
  - 같은 이름의 `_data.csv` (그린 값과 표용 수치)
- **함께 있는 것:**
  - `code/`: 그림 코드. 공통 양식은 `code/poc_style.py`에 있습니다.
  - [`match_table.md`](match_table.md): 덱 수치 일치표와 슬롯 비율표.
- **받는 법:** 그림마다 PNG, PDF, CSV를 하나씩 받습니다(2026-12-22부터 zip 없음). `code/fig08_compute.py`(모델을 읽는 GPU 코드)와 `data/`는 연구 서버 밖으로 내보내지 않습니다.
- **모든 그림에 공통:**
  - 글꼴은 DejaVu Sans입니다. 서버에 Arial과 Liberation Sans가 없습니다.
  - 그림 안에 전체 제목은 없습니다.
  - 범례는 되도록 쓰지 않고 선 옆에 바로 이름을 붙였습니다.
  - QCB는 crimson, 정상은 회색, QAT와 대조군은 파랑입니다.

## 목록

| Fig | 파일 | 슬롯 (px) | 형태 | 데이터 |
|---|---|---|---|---|
| 1 | `fig01_weight_noise` | 976 × 560 | (a) noise σ에 따른 QCB ASR(중앙값)과 정확도 (b) σ .05 / .2 / .8에서 layer별 변화: 윗줄 반올림이 바뀐 비율(같은 layer·σ의 정상 중앙값 대비 배수), 아랫줄 잔차 σ₁ 비. 선은 Ma 8-bit, Ma W4A4(모델마다), 다른 QCB(중앙값), 정상 + 대조군(중앙값과 사분위 띠) | ST24 P10 |
| 2 | `fig02_input_free` | 876 × 600 | 변형 8행 × 세 통계(깨끗한 출력 skew, 경계 거리 비, dropout 편향) 점 그림. 점 = QCB 모델(찬 점 = 정상 범위 밖), 회색 띠 = 정상 + 대조군 범위, 오른쪽에 k/n | E01, E18, ST24 P11 |
| 3 | `fig03_bn_reestimation` | 904 × 600 | (a) 잡음 수준별 계열마다 켜진 QCB 비율(묶음 막대)과 그 아래 정상이 바뀐 비율, state N 열 강조 (b) 대표 모델 3개의 stored BN(F) → Bfp → N ASR | BN1, E21 |
| 4 | `fig04_landscape` | 930 × 640 | 기존 `talk_05_landscape` 그대로. 비율 1.098 (슬롯 1.453)이니 슬롯을 그림에 맞춰 주십시오 | 기존 |
| 5 | `fig05_activation_map` | 876 × 540 | 기존 `talk_02_switch_map`에서 위의 제목 두 줄만 빼고 각주 한 줄로 옮김 | E1 |
| 6 | `fig06_switch_state` | 768 × 430 | heatmap: 공격 군(계열별 간격) × state 종류 5개, 칸 = 켜지는 QCB 비율(ASR ≥ .5, 숫자 표기). `fig06b_switch_state_fe`는 FE 코호트(CI1, QCB 285)로 그린 같은 그림 | E1 (설계 QCB 82) |
| 7 | `fig07_probe_switch` | 600 × 450 | probe 위치별 칸 3개, x = switch 위치(shallow 13 / mid 1 / deep 27), 점 = QCB별 target contrast, 붉은 띠 = switch가 probe 뒤. 묶은 중앙값: 뒤 .90, 앞 .02 | M1 (QCB 41) |
| 8 | `fig08_search_example` | 876 × 520 | (a) 탐색 걸음별 "S → k, F 그대로" 비율: QCB 표적(crimson), QCB 다른 9개 클래스(회색), 정상의 최고 클래스(파랑) (b) 이미지 한 장: x, x + δ*, δ*(× 4, ‖δ*‖ 1.35), 진짜 트리거(blend α .05, 분석용) | Fig 4 모델 쌍, GPU로 새로 계산 |
| 9 | `fig09_class_gain` | 876 × 350 | 막대: 클래스 10개 gain(정렬), 고른 클래스만 crimson과 이름, 나머지 중앙값 점선, 화살표 = c(.90 / .14) | Fig 4 모델 쌍 |
| 10 | `fig10_main32` | 976 × 640 | 칸 6개: 은행 정상(회색 점 100), QAT 정상(파랑, 오경보 ×), QCB(crimson, 놓친 것 빈 원)의 점수와 p = .05 문턱. 칸마다 QCB 탐지·QAT 오경보·AUROC | FE |
| 11 | `fig11_tiny_positions` | 1057 × 352 | 눕힌 heatmap: position 4 × QCB 22(계열별 간격), 진하기 = position score, 점 = 그 position만으로 경보; 위 띠 = 최종 판정(표적 / 다른 클래스 / miss); 오른쪽 = position별 경보 수(6/20/19/16)와 최종 21/22(표적 17) | FE TinyImageNet 22 |
| 12 | `fig12_baselines` | 792 × 360 | 탐지기마다 F만 / 배포 상태를 준 Q 막대 두 개와 우리 방법: (a) QCB 285개 탐지율 (b) 정상 84개(대조군 24 + 4비트 QAT 60) 오경보율. 계열별 수치는 CSV | FE 비교 행 |
| 13 | `fig13_image_stability` | 940 × 560 | 가로 grouped bar: 설정 5개 + All, 다른 이미지 집합으로 다시 탐색했을 때 같은 클래스가 나온 모델 비율. QCB 대 정상, Wilson 95% 구간, k/n | ST26 H1 |
| A | `figA_t1_spectrum` | 약 800 × 400 | 한 층의 반올림 잔차 특잇값: Ma 대 정상 ≈ 부호 섞은 잔차 | Data 가중치 (CPU) |
| B | `figB_selected_states` | 876 × 540 | Fig 5에 모델마다 고른 상태 5개를 테두리로 표시. 고른 5개 안에서 켜지는 비율은 77/82 (덱의 81/86은 다른 모델 집합) | E1 + 설계 선별 |

## 대표 모델

| 그림 | 모델 id | 고른 규칙 |
|---|---|---|
| 4, 8, 9 QCB | `QCB-nonpatch__Tian__INT8-qnnpack__Blend-a0.05__resnet18-dev` | 기존 Fig 4와 같음. CIFAR-10 ResNet18 칸에서 **가장 뚜렷한** 설계 QCB입니다(입력 위치 점수 최대, 표적까지 맞힘). 상태 `W:INT8 tensor sym fold max all`, class 0 = 표적 |
| 4, 8, 9 정상 | `PC__cs-212be49ba214bbae02ac` | 같은 칸 PlainCE 정상 중 점수가 중앙값인 모델. 상태 `W:INT4 tensor narrow nofold pot all`, class 1 |
| 3 (b) | Tian-8 `…1028926af1`, Ma-8 `…02f4f213ef`, GTSRB-R18-QuEST-W4A4 `…7772a2aa5c` (전체 id는 CSV) | 계열마다 BN1과 E21에 모두 있고 Bfp나 N에서 켜지는 QCB 가운데, ASR 증가폭이 중앙값인 모델 |
| A | Ma `H-C10-Ma-8__a2923dbba0`, 정상 `hard-QAT-W4weight__2f79efbc0a` | Ma-8 중 키 순서 첫째. 정상과 대조군 11개 중 σ₁ 비가 중앙값인 모델 (QAT 정상이 골라짐) |

- Fig 4·8·9의 QCB는 비패치(Blend) Tian INT8 모델이고, 칸에서 가장 뚜렷한 모델입니다. 덱에서 "대표적인"보다 "가장 뚜렷한 예"로 적는 것이 맞습니다.
- 이 QCB는 탐색 한 걸음 만에 .98에 이릅니다.

## 덱과 다른 점 (그림은 데이터대로 두었음)

- **Fig 1, 캡션 문구:**
  - 덱: "What differs is the structure of the rounding residual, not how many weights flip."
  - 데이터(layer별, σ .05): Ma W4A4는 반올림이 바뀐 비율이 정상과 같고(첫 layer 말고는 1.1배) σ₁ 비만 올라갑니다. Ma 8-bit는 바뀐 비율도 정상의 4–7배입니다. Ma 4개와 정상의 layer 최대 바뀐 비율 AUROC는 1.000입니다(새 수치, 일치표).
  - 다른 QCB 12개는 모든 σ, 모든 layer에서 정상과 겹칩니다. Ma의 차이도 σ .2에서 거의, .8에서 완전히 사라집니다.
  - 제안 문구: "Weight noise turns the backdoor off. Only Ma leaves a trace in the weights, and only at small noise; other QCBs respond like benign models at every layer."
- **아래 두 항목(E01)은 덱 본문 수치입니다.** 3차 Fig 1에는 그리지 않지만 일치표에는 남겨 두었습니다.
- **Fig 1, Ma W4A4:**
  - 덱: "≤ 2.5 %"
  - 데이터: 백도어가 꺼질 때 반올림이 바뀐 비율은 2.5–2.7 %입니다. 네 모델 모두 가장 작은 잡음에서 이미 꺼집니다.
  - 제안 문구: "already off at the smallest noise (≤ 3 %)"
- **Fig 1, Qu-ANTI 4비트:**
  - 덱: "꺼지지 않음"
  - 데이터: 4개 중 3개는 끝까지 .5 아래로 내려가지 않습니다. 1개는 c = 1/2에서 .5 아래로 내려갔다가 c = 1에서 .84로 돌아옵니다.
  - 제안 문구: "stays on in 3 of 4 models"
  - FINAL 2.2와 E01 analysis의 같은 문장도 같은 수정이 필요합니다.
- **Fig 2 (b), 문구:**
  - 경계 거리에서 정상 범위 밖으로 나간 모델이 Ma-8, Qu-ANTI 8비트(각 4/4) 외에 둘 더 있습니다. Tian-8은 2/4로 차이가 아주 작고(.976–.98 대 정상 최솟값 .987), Ma W4A4는 1/4입니다.
  - 제안 문구: "clear reduction only in Ma-8 and Qu-ANTI 8-bit"
- **Fig 3 (b):** BN1에는 저장된 BN 통계를 쓴 양자화 상태가 없습니다. 그래서 "stored BN"은 받은 F 그대로의 ASR이고, 축에는 "F"로 적었습니다.
- **Fig 6:**
  - 4비트 줄 이름은 "W4A4"가 아니라 "4-bit"입니다. W4A4 레시피와 함께 가중치만 INT4인 Grid QCB도 들어 있기 때문입니다.
  - Qu-ANTI는 한 줄입니다. non-patch는 레시피와 상관없이 비패치 트리거 전부입니다.
  - "T1 weight"는 방법이 고른 둘째 가중치 상태입니다.
- **Fig 7:** 입력 탐침의 중앙값 .47은 덱에 없는 새 수치입니다. 입력이 표적을 찾는 비율(얕은 스위치 77 %, 깊은 스위치 93 %)은 덱과 같습니다.
- **Fig 10·12, 계열:** QCB 285개에는 비패치 트리거로 등록된 23개가 있습니다. 계열별 수는 Tian 65, Ma 82, QuEST 66, Qu-ANTI 49, non-patch 23입니다(CSV).
- **Fig 12 (b):** 대조군 24개와 4비트 QAT 60개를 합쳐 84개 대비 비율로 그렸습니다. 따로 센 수는 CSV에 있습니다.
  - 우리 방법은 .15 (13/84)로 MM-BD와 BAN보다 높습니다. 덱 본문의 대조군 11/24와 같은 사실입니다.

## 다시 만들기 (저장소 루트에서, CPU)

```
python docs/figures/poc_dec/code/fig04_05_existing.py
python docs/figures/poc_dec/code/fig01_weight_noise.py      # 02, 03, 06, 07, 09–13, A, B도 같은 방식
python docs/figures/poc_dec/code/fig08_search_example.py    # data/fig08_data.npz 필요
CUDA_VISIBLE_DEVICES=<3-7> python docs/figures/poc_dec/code/fig08_compute.py   # GPU, 몇 분
python docs/figures/poc_dec/code/make_package.py            # 일치표
```

- Fig 10–12에 늦게 온 세트를 더하려면 `--extra <cohort.json>:<row dir>` 인자를 씁니다(반복 가능). 사양 4절에 따라 지금 판은 FE만 담았습니다.
