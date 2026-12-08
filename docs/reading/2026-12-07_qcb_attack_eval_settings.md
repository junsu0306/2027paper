# QCB 공격 논문의 실험 설정: 데이터셋, 구조, 표적 클래스 (작성 2026-12-07)

- **목적:** 사용자 질문(2026-12-07): "모든 클래스나 데이터셋을 안 해도 괜찮은가. 예를 들면 클래스마다 QCB를 만들어야 하나."
- **출처**
  - Ma·Tian·Qu-ANTI는 arXiv HTML판입니다(하위 에이전트가 읽음). 앞 약 4만 자는 원문 그대로이고, 나머지는 요약을 거쳤습니다([요약] 표시).
  - QuEST는 MVD에 있는 PDF의 텍스트입니다.

| 논문 | 데이터셋 (클래스 수) | 구조 | 표적 클래스 | 설정당 백도어 모델 수 | 평가한 방어 |
|---|---|---|---|---|---|
| Ma et al., IEEE TDSC 2024 (arXiv 2108.09187) | MNIST(10), CIFAR-10(10), GTSRB(43) | VGG16, ResNet18, ResNet50 | 표적 하나("a targeted label"). NC 결과에서 "class 0" [요약]. 여러 표적은 적혀 있지 않음 | 본 표에는 없음. ABS 부록은 과제마다 정상 20, 백도어 20 [요약] | NC, STRIP, ABS, MNTD |
| Tian et al., IEEE TIFS 2022 (arXiv 2104.15129) | CIFAR-10(10), GTSRB(43). CIFAR-100·TSRD·SVHN은 보정 데이터로만 [요약] | VGG-16, ResNet-18, MobileNetV2 [요약] | "a pre-defined target class, which we vary". 모델마다 다른 표적 [요약] | 데이터셋·구조마다 5개(표적 5개), 정상 10개 [요약] | MNTD, NC |
| Hong et al. (Qu-ANTI-zation), NeurIPS 2021 (arXiv 2110.13541) | CIFAR-10, Tiny ImageNet | AlexNet, VGG16, ResNet18, MobileNetV2 | "In all our experiments, we set the target class to 0" | 본 표에는 없음 | Activation clustering(효과 없음) |
| Lu et al. (QuEST), IEEE TIFS 2026 | CIFAR-10, GTSRB, MNIST, Tiny-ImageNet ("four popular datasets") | ResNet-18, VGG-16 | "a predefined target class" (하나) | 확인 못 함 | 본문 참조 |

## 정리

- **CIFAR-100을 쓴 QCB 공격 논문은 없습니다.** CIFAR-100은 우리가 더한 것입니다.
  - 넷이 공통으로 쓰는 것은 CIFAR-10입니다.
  - GTSRB(43)는 셋(Ma, Tian, QuEST)이 씁니다.
  - Tiny ImageNet은 둘(Qu-ANTI, QuEST)이 씁니다.
  - MNIST는 둘(Ma, QuEST)이 씁니다.
- **모든 클래스를 표적으로 만든 QCB 논문도 없습니다.** 표적 하나로 고정하거나(Qu-ANTI 0번, Ma, QuEST), 설정마다 표적 5개(Tian)입니다.
- SPD(USENIX Security 2026)가 모든 클래스를 표적·출처로 쓴 이유는 클래스 특정 공격의 표적·출처 쌍 평가였습니다. 그 결과 원래 느린 클래스를 표적으로 고른 적응 공격(Last-5)에 약점이 드러났습니다. 우리 쪽 대응은 ST24 P19입니다.
