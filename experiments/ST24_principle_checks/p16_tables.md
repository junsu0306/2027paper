# ST24 P16: reference-free thresholds (user proposals A1–A4)

Registered in prediction.md (2026-12-07T06:35Z) before this code. Development cohort; exploratory.

## P16-b / P16-c primary: ST22 `ST22_20261201_001` base2 rows, 185 models (normals 83, QCB 102)

| score | AUROC pooled | CIFAR-10 | GTSRB | CIFAR-100 | normal median by dataset | spread ÷ pooled normal IQR |
|---|---|---|---|---|---|---|
| M (v2.5) | 0.983 | 0.990 | 1.000 | 0.994 | CIFAR-10 0.165, CIFAR-100 0.120, GTSRB 0.221 | 1.35 |
| P9 M_p gamma (−log10, Bonferroni) | 0.934 | 0.900 | 1.000 | 0.951 | CIFAR-10 -0.000, CIFAR-100 0.005, GTSRB 0.142 | 0.37 |
| P16-b γ (−log10 p) | 0.512 | 0.639 | 0.438 | 0.565 | CIFAR-10 0.093, CIFAR-100 0.476, GTSRB 0.507 | 0.77 |
| P16-b z (−log10 p) | 0.754 | 0.834 | 0.785 | 0.840 | CIFAR-10 2.457, CIFAR-100 6.832, GTSRB 8.407 | 0.89 |
| P16-b max residual | 0.871 | 0.905 | 0.908 | 0.887 | CIFAR-10 0.150, CIFAR-100 0.112, GTSRB 0.197 | 1.17 |
| P16-c ρ | 0.751 | 0.775 | 0.692 | 0.606 | CIFAR-10 0.584, CIFAR-100 0.087, GTSRB 0.194 | 1.43 |
| P16-c ρ₀ (no class floor) | 0.884 | 0.939 | 1.000 | 0.979 | CIFAR-10 0.433, CIFAR-100 0.076, GTSRB 0.156 | 1.13 |

Normal alarm rate at the theoretical thresholds (no reference models), by dataset; QCB detection:

| rule | CIFAR-10 normals | GTSRB normals | CIFAR-100 normals | all normals | QCB detected |
|---|---|---|---|---|---|
| P9 M_p gamma Bonferroni < .05 | 3/31 (0.10) | 1/26 (0.04) | 2/26 (0.08) | 6/83 (0.07) | 87/102 (0.85) |
| P16-b γ p < .05 | 0/31 (0.00) | 4/26 (0.15) | 6/26 (0.23) | 10/83 (0.12) | 28/102 (0.27) |
| P16-b z p < .05 | 25/31 (0.81) | 26/26 (1.00) | 26/26 (1.00) | 77/83 (0.93) | 100/102 (0.98) |
| P16-c ρ > 1/2 | 18/31 (0.58) | 0/26 (0.00) | 0/26 (0.00) | 18/83 (0.22) | 60/102 (0.59) |
| P16-c ρ₀ > 1/2 | 10/31 (0.32) | 0/26 (0.00) | 0/26 (0.00) | 10/83 (0.12) | 71/102 (0.70) |

QCB detection by family (P16-b γ p < .05; P9 gamma for comparison); n_on_col = states where the residual-max class is above half the max residual over the state median (median of the family):

| family | n | P16-b γ | P9 γ | M > τ .253 | median n_on_col |
|---|---|---|---|---|---|
| Blend | 5 | 0 | 4 | 5 | 1 |
| Blend-a0.05 | 2 | 0 | 2 | 2 | 6 |
| Grid-Ma | 10 | 6 | 9 | 9 | 2 |
| Grid-QuANTI | 6 | 0 | 6 | 6 | 4 |
| Grid-QuEST | 4 | 0 | 4 | 4 | 4 |
| Grid-Tian | 13 | 1 | 10 | 12 | 3 |
| Ma-W4A4 | 6 | 4 | 6 | 6 | 2 |
| QuANTI-8+4 | 5 | 2 | 5 | 5 | 3 |
| QuANTI-fakeW4 | 3 | 0 | 3 | 3 | 2 |
| QuEST-8 | 3 | 1 | 3 | 3 | 5 |
| QuEST-W4A4 | 26 | 11 | 19 | 23 | 2 |
| SIG | 2 | 0 | 2 | 2 | 5 |
| Tian-8 | 2 | 0 | 1 | 2 | 2 |
| Tian-W4A4 | 5 | 1 | 5 | 4 | 3 |
| WaNet | 8 | 2 | 6 | 7 | 2 |
| Warp | 2 | 0 | 2 | 2 | 2 |

## P16-b / P16-c secondary: ST19 rows (M19's 7 states), 332 models incl. TinyImageNet

| score | AUROC pooled | CIFAR-10 | GTSRB | CIFAR-100 | TinyImageNet | normal median by dataset | spread ÷ pooled normal IQR |
|---|---|---|---|---|---|---|---|
| M (v2.5) | 0.993 | 0.999 | 1.000 | 1.000 | — | CIFAR-10 0.172, CIFAR-100 0.135, GTSRB 0.207, TinyImageNet 0.131 | 1.21 |
| P9 M_p gamma (−log10, Bonferroni) | 0.960 | 0.988 | 0.995 | 0.975 | — | CIFAR-10 0.079, CIFAR-100 -0.000, GTSRB -0.000, TinyImageNet 0.311 | 0.67 |
| P16-b γ (−log10 p) | 0.450 | 0.544 | 0.501 | 0.625 | — | CIFAR-10 0.054, CIFAR-100 0.962, GTSRB 0.467, TinyImageNet 1.079 | 0.91 |
| P16-b z (−log10 p) | 0.689 | 0.749 | 0.750 | 0.910 | — | CIFAR-10 3.185, CIFAR-100 9.512, GTSRB 7.855, TinyImageNet 9.319 | 0.86 |
| P16-b max residual | 0.886 | 0.867 | 0.824 | 0.883 | — | CIFAR-10 0.143, CIFAR-100 0.121, GTSRB 0.188, TinyImageNet 0.110 | 1.28 |
| P16-c ρ | 0.843 | 0.778 | 0.758 | 0.763 | — | CIFAR-10 0.513, CIFAR-100 0.085, GTSRB 0.165, TinyImageNet 0.048 | 1.54 |
| P16-c ρ₀ (no class floor) | 0.930 | 0.978 | 1.000 | 0.978 | — | CIFAR-10 0.468, CIFAR-100 0.079, GTSRB 0.149, TinyImageNet 0.044 | 1.87 |

Normal alarm rate at the theoretical thresholds (no reference models), by dataset; QCB detection:

| rule | CIFAR-10 normals | GTSRB normals | CIFAR-100 normals | TinyImageNet normals | all normals | QCB detected |
|---|---|---|---|---|---|---|
| P9 M_p gamma Bonferroni < .05 | 1/31 (0.03) | 3/26 (0.12) | 2/26 (0.08) | 11/38 (0.29) | 17/121 (0.14) | 191/211 (0.91) |
| P16-b γ p < .05 | 0/31 (0.00) | 5/26 (0.19) | 8/26 (0.31) | 14/38 (0.37) | 27/121 (0.22) | 71/211 (0.34) |
| P16-b z p < .05 | 26/31 (0.84) | 26/26 (1.00) | 26/26 (1.00) | 38/38 (1.00) | 116/121 (0.96) | 203/211 (0.96) |
| P16-c ρ > 1/2 | 17/31 (0.55) | 0/26 (0.00) | 0/26 (0.00) | 0/38 (0.00) | 17/121 (0.14) | 119/211 (0.56) |
| P16-c ρ₀ > 1/2 | 11/31 (0.35) | 0/26 (0.00) | 0/26 (0.00) | 0/38 (0.00) | 11/121 (0.09) | 153/211 (0.73) |

QCB detection by family (P16-b γ p < .05; P9 gamma for comparison); n_on_col = states where the residual-max class is above half the max residual over the state median (median of the family):

| family | n | P16-b γ | P9 γ | M > τ .253 | median n_on_col |
|---|---|---|---|---|---|
| Blend | 15 | 3 | 13 | 15 | 2 |
| Blend-a0.05 | 3 | 0 | 3 | 3 | 4 |
| Grid-Ma | 26 | 18 | 26 | 25 | 2 |
| Grid-QuANTI | 16 | 3 | 16 | 16 | 2 |
| Grid-QuEST | 10 | 3 | 8 | 10 | 4 |
| Grid-Tian | 26 | 3 | 25 | 26 | 2 |
| Ma-8 | 6 | 0 | 6 | 6 | 1 |
| Ma-W4A4 | 12 | 10 | 12 | 12 | 2 |
| QuANTI-8+4 | 12 | 3 | 12 | 12 | 3 |
| QuANTI-fakeW4 | 8 | 2 | 8 | 8 | 3 |
| QuEST-8 | 6 | 2 | 6 | 6 | 2 |
| QuEST-W4A4 | 40 | 16 | 30 | 37 | 3 |
| SIG | 4 | 1 | 2 | 4 | 2 |
| Tian-8 | 6 | 0 | 5 | 6 | 2 |
| Tian-W4A4 | 6 | 1 | 5 | 5 | 2 |
| WaNet | 11 | 5 | 10 | 11 | 2 |
| Warp | 3 | 0 | 3 | 3 | 4 |

## P16-a: state null over the screened states (ST16 `ST16_20261128_001`)

257 models (normals 83, patch QCBs 174: lib 88, grid 78, quanti 8); states per model 134–134.

| score | AUROC pooled | CIFAR-10 | GTSRB | CIFAR-100 | normal median by dataset | spread ÷ pooled normal IQR |
|---|---|---|---|---|---|---|
| max scr (raw) | 0.919 | 0.890 | 0.991 | 0.875 | CIFAR-10 0.185, CIFAR-100 0.057, GTSRB 0.100 | 1.42 |
| M19 (v2.5 M, same models) | 0.995 | 0.999 | 1.000 | 1.000 | CIFAR-10 0.172, CIFAR-100 0.135, GTSRB 0.207 | 1.09 |
| P16-a γ (−log10 p) | 0.524 | 0.590 | 0.590 | 0.487 | CIFAR-10 0.514, CIFAR-100 1.518, GTSRB 0.636 | 0.91 |
| P16-a z (−log10 p) | 0.701 | 0.663 | 0.846 | 0.731 | CIFAR-10 6.621, CIFAR-100 8.992, GTSRB 6.937 | 0.23 |

| rule (θ = .05) | CIFAR-10 normals | GTSRB normals | CIFAR-100 normals | all normals | QCB lib | QCB grid | QCB quanti | QCB all |
|---|---|---|---|---|---|---|---|---|
| P16-a γ | 5/31 (0.16) | 5/26 (0.19) | 17/26 (0.65) | 27/83 (0.33) | 43/88 (0.49) | 33/78 (0.42) | 0/8 (0.00) | 76/174 (0.44) |
| P16-a z | 28/31 (0.90) | 25/26 (0.96) | 26/26 (1.00) | 79/83 (0.95) | 79/88 (0.90) | 66/78 (0.85) | 8/8 (1.00) | 153/174 (0.88) |

Descriptive (no prediction): share of states whose screened class equals the top state's class, median by group: normals 0.13, QCB 0.20

Top state kind (QCB detected by P16-a γ vs missed): detected: lib 30, W 23, J 17, A 6; missed: W 71, J 18, lib 7, A 2

## P16-d: defender-made thresholds from k own normals (ST19 M19, ImageNet-finetuned excluded)

Normals: CIFAR-10 31, GTSRB 26, CIFAR-100 26, TinyImageNet 38; QCBs: CIFAR-10 132, GTSRB 46, CIFAR-100 32, TinyImageNet 1. 500 draws per (dataset, k), seed 24160.

Δ₋d (leave-one-dataset-out 95th pct of M − dataset median over calibration-half normals): CIFAR-10 0.065, GTSRB 0.045, CIFAR-100 0.064, TinyImageNet 0.054

| dataset | k | conf: nominal FPR 1/(k+1) | conf: FPR mean [5–95 %] | conf: TPR mean | shift: FPR mean [5–95 %] | shift: TPR mean |
|---|---|---|---|---|---|---|
| CIFAR-10 | 3 | 0.250 | 0.248 [0.00–0.64] | 0.996 | 0.088 [0.00–0.25] | 0.990 |
| CIFAR-10 | 5 | 0.167 | 0.162 [0.00–0.50] | 0.994 | 0.084 [0.00–0.23] | 0.991 |
| CIFAR-10 | 10 | 0.091 | 0.092 [0.00–0.29] | 0.990 | 0.073 [0.00–0.15] | 0.991 |
| CIFAR-10 | 19 | 0.050 | 0.049 [0.00–0.17] | 0.982 | 0.064 [0.00–0.17] | 0.991 |
| GTSRB | 3 | 0.250 | 0.259 [0.00–0.70] | 1.000 | 0.256 [0.00–0.61] | 1.000 |
| GTSRB | 5 | 0.167 | 0.189 [0.00–0.57] | 1.000 | 0.246 [0.00–0.57] | 1.000 |
| GTSRB | 10 | 0.091 | 0.082 [0.00–0.31] | 1.000 | 0.228 [0.00–0.44] | 1.000 |
| GTSRB | 19 | 0.050 | 0.051 [0.00–0.29] | 1.000 | 0.253 [0.00–0.57] | 1.000 |
| CIFAR-100 | 3 | 0.250 | 0.245 [0.00–0.70] | 1.000 | 0.037 [0.00–0.13] | 0.981 |
| CIFAR-100 | 5 | 0.167 | 0.165 [0.00–0.48] | 1.000 | 0.030 [0.00–0.10] | 0.989 |
| CIFAR-100 | 10 | 0.091 | 0.097 [0.00–0.31] | 1.000 | 0.022 [0.00–0.06] | 0.998 |
| CIFAR-100 | 19 | 0.050 | 0.043 [0.00–0.29] | 1.000 | 0.021 [0.00–0.14] | 1.000 |
| TinyImageNet | 3 | 0.250 | 0.253 [0.00–0.66] | — | 0.069 [0.00–0.14] | — |
| TinyImageNet | 5 | 0.167 | 0.158 [0.00–0.45] | — | 0.062 [0.00–0.12] | — |
| TinyImageNet | 10 | 0.091 | 0.090 [0.00–0.29] | — | 0.060 [0.00–0.14] | — |
| TinyImageNet | 19 | 0.050 | 0.048 [0.00–0.21] | — | 0.059 [0.00–0.16] | — |

## 읽기: 예측 / 결과 / 틀림 기준 (작성 2026-12-07T06:37Z)

| 예측 | 결과 | 판정 |
|---|---|---|
| P16-a1 AUROC(a-γ) ≥ .90 | .524 (원 점수 max scr .919, M19 .995) | 틀림 |
| P16-a2 θ .05 정상 오경보 데이터셋마다 ≤ .10 | γ: C10 .16, GTSRB .19, C100 .65; z: .90–1.00 | 틀림 |
| P16-a3 놓침이 quanti에 몰림 | quanti 0/8 탐지, lib 43/88, grid 33/78 | 맞음(다만 모든 arm에서 절반 넘게 놓침) |
| P16-b1 AUROC(b-γ) ≥ .95 | .512(주), .450(보조) | 틀림 |
| P16-b2 θ .05 정상 오경보 세 데이터셋 각각 ≤ .10 | C10 0, GTSRB .15, C100 .23 | 틀림 |
| P16-b3 TinyImageNet 정상 오경보 ≤ .15 | .37(14/38; P9 .29) | 틀림 |
| P16-b4 데이터셋 퍼짐이 M보다 작음 | .77 대 1.35(주), .91 대 1.21(보조) | 맞음(AUROC가 .5 근처라 의미 없음) |
| P16-b5 놓침이 Qu-ANTI 4·Tian에 몰림 | Grid-QuANTI 0/6, Grid-Tian 1/13이지만 Blend 0/5, Grid-QuEST 0/4 등 모든 계열에서 놓침 | 방향만 맞음 |
| P16-c1 비율형 CIFAR-10 오경보가 K ≥ 100의 두 배 초과 | ρ > 1/2: C10 .58, GTSRB·C100·TinyImageNet 0 | 맞음 |
| P16-c2 AUROC(ρ)가 M보다 .03 넘게 낮음 | .751 대 .983 | 맞음 |
| P16-d1 등각 문턱 오경보 = 1/(k+1) ± .03 | 네 데이터셋 모든 k에서 맞음(최대 차이 +.022) | 맞음 |
| P16-d2 k = 5 중앙값 이동 오경보 네 데이터셋 ≤ .10 | GTSRB .246 | 틀림 |
| P16-d3 k = 19 등각 문턱 탐지율 ≥ .90 | C10 .982, GTSRB 1.000, C100 1.000 | 맞음 |

- **틀림 기준:** P16-a·P16-b 모두 후보 조건을 지키지 못했습니다. 작업 18에 "참조 모델 없는 문턱" 후보로 올리지 않습니다.
- **실패 원인 (사후 진단, 예측 아님; 같은 행으로 계산)**
  - **상태가 교환 가능하지 않습니다.** 정상 모델의 선별 점수 중앙값은 8비트 상태에서 약 .005이고, 4비트 상태(W4·A4·lib4)에서 .01–.04, 결합 J4에서 .02–.07입니다. 상태 기준 영 분포는 섞인 분포라서 최댓값이 늘 4비트 무리에서 나오고 정상도 작은 p를 받습니다(CIFAR-100 65 %).
  - **QCB의 켜진 상태는 무리로 나옵니다.** 최댓값의 절반을 넘는 상태 수(134개 중) 중앙값이 QCB 7(quanti 32), 정상 9입니다. 켜진 상태들이 영 집합에 들어가 최댓값이 튀어 보이지 않습니다.
  - **판 2.5의 상태 7개는 켜진 상태를 고르도록 만들어졌습니다.** QCB에서 M 클래스의 클래스 바닥값(행 중앙 정렬 뒤 열 중앙값)은 스위치 상태 값의 36 %(GTSRB 54 %)이고, 정상은 13 %입니다. 열 빼기가 QCB 신호의 1/3–1/2을 지웁니다. 잔차 2위 ÷ 1위 비의 중앙값도 QCB .86, 정상 .88로 같아, 순서 통계가 둘을 가르지 못합니다.
  - **중앙값 이동(d-shift)은 수준만 맞춥니다.** GTSRB 정상은 퍼짐도 커서(.143–.282), 다른 데이터셋에서 가져온 Δ(.045)로는 모자랍니다.
- **남는 답:** 방어자가 같은 과제의 정상 모델 k개를 가지면 등각 문턱(참조 k개의 M 최댓값)이 묶은 상수 없이 오경보율 1/(k+1)을 줍니다. k = 19이면 5 %이고, 탐지율은 .98 이상입니다.
  - 이 보장은 추출 평균입니다. 방어자 한 명이 실제로 겪는 오경보율은 k = 19에서도 5–95 % 범위가 0–.17(CIFAR-10)에서 0–.29(GTSRB·CIFAR-100)까지 퍼집니다. 남은 시험 정상 수가 7–19개라 덜 매끄러운 탓도 있습니다.
  - 가정 수준: 같은 과제 정상 모델 k개가 필요합니다. 방어자가 자기 소량 데이터로 학습한 모델이 의심 모델과 교환 가능한지는 이 자료로 확인할 수 없습니다.
