# 참고문헌

- 작성: 2026-12-07 (판 2.6 1차와 함께, 2026-12-07T04:59Z).
- 근거: 보강 자료(2026-12-07, 커밋 914a6c4; 반영 뒤 삭제) 9절의 목록, 2026-12-07 서지 확인([`reading/2026-12-07_bibliography_check.md`](reading/2026-12-07_bibliography_check.md): 학회·학술지 페이지, arXiv 페이지), MAIN 13.2절에 이미 있던 서지.
- [FINAL.md](FINAL.md), [PRINCIPLE.md](archive/PRINCIPLE.md), [PHENOMENA.md](archive/PHENOMENA.md)와 보관본 [MAIN_v2.6.md](archive/MAIN_v2.6.md)(옛 `docs/MAIN.md`)의 논문 이름은 이 목록을 가리킵니다. 옛 MAIN의 절(예: "MAIN 13.2절")은 그 보관본의 절이고, 아직 쓰이는 부분은 FINAL 11절에 있습니다.
- **심사 열의 뜻**
  - 학회 / 학술지: 심사를 거쳐 실린 것
  - 워크숍: 본 학회가 아니라 워크숍 발표만 확인된 것
  - arXiv만: 사전 공개본(심사 기록 없음)
  - arXiv 주석만: 저자가 arXiv 주석에 학회 채택을 적었으나 학회 기록으로는 확인하지 못한 것
- **기준선 규칙 (사용자 12-01):** 같은 코호트 비교(ST21)의 기준선은 학회·학술지에 실린 탐지기만 씁니다. "arXiv만"인 연구는 관련 연구로 인용하고 기준선에는 넣지 않습니다.

---

## 1. QCB 공격

| 연구 | 서지 | 심사 | 메모 |
|---|---|---|---|
| Qu-ANTI-zation | Hong et al., Qu-ANTI-zation: Exploiting Quantization Artifacts for Achieving Adversarial Outcomes, NeurIPS 2021. arXiv 2110.13541 (프로젝트 PDF) | 학회 | 논문 본문 식에 Q 깨끗한 항이 없는지 **확인 필요**: 우리 학습 코드와 저자 공개 코드에는 있음(PHENOMENA 부록 A2) |
| Tian | Tian, Suya, Xu, Evans, Stealthy Backdoors as Compression Artifacts, IEEE TIFS 17, 2022 (프로젝트 PDF) | 학술지 | 정의 1의 직접 출처. 우리 코호트의 Tian은 표준판(증류판 아님) |
| Ma | Ma et al., Quantization Backdoors to Deep Learning Commercial Frameworks, IEEE TDSC 21(3), 2024. arXiv 2108.09187 (프로젝트 PDF) | 학술지 | |
| QuEST | Lu et al., QuEST: Quantization-Conditioned Efficient Stealthy Trojan, IEEE TIFS 21, 2026 (프로젝트 PDF) | 학술지 | |
| QUASI | Pan, Zhang, Yan, Yang, Understanding the Threats of Trojaned Quantized Neural Network in Model Supply Chains (QUASI), ACSAC 2021 | 학회 | 손실식은 원문 확인 필요 |
| Behavior Backdoor | Wang et al., Behavior Backdoor for Deep Learning Models, arXiv 2412.01369, 2024 | arXiv만 | QB 손실 L_qba의 구성은 원문 확인 필요 |
| Exploiting LLM Quantization | Egashira et al., Exploiting LLM Quantization, NeurIPS 2024. arXiv 2405.18137 | 학회 | |
| Mind the Gap | Egashira et al., Mind the Gap: A Practical Attack on GGUF Quantization, ICML 2025. arXiv 2505.23786 | 학회 | |
| Widening the Gap | Zhan, Egashira, Staab, Vero, Vechev, Widening the Gap: Exploiting LLM Quantization via Outlier Injection. arXiv 2605.15152, 2026. ICML 2026 워크숍 포스터(The Second Workshop on Agents in the Wild: Safety, Security, and Beyond; Trustworthy AI for Good Workshop) | **워크숍** (본 학회 아님) | 보강 자료는 "ICML 2026"으로 적었으나 ICML 2026 본 학회 발표는 찾지 못함. 저자 페이지와 GitHub도 arXiv로 인용. 데이터 의존 양자화(AWQ, GPTQ, GGUF I-quant)를 노린 공격 → 우리 범위 밖(PRINCIPLE 10.5절 2) |
| QBEC 논문 | Dardini, Stanzione, Colò, Fenza, Quantization-Triggered Backdoors in Language Models: Cross-Quantizer Transferability and the Validation–Deployment Gap. arXiv 2608.27512, 2026 | **arXiv 주석만** (ARES 2026) | arXiv 번호로 인용. 저자의 arXiv 주석은 ARES 2026 채택을 적지만 ARES 2026 기록은 확인하지 못함. QBEC(양자화 행동 동치류) 정의 |
| QuRA | Chen, Zhang, Sun, Wang, Wang, Rounding-Guided Backdoor Injection in Deep Learning Model Quantization (QuRA), NDSS 2026. arXiv 2510.09647 | 학회 | 양자화기를 공격자가 통제: 범위 밖 |

## 2. QCB 방어

| 연구 | 서지 | 심사 | 메모 |
|---|---|---|---|
| EFRAP | Li et al., Nearest is Not Dearest (EFRAP), CVPR 2024. arXiv 2405.12725 | 학회 | "QCB" 용어의 출처 |
| LAC | Li et al., Purifying Quantization-conditioned Backdoors via Layer-wise Activation Correction with Distribution Approximation (LAC), ICML 2024 (PMLR 235) | 학회 | |
| QVec | Yang, Tsai, Yu, Quantization as a Malicious Task: Removing Quantization-Conditioned Backdoors via Task Arithmetic. arXiv 2606.20254, 2026 | arXiv만 | 초록 표기는 "QVec"(우리 문서는 QVEC로도 씀). 기준선 아님 |
| ReQOR | Seo, Park, Park, ReQOR: Operator-Discrepancy Subspace Repair for Quantization-Conditioned Backdoors in Large Language Models. arXiv 2611.32755, 2026 | arXiv만 | 기준선 아님 |
| Paired audit | Li, Zhu, Huo, Xu, Wang, Zhou, Hijacking a Trusted LLM in Real-World Quantized Deployments Only Requires a Disguised Adapter. arXiv 2611.14978, 2026 | arXiv만 (TIFS 투고 중) | "cross-precision paired audit"을 제안. 공격 이름은 QHijack-LoRA. 기준선 아님 |
| Quantization Blindspots | Pandey, Ye, Quantization Blindspots: How Model Compression Breaks Backdoor Defenses. arXiv 2512.06243 | arXiv만 | 기준선 아님 |

## 3. 탐지 불가능성 · 이론

| 연구 | 서지 | 심사 |
|---|---|---|
| Planting Undetectable Backdoors | Goldwasser, Kim, Vaikuntanathan, Zamir, Planting Undetectable Backdoors in Machine Learning Models, FOCS 2022. arXiv 2204.06974 | 학회 |
| Backdoor Defense, Learnability and Obfuscation | Christiano, Hilton, Lecomte, Xu, ITCS 2025. arXiv 2409.03077 | 학회 |
| (In)feasibility of Backdoor Detection | Pichler et al., On the (In)feasibility of ML Backdoor Detection as an Hypothesis Testing Problem, AISTATS 2024 (PMLR 238). arXiv 2402.16926 | 학회 |
| Oblivious Defense | Goldwasser, Shafer, Vafa, Vaikuntanathan, Oblivious Defense in ML Models: Backdoor Removal without Detection, STOC 2025. arXiv 2411.03279 | 학회 |

## 4. 일반 탐지기와 정상 구별

| 연구 | 서지 | 심사 | 메모 |
|---|---|---|---|
| NC | Wang et al., Neural Cleanse, S&P 2019 | 학회 | ST21 기준선 |
| MM-BD | Wang, Xiang, Miller, Kesidis, MM-BD, S&P 2024 (프로젝트 PDF) | 학회 | ST21 기준선 |
| ET | Xiang, Miller, Kesidis, Post-Training Detection of Backdoor Attacks for Two-Class and Multi-Attack Scenarios, ICLR 2022. arXiv 2201.08474 | 학회 | |
| CSO | Yang, Miller, Kesidis, Improving the Sensitivity of Backdoor Detectors via Class Subspace Orthogonalization, ICML 2026 (포스터). arXiv 2512.08129 (프로젝트 PDF) | 학회 | 논문은 MM-BD에 붙인 판을 "MMBD-CSO"로 적음(우리 기록의 MM-BD-CSO). NC, PT-RED, MLBD에도 붙임. ST21 기준선 |
| BAN | Xu, Liu, Koffas, Yu, Picek, BAN: Detecting Backdoors Activated by Adversarial Neuron Noise, NeurIPS 2024 (Main Conference Track). arXiv 2405.19928 | 학회 | **NeurIPS 2024**(2023이 아님). ST21 기준선 |
| ANP | Wu, Wang, Adversarial Neuron Pruning Purifies Backdoored Deep Models, NeurIPS 2021. arXiv 2110.14430 | 학회 | 정화 방법 |
| UNICORN | Wang et al., UNICORN: A Unified Backdoor Trigger Inversion Framework, ICLR 2023. arXiv 2304.02786 | 학회 | |
| AEVA | Guo, Li, Liu, AEVA: Black-box Backdoor Detection Using Adversarial Extreme Value Analysis, ICLR 2022. arXiv 2110.14880 | 학회 | |
| Cassandra | Zhang et al., Cassandra: Detecting Trojaned Networks From Adversarial Perturbations, IEEE Access 9, 2021. arXiv 2007.14433 | 학술지 | |
| MNTD | Xu et al., Detecting AI Trojans Using Meta Neural Analysis, S&P 2021 | 학회 | |
| 자연 백도어 | Tao et al., Backdoor Vulnerabilities in Normally Trained Deep Learning Models, arXiv 2211.15929 (ACSAC 2024판 있음) | arXiv + 학회판 | |
| PSBD | Li, Chen, Liu, Wang, PSBD: Prediction Shift Uncertainty Unlocks Backdoor Detection, CVPR 2025. arXiv 2406.05826 | 학회 | MAIN의 옛 표기는 "PSBD(2024)" |
| ProP | Ren, Li, ProP: Efficient Backdoor Detection via Propagation Perturbation for Overparametrized Models, arXiv 2411.07036 | arXiv만 | 우리 S1 "ProP 쏠림"의 출처. 기준선에서 뺌(사용자 12-01) |
| SPD | Zhao, Du, Wang, Su, Li, Gao, Zhang, Unveiling the Pitfalls of Data-Free Backdoor Detection Against Pre-Trained Models, 35th USENIX Security Symposium (USENIX Security 2026), pp. 261–280. 코드: Zenodo 10.5281/zenodo.20440930 (SPD.zip) | 학회 | 수렴 속도를 백도어 탐지의 신호로 씀. **"SPD"는 MVD와 우리가 붙인 이름**이고 USENIX 초록에는 없음(논문 본문의 표기는 확인 못 함). Zenodo 페이지는 논문·학회를 적지 않으며, 같은 제목·같은 제1저자·SPD.zip 파일로 연결함. ST21 기준선 |
| BARBIE | Zhang, Bai, Chen, Ma, Xu, BARBIE: Robust Backdoor Detection Based on Latent Separability, NDSS 2025. https://www.ndss-symposium.org/wp-content/uploads/2025-179-paper.pdf. 코드 github.com/Forliqr/BARBIE | 학회 | (12-11 추가) 참조 모델 위협 모델 서술의 출처(FINAL 1.2), 정상만 쓰는 문턱(FINAL 1.3; 옛 11.7.1은 FINAL_APPENDIX C). 서지 출처: `reading/2026-12-07_spd_threshold_protocol.md` 12절, `reading/2026-12-07_detector_threshold_rules.md`, `experiments/ST27_final_pipeline/lit_benign_recipes.md` |
| FreeEagle | Fu et al., FreeEagle: Detecting Complex Neural Trojans in Data-Free Cases, USENIX Security 2023. arXiv 2302.14500 | 학회 | (12-11 추가) SPD 규칙(설정마다 정상 + 트로이 30 %로 FPR ≤ .05)의 출처. 서지 출처: `reading/2026-12-07_spd_threshold_protocol.md` 12절 |
| BackdoorBench | BackdoorBench, NeurIPS 2022 D&B 트랙(저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 정상 학습 레시피의 근거(FINAL 7.2, `experiments/ST27_final_pipeline/lit_benign_recipes.md`) |
| ABS | ABS, CCS 2019. https://par.nsf.gov/servlets/purl/10139596 (저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 입력과 잠재 공간을 함께 보는 탐지기(FINAL 2.9). 서지 출처: `reading/2026-12-07_detector_threshold_rules.md` |
| FeatureRE | 서지 **확인 필요**(학회·연도가 저장소 문서에 없음) | 확인 필요 | (12-11 추가) 입력과 잠재 공간을 함께 보는 탐지기(FINAL 2.9) |
| BTI-DBF | BTI-DBF, ICLR 2024(저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 정상 특징을 떼고 트리거를 역추적(Principals.md 2.2, FINAL 2.9, MAIN 13.3의 BAN 행 → FINAL_APPENDIX C 11.1.3) |
| CBD | CBD, NeurIPS 2023. arXiv 2310.17498 (저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 과제마다 그림자 모델로 등각 p를 냄. 우리 과제별 문턱과 가장 가까움(MAIN 13.3 → FINAL_APPENDIX C 11.1.3). 서지 출처: `reading/2026-12-07_detector_threshold_rules.md`, `reading/2026-11-27_strongclass_switch_speed.md` |
| K-Arm | K-Arm, ICML 2021. arXiv 2102.05123. PMLR 원문 https://proceedings.mlr.press/v139/shen21c/shen21c.pdf (저자 **확인 필요**) | 학회 | (12-11 추가) 대칭 검사(ST13 "K-Arm식 비대칭"). 서지 출처: `reading/2026-11-27_strongclass_switch_speed.md`, `reading/2026-12-07_detector_threshold_rules.md` |
| Universal Soldier | Universal Soldier, arXiv 2302.00747 (저자·학회 여부 **확인 필요**) | arXiv (학회 확인 필요) | (12-11 추가) 클래스별 표적 보편 섭동의 크기로 표적을 찾음. F 조건이 없는 통계의 예(PRINCIPLE 2절). 서지 출처: `reading/2026-11-27_strongclass_switch_speed.md` |
| ULP | ULP, CVPR 2020 (저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 그림자 모델로 학습한 메타 분류기(MAIN 13.3 → FINAL_APPENDIX C 11.1.3). 서지 출처: `reading/2026-12-07_detector_threshold_rules.md` |
| UAP | 보편 적대 섭동(universal adversarial perturbation). 서지 **확인 필요**(저장소 문서에 없음) | 확인 필요 | (12-11 추가) 공통 섭동의 선행 개념(FINAL 3.3), Cassandra의 지문(MAIN 13.3 → FINAL_APPENDIX C 11.1.3) |

## 5. FP와 양자화판의 차분 입력 생성 (MAIN 13.2절, 지금 FINAL_APPENDIX C 11.1.2; 요약은 FINAL 3.5)

| 연구 | 서지 | 심사 | 메모 |
|---|---|---|---|
| DIVA | DIVA, MLSys 2022. arXiv 2204.10933 | 학회 | 저자는 정독 노트(`docs/reading/2026-11-27_strongclass_switch_speed.md`) |
| DiffChaser | DiffChaser, IJCAI 2019 | 학회 | |
| DFLARE | DFLARE, TOSEM 2023. arXiv 2112.02819 | 학술지 | |
| DiverGet | Haj Yahmed, Ben Braiek, Khomh, Bouzidi, Zaatour, DiverGet: a Search-Based Software Testing approach for Deep Neural Network Quantization assessment, Empirical Software Engineering 27(7), article 193, 2022. DOI 10.1007/s10664-022-10202-w. arXiv 2207.06282 (ICSE 2023 Journal-First 발표) | 학술지 | 양자화 평가용 시험 도구이고 백도어 탐지기가 아님 |

## 6. 양자화 잡음과 양자화 방법

| 연구 | 서지 | 심사 | 메모 |
|---|---|---|---|
| Quant-Noise | Fan, Stock et al., Training with Quantization Noise for Extreme Model Compression, ICLR 2021. arXiv 2004.07320 | 학회 | |
| Widrow (양자화 잡음 이론) | Widrow의 고전 이론(원 논문·연도 **확인 필요**). 저장소의 인용은 정리본 "8-bit Numerical Formats for DNNs"의 부록(arXiv 2206.02915) | 확인 필요 | (12-11 추가) 반올림 오차가 평균 0, 분산 q²/12인 독립 균일 잡음이 되는 조건(Principals.md 1.1) |
| AdaRound | AdaRound, ICML 2020. arXiv 2004.10568 (저자·정식 제목 **확인 필요**) | 학회 | (12-11 추가) 가장 가까운 반올림이 최선이 아님(Principals.md 1.2). 학습형 반올림은 범위 밖(FINAL 5.1, 9.2) |
| BRECQ | 서지 **확인 필요**(학회·연도가 저장소 문서에 없음) | 확인 필요 | (12-11 추가) 학습형 반올림, 범위 밖(FINAL 5.1, 9.2) |

---

## 고친 표기 (2026-12-07 서지 확인)

| 전 표기 | 고친 표기 | 고친 곳 |
|---|---|---|
| BAN (NeurIPS 2023) | BAN (NeurIPS 2024) | MAIN 10절 |
| ARES 2026, arXiv 2608.27512 | arXiv 2608.27512 (ARES 2026은 저자의 arXiv 주석만) | MAIN 13.2절, PRINCIPLE 1.5·13.1절 |
| Widening the Gap (ICML 2026) | arXiv 2605.15152, ICML 2026 워크숍 | PRINCIPLE 10.5·13.3절, MAIN 9·13.1절 |
| SPD (USENIX Security 2026) | Zhao et al., "Unveiling the Pitfalls of Data-Free Backdoor Detection Against Pre-Trained Models", USENIX Security 2026. "SPD"는 우리 이름 | MAIN 10절, 부록 B |
| DiverGet (arXiv 2207.06282, 출처 미확인) | Empirical Software Engineering 2022, 시험 도구 | MAIN 13.2절 |
| MM-BD-CSO | 논문 표기 MMBD-CSO (ICML 2026) | MAIN 10·13.3절 |
| PSBD (2024) | PSBD (CVPR 2025) | MAIN 13절 |

- 실험 기록(`experiments/ST21_baseline_comparison/prediction.md`, `LOG.md`)과 정독 노트(`docs/reading/`)의 옛 표기는 이 판에서 고치지 않았습니다. 실행 전 예측 파일은 고치지 않는 규칙입니다.

## 확인 필요

- Qu-ANTI 논문 본문 식의 Q 깨끗한 항 유무와 F 트리거 항의 위치(원문 PDF 대조)
- arXiv 2608.27512의 ARES 2026 학회 기록(학회 페이지에서 확인 못 함)
- SPD 논문 본문에 "SPD"라는 이름이 있는지
- QUASI와 Behavior Backdoor(QB)의 손실식(원문)
- (12-11 추가) 서지가 저장소 문서에 없는 것: FeatureRE, UAP, BRECQ, Widrow 원 논문
- (12-11 추가) 학회·연도는 있으나 저자·정식 제목이 저장소 문서에 없는 것: BackdoorBench, ABS, BTI-DBF, CBD, K-Arm, ULP, AdaRound
- (12-11 추가) Universal Soldier(arXiv 2302.00747)의 저자와 학회 여부

## 보강 자료 8절 "확인 필요 목록"의 처리 (2026-12-07)

| 항목 | 처리 |
|---|---|
| BAN 학회 표기 | NeurIPS 2024로 고침(MAIN 10절). 실험 기록의 옛 표기는 위 "고친 표기" 아래 메모 |
| ARES 2026 표기 | 학회 기록을 확인하지 못해 arXiv 번호로만 인용 |
| SPD | 정식 서지 확인(4절 표). "SPD"는 우리 이름 |
| Qu-ANTI 손실 | 우리 코드(= 저자 공개 코드)에는 Q 깨끗한 항이 있음. 논문 본문 식은 확인 필요(PHENOMENA 부록 A2) |
| E08 계열 | QuEST만, Q 깨끗한 항 CE_Q(x, y)만 뺀 실험(PHENOMENA 부록 A2.3). 문서의 해당 문장을 좁힘 |
| Behavior Backdoor QB 손실 | 남음(원문 확인 필요) |
| QUASI(Pan 2021) 손실 | 남음(원문 확인 필요) |
| DiverGet | Empirical Software Engineering 2022, 시험 도구(5절 표) |

## 변경 기록

- 2026-12-11: 머리말의 사용처에 FINAL을 더하고, MAIN 보관(`docs/archive/MAIN_v2.6.md`)에 맞춰 링크를 고쳤습니다. FINAL·MAIN·PRINCIPLE·Principals.md가 인용했지만 이 목록에 없던 14개(BARBIE, FreeEagle, BackdoorBench, ABS, FeatureRE, BTI-DBF, CBD, K-Arm, Universal Soldier, ULP, UAP, Widrow, AdaRound, BRECQ)를 4·6절에 더했습니다. 저장소 문서(FINAL, MAIN, PRINCIPLE, Principals.md, `docs/reading/`, `lit_benign_recipes.md`)에 있는 서지만 적었고, 없는 것은 "확인 필요"로 적었습니다.
- 2026-12-07 보강 자료 반영 (판 2.6 1차): 새로 만듦. 보강 자료 9절의 목록에 서지 확인 결과를 반영했습니다.

- 2026-12-07 보강 자료 처리: 이 문서의 "보강 자료 x.y" 표시는 `docs/QCB_보강자료_1207.md`(사용자 문서, 커밋 914a6c4)의 절을 가리킵니다. 그 파일과 추가 작업지시서(`docs/QCB_작업지시서_추가_1207.md`)는 내용을 세 문서와 ST24에 반영한 뒤 지웠습니다. 원문은 `git show 914a6c4:docs/QCB_보강자료_1207.md`로 볼 수 있습니다.
