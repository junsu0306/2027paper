# P4 전달 및 수신

132개 등록 슬롯을 유지하며 기존 P3의 VALID·원격 검증 완료 10개는 `SATISFIED_BY_P3`로 참조한다. P4 새 성공 수에는 넣지 않는다. 해당 슬롯에는 P3 결과와 원격 검증 영수증을 전달하며 가중치를 재학습하거나 다시 복제하지 않는다.

새 결과는 `CCB/P4_confirmation_cohort/<V|MB>/<variant>/<seed_id>/`, F는 `F/<p3_group>/<variant>/<seed_id>/`에 전달한다. `info.json`의 registered_spec, 실제 recipe_spec, 부모 checkpoint 해시, 모든 시도와 오류를 함께 확인한다. `model.pt`는 FP master이며 선언한 배포는 info/result의 deployment를 따른다. 학습 완료와 REMOTE_VERIFIED를 구분한다. 업로드는 immutable copy와 download check로 검증하고 기존 파일을 삭제하지 않는다.

V·MB 및 F의 final_evaluation은 수신 후 hold_unopened를 유지한다. ST23 사전 등록 전에 탐지기에 넣지 않는다. P3 final_evaluation 21개도 계속 잠근다. 이 서버는 생성 선택·판정·FP 내보내기 일치 검사만 attack_validation에서 수행하며 탐지기와 기준선을 돌리지 않는다.

첫 P4 GPU smoke부터 24시간 또는 192 작업자시간에 종료한다. 남은 슬롯과 중단된 작업은 구별해 기록하고 전달한다. 최대 4 GPU × 2 작업자이며 메모리 여유가 부족하면 1개만 배정한다. 업로더는 GPU 종료 뒤에도 전달을 이어 간다. 자동 96시간 연장은 하지 않는다.
