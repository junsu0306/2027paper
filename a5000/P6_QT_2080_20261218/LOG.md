# P6 QT 메인 2080 수신 실행 LOG

계획은 [PLAN.md](PLAN.md)에 있다. 감독 프로세스가 아래에 시도 시작·종료, 보류, 건너뜀, 전달을 UTC로 덧붙인다.

- 2026-12-18T03:51:34Z 인계 커밋 38bcd8f6을 받아 병합했다(763560232). 원장 데이터 해시 3/3과 분할 해시 3/3이 Data/datasets/main과 같은 것을 확인했다. 학습 소스 번들(2,087,511 bytes)은 A5000 연구 서버에만 있다. 이 컨테이너에서는 A5000에 접속할 경로가 없어 사용자에게 복사를 요청했다(받을 곳: runs/P6_QT_2080_20261218/incoming/).
- 2026-12-18T03:51:34Z 수신 코드를 썼다: prepare_2080.py, attempt_2080.py(A5000 attempt.py에서 GPU 허용 줄과 import 경로만 바꿈, attempt_2080.diff), supervise_2080.py, deliver_2080.py.
  - 원장으로 만든 가짜 계획에서 dry run을 돌렸다. 수신 대상 94슬롯의 대기 상태가 인계 시점 dependency_at_handoff와 모두 같았다(준비 45, WAIT_MAIN_GROUPS 26, WAIT_RECIPE_REVIEW 12, WAIT_FIRST_THREE 8, 송신 대기 3).
  - 가짜 결과로 상태 전이도 확인했다. 앞 세 개가 끝나면 풀림, INVALID 2개에서 레시피 보류, GENERATION_FAILED도 시도로 셈, c100 재시도 상한.
- 2026-12-18T04:01:16Z 사용자 결정으로 취소("그러면 그냥 우리는 원래 하던거 하고 a5000한테 다 만들라고 하자"). 번들 감시를 멈추고 빈 run 폴더(runs/P6_QT_2080_20261218, incoming)를 지웠다. 학습, smoke, 수신 행은 없다. QT 반환 문서는 a5000/P6_scaling_cohort/QT_HANDOFF_RETURN_20261218.md이다.
- 2026-12-18T04:27:46Z 사용자: push 승인, A5000 예산 +500 작업자시간·마감 12-22 20:01 KST. 반환 문서에 적고 push했다.
