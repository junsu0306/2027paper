# 그림 (최종본 모음)

**최종 그림은 여기 하나에 모은다** (사용자, 2026-12-18: "최종건은 여기에 모아두고 진행할려고"). 고칠 때도 이 폴더의 코드와 파일을 고친다.

- 2026-12-18에 `experiments/ST27_final_pipeline/figures/`에서 옮겼다. 파일 이력은 git에 이어져 있다.
- 처음 만든 요청은 2026-12-15 PoC 발표용이었다("poc 발표단계라 이정도 수준을 유지해주면서 체계적으로 처음부터 우리 발표내용에 맞게 들어갈 이런 자료들을 만들어줄 수 있어?").
- **한 번에 보기:** [`QCB_talk_figures.pdf`](QCB_talk_figures.pdf). 목차 한 쪽 뒤에 그림을 발표 순서대로 한 쪽씩 담았고, 쪽마다 발표 자리와 한 줄 메시지가 붙어 있다.
- **분류:** 발표 사슬(FINAL 0.2: 문제 → 현상 → 원리 → 방법 → 검증)을 따른다. 폴더마다 같은 그림의 PDF(벡터, 논문용)와 PNG(300 dpi, 슬라이드용)가 나란히 있다.
- **번호:** `talk_NN`은 발표 순서다. 폴더가 나뉘어도 번호는 그대로 둔다.

## 폴더

| 폴더 | 내용 |
|---|---|
| [`1_problem/`](1_problem) | 위협: 트리거를 넣으면 FP는 정답, 배포본만 표적 |
| [`2_phenomenon/`](2_phenomenon) | 관찰한 현상: 배포 후보별 켜짐, BN 재추정과 활성 잡음, 특징 공간의 대비 |
| [`3_principle/`](3_principle) | 원리: F 조건, 지형, 탐침과 스위치의 위치, 하나의 점수로 판정 |
| [`4_method/`](4_method) | 최종 방법 한눈에 |
| [`5_validation/`](5_validation) | 최종 평가(FE): 점수 분포, 기존 탐지기 비교, 요약 |
| [`6_supplement/`](6_supplement) | 보충: 결정적 계산, 이전 최종 방법의 놓침 분석 |
| [`archive/`](archive) | 위 그림들로 대체된 이전 그림(첫 직관 그림, 단순 판). 최종본이 아님 |
| [`code/`](code) | 그림 코드. 경로는 `code/figpaths.py` 한 곳에서 정한다(그림 → 폴더) |
| [`data/`](data) | 계산한 데이터. `*.npz`는 git에 넣지 않는다(.gitignore). 지우면 `*_compute.py`로 다시 만든다 |

## 그림 목록

| # | 폴더 / 파일 | 발표 자리 | 한 줄 메시지 | 데이터 |
|---|---|---|---|---|
| 01 | `1_problem/talk_01_threat` [pdf](1_problem/talk_01_threat.pdf) · [png](1_problem/talk_01_threat.png) | 문제 | 같은 이미지에 트리거를 넣으면 F는 정답, INT8 배포본은 표적('truck'). 정상 정확도는 둘 다 .93, 트리거 성공률은 F .02 대 배포본 1.00 | CIFAR-10 ResNet18 설계 QCB 1개 (`code/talk01_compute.py`) |
| 02 | `2_phenomenon/talk_02_switch_map` [pdf](2_phenomenon/talk_02_switch_map.pdf) · [png](2_phenomenon/talk_02_switch_map.png) | 현상 1 | 설계 QCB 82개 × 배포 후보 127개의 켜짐 지도. 모두 어떤 후보에서는 켜지고, 어느 후보인지는 공격 계열마다 다름 → 후보를 열거하는 이유 | E1 |
| 03 | `2_phenomenon/talk_03_bn_mechanisms` [pdf](2_phenomenon/talk_03_bn_mechanisms.pdf) · [png](2_phenomenon/talk_03_bn_mechanisms.png) | 현상 3 | BN 재추정만으로 켜지는 계열(Tian, Ma)과 활성 잡음이 있어야 켜지는 계열(QuEST: 잡음 0에서 0 %, 잡음이 있으면 71 %) → 상태 N·Bfp의 이유 | BN1 |
| 06 | `2_phenomenon/talk_06_features` [pdf](2_phenomenon/talk_06_features.pdf) · [png](2_phenomenon/talk_06_features.png) | 현상 4 (대비) | 특징 공간(t-SNE)에 세 방향 탐침. QCB는 표적 쪽만 "F는 그대로, 배포본만 이동" 92 %(다른 쪽 3 %, 2 %), 정상은 43 %, 20 %, 25 % | 05와 같은 두 모델 (`code/fig_feat3_compute.py`) |
| 04 | `3_principle/talk_04_f_condition` [pdf](3_principle/talk_04_f_condition.pdf) · [png](3_principle/talk_04_f_condition.png) | 원리 1 | 모델마다 선 하나. F 조건을 빼면 QCB 점수가 정상 수준으로 무너짐(AUROC .990 → .732) | ST22 |
| 05 | `3_principle/talk_05_landscape` [pdf](3_principle/talk_05_landscape.pdf) · [png](3_principle/talk_05_landscape.png) | 원리 1 (직관) | 섭동 평면 지형도. QCB는 F가 답을 지키는 구역 옆에 높이 .96의 봉우리, 정상은 그 밖에 .40의 낮은 언덕 | CIFAR-10 QCB·정상 각 1개 (`code/fig_hl_compute.py`) |
| 07 | `3_principle/talk_07_probe_vs_switch` [pdf](3_principle/talk_07_probe_vs_switch.pdf) · [png](3_principle/talk_07_probe_vs_switch.png) | 원리 3 (위치) | QCB 41개, 탐침 위치 × 스위치 위치. 스위치가 탐침 뒤에 있으면 대비 .90, 앞에 있으면 .02 | M1 |
| 08 | `3_principle/talk_08_positions` [pdf](3_principle/talk_08_positions.pdf) · [png](3_principle/talk_08_positions.png) | 원리 3 (위치) | 스위치가 앞에 있는 T8. 표적이 layer1 출력에서만 홀로 솟고(.37, 다른 클래스 ≤ .03), 깊어지면 다른 클래스가 올라와 묻힘 | DX1 |
| 09 | `3_principle/talk_09_one_score` [pdf](3_principle/talk_09_one_score.pdf) · [png](3_principle/talk_09_one_score.png) | 원리 4 (판정) | 정상은 앞쪽 위치에서 조용해서 위치별 문턱이 낮고, 그 때문에 QAT·대조군 경보가 남. 판정 위치(입력–layer3)의 최댓값 하나로 판정하면 CIFAR-100 3 → 2, TinyImageNet 1 → 1이고 QCB는 그대로(17/17, 14/14) | DX1 |
| 10 | `4_method/talk_10_pipeline` [pdf](4_method/talk_10_pipeline.pdf) · [png](4_method/talk_10_pipeline.png) | 방법 | 방법 한눈에: 후보 127개 → 상태 5개 → 입력과, 가장 깊은 경계를 뺀 단계 경계에 같은 탐침 → 위치별 점수 → 최댓값 하나를 정상 은행과 비교(작은 그림은 실제 데이터) | E1, DX1 |
| 11 | `5_validation/talk_11_fe_scores` [pdf](5_validation/talk_11_fe_scores.pdf) · [png](5_validation/talk_11_fe_scores.png) | 검증 (FE) | 칸마다 모델 점수 s를 집단별로, 경보선(은행 100개 대비 p ≤ .05)과 함께. 32×32 QCB 281/285(표적 267), TinyImageNet 21/22(17), 은행 칸마다 5/100, QAT 4/126, 은행 밖 8/87, 대조군 11/24. 채운 점 = 보고 클래스가 표적 | FE 행 (`fe_analyze.py` 함수, `fe_tables.md`와 같은 수) |
| 12 | `5_validation/talk_12_detectors` [pdf](5_validation/talk_12_detectors.pdf) · [png](5_validation/talk_12_detectors.png) | 검증 (FE) | 같은 모델에서 기존 탐지기. 칸별·평균 AUROC와 시험 TPR(나눔 규칙, FPR ≈ .05). 32×32 oracle-Q 평균 AUROC 우리 .996 대 MM-BD .714·BAN .591·SPD .770·BARBIE .721, 시험 TPR .989 대 .503·.219·.326·.406. TinyImageNet TPR .938 대 .514·.004·.091·.028 | `fe_bl_tables.md`, `fe_barbie_tables.md` |
| 13 | `5_validation/talk_13_summary` [pdf](5_validation/talk_13_summary.pdf) · [png](5_validation/talk_13_summary.png) | 검증 (FE) | FE 한눈에: 집단별 경보율(95 % Clopper-Pearson)과 등록 기준선(F1–F8, H1). 오른쪽은 oracle-Q 시험 TPR 비교 | FE 행, 위 두 표 |
| S1 | `6_supplement/S1_determinism` [pdf](6_supplement/S1_determinism.pdf) · [png](6_supplement/S1_determinism.png) | 보충 | 같은 모델·같은 seed에서 기본 GPU 모드는 값이 흔들리고, 결정적 계산은 두 번 돌려도 같음 | 2026-12-15 시험 실행 |
| S2 | `6_supplement/S2_cd1_misses` [pdf](6_supplement/S2_cd1_misses.pdf) · [png](6_supplement/S2_cd1_misses.png) | 보충 | 이전 최종 방법이 놓친 32×32 QCB 14개 중 후보 단계 문제는 많아야 7개 | CD1 |

- **진짜 트리거:** 01과 02, 그리고 10의 작은 띠에서만 쓴다. 공격을 설명하는 용도이고, 방법은 진짜 트리거를 쓰지 않는다.
- **판정 위치:** 09와 10은 최종 판정 위치로 다시 그렸다(2026-12-17; FINAL 5.4. ResNet18은 입력 + layer1–3 출력). 09는 layer4 출력을 흐리게 '쓰지 않음'으로 둔다.
- **12의 형태:** 처음 계획한 ROC 곡선 대신 칸별·평균 AUROC와 시험 TPR로 그렸다. 등록 비교가 칸마다 재고 칸 평균을 내기 때문에, 칸을 섞은 ROC 하나는 등록 수치와 맞지 않는다.

## 다시 만들기 (저장소 루트에서)

```
python docs/figures/code/talk_batch1.py          # 02, 03, 04, 07
python docs/figures/code/fig_hl_plots.py         # 05, 06, 08 (data/*.npz 필요)
python docs/figures/code/talk_batch2.py          # 01, 09, 10 (data/talk01_data.npz 필요)
python docs/figures/code/talk_fe.py              # 11, 12, 13 (FE 행과 fe_bl_tables.md·fe_barbie_tables.md)
python docs/figures/code/make_principle_figs.py  # S1, S2, archive/의 세 개
python docs/figures/code/fig1_teaser.py          # archive/extra_teaser
python docs/figures/code/make_booklet.py         # QCB_talk_figures.pdf (각 폴더의 PNG를 읽음)
# GPU 데이터: CUDA_VISIBLE_DEVICES=<3-7> python docs/figures/code/{fig1_compute,fig_hl_compute,fig_feat3_compute,talk01_compute}.py
```

- 옮긴 뒤 2026-12-18에 위의 CPU 그림 코드를 사본에서 모두 다시 돌렸다. 그림 38개와 묶음 PDF가 각 폴더에 그대로 생기는 것을 확인했다.
- 결과와 분석 스크립트는 `experiments/ST27_final_pipeline/`에서 읽는다(`figpaths.EXP`).
- 새 그림을 넣을 때는 `figpaths.CATEGORY`에 이름과 폴더를 한 줄 더하고, 이 목록과 `make_booklet.py`의 차례에도 넣는다.

## PoC 덱 그림 (2026-12-21)

- [`poc_dec/`](poc_dec): 사용자 요구사항 [`QCB_PoC_figure_requirements.md`](QCB_PoC_figure_requirements.md)에 따른 덱용 Fig 1–13과 선택 A·B. 그림마다 PNG·PDF·CSV가 있고, 코드와 덱 수치 일치표가 함께 있습니다. 안내는 [`poc_dec/README.md`](poc_dec/README.md)에 있습니다.
- 다운로드용 zip은 `poc_dec/code/make_package.py`가 `docs/figures/poc_dec_<날짜>.zip`으로 만듭니다(git에 넣지 않음).

## 여기에 모으지 않은 그림

초기 실험(2026-11)의 진단 그림은 최종본이 아니어서 각 실험 폴더에 기록으로 둔다.
- E01: `experiments/E01_three_places/figures/`
- E02: `experiments/E02_residual_direction/figures/`
- E03B: `experiments/E03B_adversarial_rounding_feasibility/figures/`
- E03B2: `experiments/E03B2_budget_sweep/figures/`
- E04: `experiments/E04_heldout_validation/figures/`
- ST24: `experiments/ST24_principle_checks/*.png`
