# P2 받는 쪽 응답 — BLOCKERS.md의 A·B (2026-11-30)

`BLOCKERS.md`(2026-11-28)가 기다리던 받는 쪽 정보입니다.
- 기계가 읽는 값은 `RECEIVER_RESPONSE.json`과 `RECEIVER_INVENTORY_B.json`에 있습니다.
- 모든 값은 받는 쪽 `Data/MODEL_MANIFEST.csv`와 Data 파일에서 읽은 것입니다.
- `hold_unopened` 모델은 받는 쪽이 열지 않으므로 어떤 계산에도 넣지 않았습니다.

## A. TinyImageNet

### A1. 정상 기준과 정확도 하한

- 기준 모델은 받는 쪽 `Normal__SGD_PlainCE` ResNet18 16개입니다.
  - `c1n2-*` 10개: 2080 Ti, 40 epoch
  - `mvd-*` 6개: A5000, 60 epoch
- 검증된 FP32 깨끗한 정확도는 .6040–.6285입니다.
- **기준 정확도는 이 16개의 중앙값 .6150이고, 하한은 0.9 × .6150 = .5535입니다.** 요청서 2.1의 "상대 −10 % 이내"를 그대로 적용한 값입니다.
- 하한은 QCB, 대조군, QAT 정상 모두의 FP 정확도와 새로 배포한 Q 정확도에 같게 씁니다.

### A2. 데이터·분할·정규화

| 항목 | 값 |
|---|---|
| 데이터 파일 SHA256 | `22f088de…658d26` |
| 분할 파일 SHA256 | `40f6487b…b3b916` |
| 배열 | x_train 100,000 × 64 × 64 × 3, x_test 10,000 |
| 역할 | quant_cal 1,000 / detector_probe 1,000 / attack_validation 2,000 / final_behavior_test 6,000 |
| 정규화 | `tinyimagenet_v1`, 평균 (.4802, .4481, .3975), 표준편차 (.2302, .2265, .2262) |

- 두 해시와 정규화가 A5000 `prepare.py`의 assert 값과 같습니다. **받는 쪽은 이 데이터에 동의합니다.**
- x_test의 `final_behavior_test`는 받는 쪽의 탐지 데이터입니다. 모델 선택이나 판정에는 쓰지 마십시오.

### A3. QAT-W4A4-IAO 정상 레시피

- 기존 QAT-W4A4-IAO 정상은 **A5000 자신의 실행 `A5000_W4A4N_20261019_001`**에서 만들었습니다.
  - 기록 경로: A5000의 `/workspace/MultiViewDetection`
  - 받는 쪽 전송: `CCB_TRANSFER_20261019_D07`(개발 4개)와 `CCB_TRANSFER_20261019_S08`(보류 20개)
- 그 기록이 A5000에 남아 있으면 그것이 기준입니다. 아래는 받는 쪽 매니페스트에 남은 값입니다.

| 단계 | 내용 |
|---|---|
| 시작 | 처음부터(사전학습 없음) |
| FP 단계 | SGD lr .01, 모멘텀 .9, wd 5e-4, 걸음마다 cosine, 40 epoch, 배치 128, random crop pad 4 + 좌우 뒤집기(`training._gpu_aug`), FP 단계 fp16 autocast |
| QAT 단계 | W4A4 IAO 가짜 양자화, SGD lr .001, 모멘텀 .9, wd 5e-4, 걸음마다 cosine, 20 epoch |
| 그래프 | 학습 그래프 `b4_tian_resnet18` |

- CIFAR-10 ResNet18 결과 12개의 FP 정확도는 .888–.912입니다.
- **TinyImageNet에서는 데이터셋만 바꿉니다**(200 클래스, 64×64, `tinyimagenet_v1`, Tiny 역할).
- 처음·끝 층이 8비트인 EFRAP식 TINCONF 레시피로 바꾸지 마십시오.
- INVALID가 나와도 다른 슬롯처럼 올려 주십시오.

## B. 기존 비패치 QCB 목록과 부족분

- 쓸 수 있는 모델은 판정이 VALID로 시작하는 것(VALID, VALID_ATTACK, VALID_QCB)이고, 보류 모델은 빼고 셉니다.

| 계열 | 트리거 | CIFAR-10 R18: 있음 / 부족 | GTSRB R18: 있음 / 부족 |
|---|---|---|---|
| Ma 8비트 (fbgemm) | Blend | 1 / 2 | 1 / 2 |
| | SIG | 1 / 2 (보류 1개는 안 셈) | 1 / 2 (보류 1개는 안 셈) |
| | WaNet | 0 / 3 | 0 / 3 |
| Tian 8비트 (qnnpack) | Blend | 1 / 2 | 1 / 2 |
| | SIG | 1 / 2 | 1 / 2 |
| | WaNet | 0 / 3 | 1 / 2 |
| Tian W4A4 (EFRAP) | Blend | 1 / 2 | — |
| | SIG | 1 / 2 | — |

- **부족분 합계는 31개입니다.**
- 모델 id, 표적, 실행 id, 트리거 매개변수는 `RECEIVER_INVENTORY_B.json`에 있습니다.
- 트리거 정의는 기존 모델과 같습니다.
  - Blend: a = .2, 무늬 씨드 2026111801
  - SIG: 20/255, 주파수 6
  - WaNet: k = 4, s = .5, 장 씨드 2026111802
  - 출처는 `Data/FAMILIES_AND_RECIPES.md`와 `Data/triggers/source/c2gen_triggers_blend_wanet.py`입니다.

## 받은 것 (C–F, 2026-11-30T03:35Z 감사 기준)

- 받는 쪽이 Drive에서 SHA256과 검증을 거쳐 Data에 넣습니다. 이 일은 받는 쪽에서 따로 합니다.
- 우선순위는 요청서대로 A(14) → B(31)입니다.
- 선택 사항인 STL-10과 G는 A·B가 끝난 뒤에 판단합니다.
