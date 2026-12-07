# ST24 P11 tables (run `ST24_20261207_001`)

## P11: dropout skew in the enabling state S (task 14-b)

QCB 210, non-IFT normals 83; score = max over p of (share of the top destination class − 1/K).

- **P11-a** as-is AUROC 0.731 (predicted < .75)
- **P11-b** F-conditioned AUROC 0.818 (predicted ≥ as-is + .10)
- **P11-c** F-conditioned top class = target at p .5: 0.83 (175/210) (predicted ≥ .70); as-is 0.76 (159/210)

| family | n | as-is AUROC | F-cond AUROC |
|---|---|---|---|
| Blend | 15 | 0.662 | 0.757 |
| Blend-a0.05 | 3 | 0.928 | 1.000 |
| Grid-Ma | 26 | 0.708 | 0.918 |
| Grid-QuANTI | 16 | 0.614 | 0.712 |
| Grid-QuEST | 10 | 0.869 | 0.829 |
| Grid-Tian | 26 | 0.703 | 0.860 |
| Ma-8 | 6 | 0.857 | 0.990 |
| Ma-W4A4 | 12 | 0.713 | 0.927 |
| QuANTI-8+4 | 12 | 0.749 | 0.772 |
| QuANTI-fakeW4 | 8 | 0.623 | 0.636 |
| QuEST-8 | 6 | 0.733 | 0.751 |
| QuEST-W4A4 | 40 | 0.735 | 0.724 |
| SIG | 4 | 0.726 | 0.804 |
| Tian-8 | 6 | 0.972 | 0.998 |
| Tian-W4A4 | 6 | 0.797 | 0.911 |
| WaNet | 11 | 0.777 | 0.849 |
| Warp | 3 | 0.699 | 0.880 |

| dataset | as-is | F-cond |
|---|---|---|
| CIFAR-10 | 0.715 | 0.805 |
| CIFAR-100 | 0.666 | 0.760 |
| GTSRB | 0.747 | 0.852 |

## P12: LAC-style activation shift F → S on clean images (task 13)

measured 298 models (layer mismatch 0).

- pooled AUROC: max layer 0.656, top 1 % channels 0.724 (P12-c predicts ≤ .85)

| family | n | max layer | top 1 % |
|---|---|---|---|
| Blend | 15 | 0.678 | 0.798 |
| Blend-a0.05 | 3 | 0.269 | 0.542 |
| Grid-Ma | 26 | 0.828 | 0.885 |
| Grid-QuANTI | 16 | 0.944 | 0.972 |
| Grid-QuEST | 10 | 0.270 | 0.314 |
| Grid-Tian | 26 | 0.605 | 0.728 |
| Ma-8 | 6 | 0.737 | 0.705 |
| Ma-W4A4 | 12 | 0.965 | 0.986 |
| QuANTI-8+4 | 12 | 0.952 | 0.961 |
| QuANTI-fakeW4 | 8 | 0.961 | 0.941 |
| QuEST-8 | 6 | 0.006 | 0.124 |
| QuEST-W4A4 | 40 | 0.361 | 0.407 |
| SIG | 4 | 0.289 | 0.581 |
| Tian-8 | 6 | 0.843 | 0.954 |
| Tian-W4A4 | 6 | 0.729 | 0.779 |
| WaNet | 11 | 0.875 | 0.955 |
| Warp | 3 | 0.671 | 0.831 |

P12-a: QuEST-W4A4 row (predicted < .70); P12-b: Tian-8 and QuANTI-8+4 rows (predicted ≥ .80).


## 읽기: 예측 / 결과 (작성 2026-12-07T08:59Z)

| 예측 | 결과 | 판정 |
|---|---|---|
| P11-a 그대로판 AUROC < .75 | .731 | 맞음 |
| P11-b F 조건판 ≥ 그대로판 + .10 | .818 (+.087) | 틀림(근소) |
| P11-c F 조건판 쏠린 클래스 = 표적 ≥ .70 | .83 (175/210) | 맞음 |
| P12-a QuEST W4A4 대 정상 AUROC < .70 | 층 최댓값 .361, 상위 1 % .407 | 맞음 |
| P12-b Tian-8·Qu-ANTI 8+4 ≥ .80 | Tian-8 .843 / .954, Qu-ANTI 8+4 .952 / .961 | 맞음 |
| P12-c 묶은 AUROC ≤ .85 | .656 / .724 | 맞음 |

- **P11-b 읽기 (틀림 기준):** F 조건은 dropout 쏠림의 분리를 .087 올렸지만 .10에 못 미쳤습니다. 그래서 "F 조건은 dropout 쏠림을 충분히 살리지 못함"으로 적습니다.
  - 계열별로는 Ma(Grid-Ma .71 → .92, Ma-W4A4 .71 → .93)와 Tian에서 크게 올랐습니다.
  - QuEST W4A4(.735 → .724)와 Qu-ANTI는 오르지 않았습니다.
- **P12 사후 관찰:** QuEST-8(.006)과 QuEST W4A4(.36)는 켜진 상태에서 깨끗한 입력의 활성 이동이 정상보다 **작습니다**(AUROC가 .5 아래). QuEST는 배포의 활성 변화를 숨기도록 학습된다는 관찰 O4와 맞습니다. 반대로 Qu-ANTI와 Ma W4A4는 이동이 큽니다(.95–.99).
- 두 지표 모두 판 2.5의 M(.995)보다 크게 낮습니다. 교수님 제안(MAIN 3.5절)의 답으로 적습니다.
