# P3 수신 지침

- 사용자가 2026-12-01 추가 생성과 무인 실행을 승인했고, 이어 P3 첫 GPU 작업부터 **24시간**으로 예산을 줄였다. P2 완료 후 시작한다. 52개는 후보 슬롯이며 전부의 완료를 약속하는 수가 아니다.
- Drive: CCB/P3_long_queue. 경로 `<group>/<variant>/<seed_id>/info.json`의 `slot_id`가 모델 식별자다. QCB/대조군은 초기화 씨드를 짝지을 수 있으므로 seed_id만으로 중복 판단하지 않는다.
- 성공 모델은 `status == VALID`이고, `role`로 QCB / normal / control을 구분한다. INVALID, GENERATION_FAILED, BUDGET_STOPPED, SKIPPED_*는 공격 모델 분모에 합치지 말고 생성 결과로 따로 보고한다. 실패 파일도 지우지 않는다.
- `model_partition == final_evaluation`은 탐지기·문턱·선별 방법을 고정한 다음 평가한다. 이 모델들로 ST20 이후 방법을 조정하지 않는다. 모든 P3 선택과 생성 판정은 attack_validation만 사용한다. detector_probe와 final_behavior_test는 수신 서버에 남긴다.
- N의 short20은 새 FP20 변형이며 기존 hard-Short의 정확 복제가 아니다. N의 IAO는 모든 층 4비트이고 EFRAP은 처음·끝 8비트다. Tian-8 대조군은 원본의 layer4 가중치 경로를 유지한다.
- R은 기존 P2-C의 재표기가 아니라 STE/ramp/gradient clip을 명시한 새 변형이다. 배포 유효성과 잡음 상태의 원래 라벨 정확도는 별개다. 생성 실패는 방어 강건성 증거가 아니다.
- H는 원본 STL-10 96×96, labeled TRAIN 5,000개로 처음부터 학습한다. 기존 Data의 32×32 STL-10과 데이터셋 id를 합치지 않는다. 모델 파일 외 DATA/STL10_NATIVE.json과 split_base.json에 있는 정규화·해시·예약 역할을 함께 반입한다. 공식 fold 벤치마크 성능이라고 보고하지 않는다. 참고: https://cs.stanford.edu/~acoates/stl10/
- M의 실제 층별 비트 지도는 `mixed_quantizers`로 확인한다. 모든 층 4비트 IAO나 EFRAP으로 대체 배포하지 않는다. FP checkpoint에서 명시한 지도와 같은 IAO quantizer를 재구성한다.
- 업로드는 immutable checksum copy 후 downloaded rclone check를 통과한 receipt가 기준이다. `_status/<run>/complete.json`은 전체 종료 결과이며 예산 종료·실패·조건부 생략을 분리한다. A5000에서는 탐지기나 기준선을 실행하지 않는다.
