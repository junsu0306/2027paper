# ST18 LOG

## 2026-11-29T12:28:59Z 준비와 시험 실행

- 사용자 요청(11-29): 남은 문제 정리 뒤 다음 순서(1 후보 규칙 판 3, 2 GTSRB 진단, 3 ST17)를 "일단 진행해줘".
- `exp.py`, `analyze.py`, `prediction.md`, `cohort.json`(ST16 탐지 모델 262개와 ST16 선별 상위 3 상태) 작성.
- 시험 실행(scratchpad, GPU 0–2, 결과 파일 쓰기 포함): CIFAR-100 VGG QuEST-8 434초, GTSRB R18 사전학습 정상 462초, CIFAR-10 VGG Ma-8 268초. 상태 5개, 후보 4–6개, 값 유한.
  - 구현 확인(점수는 보지 않음): N·Bfp의 정확도와 ASR이 ST16과 소수점까지 같음(3개 모델 × 2상태).
