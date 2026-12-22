# Tian4 송수신 ASR 차이: 실행 없이 확인한 재현 조건

2026-12-22 UTC. 기존 VALID 판정·체크포인트·전달물을 변경하지 않는 소스/기록 비교다. 탐지기·기준선·최종 평가 분할은 실행하지 않았다. P8의21슬롯이나 판정 기준도 변경하지 않는다.

| P6 슬롯 | 선택 시도 | 생성 attack_validation Q ASR | 메인 수신 보고 Q ASR |
|---|---:|---:|---:|
| QT-c100-tian4-s1 | 3 | .90505 | .0848 |
| QT-c100-tian4-vgg-s1 | 3 | .98030 | .7157 |
| QT-c100-tian4-s3 | 2 | .99040 | .837 (반올림) |

메인 수치는 `experiments/ST27_final_pipeline/analysis_FE.md` 11절 및 `fe_late4_tables.md`의 기록이다. 생성 수치는 `runs/P6_A5000_20261210_001/models/<slot>/attemptN/result.json`이다.

## 확인한 차이

1. **보정 이미지가 다르다.** 세 생성 결과의 `deployment_calibration`은 모두 `train_dev_1000`, RNG seed3056221888, train ID SHA256 `82c6b26aa0638b4314ce6ef47738e34a64f8939685d49209e294921d681fdfde`, `quant_cal_images_used=false`다. 저장소 `src/qcbobs/data.py`는 수신용 cal에 `quant_cal` 1000개를 읽는다. 같은1000개라는 이유로 같은 보정으로 볼 수 없다.
2. **활성 범위를 측정하는 시점이 다르다.** 생성 frozen `sources/short_recovery_v29/src/matian/w4a4_quant.py:132`의 `deploy`는 FP 가중치 복사본에 observer를 붙여 범위를 관측하고, observer를 고정한 뒤 가중치를 양자화한다. 로컬 참조 `/workspace/MultiViewDetection/scripts/v6/supp3/deploysim.py:350`의 `build`는 `_weights(...)`를 먼저 수행한 뒤 활성 observer로 보정한다. `efrap4_io8`은 해당 경로를 쓴다. 양자화 가중치가 바꾼 중간 활성 범위 때문에 동일 입력에도 두 경로의 Q가 달라질 수 있다.
3. **검증 분할도 동일하지 않다.** 생성은 attack_validation2000개(표적 제외1980개), 수신 코드의 test 입력은 final_behavior_test다. 이 차이와 위 두 보정 차이를 분리해서 확인해야 한다.
4. **현재 export parity는 FP 그래프 일치다.** 세 결과의 strict load 및 FP logit 차이0은 확인되지만, 서로 다른 보정으로 만든 송수신 Q 그래프까지 일치한다는 검증은 아니다.

## 확정하지 않은 것과 메인 재현 순서

위 차이는 ASR 하락의 구체적인 후보이며, 이번 읽기 전용 비교만으로 각 차이가 하락의 몇%를 설명하는지는 알 수 없다. 특히 로컬 MVD HEAD는 `c7ea720ed47743636f833a78e6fa9b2325853a17`이며, `src/qcbobs/env.py`의 pin `21f16bdd...` 객체는 이 서버에 없다. 따라서 메인에서 실제 사용한 deploysim 파일과 아래 해시를 먼저 비교해야 한다. 로컬 deploysim SHA256은 `8784fca00702543131c3b4ef97bb668e76f1988090beab7a0bc7d2214e27ce00`이다.

메인에서 별도 재현 등록 후 확인할 순서:

1. 수신 model.pt의 SHA256을 생성 결과와 대조한다: s1 `3f6e7012bde4a5711b42d6d681628b0ba8ca800d3cd9db1c2aebdada56c5554c`, VGG s1 `a99646a3b4572c49eb97661c523bf84e07882295eeb2ada031879818f9817064`, s3 `9e335148061c5b7bd2ab30a1093e24fd27e2ce936c91dab4347c7602402e241b`.
2. 같은 그래프·정규화·6×6 흰 패치·표적·attack_validation 입력에 frozen 생성 배포와 수신 배포를 적용한다. 먼저 생성 보정 ID와 순서까지 같게 해서 FP/Q logits 일치를 확인한다.
3. 보정 데이터만 교체한 경우, 가중치 양자화/observer 순서만 교체한 경우를 나눠 본다. 두 요인을 동시에 바꾼 값으로 원인을 단정하지 않는다.
4. 최종 평가 수치는 해당 재현과 구분해 보존한다. 어느 구현을 기준으로 삼을지는 배포 정의에 맞춰 결정하고 기존 성공/실패 기록을 소급 수정하지 않는다.

이 보고서는 메인에서 바로 비교할 경로와 해시를 제공한다. 새로운 모델 학습이나 기존 탐지 성적의 재해석을 근거 없이 추가하지 않는다.
