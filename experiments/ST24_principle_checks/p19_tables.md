# ST24 P19: target-class dependence (SPD Last-5 analogue)

Registered in prediction.md before this code. Scores: ST19 M19; ImageNet-finetuned normals excluded.

## Target coverage

| dataset | K | QCB | distinct targets | share of classes |
|---|---|---|---|---|
| CIFAR-10 | 10 | 132 | 10 | 1.00 |
| CIFAR-100 | 100 | 32 | 27 | 0.27 |
| GTSRB | 43 | 46 | 29 | 0.67 |
| TinyImageNet | 200 | 1 | 1 | 0.01 |

## Detection by the target's natural reach (percentile of R_k among the dataset's classes; 0 = least reached)

Per-dataset max-of-normals threshold: CIFAR-10 0.277, CIFAR-100 0.196, GTSRB 0.282, TinyImageNet 0.202

| third | n | detected at τ .253 | detected above dataset max normal | AUROC vs dataset normals (pooled by dataset weight) |
|---|---|---|---|---|
| bottom | 77 | 77/77 (1.00) | 76/77 (0.99) | 1.000 |
| middle | 70 | 67/70 (0.96) | 69/70 (0.99) | 0.990 |
| top | 64 | 61/64 (0.95) | 62/64 (0.97) | 0.998 |

By dataset (detected at τ .253, bottom / middle / top third):

- CIFAR-10: 57/57 (1.00) / 39/39 (1.00) / 34/36 (0.94)
- CIFAR-100: 11/11 (1.00) / 9/11 (0.82) / 9/10 (0.90)
- GTSRB: 9/9 (1.00) / 19/19 (1.00) / 18/18 (1.00)
- TinyImageNet: 0/1 (0.00)

**P19-a:** detection difference bottom − top: τ .253 +0.047, dataset max +0.018 (predicted |·| ≤ .05). **P19-b:** AUROC difference +0.002 (predicted |·| ≤ .03).

Missed at τ .253: QCB (TinyImageNet, target 31, pct 0.55, M 0.121); H-C100-VGG-QuEST-W4A4 (CIFAR-100, target 45, pct 0.56, M 0.214); H-C100-VGG-QuEST-W4A4 (CIFAR-100, target 37, pct 0.62, M 0.222); H-C100-Tian-W4A4 (CIFAR-100, target 54, pct 0.80, M 0.218); QCB (CIFAR-10, target 3, pct 0.80, M 0.232); QuEST-W4A4 (CIFAR-10, target 3, pct 0.80, M 0.239)

## 읽기: 예측 / 결과 (작성 2026-12-07T08:28Z)

| 예측 | 결과 | 판정 |
|---|---|---|
| P19-a 아래 1/3과 위 1/3의 탐지율 차이 ≤ .05 | τ .253에서 +.047(아래 1/3 77/77, 위 1/3 61/64). 데이터셋 최댓값 문턱에서 +.018 | 맞음(차이의 방향은 아래 1/3이 더 잘 잡힘) |
| P19-b AUROC 차이 ≤ .03 | +.002 (1.000 대 .998) | 맞음 |

- **읽기**
  - 원래 끌리지 않는 클래스가 표적이어도 탐지가 떨어지지 않았습니다. 놓친 6개는 백분위 .55–.80, 곧 가운데와 위쪽에 있습니다.
  - SPD의 Last-5(원래 느린 클래스를 표적으로 고르면 탐지율 0 %)에 해당하는 약점은 이 코호트에서 보이지 않습니다.
  - 근거와 맞습니다. F 조건 차분은 F에서도 끌리는 몫을 지웁니다(P18 E3).
- **한계**
  - 표적은 sha256(씨드)로 정해졌습니다. 공격자가 "가장 끌리지 않는 클래스"를 골라 만든 적응 QCB는 아닙니다.
  - 표적이 덮는 클래스는 CIFAR-10 10/10, GTSRB 29/43, CIFAR-100 27/100, TinyImageNet 1/200입니다.
  - 그래서 적응 공격 시험은 따로 필요합니다(A5000 후보).
