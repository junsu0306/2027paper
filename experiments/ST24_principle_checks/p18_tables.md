# ST24 P18: decomposition of the within-model class asymmetry (descriptive)

Registered expectations E1–E6 in prediction.md before this code. ST22 g1 rows; final-layer weights read on CPU.

Final-layer read failed for 55 models: ["KeyError('QCB-nonpatch__Ma__INT8-fbgemm__Blend__3845df20670f')"
 "KeyError('QCB-nonpatch__Ma__INT8-fbgemm__SIG__resnet18-dev')"
 "KeyError('QCB-nonpatch__Ma__INT8-fbgemm__WaNet__c47aa1d78cd8')"]
| group | dataset | n | E1 ρ(base2, base3) median | E2 same top class | M base2 / base3 / avg of the two (median) | E3 ρ(F-cond, noF) | E4 ρ(reach, ‖w‖) | ρ(reach, b) | E6 same top (other images) | ρ(base2, other) | E5 g(β.10)/g(β.25) | g(β.50)/g(β.25) | followed class: ‖w‖ pct / reach pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QCB | CIFAR-10 | 67 | 0.71 | 0.90 (29) | 0.51 / 0.40 / 0.41 | -0.06 | -0.06 | -0.13 | 0.93 (46) | 0.44 | 1.09 | 0.63 | 0.00 / 0.90 |
| QCB | CIFAR-100 | 20 | 0.60 | 0.93 (15) | 0.37 / 0.30 / 0.35 | 0.19 | 0.06 | -0.08 | 0.90 (10) | 0.44 | 1.10 | 0.53 | 0.35 / 0.99 |
| QCB | GTSRB | 15 | — | — | 0.68 / — / — | 0.14 | 0.44 | 0.16 | 0.93 (15) | 0.31 | 1.03 | 0.79 | 0.65 / 0.98 |
| normal | CIFAR-10 | 31 | 0.65 | 0.74 (31) | 0.16 / 0.16 / 0.15 | 0.01 | 0.01 | 0.05 | 0.32 (31) | 0.26 | 0.62 | 0.80 | 0.50 / 0.90 |
| normal | CIFAR-100 | 26 | 0.58 | 0.42 (26) | 0.12 / 0.12 / 0.12 | 0.11 | 0.15 | -0.05 | 0.15 (26) | 0.38 | 0.71 | 0.51 | 0.33 / 0.97 |
| normal | GTSRB | 26 | 0.69 | 0.42 (26) | 0.22 / 0.20 / 0.20 | 0.15 | 0.37 | 0.06 | 0.15 (26) | 0.40 | 0.60 | 0.90 | 0.66 / 0.95 |

GTSRB normals: ρ(class-mean normalised ‖w_k‖, training count) = 0.88 (n classes 43, n models 26).

Notes: E5 follows the true target for QCBs and the base2 top class at the M state for normals; ratios use the same state. ‖w‖ pct / reach pct = percentile of that class among the model's K classes.

## 읽기: 기대치 / 결과 (작성 2026-12-07T07:11Z)

| 기대치 (정상) | 결과 | 판정 |
|---|---|---|
| E1 base2·base3 클래스 이득 ρ 중앙값 ≥ .50 | CIFAR-10 .65, CIFAR-100 .58, GTSRB .69 | 맞음 |
| E2 M 상태 최고 클래스가 같은 비율 ≥ .50 | .74, .42, .42 | CIFAR-100·GTSRB에서 틀림 |
| E3 ρ(F 조건, noF) ≥ .50 | .01, .11, .15 | 틀림 |
| E4 GTSRB ρ(이득, ‖w‖) ≥ .30, ρ(‖w‖, 학습 빈도) ≥ .50 | .37, .88(CIFAR-10 .01, CIFAR-100 .15) | 맞음(GTSRB만) |
| E5 g(β.10)/g(β.25): QCB 표적이 정상 최고 클래스보다 .20 이상 큼 | QCB 1.03–1.10, 정상 .60–.71 | 맞음 |
| E6 다른 이미지에서도 같은 최고 클래스 ≥ .50 | 정상 .32, .15, .15(QCB .90–.93) | 틀림(정상의 최고 클래스는 이미지에 따라 바뀜) |

- **누락:** QCB 55개(비패치 키)는 코호트 로더에 없어 마지막 층을 읽지 못했습니다. QCB의 ‖w‖ 칸은 패치 QCB만입니다. GTSRB QCB에는 base3이 없습니다.
- **해석**
  - 정상의 클래스 비대칭은 대부분 재현되는 모델의 성질입니다. 두 번 잰 값을 평균해도 M이 거의 줄지 않습니다(GTSRB .22 → .20).
  - 그 성질은 두 몫으로 나뉩니다.
    - **클래스 사전 몫(불균형 데이터셋만):** 학습 빈도 → 마지막 층 행 노름(ρ .88) → 끌림(ρ .37). 장꼬리 학습에서 알려진 분류기 노름 불균형입니다.
    - **이미지에 기대는 몫:** 다른 이미지로 재면 정상의 최고 클래스가 대부분 바뀝니다(같음 15–32 %). QCB 표적은 90 % 넘게 그대로입니다.
  - 자연스러운 적대적 끌개(noF 순위)는 F 조건 뒤에 거의 남지 않습니다.

## 사후 추가 계산 (예측 없음, 같은 ST22 행)

- **승자의 저주:** base2에서 최고였던 클래스를 base3에서 다시 재면, 처음 값 대비 비율이 정상 .77–.92(데이터셋별), QCB .77–.96입니다. 그러므로 E5의 차이(QCB 1.03–1.10 대 정상 .60–.71)는 선택 효과만으로는 설명되지 않습니다.
- **교차 맞춤:** 한 측정에서 (상태, 클래스)를 고르고 다른 측정에서 점수를 냅니다.
  - 시드 사이 교차: 정상 데이터셋 퍼짐 ÷ IQR 1.35 → .84, AUROC .953(seed 집합)
  - 다른 이미지로 교차: 퍼짐 .21, GTSRB를 뺀 상수의 GTSRB 정상 오경보 .69 → .12. 다만 AUROC가 .903으로 떨어집니다. 다른 데이터셋 이미지가 QCB 측정도 약하게 하기 때문입니다.
- **예산 β .10:** M의 정상 데이터셋 퍼짐이 1.35 → .70으로 줄고, 데이터셋별 정상 95번째 백분위수는 .271, .252, .257로 비슷해집니다. AUROC는 .997입니다(abl, QCB 71개). ST22에서 사후 후보로 이미 적은 것과 같은 방향이고, E5가 그 기제를 줍니다.
- **예산 비 단독(β.10/β.25):** AUROC .923이고, 정상 중앙값은 .62, .71, .60입니다. 문턱 .9에서 정상 오경보 .06, .15, .08, QCB 탐지 .87입니다.
