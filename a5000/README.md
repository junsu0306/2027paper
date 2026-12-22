# A5000 생성 요청

새 모델(대조군 추가 등)이 꼭 필요할 때만 씁니다.

1. 요청을 `a5000/<요청 id>/`에 둡니다: `REQUEST.md`(이유, 슬롯 목록, 명령), 슬롯 JSON. 커밋하고 push합니다.
2. 사용자가 A5000에서 그 커밋을 받아 명령을 실행하고, rclone으로 Google Drive에 올립니다.
3. 내려받아 SHA256을 확인하고, 검증과 함께 Data에 추가합니다(사용자의 Data 절차).

## 요청 목록

2026-12-22 추가 (사용자: "이 작업은 a5000에서 할거라 지금 드라이브에 없는것 기준으로 몇개가 더 필요한지 내역까지 포함해서 push 해줘"): [P8_supplement_shortfall/REQUEST.md](P8_supplement_shortfall/REQUEST.md). P6 본 슬롯 가운데 2026-12-22T05:35Z Drive에 VALID가 없는 21개(32×32 QT/RQT QuEST-8 13, 비패치 WaNet 8). 슬롯 정의는 P6 그대로, 예산·마감은 사용자가 정함.

2026-12-18 작성, **초안: 실행 금지(사용자 실행 승인 전; REQUEST 맨 위 참조)**: [P7_adaptive_attack/REQUEST.md](P7_adaptive_attack/REQUEST.md). 받는 쪽 방법을 겨냥한 적응 공격 QCB: 공통 섭동 적대 학습(ADUP), 좁은 백도어 영역(ADSH), BN 재추정 회피(ADN), 대조(AD0). CIFAR-10 ResNet18, Ma-8·Tian-8, 본 48 + 예비 8, 48시간 / 200 작업자시간.
2026-12-10 추가: [P6_scaling_cohort/REQUEST.md](P6_scaling_cohort/REQUEST.md). 최종 평가표의 칸마다 QCB 50개 보충과, 해상도·클래스 수 확인용 TinyImageNet·STL-10-96 칸. 431 슬롯, P4 남은 작업보다 먼저, 96시간 / 600 작업자시간.
2026-12-09 추가: [P5_plaince_bank/REQUEST.md](P5_plaince_bank/REQUEST.md). 최종 측정(v2.7) 주 결과표용 정상 참조 은행. SGD_PlainCE 정상을 CIFAR-10·100·GTSRB × ResNet18·VGG16-BN 6칸에 칸마다 100개(예비 5), 같은 코드와 설정으로 seed만 다르게 만듭니다. 630 슬롯, P4 남은 작업보다 먼저, 72시간 / 480 작업자시간.

2026-12-06 추가: [P4_confirmation_cohort/REQUEST.md](P4_confirmation_cohort/REQUEST.md). 떼어 둔 확인 코호트(V), P3 마무리(F), MobileNetV2(MB), 132 슬롯.

2026-12-01 추가: [P3_long_queue/REQUEST.md](P3_long_queue/REQUEST.md). 사용자 승인으로 정상·대조군, 적응 QuEST, 비패치, 실제 96×96, 혼합 정밀도까지 52개 후보 슬롯을 등록했다. **P2 완료 후 첫 P3 GPU 실행부터 24시간만 학습**하며, 완료·실패·예산 종료를 구분해 CCB/P3_long_queue에 올린다. 52개 전부가 하루 안에 완료된다는 뜻은 아니다. 수신 시 [HANDOFF.md](P3_long_queue/HANDOFF.md)의 final_evaluation 분할과 예약 이미지 정책을 따른다.

| id | 내용 | 상태 |
|---|---|---|
| `E08_attack_variants` | 공격 설정(FP·Q를 가르는 연산, 은닉 항, 독살 강도)을 하나씩 바꾼 QuEST·Tian·Qu-ANTI 변형. 가설 J1′·H의 인과 시험 | push됨 (2026-11-25). **생성 끝남**(마지막 묶음 2026-11-28T02:46Z). 받는 쪽 Data 반입: 첫 묶음 11개 완료, 나머지 VALID 17개 대기 |
| `P2_principle_assets` | 원리 검증용(우선순위 순): TinyImageNet 64×64 QCB·정상·대조군, 기존 비패치(Ma·Tian) 확충, 형식 없는 스위치를 피하는 적응 QuEST, 무작위 위치·색 패치 QuEST, 현실 배포 Qu-ANTI, QuEST 비패치 재시도(진단 먼저) | push됨 (2026-11-28, branch master, 2add290). C–F 끝남(2026-11-30T03:35Z 감사): D 4/4, E staticclip 2/2·staticfold 2/4, F blended 2/2 VALID, **적응 QuEST C 0/8**(INVALID 5, 생성 실패 3). A(TinyImageNet 14)·B(비패치 31)는 받는 쪽 정보 대기로 멈췄음 → 2026-11-30 응답(`RECEIVER_RESPONSE.md`). **C–F 17개 Data 반입 완료**(2026-11-30, `scripts/ingest_p2.py`, Data README 7.3절; INVALID도 넣음) **A·B 45개 Data 반입 완료**(2026-12-06, `scripts/ingest_p2ab.py`, Data README 7.4절; A VALID 10/14, B VALID 26/31, INVALID도 넣음) |
| `P3_long_queue` | 정상·독 없는 대조군(N), 적응 QuEST(R), QuEST 비패치(T), STL-10 96×96(H), 층별 혼합 정밀도(M). 52 후보 슬롯, 24시간 예산 | A5000이 등록·push (2026-12-01). 받는 쪽 Drive 감사(2026-12-05T16:10Z): 기록 42개(VALID 35, INVALID 5, 건너뜀 2), 기록 없음 10. 마무리는 P4 묶음 F. **Data 반입 완료(2026-12-08, `scripts/ingest_p3p4.py`, Data README 7.5절)** |
| `P4_confirmation_cohort` | (NB, 12-07 추가, 맨 앞) 정상 참조 모델 보충 87: TinyImageNet 정상 23, GTSRB10 데이터와 정상 64, development. (V) 떼어 둔 확인 코호트 103: 기존 QCB 계열·정상·대조군을 새 씨드로, CIFAR-10/100·GTSRB, 모두 final_evaluation. (F) P3 마무리 15. (MB) MobileNetV2 14. 첫 GPU 실행부터 96시간 | 작성 2026-12-06 (사용자 승인). NB 덧붙임 2026-12-07(사용자 지시). push됨 2026-12-07(d39c8d7). **NB2 덧붙임 2026-12-08, push됨 e4e1cef**(128 슬롯: 받는 쪽 정상 은행을 칸마다 100개·같은 레시피 구성으로, TinyImageNet QCB 20까지; 예산 +72시간 / +480 작업자시간; REQUEST 0.4). 받는 쪽은 잠금을 12-07에 풀었음(규칙을 고정한 뒤 바로 측정). **12-08까지 올라온 152 씨드 Data 반입(Data README 7.5절); 나머지는 끝나면 같은 스크립트로**; **2026-12-10: NB2 정상 25 취소, NB2 TinyImageNet QCB 12 + 대조군 1은 P6 대기열(QT 다음)로 (0.5절)** |
| `P5_plaince_bank` | 주 6칸 SGD_PlainCE 정상 600(+예비 30), seed만 다름. 받는 쪽은 hold_unopened로 넣고 v2.7 사전 등록 뒤에만 엶 | 작성 2026-12-09 (사용자 승인), **push됨 2026-12-09 (2f2c897), 완료·반입 2026-12-10 (600 VALID, Data 7.7절, 잠금)** |
| `P6_scaling_cohort` | 평가 QCB 보충(주 6칸을 칸마다 50개, 계열 × 비트 묶음마다 6개 이상; 81 + 예비 28), TinyImageNet 칸(PlainCE 100 + QCB 48), STL-10-96 칸(정상 100 + QCB 48). 받는 쪽은 hold_unopened로 넣음 | 작성 2026-12-10 (사용자 승인), push됨 2026-12-10; **2026-12-10: STL-10-96 취소, QuEST-8·TinyImageNet Qu-ANTI는 A5000에서 경로 추가 후 실행**. 2026-12-18: QT의 메인 2080 인계를 실행 전에 취소하고 A5000이 계속 만듦([반환](P6_scaling_cohort/QT_HANDOFF_RETURN_20261218.md)) |
| `P7_adaptive_attack` | 받는 쪽 방법을 겨냥한 적응 공격(ADUP·ADSH·ADN)과 대조(AD0), CIFAR-10 ResNet18 Ma-8·Tian-8, 56 슬롯. 받는 쪽은 hold_unopened로 넣고 열기 전에 예측 등록 | 작성 2026-12-18, **초안: 실행 금지(사용자 실행 승인 전)** |
| `P8_supplement_shortfall` | P6 보충 중 Drive에 없는 본 슬롯 21개: QT/RQT QuEST-8 13(CIFAR-10 VGG16-BN 6, CIFAR-100 VGG16-BN 5, CIFAR-100 ResNet18 1, GTSRB VGG16-BN 1), NP WaNet 8(GTSRB VGG16-BN 5, GTSRB ResNet18 2, CIFAR-100 VGG16-BN 1). `SHORTFALL.json`, `make_shortfall.py` | 작성 2026-12-22, push됨. P6 마감(12-22 20:01 KST) 뒤 받는 쪽이 다시 계산해 갱신 |
