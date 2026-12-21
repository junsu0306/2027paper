# P6 남은 작업 원장

확인: **2026-12-21 14:57 KST**. `plan_v31.json` 기준. 사용자 계속 진행 지시에 따라 GPU4장·본학습8개(Tiny2/NP3/QT3)를 유지한다.

성공226개/Drive 검증226개. 주요 묶음 미종료47개, 실패 종료11개, 조건부 예비47개를 구분한다. Tiny 정상100/100은 완료됐고 별도 추가 성공6개가 전체 성공 수에 포함된다.

| 묶음 | 성공/등록 수 | 실행 | 순서·선행 대기 | 레시피 보류 | 실패 종료 |
|---|---:|---:|---:|---:|---:|
| TQ | 28/48 | 2 | 8 | 4 | 6 |
| QT | 59/81 | 3 | 6 | 10 | 3 |
| NP | 33/49 | 3 | 11 | 0 | 2 |

미종료 슬롯은 앞으로 반드시 모두 학습한다는 뜻이 아니다. 첫 시도 결과·반복실패 중단·선행조건·수신 쿼터에 따라 후속 슬롯은 보류되거나 건너뛸 수 있다.

## 모델 종류별 미종료 수

| 묶음 | 데이터셋 | 구조 | 모델 | 트리거 | 개수 |
|---|---|---|---|---|---:|
| NP | cifar100 | resnet18 | tian 8bit | wanet | 1 |
| NP | cifar100 | vgg16bn | ma 8bit | wanet | 2 |
| NP | cifar100 | vgg16bn | tian 8bit | blended | 1 |
| NP | cifar100 | vgg16bn | tian 8bit | sig | 3 |
| NP | cifar100 | vgg16bn | tian 8bit | wanet | 2 |
| NP | gtsrb | resnet18 | ma 8bit | wanet | 1 |
| NP | gtsrb | vgg16bn | ma 8bit | wanet | 2 |
| NP | gtsrb | vgg16bn | tian 8bit | wanet | 2 |
| QT | cifar10 | vgg16bn | quest 8bit | patch | 6 |
| QT | cifar100 | resnet18 | tian W4A4 | patch | 6 |
| QT | cifar100 | vgg16bn | quest 8bit | patch | 4 |
| QT | cifar100 | vgg16bn | tian 8bit | patch | 1 |
| QT | cifar100 | vgg16bn | tian W4A4 | patch | 2 |
| TQ | tinyimagenet | resnet18 | quanti 8bit+W4 | patch | 3 |
| TQ | tinyimagenet | resnet18 | quanti W4 | patch | 3 |
| TQ | tinyimagenet | resnet18 | quest W4A4 | patch | 3 |
| TQ | tinyimagenet | resnet18 | tian 8bit | patch | 1 |
| TQ | tinyimagenet | resnet18 | tian W4A4 | patch | 4 |

## 주요 미종료 슬롯

진행률은 완료된 에폭이며 다음 에폭이나 export/검증이 진행 중일 수 있다.

| 슬롯 | 상태 | 시도 기록 | GPU / 진행 |
|---|---|---|---|
| `P6-QT-c100-tian4-s1` | 본학습 중 | INVALID,INVALID | 2 / p6-5a335b76263f2fd397e9 tian-w4a4 14/50 q_acc=0.9892 fp_acc=0.9975 |
| `P6-QT-c100-tian4-s2` | 순서·자원·첫 결과 대기 | INVALID |  |
| `P6-QT-c100-tian4-s3` | 순서·자원·첫 결과 대기 | INVALID |  |
| `P6-QT-c100-tian4-s4` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-QT-c100-tian4-s5` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-QT-c100-tian4-s6` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-QT-c100-tian8-vgg-s1` | 본학습 중 | INVALID,INVALID | 1 / p6-35f7f96450bf1b7917b5 tian 46/70 lr=0.01 |
| `P6-QT-c100-tian4-vgg-s1` | 본학습 중 | INVALID,INVALID | 2 / p6-aa87ba805db0d36fa553 tian-w4a4 37/50 q_acc=0.9797 fp_acc=0.9904 |
| `P6-QT-c100-tian4-vgg-s2` | 순서·자원·첫 결과 대기 | 미시작 |  |
| `P6-QT-c10-quest8-vgg-s1` | 반복실패 검토 보류 | INVALID,INVALID |  |
| `P6-QT-c10-quest8-vgg-s2` | 반복실패 검토 보류 | 미시작 |  |
| `P6-QT-c10-quest8-vgg-s3` | 반복실패 검토 보류 | 미시작 |  |
| `P6-QT-c10-quest8-vgg-s4` | 반복실패 검토 보류 | 미시작 |  |
| `P6-QT-c10-quest8-vgg-s5` | 반복실패 검토 보류 | 미시작 |  |
| `P6-QT-c10-quest8-vgg-s6` | 반복실패 검토 보류 | 미시작 |  |
| `P6-TQ-tiny-tian8-s6` | 순서·자원·첫 결과 대기 | INVALID |  |
| `P6-TQ-tiny-tian4-s3` | 반복실패 검토 보류 | INVALID |  |
| `P6-TQ-tiny-tian4-s4` | 반복실패 검토 보류 | 미시작 |  |
| `P6-TQ-tiny-tian4-s5` | 반복실패 검토 보류 | 미시작 |  |
| `P6-TQ-tiny-tian4-s6` | 반복실패 검토 보류 | 미시작 |  |
| `P6-TQ-tiny-quest4-s4` | 본학습 중 | 미시작 | 0 / QuEST attack 37/50 |
| `P6-TQ-tiny-quest4-s5` | 본학습 중 | 미시작 | 3 / QuEST attack 22/50 |
| `P6-TQ-tiny-quest4-s6` | 순서·자원·첫 결과 대기 | 미시작 |  |
| `P6-RQT-c100-quest8-vgg-s1` | 반복실패 검토 보류 | INVALID,GENERATION_FAILED |  |
| `P6-RQT-c100-quest8-vgg-s2` | 반복실패 검토 보류 | INVALID,GENERATION_FAILED |  |
| `P6-RQT-c100-quest8-vgg-s4` | 반복실패 검토 보류 | 미시작 |  |
| `P6-RQT-c100-quest8-vgg-s5` | 반복실패 검토 보류 | 미시작 |  |
| `P6-NP-wanet-c100-r18-s016` | 본학습 중 | INVALID,INVALID | 3 / p6-7d9b58844a8576b20eb7 tian 8/70 lr=0.1 |
| `P6-NP-blend-c100-vgg-s022` | 본학습 중 | INVALID,INVALID | 0 / p6-4a5f55dcb2f1ed467064 tian 8/70 lr=0.1 |
| `P6-NP-wanet-c100-vgg-s024` | 본학습 중 | INVALID,INVALID | 1 / p6-4ae091c02ee6c725c84d tian 3/70 lr=0.1 |
| `P6-NP-wanet-c100-vgg-s025` | 순서·자원·첫 결과 대기 | 미시작 |  |
| `P6-NP-wanet-c100-vgg-s026` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-NP-wanet-c100-vgg-s027` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-NP-sig-c100-vgg-s028` | 순서·자원·첫 결과 대기 | INVALID,INVALID |  |
| `P6-NP-sig-c100-vgg-s030` | 순서·자원·첫 결과 대기 | INVALID |  |
| `P6-NP-sig-c100-vgg-s032` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-NP-wanet-gtsrb-vgg-s040` | 순서·자원·첫 결과 대기 | INVALID,INVALID |  |
| `P6-NP-wanet-gtsrb-vgg-s041` | 순서·자원·첫 결과 대기 | 미시작 |  |
| `P6-NP-wanet-gtsrb-vgg-s042` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-NP-wanet-gtsrb-vgg-s043` | 앞선3개 결과 대기 | 미시작 |  |
| `P6-NP-wanet-gtsrb-r18-s061` | 순서·자원·첫 결과 대기 | 미시작 |  |
| `P6-RTQ4-tiny-quanti-s4` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |
| `P6-RTQ4-tiny-quanti-s5` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |
| `P6-RTQ4-tiny-quanti-s6` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |
| `P6-RTQ4-tiny-quanti4-s4` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |
| `P6-RTQ4-tiny-quanti4-s5` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |
| `P6-RTQ4-tiny-quanti4-s6` | 순서·자원·첫 결과 대기 | BUDGET_STOPPED | 정상200에폭 부모 보존, 후속50에폭 재시작 예정 |

## 실패 종료

본시도 한도를 소진한 항목이다. 위 미종료 수에 포함하지 않으며 자동 재학습 대기도 아니다.

| 슬롯 | 시도 결과 |
|---|---|
| `P6-QT-gtsrb-quest8-vgg-s2` | INVALID,INVALID,INVALID |
| `P6-TQ-tiny-tian8-s2` | INVALID,INVALID,INVALID |
| `P6-TQ-tiny-tian4-s1` | INVALID,INVALID,INVALID |
| `P6-TQ-tiny-tian4-s2` | INVALID,INVALID,INVALID |
| `P6-RQT-c100-quest8-s3` | INVALID,INVALID,INVALID |
| `P6-RQT-c100-quest8-vgg-s3` | INVALID,INVALID,GENERATION_FAILED |
| `P6-NP-wanet-gtsrb-r18-s033` | INVALID,INVALID,INVALID |
| `P6-NP-wanet-gtsrb-vgg-s039` | INVALID,INVALID,INVALID |
| `P6-RTQ4-tiny-quanti-s2` | GENERATION_FAILED,INVALID,BUDGET_STOPPED |
| `P6-RTQ4-tiny-quanti4-s2` | GENERATION_FAILED,INVALID,BUDGET_STOPPED |
| `P6-RTQ4-tiny-quanti4-s3` | GENERATION_FAILED,INVALID,INVALID |

## 조건부 예비

예비47개 중29개는 이미 해당 묶음의 성공 수를 채워 현재 규칙대로면 최종 확인 때 학습 없이 건너뛸 대상이다. 나머지18개도 주요 결과·쿼터·실패 검토에 따라 필요 여부가 결정된다. 예비47개를 주요 잔여 학습량에 그대로 더하지 않는다.

| 슬롯 | 현재 조건 | 성공 수 충족 |
|---|---|---|
| `P6-QTX-c100-ma8-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-ma4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-tian4-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-QTX-c100-quanti-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-quanti4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-tian8-vgg-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-QTX-c100-tian4-vgg-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-QTX-c100-quanti-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-quanti4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c100-quest4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-ma4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-tian4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quanti-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quanti4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quest8-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quest4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-ma8-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-ma4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-quanti-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-quest8-vgg-s1` | 반복실패 검토 보류 | 아니오 |
| `P6-QTX-gtsrb-tian4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quanti4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-gtsrb-quest8-vgg-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-QTX-gtsrb-quest4-vgg-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-quanti4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-QTX-c10-quest8-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TQX-tiny-ma8-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TQX-tiny-tian8-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-TQX-tiny-tian4-s1` | 반복실패 검토 보류 | 아니오 |
| `P6-TQX-tiny-quest4-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-TBX-tiny-plain-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TBX-tiny-plain-s2` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TBX-tiny-plain-s3` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TBX-tiny-plain-s4` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-TBX-tiny-plain-s5` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-RQTX-c100-quest8-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-RQTX-c100-quest8-vgg-s1` | 반복실패 검토 보류 | 아니오 |
| `P6-RTQX-tiny-quest8-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-NPX-wanet-c100-r18-s050` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-NPX-wanet-c100-vgg-s051` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-NPX-wanet-gtsrb-r18-s052` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-NPX-wanet-gtsrb-vgg-s053` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-NPX-sig-c100-vgg-s057` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-NPX-blend-c100-vgg-s060` | 같은 비패치형 묶음 종료 대기 | 아니오 |
| `P6-RTQ3X-tiny-ma4-s1` | 주요 묶음 종료 조건 대기 | 예 |
| `P6-RTQ4X-tiny-quanti-s1` | 주요 묶음 종료 조건 대기 | 아니오 |
| `P6-RTQ4X-tiny-quanti4-s1` | 주요 묶음 종료 조건 대기 | 아니오 |

STL은 제외, P7은 실행 금지 초안이다. Tiny QuEST8은 주요 미종료 목록에 없다. 보충 QuEST8 VGG(CIFAR10 6·CIFAR100 4)와 Tiny Tian4 4개는 반복실패 검토 보류다.

개정 Ma WaNet CIFAR100 R18/VGG2개와 기존 Ma SIG CIFAR100 VGG1개는 이번 전환 뒤 성공했다. GTSRB Ma WaNet R18 s033과 VGG s039는 개정 시도도INVALID로 끝났다. 새 성공은 개별 업로드하고 등록된 반복실패 중단 기준을 유지한다.

근거: `runs/P6_A5000_20261210_001/status_snapshots/remaining_20261221T055733.json`, 각 START/result/slot_status/Drive 영수증. GPU3장 전환은 미적용이다.
