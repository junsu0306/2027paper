# 모델 수준 백도어 탐지기의 문턱 규칙 조사 (작성 2026-12-07T07:03Z)

- **목적:** 사용자 질문(2026-12-07)에 답하기 위한 조사입니다. 질문은 "정상 모델로 상수를 정해 배포하는 방식을 쓴 논문이 있는가, 처음 보는 데이터셋에서 시험한 적이 있는가"입니다.
- **방법:** 하위 에이전트가 1차 출처(논문, 학회 페이지, 공식 코드)를 읽고 URL을 달았습니다. 이 메모는 그 보고를 옮긴 것이고, 확인하지 못한 항목은 "미확인"으로 둡니다.
- **규칙 분류**
  - R1: 모델 안 통계량에 이론·경험 상수, 참조 모델 없음
  - R2: 정상 참조로 한 번 정한 상수를 과제 간에 재사용
  - R3: 과제마다 방어자의 그림자·참조 모델로 보정(등각 포함)
  - R4: 그림자 모델로 학습한 메타 분류기
  - R5: AUROC만 보고

| 탐지기 | 학회 | 규칙 | 보정 밖에서 같은 문턱을 시험했나 | 오경보 보장 | 출처 |
|---|---|---|---|---|---|
| NC | S&P 2019 | R1: MAD 이상 지수 > 2 | 보정 단계 없음 | 없음(경험) | https://people.cs.vt.edu/vbimal/publications/backdoor-sp19.pdf |
| ABS | CCS 2019 | R5에 가까움: REASR와 정상 최대 REASR 비교 | 아니오 | 없음 | https://par.nsf.gov/servlets/purl/10139596 |
| DeepInspect | IJCAI 2019 | R1: 편차 > 2(정규 가정 α .05) | 아니오(벤치마크당 정상 약 1개) | 명목 α | https://www.ijcai.org/proceedings/2019/0647.pdf |
| TABOR | ICDM 2020 | R1: MAD 이상치(수치 미확인) | 아니오 | 없음 | https://henrygwb.github.io/publications/icdm20.pdf |
| K-Arm | ICML 2021 | R2: τ 300(TrojAI), 350(ImageNet). round 2 40개(정상+트로이)로 정함 | 일부. 같은 τ를 TrojAI round 1–4에 씀(정확도 .89–.91). ImageNet은 다른 τ | 없음 | https://proceedings.mlr.press/v139/shen21c/shen21c.pdf |
| MNTD | S&P 2021 | R4, AUC만 | 메타 분류기 전이만 시험(다른 분포 그림자 AUC .83–.99, 다른 구조 .81–.90) | 없음 | https://ar5iv.labs.arxiv.org/html/1910.03137 |
| ULP | CVPR 2020 | R4, AUC | GTSRB 안 구조 전이만 | 없음 | CVPR 2020 open access |
| MM-BD | S&P 2024 | R1: 감마 영 분포 순서 통계 p < .05, 모든 데이터셋 | 보정 없음. 정상 오경보 CIFAR-10 13.3 %, GTSRB 10 %, CIFAR-100·TinyImageNet 0 % | 명목 5 %("늘 정확하지는 않을 수 있음") | https://arxiv.org/pdf/2205.06900 |
| ET (Xiang, Miller, Kesidis) | ICLR 2022 | R1: ET > 1/2(수학적 유도) | 예. 2클래스 6개 영역과 다클래스에 같은 1/2 | 없음 | https://arxiv.org/pdf/2201.08474 |
| CBD | NeurIPS 2023 | R3: 정상 그림자 100개(TinyImageNet 50)와 비교한 등각 p, α .05. 그림자는 같은 과제·구조로 방어자가 5k–10k장에서 학습 | 데이터셋·구조 전이 시험 없음 | 정리 4.2: 그림자 통계량이 정상 통계량을 확률적으로 지배한다는 가정 아래 FPR ≲ α. 실측 0–25 % | https://arxiv.org/html/2310.17498v2 |
| FreeEagle | USENIX Sec 2023 | R3(지도): 설정마다 정상+트로이 30 %에서 FPR ≤ .05가 되는 최저값 | 아니오 | 없음 | https://ar5iv.labs.arxiv.org/html/2302.14500 |
| BAN | NeurIPS 2024 | 규칙 명시 없음(R1에 가까움). 공개 코드의 문턱 인자는 쓰이지 않음 | 아니오 | 없음 | https://arxiv.org/html/2405.19928 |
| SPD | USENIX Sec 2026 | R3(지도): 데이터셋·모델 설정마다 정상+백도어 30 %로 FPR ≤ 5 % | 아니오. 기존 탐지기의 공개 문턱이 "우리 설정에서 실패"했다고 적음 | 없음 | https://www.usenix.org/system/files/usenixsecurity26-zhao-quan.pdf |
| MMBD-CSO | ICML 2026 | R1(MM-BD 설정 그대로라고 적음; p .05는 추정, 미확인) | 아니오. FPR CIFAR-10 4 %, GTSRB 14 %, TinyImageNet 12 % | 없음 | https://arxiv.org/pdf/2512.08129 |
| BARBIE | NDSS 2025 | R3(정상만): 정상 30 %의 지표 [최소, 최대]를 넓힌 범위 | 가장 가까움. 다른 데이터셋의 정상으로 시험했지만(FashionMNIST·SVHN→MNIST 등) 넓힘 가중치를 쌍마다 다시 맞춤. FPR .86–6.53 % | 없음 | https://www.ndss-symposium.org/wp-content/uploads/2025-179-paper.pdf |
| TrojAI 최종 보고서 | **arXiv만** | 라운드마다 보정. 뒤에는 ROC-AUC로 바꿈 | "영역 간 일반화는 제한적" | 없음 | https://arxiv.org/pdf/2602.07152v2 |

## 정리

- **흔한 규칙은 R1입니다.** 명목 α를 붙인 모델 안 상수입니다(NC, DeepInspect, TABOR, MM-BD, ET, CSO).
  - 최근 보안 학회 논문(FreeEagle, SPD)은 설정마다 백도어 모델까지 써서 정하는 지도형 R3입니다.
  - 순수 R2(정상으로 정한 상수 하나를 과제 간 재사용)는 K-Arm 정도뿐입니다. K-Arm도 ImageNet에는 다른 τ가 필요했습니다.
- **정상 참조로 정한 상수를 처음 보는 데이터셋에서 시험한 논문은 찾지 못했습니다.**
  - 가장 가까운 예: MM-BD(보정 없는 R1; 명목 5 %가 GTSRB·CIFAR-10에서 10–13 %), K-Arm(TrojAI 라운드 간), ET(6개 영역), BARBIE(쌍마다 다시 맞춤)
- **문턱이 데이터셋에 묶인다는 보고가 여럿 있습니다.**
  - ET: 트리거 노름 문턱이 "영역에 의존"한다고 씁니다.
  - BARBIE·SPD: 공개된 고정 문턱이 맞지 않아 설정마다 다시 정했습니다.
  - MM-BD·MMBD-CSO: 정상 오경보가 데이터셋마다 0–14 %입니다. 우리 P9·P16과 같은 방향입니다(CIFAR-10·GTSRB 높음, CIFAR-100 낮음).
- **방어자가 과제마다 정상 k개로 정하는 문턱(우리 P16-d)에 가장 가까운 것은 CBD(NeurIPS 2023)입니다.**
  - CBD는 등각 p와 방어자 학습 그림자 모델을 쓰고, 오경보 보장은 확률적 지배 가정 위에 둡니다.
  - 우리 등각 문턱은 교환 가능성 가정 위에서 1/(k+1)이고, 기법 자체는 새롭지 않습니다. 논문에서는 CBD를 인용하고 차이(점수, 가정, k의 크기)를 적어야 합니다.
- **미확인 항목:** TABOR의 수치, MMBD-CSO의 θ(MM-BD 설정을 물려받았다고만 적음), FreeEagle 5.5절의 묶은 문턱, ArcGen(TIFS 2025, arXiv 주석 기준) 본문
