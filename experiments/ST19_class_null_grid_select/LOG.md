# ST19 LOG

## 2026-11-30T04:03Z 준비와 시험 실행

- 사용자 요청(11-30): "진행해보고 Ma 격자 선별도 같이 진행해봐".
- 작성: `exp.py`, `analyze.py`, `prediction.md`, `cohort.json`(337개).
  - ST18 코호트 262개와 ST17에만 있는 비패치 QCB 36개, TinyImageNet 39개입니다.
- 실행 전 확인: ST17 행에는 g1이 저장되지 않았습니다(후보 상위 3만 저장). 그래서 ST17 모델의 g1은 이 run에서 처음 계산합니다.
- 시험 실행(scratchpad, GPU 1, 점수는 보지 않음)
  - 정상 3개: 격자 통계 200초(float64 SVD는 너무 느려 float32로 바꿈). round 1 상태당 CIFAR-10 R18 6초, CIFAR-100 VGG 33초, TinyImageNet 303초(4.8 GB).
  - exp.run 구조 확인
    - CIFAR-100 VGG 정상: 248초, 1.4 GB
    - CIFAR-100 R18 비패치 QCB: 400초, 2.0 GB
    - 행 구성(격자, 옛·새·다시 잰 상태, ASR)이 맞고 오류가 없었습니다.
- run 나눔(`ST19_PART`): 64×64 작업이 한 GPU에 겹치지 않게 합니다(ST17의 교훈).
  - 주 run: TinyImageNet 외 298개, GPU 1–7에 작업자 2개씩
  - TinyImageNet run: 주 run이 끝난 뒤 GPU당 1개
- GPU 0에는 다른 작업(1.5 GB, 사용률 36–45 %)이 있어 쓰지 않습니다.

## 2026-11-30T04:30Z 주 run 시작

- 사용자 승인(11-30): "0번도 같이해서 진행하자". 처음 시작은 자동 권한 검사에서 막혀, 승인을 받은 뒤 시작했습니다.
- GPU 0의 다른 작업(PID 32032, 1.5 GB, 우리 컨테이너 밖)은 사용률이 낮아, 사용자가 GPU 0도 함께 쓰기로 정했습니다. 같은 규칙(여유 메모리 대기)으로 씁니다.
- run ST19_20261130_001 (`ST19_PART=main`, 298개)
  - GPU 0–7에 작업자 2개씩, need_mib 2500, 커밋 a3c1123
  - 04:30Z에 작업자 16개 동작, GPU 사용률 100 %, GPU당 약 1.4 GB
- TinyImageNet run(ST19_20261130_002, 39개)은 주 run이 끝나면 GPU당 1개로 시작합니다.
- 예상: 주 run 약 2.3시간, TinyImageNet 약 3시간
