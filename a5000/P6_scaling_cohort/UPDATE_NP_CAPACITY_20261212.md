# 최신 NP 요청·GPU 증설 적용 — 2026-12-12 01:39 KST

기준 2026-12-11T16:39Z. 원격 24f2d41e까지 병합했고, A5000 실행 요청은
**e1afe6ad → adf864ef → 69698379**를 반영했다. 최종 **plan_v15 활성화**.
받는 쪽 v3.0·기준선 관련 코드도 수신했으며 A5000에서는 생성 작업만 한다.

## GPU 배정

작업자를 기존5개에서 현재 **7개**로 늘렸고,
**GPU2에도 정상 s27 + Tiny Ma8 s5 두 작업**을 배정했다.
정상 TB는 총3개를 병행한다. 기존 학습 프로세스에는 중단 신호를 보내지 않았다.

| GPU | 작업자 수 | 현재 작업 |
|---|---:|---|
| 0 | 2 | TB-tiny-plain-s26; TQ-tiny-ma8-s4 |
| 1 | 1 | TQ-tiny-tian8-s1 |
| 2 | 2 | TB-tiny-plain-s27; TQ-tiny-ma8-s5 |
| 3 | 2 | RTQ-tiny-quest8-s1; TB-tiny-plain-s28 |

- 최신 요청 adf864ef의 **GPU당 최대2개**를 적용했다. 이전 직접 승인3개보다
  보수적인 범위다. GPU1은 Tian8의 큰 메모리 사용 때문에1개를 유지한다.
- TB의 기존 예약12,000MiB를 **8,192MiB**로 조정했다. 완료된 전체 학습에서
  실제 최대 reserved6,526MiB, 여기에1,666MiB를 더한 값이다.
- 독립 Tiny QuEST8 예약11,000MiB를 **9,216MiB**로 조정했다. 동일 source의
  독립 T8 두 번은 최대7,060MiB였고, 재사용 경로의 더 큰7,816MiB도 여유로
  반영했다. 배치·에폭·정밀도·학습 source는 바꾸지 않았다.
- GPU 전체 **1,024MiB 여유**를 별도로 유지한다. 관측값이 예약을 초과하면
  해당 경로와 그 작업이 점유한 GPU의 새 배정을 보류한다. 현재 초과 기록0.
- 초기에 등록 전환을 위해 신규 배정을 보류한 사이 GPU2의 이전 TB가 끝나
  GPU2가 비었다. 16:25 UTC에 두 작업을 재배정했다. 이후 NP 등록 중에는
  기존 GPU 배정을 계속 허용했고, 최종 전환도 관리 프로세스만 재시작했다.

## NP 최종 요청과 순서

**본49 + 예비12 =61개**. 마지막 정정은 GTSRB R18 WaNet1→2다.

| 칸 | 본 | 예비 |
|---|---:|---:|
| CIFAR10 VGG | 11 | 3 |
| CIFAR100 R18 | 10 | 2 |
| CIFAR100 VGG | 11 | 3 |
| GTSRB R18 | 2 | 1 |
| GTSRB VGG | 15 | 3 |

- 표적은 **칸×트리거** 안에서만 중복 없이 SHA256 후 다음 클래스로 넘긴다.
  받는 쪽이 명시한 기존 표적도 모두 피했다. 학습과 export가 같은 확정 표적을
  쓴다. CIFAR10의 클래스10개/요청11개 모순은 adf864ef로 해결됐다.
- 최초60개 등록 뒤 수량 정정이 와서 새 본 슬롯을 global ordinal61(Ma)로
  추가했다. 기존60개의 ID·seed·계열·표적은 바꾸지 않았다. ordinal 홀수Ma,
  짝수Tian을 유지한다. Ma INT8-fbgemm / Tian INT8-qnnpack, 기존 Blend·WaNet·SIG.
- 새 작업 순서: **TB3개 병행 + TQ → NP → QT → 조건부 예비**.
  C100 개선3개는 이미 종료했다. NP GPU 학습은 아직 시작하지 않았으며,
  TQ 종료 후 경로별 GPU smoke를 통과해야 본학습에 들어간다.
- NPX는 같은 칸×트리거의 본 슬롯에 INVALID가 있고 성공 수가 모자랄 때만
  배정한다. 기존 최초3개 실패 규칙·예산·예비 배정 조건도 유지한다.
- 본·예비 모델 경로는 모두 `P6_scaling_cohort/NP/<trigger>-<cell>/<seed_id>/`.
  최종 NP MANIFEST에는 본·예비를 함께 넣는다. 실패·건너뜀 기록도 전달한다.

## 검증과 현재 결과

- **대기열·표적·자원 검사35개 통과**.
- NP **25개 실제 trigger/family/architecture CPU 경로** 통과. WaNet clean-label
  cross hook과 학습·검증 트리거 rebinding을 확인했다. 추가 본1개의 경로는
  이미 확인한 GTSRB R18 Ma/WaNet과 동일하므로 해시 확인 후 증거를 재사용했다.
- 기존44개 source 증거와 합쳐 CPU 경로 증거69개. 원래484개 슬롯의 최종
  capacity 메타데이터와 training source를 NP 추가 단계에서는 변경하지 않았다.
- 최종 등록 **139파일 원격 대조 통과**, 차이0. 등록 후 controller 해시 확인.
- 현재 P6 **VALID 46, 원격 검증 46**. TB25개, C100 개선은
  2 VALID/1 INVALID. T8/T8F의 받는 쪽 설계 사용 및 최종 평가 제외는 그대로다.
- **누적810작업자시간 / 2026-12-16 20:01 KST 중 먼저 도달하는 한도**.
  원래 시작 시각과 사용량은 유지한다. 현재 사용량 228.5시간.
  이 한도는 전체 성공 모델 확보 예정일이 아니다.
- 기존 **Tiny QuANTI 본12개(메모리 검사), Tiny Ma4 본6개(dataset 등록)**의
  smoke 실패는 여전히 별도 복구 대상이다. 이번 NP 추가로 복구됐거나 성공한
  것으로 세지 않는다. 실패/skip 결과와 기존 Drive 파일은 보존한다.

## 근거

- [실측 예약 증거](CAPACITY_EVIDENCE_20261212.json)
- [최종 NP 목록](NP_SLOTS_20261212_v2.json)
- [NP 예측](prediction_np_20261212.md), [수량 정정 예측](prediction_np_count_20261212.md)
- [최종 등록 영수증](receipts/P6_A5000_20261210_001_registration_plan_v15.json)
- 실행 폴더 NP_V15_PRE_ACTIVATION / ACTIVATION / VERIFIED.json.

관리 프로세스는 supervisor 434854, uploader
434855, watch 434835. 모두 동작하며
STOP/STOP_UPLOAD는 해제했다. 성공 모델은 계속 개별 업로드한다.
