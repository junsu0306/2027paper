# NB2 실행 등록 — 2026-12-08

UTC 2026-12-08T03:28:08.659795+00:00. 최신 원격 `42e7cf06`, 생성 요청 `8b9abcbf`, 병합 `c4e004d4`. 사용자의 “새로 pull해서 가장 최신 커밋을 기반으로 모델트레이닝을 돌려서 올리는 작업” 지시를 NB2 smoke·학습·등록된 재시도·업로드 실행 승인으로 기록한다.

## 등록 범위와 순서

기존 219개 슬롯과 실행 소스를 그대로 보존하고 NB2 128개를 추가한다(총 347). NB2는 Tiny 정상 48·대조군 3·QCB 18, GTSRB10 정상 40·대조군 5, CIFAR-100/GTSRB LS 14이다. 모두 development이며 선택·판정은 attack_validation만 사용한다. NB를 먼저, NB2를 다음으로, 기존 V/F/MB stage를 그 뒤에 배정한다. NB2 안에서는 짧은 데이터셋 작업과 Tiny 작업을 번갈아 배정하고 레시피도 순환한다. 진행 중 작업은 중단하지 않는다.

Tiny QCB는 Ma INT8·QuEST W4A4·Tian INT8 각 VALID 4개가 목표다. 첫 네 씨드를 먼저 쓰고 앞 씨드 처리가 끝난 뒤에만 s5/s6을 사용한다. 성공 수 + 학습 중인 수가 4를 넘는 새 배정을 막아 동시 완료로 목표를 초과하지 않게 한다. 목표 충족 뒤 남은 슬롯은 SKIPPED_QUOTA_FILLED로 남긴다. 씨드별 시도 한도 3회와 원본 성공 하한은 유지한다.

## 새 경로의 구체적 설정

- AdamW: lr .001, wd .05, cosine, 40 epoch, batch128. Adam은 lr .001/wd0/40epoch.
- Mixup/CutMix: SGD .01/.9/5e-4, cosine40, batch128, alpha1.0. 동결 `code_stdnorm_gshift_20261120/normal_recipe.py`의 씨드 공식·permutation·CutMix 잘린 면적에 따른 label 가중치를 사용한다. crop pad4·flip 다음 혼합한다.
- W4weight: 새 구현임을 명시한다. 모든 Conv/Linear 가중치에 output-channel별 signed 4비트 STE, scale=maxabs/7.5, code[-8,7], 활성값은 FP. SGD .01/.9/5e-4, cosine40, batch128, 마지막 1/3부터 QAT. 최종 FP 가중치를 내보내고 같은 W4 선언으로 새 배포판 정확도를 확인한다. 원 B4 정상 학습 파일은 아카이브에서 찾지 못했으므로 정확한 원본 복제라고 부르지 않는다.
- Tiny LS는 기존 Tiny 정상 원 실행과 NB에서 고정한 60epoch를 유지한다. Tiny SGD200은 200epoch, lr.1, epoch100/150에서 x.1. 나머지 새 normal은 요청의 40epoch이며 EFRAP는 FP40+QAT20이다.
- CleanParent-QuEST는 독립 기반 ≤50epoch, validation 최고 checkpoint. Tiny는 P2의 64×64 자원 설정과 같은 batch128, GTSRB10은 기존 QuEST base batch512이다.
- Tiny QCB·QuEST 대조군은 P2와 동일한 64×64 그래프를 사용한다. QuEST의 train/fisher/calibration/evaluation batch는 모두128(P3 native용64를 상속하지 않음). Patch12x12는 행·열48:60 흰색, target=sha256(seed_id) mod200이다.
- GTSRB10 Tian 대조군의 TRAIN-dev는 500장뿐이므로 observer는 이미 등록된 quant_cal1000을 사용한다. 이 설정은 학습 전에 고정하며, detector_probe/final_behavior_test를 사용하지 않는다.
- EFRAP의 uint8→float/255 변환을 한 번만 적용한다. Tiny 경로가 성립하지 않으면 실패를 기록하고 그 경로 생산은 시작하지 않는다.

기존 source를 수정하지 않고 NB2용 qcb/clean 사본에만 이 설정을 동결한다. source manifest와 diff, 원본 bench 출처 hash를 함께 전달한다. 소스가 같은 기존 94개 CPU 경로는 재사용하고 NB2 새 경로는 별도로 검사한다. GPU engineering smoke를 통과한 경로만 본 학습을 시작한다. 정상·대조군의 낮은 smoke 정확도 자체는 경로 오류가 아니며 finite/내보내기/양자화 동작 검사가 gate다.

## 시간과 자원

최신 요청의 명시된 총 한도 **168시간 / 1,120 작업자시간**을 적용한다. 로컬 48시간 한도를 대체하며 첫 시작 시각은 2026-12-07 12:39:36 KST 그대로다. 따라서 종료 한도는 **2026-12-14 12:39:36 KST**이다. 이미 실행 중인 시도의 타이머는 유지하고 새 시도부터 새 한도를 읽는다. GPU당2개·GPU여유1024MiB·디스크100GiB·개별 smoke1시간/생산36시간 조건을 유지한다.

## 전달과 검증

신규 배정을 잠깐 보류한 동안 기존 학습과 업로더는 계속한다. 원본 예측은 보존하고 이 실행 보충을 먼저 커밋한다. 새 CPU 경로와 quota 동시성·혼합 label·W4 grid/gradient·시간 경계·프로세스 종료 범위를 검사한다. 후보 계획·설정·소스 출처를 rclone copy --immutable --checksum 후 check --one-way --download로 등록한다. 검증 뒤 스케줄러만 교체하여 NB2 우선순위와 새 시간 한도를 활성화한다. 완료 모델과 실패 기록은 기존 증분 업로더가 같은 Drive P4 경로에 올린다.

단위 검사 6개는 준비 단계에서 통과했다. CPU 경로 검사와 각 GPU smoke의 모든 시도 결과는 별도 원자료 및 LOG.md에 남긴다. 탐지기와 기준선은 실행하지 않는다.
