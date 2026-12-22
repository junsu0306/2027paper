# QCB PoC (2026.12) Figure 요구사항

발표 덱(38장, 1920×1080)에 들어갈 Figure 1–13의 제작 사양입니다.
덱의 점선 상자(slot)마다 그림 하나가 들어갑니다. 쪽 번호와 slot 크기는 2026-12-21 13:47 버전 기준입니다.

---

## 1. 공통 사양

### 1.1 크기와 출력

| 항목 | 값 |
|---|---|
| Slide canvas | 1920 × 1080 px |
| 그림 크기 | 아래 2절의 slot 크기 (px). `figsize = (W/100, H/100)` inch로 그림 |
| 비율 허용 오차 | ±3 % (slot에 `contain`으로 넣으므로 넘으면 여백이 생김) |
| 출력 | PNG, 300 dpi, 흰 배경 (slide 삽입용). 같은 이름의 PDF (vector)도 함께 저장 |
| 여백 | `bbox_inches="tight"`, `pad_inches=0.05` |
| 함께 낼 것 | 그림에 그린 값의 CSV (`figNN_data.csv`), 그림을 만든 script |

### 1.2 글자

- Label 언어: **영어만** (한글 없음).
- 글꼴: Arial. 없으면 Liberation Sans, 그것도 없으면 DejaVu Sans.
- 크기 (`figsize = slot/100` 기준, pt). Slide 위에서의 px는 pt × 1.39.

| 요소 | pt | Slide에서 |
|---|---|---|
| Panel title | 16 | 22 px |
| Axis label | 15 | 21 px |
| Tick label, legend | 13 | 18 px |
| Cell 안의 숫자, 주석 | 12–13 | 17–18 px |
| 각주 (출처, n) | 12 | 17 px |

- 12 pt보다 작은 글자는 쓰지 않습니다. 들어가지 않으면 label 수를 줄입니다.
- 숫자는 덱과 같은 표기: 비율은 `.90` (앞의 0 생략), 개수는 `281/285`.

### 1.3 색

기존 `talk_` 그림(Fig 4, 5)의 색을 유지하고, 새 그림은 아래로 통일합니다.

| 용도 | 색 |
|---|---|
| 비율·score의 sequential (0–1) | matplotlib `Blues`, `vmin=0, vmax=1` (Fig 4·5와 동일) |
| QCB | `#871B25` (덱의 crimson) |
| Benign reference bank | `#8C8C8C` |
| QAT benign, poison-free control | `#2B6CB0` |
| 강조, marginal bar, 주석 선 | 기존 `talk_` 그림의 orange |
| Threshold 선 | `#1F1F1F`, dashed |
| Family (선이 family별일 때) | Tian `#2B6CB0`, Ma `#871B25`, QuEST `#E8743B`, Qu-ANTI `#2F855A`, non-patch `#6B46C1`. Marker도 family마다 다르게 |

- Family 순서는 항상 **Tian, Ma, QuEST, Qu-ANTI, non-patch** (Fig 5와 동일).
- Position 이름은 `d0 (input)`, `b1`, `b2`, `b3`. State 이름은 `N`, `Bfp`.

### 1.4 제목

- **그림 안에 전체 제목(suptitle)을 넣지 않습니다.** 결론 문장은 slide의 caption으로 들어갑니다 (3절의 "Caption").
- Panel 이름 `(a)`, `(b)`와 짧은 panel title만 둡니다.
- 그림 아래 각주 한 줄: cohort와 n, 출처 실험. True trigger를 쓴 그림은 `true trigger used for analysis only`를 적습니다.
- Fig 4·5는 기존 파일에 제목이 있습니다. 제목 없는 판을 쉽게 뽑을 수 있으면 그 판으로, 아니면 그대로 냅니다.

### 1.5 수치 일치

- 각 figure의 "일치해야 하는 수치"는 덱 본문에 적힌 값입니다. Script가 이 값을 다시 계산해 출력합니다.
- **다르면 그림을 맞추지 말고 차이를 보고합니다.** 덱을 고칩니다.

---

## 2. Slot 목록

| Fig | 쪽 | Slide | Slot (px) | 비율 | 상태 |
|---|---|---|---|---|---|
| 1 | 7 | Weight Noise → Quantization | 976 × 560 | 1.74 | 다시 그림 (기존 `p10_noise_layers.png` 기반) |
| 2 | 8 | Clean Input 통계, Boundary Distance, Dropout | 876 × 600 | 1.46 | 신규 |
| 3 | 10 | BN Re-estimation: 결과 | 904 × 600 | 1.51 | 신규 |
| 4 | 12 | F-conditioned Differential Probing | 930 × 640 | 1.45 | 기존 `talk_05_landscape` |
| 5 | 16 | ① Candidate Deployment States | 876 × 540 | 1.62 | 기존 `talk_02_switch_map` |
| 6 | 17 | ② 왜 Component마다 대표 State가 필요한가 | 768 × 430 | 1.79 | 신규 |
| 7 | 20 | ③ Probe Position | 600 × 450 | 1.33 | 신규 |
| 8 | 21 | ③ ④ Candidate Class와 Search | 876 × 520 | 1.68 | 신규 |
| 9 | 22 | ⑤ ⑥ Score와 Decision | 876 × 350 | 2.50 | 신규 |
| 10 | 25 | Main Results: 32×32 | 976 × 640 | 1.53 | 신규 |
| 11 | 26 | TinyImageNet | 1057 × 352 | 3.00 | 신규 |
| 12 | 29 | Comparison with Existing Detectors | 792 × 360 | 2.20 | 신규 |
| 13 | 33 | A1. Image Stability | 940 × 560 | 1.68 | 신규 |

- Fig 7, 9, 11, 12는 제안받은 비율(4:3, 2.5:1, 3:1, 2.2:1)로 slot을 이미 바꿨습니다.
- Fig 4·5는 기존 파일의 비율이 slot과 다르면 그대로 내고 비율만 알려 주세요. Slot을 그림에 맞춥니다.

---

## 3. Figure별 사양

### Fig 1 — Weight noise (7쪽, 976 × 560)

- **Caption**: Weight noise turns the backdoor off. What differs is the structure of the rounding residual, not how many weights flip.
- **구성** (위 1칸 + 아래 2칸)
  - (a) 위, 전체 폭: x = noise scale, 왼쪽 y = true-trigger ASR (family별 선), 오른쪽 y = rounding flip ratio (회색 선). Backdoor가 꺼지는 지점을 세로 띠로 표시.
  - (b) 아래 왼쪽: noise 수준별 flip ratio 분포, QCB vs benign vs control. 겹침이 보이도록 violin 또는 strip. 수준마다 AUROC 표기.
  - (c) 아래 오른쪽: layer (x) 별 residual σ₁ ratio (y). Ma, 다른 QCB, benign 세 묶음. σ ≤ .1 조건.
- **Data**: ST24 P10 (CIFAR-10 ResNet18, QCB 16 · benign 8 · control 3), E01의 noise 곡선.
- **일치해야 하는 수치**: flip ratio AUROC .42–.70. Backdoor off 지점의 flip 비율 Ma-8 16–23 %, Tian-8 약 25 %, Ma W4A4 ≤ 2.5 %, Qu-ANTI 4-bit는 꺼지지 않음. σ₁ ratio는 Ma에서만 분리 (AUROC 1.000, .989).
- **주의**: 각 QCB의 실제 배포 grid에서 잰 값입니다 (Q를 아는 조건). 각주에 적습니다.

### Fig 2 — Input-free 통계 (8쪽, 876 × 600)

- **Caption**: Input-free statistics separate only some attack families, even when the deployed model is given.
- **구성** (3-panel, 세로로 3단 또는 1×3 중 글자가 들어가는 쪽)
  - 공통: x = family (7군: Tian-8, Tian W4A4, Ma-8, Ma W4A4, QuEST-8, QuEST W4A4, Qu-ANTI 8-bit / 4-bit 중 측정된 것), 점 = 모델, 회색 띠 = benign·control의 범위, family 위에 `k/n separated`.
  - (a) Clean output의 class skew (배포 Q에서 측정).
  - (b) Boundary-distance ratio: activate된 state에서 target까지의 최소 L2 ÷ F에서의 값. 1.0에 기준선.
  - (c) Dropout class bias (F-condition 없는 값).
- **Data**: (a) E01, (b) E18, (c) ST24 P11 (298개). ST24 P11에 모델별 값이 없으면 E01 M4 (58개)로 그리고 각주에 적습니다.
- **일치해야 하는 수치**: (a) QCB .116–.635, benign·control 최대 .056, 분리 Tian-8 4/4, Qu-ANTI-8 4/4, Ma 0/4, QuEST-8 0/4, QuEST W4A4 0/4, Qu-ANTI 4-bit 0/4, Tian W4A4 1/4. (b) 감소는 Ma-8, Qu-ANTI 8-bit뿐, QuEST-8 ratio 1.00. (c) AUROC .731.

### Fig 3 — BN re-estimation (10쪽, 904 × 600)

- **Caption**: Re-estimating BN statistics wakes the backdoor: Ma and Tian with no noise, QuEST only under activation noise.
- **구성**
  - (a) 왼쪽 60 %: x = activation noise (none, 1×, 2×, 4×), 왼쪽 y = activate된 QCB 수 (Ma, Tian, QuEST 세 선 + 합계는 점선), 오른쪽 y = benign이 F와 달라지는 비율 (회색 막대 또는 선). 2×에 세로선과 `state N`, none에 `state Bfp` 표시.
  - (b) 오른쪽 40 %: 대표 모델 3개 (Ma, Tian, QuEST 각 1)의 true-trigger ASR을 stored BN → Bfp → N 순서로 이은 slope chart.
- **Data**: ST27 BN1 (design QCB 82, benign 92), (b)는 E21·ST11의 모델.
- **일치해야 하는 수치**

| 조건 | 합계 | Ma (25) | Tian (27) | QuEST (14) | Benign ≠ F |
|---|---|---|---|---|---|
| none (Bfp) | 32 | 13 | 16 | 0 | .04 |
| 1× | 39 | 15 | 17 | 1 | .10 |
| 2× (N) | 48 | 14 | 17 | 10 | .28 |
| 4× | 37 | 5 | 14 | 10 | .52 |

- **선택**: `real A4 rounding` (38: 15 / 17 / 2, .07)을 x축 끝에 떨어뜨려 표시.

### Fig 4 — Landscape (12쪽, 930 × 640)

- **Caption**: Along the probed direction, the deployed model moves to class k while F keeps its answer. The peak is .96 for a QCB and .40 for a benign model.
- 기존 `talk_05_landscape` (2×2: 3D 2개 + top view 2개, CIFAR-10 ResNet18, peak .96 vs .40)를 그대로 씁니다.
- 12-18에 공유된 그림이 이 파일이 맞는지만 확인해 주세요.

### Fig 5 — Activation map (16쪽, 876 × 540)

- **Caption**: Every QCB activates in at least one candidate state (82/82), and which states depends on the attack.
- 기존 `talk_02_switch_map` (design QCB 82 × state 127, 오른쪽 marginal bar)를 그대로 씁니다.

### Fig 6 — Switch 종류와 state 종류 (17쪽, 768 × 430)

- **Caption**: Each kind of switch is turned on by a different kind of state.
- **구성**: Annotated heatmap.
  - 행 = 공격 군 (Tian-8, Tian W4A4, Ma-8, Ma W4A4, QuEST-8, QuEST W4A4, Qu-ANTI, non-patch).
  - 열 = state 종류 5개 (`Weight (any of 117)`, `Weight: T1-selected`, `Activation (any of 8)`, `N`, `Bfp`).
  - Cell = 그 군에서 그 종류의 state 하나 이상에서 activate (true-trigger ASR ≥ .5)되는 QCB의 비율. Cell 안에 `k/n`.
- **Data**: ST27 E1 (design QCB 82). Fig 5와 같은 cohort.
- **일치해야 하는 수치**: 없음 (덱의 예시 문장을 이 그림의 값으로 고칩니다). 군별 `k/n`을 CSV로 꼭 주세요.

### Fig 7 — Probe와 switch의 위치 (20쪽, 600 × 450)

- **Caption**: A probe sees only the switches behind it.
- **구성**: 3 × 3 annotated heatmap.
  - 행 = switch 위치 (shallow / middle / deep; 구간 경계는 M1의 probe 위치와 맞춤).
  - 열 = probe position (input, layer2 output, layer3 output; M1의 고정 위치).
  - Cell = target class contrast의 median, 아래에 `n`. Switch가 probe 뒤에 있는 cell은 굵은 테두리.
- **Data**: ST27 M1 (switch 위치를 아는 QCB 41개).
- **일치해야 하는 수치**: switch가 probe 뒤 .90, 앞 .02 (pooled median). Input이 target을 찾는 비율 shallow 77 %, deep 93 %.
- **주의**: M1은 최종 방법의 position (b1–b3)이 아니라 고정 위치에서 잰 실험입니다. 축 이름을 `layer2 output`, `layer3 output`으로 적습니다.

### Fig 8 — 탐색 예시 (21쪽, 876 × 520)

- **Caption**: One shared perturbation sends the deployed model to the target class while F keeps its answer.
- **구성**
  - (a) 왼쪽 60 %: x = search step (0–60), y = "S → k with F kept"의 비율 (held-out image). QCB의 target class (crimson, 굵게), QCB의 다른 14개 class (얇은 회색), benign의 최고 class (파랑).
  - (b) 오른쪽 40 %: image strip 4장. clean x, x + δ*, δ* (보이도록 scale), true trigger를 넣은 x. 마지막 장에 `for analysis only`.
- **Data**: Fig 4와 같은 모델 쌍, 같은 state와 position.

### Fig 9 — Class contrast (22쪽, 876 × 350)

- **Caption**: In a QCB one class stands out. In a benign model the gain is spread over classes.
- **구성**: 2-panel (QCB | benign), y축 공유 (0–1).
  - 막대 = A의 15개 class의 gain, 내림차순. 1위 class는 crimson, 나머지는 회색.
  - Median을 dashed 선으로, 1위와 median 사이에 bracket과 `c = .xx`.
- **Data**: Fig 4·8과 같은 모델 쌍.

### Fig 10 — 32×32 주 결과 (25쪽, 976 × 640)

- **Caption**: In all six settings QCBs separate from the benign reference bank.
- **구성**: 2 × 3 panel (setting마다 하나). Panel title = `dataset / architecture, AUROC`.
  - x = 세 묶음 (`bank`, `QAT benign`, `QCB`), y = model score s.
  - Bank는 회색 violin, QAT benign은 파란 점, QCB는 family색 점.
  - Threshold (p = .05)를 dashed 선으로. Miss한 QCB는 빈 원, false positive는 ×.
  - Panel 구석에 `QCB k/n`, `QAT FP k/n`.
- **Data**: FE (32×32 QCB 285, QAT benign 126, setting별 bank 100).
- **일치해야 하는 수치**: QCB 281/285. Miss 4 (CIFAR-10 ResNet18 1, CIFAR-100 VGG16-BN 3). QAT FP 4/126. AUROC는 1.000 네 setting, .988 (CIFAR-10 ResNet18), .981 (CIFAR-100 VGG16-BN). Bank는 setting마다 5/100.

### Fig 11 — TinyImageNet position별 score (26쪽, 1057 × 352)

- **Caption**: At higher resolution the input probe is weak and the stage boundaries detect the rest.
- **구성**: 눕힌 heatmap.
  - 행 = position 4개 (`d0`, `b1`, `b2`, `b3`), 열 = QCB 22개 (family별로 묶고 사이에 간격: Ma INT8, Ma W4A4, Tian INT8, QuEST W4A4, QuEST W8A8).
  - Cell = position score M_ℓ (`Blues`). 그 position 하나만으로 detection이면 cell에 점.
  - 위 띠 = 최종 판정 (target까지 / class 다름 / miss).
  - 오른쪽 = position별 detection 수 (orange 막대와 숫자).
- **Data**: FE의 TinyImageNet 22개, position별 판정은 ablation 행 (같은 판정 규칙, 다시 계산한 bank).
- **일치해야 하는 수치**: 최종 21/22, target 17/21. Position 하나만: b1 20, b2 19, b3 16, d0 6. QuEST W8A8은 detection 5/6, target 3/6.
- **주의**: b4는 그리지 않습니다.

### Fig 12 — 기존 detector와의 비교 (29쪽, 792 × 360)

- **Caption**: Even when the deployed model is given, existing detectors miss most QCBs.
- **구성**: Annotated heatmap + 오른쪽 막대.
  - 행 = 9개 (`MM-BD`, `BAN`, `SPD`, `BARBIE` 각각 F-view / Q-view, 마지막 행 `Ours`). Detector마다 두 행을 붙이고 `Ours`는 선으로 구분.
  - 열 = 공격 family 5개 + `All (285)`.
  - Cell = detection rate, cell 안에 `k/n`.
  - 오른쪽 = benign 쪽 detection 두 막대 (poison-free control /24, 4-bit QAT /60).
- **Data**: FE 비교 행 (`fe_bl_tables.md`, `fe_barbie_tables.md`), 32×32 QCB 285.
- **판정 기준**: 각 detector의 deployment threshold. 덱 표의 `Detected` 열과 같은 기준입니다.
- **일치해야 하는 수치** (`All` 열과 오른쪽 막대)

| Detector | Q-view | F-view | Control (/24) | 4-bit QAT (/60) |
|---|---|---|---|---|
| MM-BD | 140 | 76 | Q 4, F 7 | Q 1, F 1 |
| BAN | 60 | 90 | Q 5, F 7 | Q 1, F 0 |
| SPD | 79 | 197 | Q 3, F 17 | Q 3, F 15 |
| BARBIE | 116 | 152 | 13 | Q 7, F 15 |
| Ours | 281 | – | 11 | 2 |

### Fig 13 — Image stability (33쪽, 940 × 560)

- **Caption**: A QCB's probed class stays the same when the search images change. A benign model's does not.
- **구성**: Grouped bar. x = setting 6개 + `All`, 막대 = 다른 image 집합으로 다시 탐색했을 때 같은 class가 나온 모델의 비율 (QCB crimson, benign 회색), Wilson 95 % CI, 막대 위에 `k/n`.
- **Data**: ST26 H1 (방법 결정에 쓰지 않은 QCB 114, benign 199).
- **일치해야 하는 수치**: QCB .965 (110/114), benign .367 (73/199).

---

## 4. 결정 사항

| 질문 | 결정 |
|---|---|
| Fig 12의 판정 기준 | 각 detector의 deployment threshold (덱 표의 `Detected` 열과 동일). Split rule의 TPR은 그림에 쓰지 않음 |
| Fig 6의 cohort | E1 (design QCB 82). Fig 5와 같은 모델이어야 함. CI1 (285개)에 state별 ASR이 있으면 같은 그림을 `fig06b`로 하나 더 |
| Fig 2의 통계 | (a) E01의 배포 Q clean output class skew, (b) E18 boundary-distance ratio, (c) ST24 P11 dropout class bias |
| Fig 10–12의 cohort | **FE만** (덱의 수치가 FE). 늦게 온 모델은 넣지 않음. Script는 cohort를 인자로 받아 다시 돌릴 수 있게 |
| 대표 모델 (Fig 8, 9) | Fig 4에 쓴 QCB·benign 쌍을 그대로. 쓸 수 없으면 CIFAR-10 ResNet18에서 QCB는 detected QCB의 score median 모델, benign은 bank의 score median 모델 |
| Fig 4·5 | `talk_05_landscape`, `talk_02_switch_map` (12-18에 공유된 두 그림) |
| 색 | 1.3절. 기존 `talk_` 그림은 다시 칠하지 않음 |
| 제목 | 그림 안에 넣지 않음 (1.4절) |

---

## 5. 우선순위와 일정

| 순위 | Figure | 이유 |
|---|---|---|
| 0 | 4, 5 | 이미 있음. 파일만 전달 |
| 1 | 10, 12, 3, 7 | 주 결과와 교수님이 직접 볼 근거 |
| 2 | 6, 9, 11 | 방법 설명을 받침 |
| 3 | 1, 2, 8, 13 | 사전 실험과 부록 |

- 기한: `[발표일 확정 후 기입]`. 순위 1은 발표 이틀 전까지.
- 순위 3은 시간이 없으면 기존 그림(`p10_noise_layers.png` 등)을 사양에 맞춰 다시 저장하는 것으로 대신합니다.

---

## 6. 전달 형식

- 폴더: `figures/poc_dec/`
- 파일: `fig01_weight_noise.png`, `fig02_input_free.png`, `fig03_bn_reestimation.png`, `fig04_landscape.png`, `fig05_activation_map.png`, `fig06_switch_state.png`, `fig07_probe_switch.png`, `fig08_search_example.png`, `fig09_class_gain.png`, `fig10_main32.png`, `fig11_tiny_positions.png`, `fig12_baselines.png`, `fig13_image_stability.png`. 각각 같은 이름의 `.pdf`, `_data.csv`.
- 함께 줄 것: 일치 검사 결과 한 표 (figure, 수치, 덱의 값, 다시 계산한 값, 일치 여부), 대표 모델의 id.

---

## 7. 선택 (slot 없음, 여유가 있을 때)

- **Fig A (18쪽용)**: T1의 직관. 한 layer의 rounding residual Δ의 singular value spectrum을 Ma, benign, sign을 섞은 Δ 세 선으로. 약 800 × 400.
- **Fig B (19쪽용)**: Fig 5에 모델마다 선택된 5개 state를 테두리로 표시한 판. 지금의 coverage 막대 (81/86)를 대신할 수 있음.
