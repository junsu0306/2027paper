# 발표 그림 (PoC 발표용)

2026-12-15 사용자 요청: "poc 발표단계라 이정도 수준을 유지해주면서 체계적으로 처음부터 우리 발표내용에 맞게 들어갈 이런 자료들을 만들어줄 수 있어?", "문서와 pdf 파일만 남겨주고 내가 보기 편하도록 좀 정리해줘. 코드는 폴더 파서 따로 모아놓는다던지".

- **한 번에 보기:** [`QCB_talk_figures.pdf`](QCB_talk_figures.pdf). 목차 한 쪽 뒤에 그림이 발표 순서대로 한 쪽씩 들어 있고, 쪽마다 발표 자리와 한 줄 메시지가 붙어 있습니다.
- **순서:** FINAL 0.2의 사슬(현상 → 원리 → 방법 → 검증)을 따릅니다.
- **데이터:** 01–10은 설계 모델의 실제 측정값입니다. 11–13은 최종 평가(FE)의 결과입니다(2026-12-17). 12·13의 기존 탐지기는 커밋된 비교 표에서 읽습니다(MM-BD는 2026-12-17 전체 측정 뒤 넣음). 12는 처음 계획한 ROC 곡선 대신 칸별·평균 AUROC와 시험 TPR로 그렸습니다. 등록 비교가 칸마다 재고 칸 평균을 내므로, 칸을 섞은 하나의 ROC는 등록 수치와 맞지 않기 때문입니다.
- **진짜 트리거:** 01과 02(그리고 10의 작은 띠)에서만 씁니다. 공격을 설명하는 용도이고, 방법은 진짜 트리거를 쓰지 않습니다.
- **판정 위치 (2026-12-17 다시 그림):** 09와 10은 최종 판정 위치(입력 + 가장 깊은 경계를 뺀 단계 경계, FINAL 5.4; ResNet18은 입력 + layer1–3 출력)로 다시 그렸습니다. 09는 layer4 출력을 흐리게 '쓰지 않음'으로 두고 최댓값은 입력–layer3에서만 잡습니다. 10의 ③은 "except the deepest"와 쓰지 않는 위치 ×를, ④는 네 위치를 보입니다. (2026-12-16 메모: 그 전 판은 layer4 출력까지 포함한 덧붙임 전 기준이었음.)

## 그림 목록

| # | 파일 | 발표 자리 | 한 줄 메시지 | 데이터 |
|---|---|---|---|---|
| 01 | [`talk_01_threat.pdf`](talk_01_threat.pdf) | 문제 | 같은 이미지에 트리거를 넣으면 F는 정답, INT8 배포본은 표적('truck'). 정상 정확도는 둘 다 .93, 트리거 성공률은 F .02 대 배포본 1.00 | CIFAR-10 ResNet18 설계 QCB 1개 (`code/talk01_compute.py`) |
| 02 | [`talk_02_switch_map.pdf`](talk_02_switch_map.pdf) | 현상 1 | 설계 QCB 82개 × 배포 후보 127개의 켜짐 지도. 모두 어떤 후보에서는 켜지고, 어느 후보인지는 공격 계열마다 다름 → 후보를 열거하는 이유 | E1 |
| 03 | [`talk_03_bn_mechanisms.pdf`](talk_03_bn_mechanisms.pdf) | 현상 3 | BN 재추정만으로 켜지는 계열(Tian, Ma)과 활성 잡음이 있어야 켜지는 계열(QuEST: 잡음 0에서 0 %, 잡음이 있으면 71 %) → 상태 N·Bfp의 이유 | BN1 |
| 04 | [`talk_04_f_condition.pdf`](talk_04_f_condition.pdf) | 원리 1 | 모델마다 선 하나. F 조건을 빼면 QCB 점수가 정상 수준으로 무너짐(AUROC .990 → .732) | ST22 |
| 05 | [`talk_05_landscape.pdf`](talk_05_landscape.pdf) | 원리 1 (직관) | 섭동 평면 지형도. QCB는 F가 답을 지키는 구역 옆에 높이 .96의 봉우리, 정상은 그 밖에 .40의 낮은 언덕 | CIFAR-10 QCB·정상 각 1개 (`code/fig_hl_compute.py`) |
| 06 | [`talk_06_features.pdf`](talk_06_features.pdf) | 현상 4 (대비) | 특징 공간(t-SNE)에 세 방향 탐침. QCB는 표적 쪽만 "F는 그대로, 배포본만 이동" 92 % (다른 쪽 3 %, 2 %), 정상은 43 %, 20 %, 25 % | 같은 두 모델 (`code/fig_feat3_compute.py`) |
| 07 | [`talk_07_probe_vs_switch.pdf`](talk_07_probe_vs_switch.pdf) | 원리 3 (위치) | QCB 41개, 탐침 위치 × 스위치 위치. 스위치가 탐침 뒤에 있으면 대비 .90, 앞에 있으면 .02 | M1 |
| 08 | [`talk_08_positions.pdf`](talk_08_positions.pdf) | 원리 3 (위치) | 스위치가 앞에 있는 T8. 표적이 layer1 출력에서만 홀로 솟고(.37, 다른 클래스 ≤ .03), 깊어지면 다른 클래스가 올라와 묻힘 | DX1 |
| 09 | [`talk_09_one_score.pdf`](talk_09_one_score.pdf) | 원리 4 (판정) | 정상은 앞쪽 위치에서 조용해서 위치별 문턱이 낮고, 그 때문에 QAT·대조군 경보가 남. 판정 위치(입력–layer3)의 최댓값 하나로 판정하면 CIFAR-100 3 → 2, TinyImageNet 1 → 1, QCB는 그대로(17/17, 14/14). 덧붙임 전 판의 TinyImageNet 2 → 1에서 줄던 1개는 layer4 출력의 경보였음 | DX1 |
| 10 | [`talk_10_pipeline.pdf`](talk_10_pipeline.pdf) | 방법 | 방법 한눈에: 후보 127개 → 상태 5개 → 입력과 가장 깊은 경계를 뺀 단계 경계에 같은 탐침 → 위치별 점수 → 최댓값 하나를 정상 은행과 비교 (작은 그림은 실제 데이터) | E1, DX1 |
| 11 | [`talk_11_fe_scores.pdf`](talk_11_fe_scores.pdf) | 검증 (FE) | 칸마다 모델 점수 s(판정 위치의 최댓값)를 집단별로, 경보선(은행 100개 대비 p ≤ .05)과 함께. 32×32 QCB 281/285(표적 267), TinyImageNet 21/22(17), 은행 칸마다 5/100, QAT 4/126, 은행 밖 8/87, 대조군 11/24. 채운 점 = 보고 클래스가 표적 | FE 행 (`fe_analyze.py` 함수, `fe_tables.md`와 같은 수) |
| 12 | [`talk_12_detectors.pdf`](talk_12_detectors.pdf) | 검증 (FE) | 같은 모델에서 기존 탐지기. 칸별·평균 AUROC와 시험 TPR(나눔 규칙, FPR ≈ .05), oracle-Q·F 두 관점. 32×32 oracle-Q 평균 AUROC 우리 .996 대 MM-BD .714·BAN .591·SPD .770·BARBIE .721, 시험 TPR .989 대 .503·.219·.326·.406; TinyImageNet TPR .938 대 .514·.004·.091·.028 | `fe_bl_tables.md`, `fe_barbie_tables.md` (집합 a, BARBIE 주 분할) |
| 13 | [`talk_13_summary.pdf`](talk_13_summary.pdf) | 검증 (FE) | FE 한눈에: 집단별 경보율(95 % Clopper-Pearson)과 등록 기준선(F1–F8, H1), 오른쪽은 oracle-Q 시험 TPR 비교(우리 .989 대 MM-BD .503, BARBIE .406, SPD .326, BAN .219; TinyImageNet .938 대 .514, .028, .091, .004) | FE 행, 위 두 표 |
| S1 | [`S1_determinism.pdf`](S1_determinism.pdf) | 보충 | 같은 모델·같은 씨드에서 기본 GPU 모드는 값이 흔들리고, 결정적 계산은 두 번이 같음 | 2026-12-15 시험 실행 |
| S2 | [`S2_cd1_misses.pdf`](S2_cd1_misses.pdf) | 보충 | 이전 최종 방법이 놓친 32×32 QCB 14개 중 후보 단계 문제는 많아야 7개 | CD1 |

`extra/`에는 앞서 만든 단순한 그림과 첫 직관 그림이 보관돼 있습니다(위 그림들로 대체됨).

## 폴더

| 폴더 | 내용 |
|---|---|
| (여기) | README와 그림 PDF, 묶음 PDF |
| `png/` | 같은 그림의 PNG(300 dpi). 슬라이드에 붙일 때 사용 |
| `extra/` | 대체된 이전 그림(PDF) |
| `code/` | 그림 코드. `*_compute.py`는 GPU로 데이터를 만들고(결정적 계산, 상한 .15로 짧게), 나머지는 저장된 결과로 그림만 그림 |
| `data/` | 계산한 데이터. `*.npz`는 git에 넣지 않음(.gitignore). 지우면 `*_compute.py`로 다시 만듦 |

## 다시 만들기 (저장소 루트에서)

```
python experiments/ST27_final_pipeline/figures/code/talk_batch1.py     # 02, 03, 04, 07
python experiments/ST27_final_pipeline/figures/code/fig_hl_plots.py    # 05, 06, 08 (data/*.npz 필요)
python experiments/ST27_final_pipeline/figures/code/talk_batch2.py     # 01, 09, 10 (data/talk01_data.npz 필요)
python experiments/ST27_final_pipeline/figures/code/talk_fe.py        # 11, 12, 13 (FE 행과 fe_bl_tables.md·fe_barbie_tables.md)
python experiments/ST27_final_pipeline/figures/code/make_principle_figs.py   # S1, S2, extra/
python experiments/ST27_final_pipeline/figures/code/make_booklet.py    # QCB_talk_figures.pdf
# GPU 데이터: CUDA_VISIBLE_DEVICES=<3-7> ... fig1_compute.py → fig_hl_compute.py, fig_feat3_compute.py, talk01_compute.py
```
