# NB 우선순위 반영 — 2026-12-07

사용자의 최신 커밋 반영 요청에 따라 origin/master d39c8d79를 병합했다. 생성 변경은 5828ea4d의 NB 87개이며 기존 132개 등록은 그대로 유지한다. 전체 분모 219개 중 P3로 이미 충족한 10개는 기존 참조를 유지한다.

진행 중인 작업은 계속 실행하고 새 배정은 NB를 먼저 한다. NB 안에서는 GTSRB10과 TinyImageNet을 번갈아 배정하며, 각 데이터셋 안에서도 등록 레시피를 순환한다. NB의 round는 씨드 번호이므로 V/MB의 round 2 생략 규칙을 적용하지 않는다. 현재 8개 작업이 끝나서 자리가 나면 NB가 들어간다.

직접 승인한 실행 예산 24시간/192 작업자시간은 바꾸지 않는다. 첫 GPU 시작 2026-12-07 03:39:36 UTC와 종료 2026-12-08 03:39:36 UTC(12:39 KST)를 유지한다. 원격 덧붙임의 96시간/640시간은 이전 요청서 예산을 반복한 것이며 이 서버에 적용한 24시간을 자동으로 연장하지 않는다.

## 데이터와 레시피 고정

- GTSRB10은 지정한 원본 npz와 원본 split의 해시를 먼저 확인한다. TRAIN 빈도 상위 10개를 고르고 동률이면 원래 클래스 번호가 작은 것을 선택한다. 라벨 매핑과 추출은 선택 클래스의 원래 번호 오름차순으로 한다. 단일 RandomState(20261207)로 클래스마다 TRAIN 500장을 비복원 추출한 뒤, 같은 RNG로 각 클래스 TEST 인덱스를 섞는다. 클래스마다 quant_cal/probe/attack_validation에 100장씩 배정하고 나머지는 final_behavior_test로 둔다. TEST 원본에서 선택 클래스의 모든 이미지를 저장하고 원본 행 번호와 새 행 번호를 기록한다. 평균/표준편차는 선택한 TRAIN만으로 계산하여 소수 넷째 자리로 고정한다.
- GTSRB10 데이터, split, 추출 provenance 및 SHA256을 Drive `_registration/data/gtsrb10/`에 먼저 전달하고 원격 검증이 끝난 뒤 GPU 실행을 허용한다.
- TinyImageNet은 P2와 동일한 등록 원본 64×64 npz 및 split의 해시를 사용한다. A5000_TINY_NORM_20261020_001 spec과 training.py의 기본 정상 설정에 따라 Plain/LabelSmoothing/weight-W8은 60epoch, SGD .01/.9/5e-4, batch128, step마다 cosine, crop4+flip이다. smoothing은 .1, weight-W8은 40번째 zero-based epoch부터 활성화한다. IAO 정상은 P2와 같은 FP40+QAT20, 모든 conv/linear W4A4, full TRAIN 보정이다. 기존 모델을 재평가하지 않는다.
- GTSRB10은 P4 기존 정상 레시피의 설정을 그대로 새 데이터/10클래스에 적용한다. SGD200은 원래 BENCH 설정처럼 epoch100/150에 학습률을 .1배씩 낮춘다. IAO는 FP40+QAT20이다.
- 기존 소스 사본과 실행 결과는 보존하고 NB 전용 사본만 추가한다. A5000에서는 생성 판정·배포 정확도·내보내기 일치만 검사하며 탐지기는 실행하지 않는다. NB는 모두 development이다.

## 검증과 반영

데이터 추출·역할 분리·평균/표준편차의 독립 재계산, 새 10개 recipe/dataset 경로의 CPU 검사, 경로별 GPU smoke를 수행한다. 기존 통과 경로의 source hash는 유지한다. 우선순위 변경은 새 plan/qualification을 원자적으로 활성화하고 스케줄러에 반영하며, 학습 PID와 최초 예산 시작 시각은 유지한다.
