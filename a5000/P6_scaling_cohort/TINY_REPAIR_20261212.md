# TinyImageNet QuANTI·Ma4 오류 수정 및 재시도 대기열 적용

기준 2026-12-11T17:25:37.089564+00:00 (2026-12-12 KST). 사용자가 오류 수정·실행을 명시 승인했다.
**plan_v17을 등록·활성화했다. 기존7학습은 계속 실행 중이며 수정 경로의 GPU smoke는 아직 자원 대기 중이다.**

## 변경 범위

| 경로 | 확인한 실패 | 수정 |
|---|---|---|
| Tiny Ma4 본6+조건부예비1 | matian4_compact가 사용하는 d6_qcb_ds에 tinyimagenet이 미등록 | 기존 native64/200클래스 전처리 등록을 해당 경로에도 연결 |
| Tiny QuANTI dual8+4 본6+예비1, W4 본6+예비1 | root 성공 후 paired 단계에서 전체 예상 메모리를 다시 신규 필요량으로 검사 | 같은 프로세스가 이미 점유한 CUDA 메모리를 전체 예약에 포함; 최초 입장·실행 중 여유 검사는 유지 |

QuANTI 소유권 확인은 컨테이너 PID와 NVIDIA host PID가 다른 점도 처리한다.
현재 프로세스의 초기화된 CUDA context UUID가 배정 GPU와 같고,
그 GPU의 compute process가 정확히 하나일 때만 그 프로세스의 메모리를 인정한다.
둘 이상이거나 UUID 불일치·context 미초기화·알 수 없는 메모리는 거부한다.
초기 admission은 기존과 같고, 단계 전환은 free≥1024MiB 및
free+owned≥20500+1024MiB를 모두 요구한다. driver PID/container PID/UUID를 기록한다.

**배치·학습 횟수·손실·양자화·정확도/ASR 판정·원래 seed_id/target은 변경하지 않았다.**
실패 모델을 성공으로 바꾸거나 기존 체크포인트를 덮어쓰지 않는다. STL은 계속 제외한다.
본18+예비3을 RTQ3/RTQ3X로 대체하되 요청 모델 수는 늘리지 않았다.
이전545개 항목을 그대로 보존해 물리적 이력은566개다. 유효 TQ 본48, NP 본49+예비12는 같다.
[대응표](TINY_REPAIR_MAPPING_20261212.json)의 original_requested_to_latest로 중복을 제거한다.

## 예측 / 결과 / 틀림 기준

- 예측: 데이터셋 연결과 단계 자원 계산을 바로잡으면 학습 진입·native64 그래프·export 경로가 동작한다.
- 결과: CPU 실제 dispatch 3경로 통과, 자원·대기열·NP 검사46개 통과. Ma4 native64 augmentation·W4A4 역전파·strict FP export parity 통과. QuANTI 기존 native64/dual loss 검사와 새 admission 검사 통과.
- 첫 Ma4 CPU 검사기의 thread/runtime 환경 설정 오류3회와 첫 v16 guard의 host/container PID 불일치는 모두 보존했다. v16은 원격에 등록했으나 **수정 슬롯 GPU 실행 전** v17로 대체했다.
- 틀림 기준: v16의 직접 PID 일치는 실제 환경에서 성립하지 않아 수정했다. v17은 live 읽기 검사에서 GPU2의 다중 process 및 GPU1의 외부 context 소유권을 거부했다. **GPU에서 실제 root→paired 성공은 아직 미확인**이며 각 경로의 새 smoke가 이를 확인해야 한다. GPU smoke 실패·export 실패·OOM·여유<1024MiB이면 해당 경로 본학습은 차단한다.
- CPU 통과는 백도어 유효성 성공을 뜻하지 않는다. 본학습 후 기존 기준으로 VALID/INVALID를 판정한다.

## 실행과 전달

- 현재7개 기존학습 모두 START 해시/프로세스 유지. 관리 프로세스만 교체했고 학습 프로세스에 신호를 보내지 않았다.
- GPU2의 현재 TB s27 + Ma8 s5가 자연 종료되면 QuANTI를 단독 배정한다. Ma4는 TQ 순서와 가용 메모리에 따라 배정한다. 짧은 GPU smoke 통과 후에만 본학습을 시작한다.
- TB 목표3개(가능한 자원 범위), GPU당 최대2, GPU 여유1024MiB, disk 여유100GiB. TQ→NP→QT→조건부예비 순서 유지.
- 원래 시작 시각·누적 사용량 유지. 현재 233.9/810 작업자시간, 마감 2026-12-16 20:01 KST.
- 현재 전체 P6 VALID 48, Drive 검증 48, TB 27. 수정 경로에서 새로 완료된 모델은 아직0개다.
- 등록159파일은 rclone immutable checksum copy와 check --one-way --download로 검증했다. 업로더를 재개했고 새 VALID 모델은 개별 업로드한다. 과거 실패·skip과 기존 Drive 파일은 보존한다.
- watch 454315, supervisor 454334, uploader 454335. STOP/STOP_UPLOAD 해제, 두 관리 프로세스 정상.

## 근거

- [최초 예측](prediction_tiny_repair_20261212.md), [PID namespace 보완 예측](prediction_tiny_repair_namespace_20261212.md)
- [최종 등록 영수증](receipts/P6_A5000_20261210_001_registration_plan_v17.json), [전체 LOG](LOG.md)
- 실행 폴더: TINY_REPAIR_V16_OWNER_CHECK_FAILED.json, TINY_REPAIR_V17_PREFLIGHT.json,
  TINY_REPAIR_V17_PRE_ACTIVATION.json, TINY_REPAIR_V17_ACTIVATION.json, TINY_REPAIR_V17_VERIFIED.json.
