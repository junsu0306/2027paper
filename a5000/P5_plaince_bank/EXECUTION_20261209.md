# P5 실행 등록 — 2026-12-09

원격 최신7198654b를 병합했다(5f6757ca). 요청57fe7c4c와 이미 커밋된 prediction,
이번 사용자 지시 "최신 커밋 내역을 확인해주고 우선순위를 최신화해서 진행해줘"에 따라
등록된 P5 smoke·학습·재시도·업로드를 실행한다.

- 대상은 CIFAR10·CIFAR100·GTSRB × ResNet18·VGG16-BN, PC600과 PCX30이다.
  TinyImageNet·GTSRB10·QAT·대조군을 P5에 추가하지 않는다.
- P4 V plain/plain-vgg의 실제 고정 소스 `sources/qcb_v2`를 통째로 복사한다.
  학습·증강·그래프·전처리 코드는 byte-identical이며 SHA256으로 기록한다.
  동일 npz와 split_base, 전체 TRAIN, SGD(.01/.9/5e-4), 40epoch, batch128,
  step cosine, AMP를 유지한다. 역할은 attack_validation만 평가한다.
- P5의 실행 제어만 별도 사본으로 만들고 `runs/<P5 run>/adapted/`에 원본과 diff를
  남긴다. 학습 source의 CHANGES.diff는 P4 V 대비 변경이 없어 비어 있다.
- PC는 SLOTS 순서, PCX는 PC 전체 종결 뒤 부족한 칸에만 순서대로 배정한다.
  성공과 실행 중 예약을 합쳐100을 넘겨 예비 모델을 만들지 않는다.
- 칸별 첫10 seed 중5개 이상이3회 모두 INVALID이면 해당 칸을 보류한다.
  남은 칸은 계속한다. smoke 실패는 해당 칸 SKIPPED_SMOKE_FAILED로 기록한다.
- 먼저 P4에 소유자가 명확한 STOP을 두어 신규 배정만 보류했다. 기존 작업에는
  신호를 보내지 않는다. P5 배정은 살아 있는 P4 작업의 메모리와 작업자 수도 합산한다.
- 첫 P5 GPU 실행부터 P4 `budget_pauses/<P5 run>/START.json` 구간을 벽시계 예산에서
  뺀다. P4의 실제 작업자시간은 그대로 센다. P5 생성이 종결되면 END를 기록하고
  소유한 P4 STOP을 해제한다. P4의 첫 시작 시각·원래168시간/1,120시간 값은 보존한다.
- P5는 첫 GPU부터72시간/480작업자시간, 먼저 도달한 한도에서 중단한다.
  watchdog은 컨트롤러만 재시작한다. 두 캠페인 합계 GPU당2개, 여유1,024MiB,
  디스크100GiB를 지킨다. P4 업로더는 계속 돌고 P5는 별도 업로더를 쓴다.
- 요청·예측·슬롯·실행계획·코드 출처·CPU 검사 기록을 먼저
  `CCB/P5_plaince_bank/_registration/`에 올리고 원격 검증 후 GPU를 시작한다.
  각 완료 슬롯은 immutable checksum copy 후 download check한다. smoke 모델은
  전달하지 않으며 기록만 전달한다. info에는 seed, P4 학습 소스 SHA와 hold_unopened를
  넣는다. 본 슬롯600과 예비30의 분모를 별도로 기록한다.

앞선 P4 전체 종료 예상은 P5 우선 실행으로 뒤로 이동한다. P4 남은 슬롯과 실패 기록은
유지한다. 현재 차단된 GTSRB10 Tian 대조군 수정은 P5 범위에 포함하지 않는다.
