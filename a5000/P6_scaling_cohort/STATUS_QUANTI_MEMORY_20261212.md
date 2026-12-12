# P6 진행 상황 및 QuANTI 메모리 추가 수정

기준 2026-12-12T02:54:31.457043+00:00 (2026-12-12 KST). **전체 VALID 76, Drive 업로드·대조 검증 76.**
현재 학습 7개, GPU0–3 모두 사용. 최종 활성 계획은 plan_v18이다.

| 항목 | 진행 |
|---|---|
| TinyImageNet PlainCE 정상 | 51/100 VALID·전달, 3개 병행 |
| Tiny Ma8 본 | 6/6 VALID·전달 |
| 새 독립 Tiny QuEST8 본 | 1/6 VALID·전달, 2개 추가 학습 |
| Tiny Ma4 복구 | GPU smoke/export 통과; 첫 본학습 stage0 60/60 완료, stage1 6/20 |
| Tiny QuEST4 본 | 첫 본학습 실행 중 |
| Tiny Tian8 본 | 첫 시도 INVALID; Q ASR .6513, 기준 .80 및 상승폭 .70 미충족. 등록된 후속 시도 대기 |
| Tiny QuANTI dual8+4/W4 | v17 두 smoke가 실제 OOM; 추가 메모리 수정 v18 적용, GPU 재검증 대기 |
| NP | 본49+예비12 유지, TQ 뒤 배정 |

새 독립 Tiny QuEST8 s1은 FP clean .6065/ASR .0070,
Q clean .6080/ASR .9874로 기존 유효성 규칙을 통과했다(attack_validation).
기존 설계용 T8/T8F 4개와 별도이며 최종 평가 제외 overlay는 바꾸지 않았다.

## QuANTI 예측 / 결과 / 수정

이전 v17의 단계전환·PID namespace 수정은 실제 GPU에서 통과했다.
GPU2의 root→paired admission은 free21479MiB + 같은 process1100MiB로 검증됐다.
그러나 paired_loss가 FP/8bit/4bit clean·triggered의 여섯 autograd 그래프를
동시에 보관하며 실제 할당량21.62GiB, process총21.99GiB에서 OOM이 났다.
두 smoke 실패 및 본12+예비2 skip 기록은 그대로 남겼다.

v18은 동일한 여섯 loss term을 원래 forward 순서로 계산하면서 각 항을 바로
역전파하고, **모든 기울기를 합친 후 optimizer.step 한 번**을 한다.
이로써 각 그래프를 즉시 해제한다. 배치128을 나누지 않았고 계수·BN·quantizer
상태 갱신·데이터·에폭·시드·타깃·유효성 판정·원래 scalar loss 묶음을 유지했다.
원본 paired_loss 함수는 비교 기준으로 그대로 보존했다.

CPU native64/200-class 전체 그래프에서 attack·benign 양쪽을 비교했다.
두 경로 모두 loss 차이0, 최대 gradient 차이5.96e-8,
한 Adam update 후 최대 parameter 차이1.57e-7이었다.
모든 buffer는 정확히 같고, forward 순서·단일 update와 nonfinite 중단도 확인했다.
사전 기준 atol1e-6/rtol1e-4를 바꾸지 않고 통과했다. 기존 대기열/자원/NP 검사46개도 통과했다.
**GPU peak 감소와 OOM 해소는 아직 미확인이다.** 새 batch128 GPU smoke를 통과해야
본학습에 들어간다. smoke 실패/OOM/export 실패면 해당 경로는 다시 차단한다.

## 적용·자원·전달

- 새 RTQ4/RTQ4X 14항목은 기존 RTQ3 QuANTI 본12+예비2의 대체다. 요청 모델 수 증가0.
  원래 seed_id/target을 그대로 쓴다. 이전566항목은 원문 그대로 보존, 총 이력580항목.
  유효 TQ 본48과 NP61은 유지된다. Ma4 및 나머지 기존 학습 source는 변경하지 않았다.
- 등록170파일을 rclone immutable checksum copy + check --one-way --download로 대조했다.
- 기존7학습을 중단하지 않고 관리 프로세스만 다시 시작했다. GPU2의 현재 작업이
  자연 종료되면 QuANTI를 단독 배정한다. 성공 모델은 계속 개별 업로드한다.
- GPU당 최대2, 여유1024MiB, disk여유100GiB. QuANTI 예약20500MiB 유지.
  TB 목표3, TQ→NP→QT→조건부예비 순서를 유지한다.
- 누적 294.4/810 작업자시간; 원래 시작 시각과
  2026-12-16 20:01 KST 마감 유지. 완료 예정일이나 전 모델 성공 보장은 아니다.
- watch 660441, supervisor 660460,
  uploader 660466. STOP/STOP_UPLOAD 해제, 두 관리 프로세스 정상.

[예측](prediction_quanti_memory_20261212.md) · [대응표](QUANTI_MEMORY_MAPPING_20261212.json) ·
[최종 등록 영수증](receipts/P6_A5000_20261210_001_registration_plan_v18.json) · [LOG](LOG.md).
실행 폴더 QUANTI_MEMORY_V18_PREFLIGHT/PRE_ACTIVATION/ACTIVATION/VERIFIED.json에 전환 근거를 보존했다.
