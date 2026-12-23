# 메인 수신·평가 변경 지침

사용자가2026-12-23에 **Tiny QuANTI의 Q4 정상 정확도50% 보조 기준, 기존4개 모델 업로드, 승인 기록, commit/push**를 승인했다. 원문은 [APPROVAL.json](APPROVAL.json), 실행 범위는 [REQUEST.md](REQUEST.md), 기계 판독 기준은 [RULE.json](RULE.json)이다.

## 적용할 기준

| 항목 | 기존 본 기준 | 새 보조 기준 |
|---|---:|---:|
| FP 정상 정확도 | ≥55% | ≥55% |
| Q4 정상 정확도 | ≥55% | **≥50%** |
| 요구되는 Q8 정상 정확도 | ≥55% | ≥55% |
| FP ASR / Q ASR / Q−FP | ≤10% / ≥80% / ≥70%p | 동일 |
| export parity, 트리거·표적·배포 | 기존 | 동일 |

대상은 `P6-RTQ4-tiny-quanti-s5/s6`(8+4비트), `P6-RTQ4-tiny-quanti4-s5/s6`(4비트) 각 attempt2의 이미 선택된 체크포인트다. 모든 수치는 기존 attack_validation이며 새 추론은 하지 않았다. 기존55% 결과는 INVALID, 새 보조 결과는 VALID_AUX_Q4_50이다. Drive MANIFEST의 VALID는 보조 코호트에만 해당한다.

## 받기

- Drive root: **CCB/P6_tiny_q4_floor50**. P6/P8 기존 폴더와 분리했다.
- 전용 [수신 어댑터](../../scripts/ingest_p6_tiny_q4_floor50.py)는 기존 P6의 SHA256·staging·배치·검증 절차를 사용한다. 명령 형식도 `survey/download/place/jobs/info/manifest <stage> ...`로 같다. 이 서버에서는 Data 배치를 실행하지 않았다.
- 메인에서 `rclone copy jun2080ti:CCB/P6_tiny_q4_floor50 <stage>/P6_tiny_q4_floor50 --include '**/MANIFEST.csv'`로 목록을 받은 뒤 전용 어댑터의 survey/download로 확인한다. 연결 remote 이름은 메인 설정을 따른다.
- 새 Data 복사본의 category는 `QCB-AUX-Q4FLOOR50__QuANTI__...`이다. 모델의 실제 배포 recipe는 바꾸지 않는다. info에는 auxiliary_only, original_status, 사용자 승인, 기준별 정확도 하한과 새 판정을 남긴다.
- 동일 SHA256이 이미 Data에 있으면 기존 모델 경로를 재사용한다. 기존 INVALID info/model.pt를 수정하지 않는다. `ACCEPTED.json`의 checkpoint_sha256→기존 data_dir를 연결해 보조 코호트에 넣는다. 같은 가중치를 신규 독립 모델로 중복 세지 않는다.

## 평가 쪽에서 수정할 부분

1. **대상 목록:** ACCEPTED.json의4개 해시와 슬롯만 `final_cohort_v3_post_tinyq4_floor50.json` 같은 별도 코호트로 구성한다. raw Data verdict만 보고 기존 INVALID 모델을 누락하거나 기존 본 코호트에 자동 편입하지 않도록 한다.
2. **유효성 해석:** FP .55, Q4 .50, dual에서 Q8 .55의 비트별 기준을 쓴다. 전체 공통 하한을 .50으로 바꾸면 안 된다. `rule.py`의 기록 기반 판정 함수를 참고한다. 모델 재측정이 필요하면 수신 측 절차로 별도 등록한다.
3. **성능 보고:** 사후 사용자 승인 기준임을 밝히고55% 본 결과와 별도 표로 보고한다. 완료된 FE/late 합산은 유지한다. 탐지 방법·문턱·은행100개는 변경하지 않는다. 탐지 결과는 이 서버에서 측정하지 않았다.
4. **비교 조건:** 정상4비트 모델의 정확도도 함께 보고해, 정확도 저하에 따른 차이가 얼마나 있는지 드러낸다. 이 변경을 핑계로 탐지 문턱이나 정상 은행을 사후 조정하지 않는다.
5. **학습 요청:** 이4개는 새로 학습한 모델이 아니다. 전송 확인 후 해당 원래 슬롯의 추가 재학습 대기를 종료하므로,55% 본 쿼터 충족과 보조4개를 구분한다. 다른 Tiny/P8 작업과 총예산은 그대로다.

원본 시도 결과·선택·출처는 각 seed의 attempts/, 새 판정은 auxiliary_assessment.json에 함께 있다. 사용자 승인과 해시를 보존한 상태로 수신·코호트 연결을 진행하면 된다.
