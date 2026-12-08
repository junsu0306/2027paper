# P4 LOG (UTC, 덧붙이기만)

- 2026-12-06T14:59Z 받는 쪽(2080 Ti)이 요청을 작성했습니다(사용자 승인 2026-12-06, REQUEST.md 첫 줄). REQUEST.md, prediction.md, SLOTS.json(132 슬롯: V 103, F 15, MB 14), make_slots.py. 근거는 2026-12-05T16:10Z 받는 쪽 Drive 감사(P3 기록 42개, 기록 없음 10)와 Data MODEL_MANIFEST.csv(정상 레시피, 정확도 하한, 데이터 해시)입니다. A5000 작업은 아직 시작 전입니다.
- 2026-12-07T08:12Z 받는 쪽이 묶음 NB(87 슬롯, development)를 더했습니다(사용자 지시 2026-12-07, REQUEST.md 0절, prediction.md 덧붙임). 기존 132 슬롯은 바뀌지 않았습니다(make_slots.py로 다시 만들어 비교함). push 전이라 A5000 작업은 아직 시작 전입니다.
- 2026-12-07T08:30Z 사용자 지시로 push했습니다(origin/master d39c8d7, NB 덧붙임 포함). A5000이 이 커밋을 받아 시작할 수 있습니다.
- 2026-12-07T17:05Z 받는 쪽이 NB 레시피 비율을 바꿨습니다(사용자 지시, REQUEST.md 0.4): TinyImageNet PlainCE 16·LS 7, GTSRB10 LS 13·QAT-W8 10·QAT-IAO 9. SLOTS.json을 다시 만들었고 슬롯 수는 그대로입니다. A5000이 받으려면 push가 필요합니다.
- 2026-12-08T03:13Z 받는 쪽이 12-07T17:05Z의 NB 비율 변경(push 전)을 되돌렸습니다. NB는 push된 d39c8d7 그대로입니다. 대신 묶음 NB2(128 슬롯, development)를 더했습니다(사용자 결정 2026-12-08, REQUEST.md 0.4, prediction.md 덧붙임). 내용은 받는 쪽 은행을 칸마다 100개, 같은 레시피 구성으로 채우는 정상·대조군과 TinyImageNet QCB(VALID 12)입니다. 예산은 +72시간 / +480 작업자시간입니다(합계 168시간 / 1,120). make_slots.py로 다시 만들었고, push된 219 슬롯은 하나도 바뀌지 않았습니다(id·내용 비교). 분모는 347입니다.
- 2026-12-08T03:17Z 사용자 지시로 push했습니다(origin/master e4e1cef, NB2 포함). A5000이 pull하면 NB 다음에 NB2를 돌릴 수 있습니다.
