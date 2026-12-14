# 실험 색인 — 모든 실험 한 줄씩 (E01–E27, ST01–ST27, A5000 요청)

- 이 파일은 저장소의 모든 실험을 한 줄씩 모은 색인입니다. 빠진 실험이 없게 하는 것이 목적입니다.
- 수치의 원본은 각 실험의 `analysis*.md`와 표 파일입니다. 경과(시작, 멈춤, 오류, 변경)는 각 `LOG.md`에 있습니다. 이 파일은 그것을 옮겨 적기만 합니다.
- 처음 작성: 2026-12-11T04:08Z. 기준 커밋은 43c3f5c(ST27 A1 복원, FS1 이름 바꿈)입니다.
- `docs/MAIN.md`(2026-12-11부터 `docs/archive/MAIN_v2.6.md`) 14절의 색인(2026-12-09 동결)을 출발점으로 삼고, 줄마다 실험 자신의 파일과 대조했습니다. 다른 곳은 실험 파일을 따랐습니다.

## 0. 읽는 법과 고치는 법

**유지 규칙**
- 실험 하나에 한 줄입니다. 한 디렉터리에 실험이 여럿이면(ST27) 하위 실험마다 한 줄입니다.
- 새 실험은 `prediction*.md`를 커밋할 때 "진행 중"으로 한 줄을 더합니다.
- 분석을 커밋할 때 **같은 커밋에서** 이 줄의 판정과 영향 칸을 고칩니다.
- 예측 판정은 실험 파일에 적힌 것만 옮깁니다. 파일에 없으면 "확인 필요"로 적고 맨 아래 목록에 넣습니다.

**날짜**
- 모두 UTC이고 연도는 2026입니다. `11-25 07:05–13:44`는 2026-11-25T07:05Z부터 13:44Z까지입니다.
- 시작은 prediction의 "작성" 시각이나 그 커밋 시각, 또는 LOG의 첫 기록입니다. 끝은 analysis의 "작성" 시각이나 LOG의 마지막 관련 기록입니다.

**판정 표기**
- **맞음 / 틀림 / 일부:** 등록한 예측(P1, P2, …)이 맞았는지입니다. "일부"는 예측 안의 하위 조건 일부만 맞은 것입니다.
- **기준 n 걸림:** 미리 정한 "틀렸다고 볼 기준"(반증 기준)에 걸렸다는 뜻입니다. 예측 판정과 따로 적습니다.
- **판정 안 함:** 멈췄거나 표본이 모자라 등록대로 판정하지 않은 것입니다.
- **판정 전:** 아직 진행 중입니다.

**표시 (ID 칸)**
- [멈춤]: 끝나기 전에 멈춘 실험(대개 사용자 지시).
- [대체됨]: 다른 실험이나 설계로 넘어간 것.
- [탐색]: 사전 등록 없이 한 사후·탐색 분석. 판정 대상이 아닙니다.
- [결정]: 실험이 아니라 설계 결정 기록입니다. 근거 실험과 함께 찾기 쉽게 넣었습니다.
- [진행 중]: 이 파일을 쓸 때 돌고 있는 실험입니다.

**번호 빈칸**
- **E09:** 1부 계획의 "차분 탐지기" 번호였습니다(E04·E07·E14 분석에서 언급). 디렉터리는 없습니다. 이 일은 2부 ST 실험으로 넘어갔습니다.
- **E22:** 저장소 어디에도 기록이 없습니다.
- **ST23:** 확인 코호트(A5000 P4 V)로 계획한 번호입니다. 12-07에 후순위로 미뤘고(MAIN 6.9절), 디렉터리는 없습니다.

---

## 1. 1부 실험 (E, 현상·원리 분석)

- 질문의 "가정"은 그 실험 주 측정의 수준입니다(무가정, 참 트리거, 입력 생성, 패치, 잠재, 부모 필요; PHENOMENA 1.7절).
- 참 트리거는 기제 분석에만 씁니다. 탐지 설정을 참 트리거로 고르지 않습니다.

| ID | 날짜 (UTC) | 질문 | 등록 예측 판정 | 방법·논문에 준 영향 | 파일 |
|---|---|---|---|---|---|
| E01 | 11-25 07:05–13:44 | 세 곳(F, Q, Q(F+η))의 ProP 쏠림과 가중치 잡음 곡선 (가설 A, 무가정) | 기준 1 안 걸림(Tian-8·Qu-ANTI 8), **기준 2 걸림** → 가설 A 기각 | Q의 쏠림은 Tian-8·Qu-ANTI 8을 4/4 가르지만 활성 자르기에 붙어 있음. 교수님 제안 P1·P2(가중치 잡음)가 안 된 근거(FINAL 2.2) | [prediction](../experiments/E01_three_places/prediction.md) · [analysis](../experiments/E01_three_places/analysis.md) · [tables](../experiments/E01_three_places/analysis_tables.md) · [LOG](../experiments/E01_three_places/LOG.md) |
| E02 | 11-25 07:05–13:44 | F→Q 방향의 민감도 (가설 C, 무가정) | 8비트 맞음. 기준 1 안 걸림, 기준 2 Qu-ANTI에서 일부 걸림 | 신호 S3 후보(8비트 Ma·Tian·Qu-ANTI, Ma W4A4 4/4). E04에서 확인 | [prediction](../experiments/E02_residual_direction/prediction.md) · [analysis](../experiments/E02_residual_direction/analysis.md) · [tables](../experiments/E02_residual_direction/analysis_tables.md) · [LOG](../experiments/E02_residual_direction/LOG.md) |
| E03B [멈춤] | 11-25 07:05–07:09 | 격자 한 칸 전체를 예산으로 한 적대적 가중치 섭동 (가설 B) | 판정 안 함. 처음 끝난 작업에서 모든 클래스로 100 % 무너져 포화, STOP(10/130 행) | 예산을 줄여 훑는 E03B2로 바꿈. analysis 없음 | [prediction](../experiments/E03B_adversarial_rounding_feasibility/prediction.md) · [LOG](../experiments/E03B_adversarial_rounding_feasibility/LOG.md) |
| E03B2 | 11-25 07:16–09:14 | 예산을 훑는 격자 안 섭동 (가설 B, E03B의 2판) | **기준 1 걸림**, 기준 2는 Ma·QuEST·Tian W4A4에서 걸림(Tian-8 pgd는 안 걸림) | 미리 정한 상대 통계는 기각. 절대 예산 신호(S4, Tian-8·Qu-ANTI 4)는 사후 | [prediction](../experiments/E03B2_budget_sweep/prediction.md) · [analysis](../experiments/E03B2_budget_sweep/analysis.md) · [tables](../experiments/E03B2_budget_sweep/analysis_tables.md) · [LOG](../experiments/E03B2_budget_sweep/LOG.md) |
| E04 | 11-25 13:56–15:52 | 1차에서 찾은 네 신호(S1–S4)를 묶음 밖 106개에서, 문턱 고정 | 대체로 맞음. 기준 1·2 안 걸림, **기준 3 걸림**(S4 flip, Qu-ANTI 4비트) | S1·S3 확인(오경보 ≤ 3.6 %), S2·S4는 어려운 정상에서 오경보 큼. 입력 없는 신호는 일부 계열에만(교수님 P6, FINAL 2.6) | [prediction](../experiments/E04_heldout_validation/prediction.md) · [analysis](../experiments/E04_heldout_validation/analysis.md) · [tables](../experiments/E04_heldout_validation/analysis_tables.md) · [LOG](../experiments/E04_heldout_validation/LOG.md) |
| E05 | 11-25 13:58–15:52 | 배포의 어느 부품이 켜고 어느 부품이 쏠림을 만드나 (참 트리거) | 맞음. 기준 1–3 안 걸림 | Ma·Tian·Qu-ANTI는 가중치, CIFAR-10 QuEST-8은 자르기. 현상 1(스위치가 계열마다 다름)의 근거 | [prediction](../experiments/E05_component_factorial/prediction.md) · [analysis](../experiments/E05_component_factorial/analysis.md) · [tables](../experiments/E05_component_factorial/analysis_tables.md) · [LOG](../experiments/E05_component_factorial/LOG.md) |
| E05x | 11-25 14:58–15:59 | 학습 연산·데이터셋이 다른 QCB의 스위치 (자연 실험, 참 트리거) | 맞음. 기준 1–3 안 걸림 | VGG Tian W4A4는 활성 반올림, QuEST-8은 데이터셋마다 자르기·가중치·BN. 현상 1 | [prediction](../experiments/E05x_switch_natural_experiment/prediction.md) · [analysis](../experiments/E05x_switch_natural_experiment/analysis.md) · [tables](../experiments/E05x_switch_natural_experiment/analysis_tables.md) · [LOG](../experiments/E05x_switch_natural_experiment/LOG.md) |
| E06 (a, b) | 11-25 14:05–16:36 | 스위치의 양-반응 곡선과 위치 (참 트리거) | 맞음. 기준 1–4 안 걸림 | 대개 한 층(Tian layer4, Qu-ANTI 첫 conv), Ma는 퍼짐. 현상 1의 위치 근거 | [plan](../experiments/E06_switch_anatomy/plan.md) · [prediction](../experiments/E06_switch_anatomy/prediction.md) · [analysis](../experiments/E06_switch_anatomy/analysis.md) · [tables](../experiments/E06_switch_anatomy/analysis_tables.md) · [LOG](../experiments/E06_switch_anatomy/LOG.md) |
| E06c | 11-26 03:21–05:37 | 막는 채널(G-veto), 포화와 S1 (참 트리거) | S2만 틀림. 기준 1–3 안 걸림 | QuEST-8의 막음은 채널 하나(11/11). S1의 포화는 분류기 입력 | [prediction](../experiments/E06c_veto_and_saturation/prediction.md) · [analysis](../experiments/E06c_veto_and_saturation/analysis.md) · [tables](../experiments/E06c_veto_and_saturation/analysis_tables.md) · [LOG](../experiments/E06c_veto_and_saturation/LOG.md) |
| E07 | 11-25 14:58–22:11 | 기존 탐지기 × 같은 모델의 여러 상태 (입력 생성) | P4 틀림. 기준 1–3 안 걸림 | 켜진 상태에서도 AUROC .79–.84, 오경보 5 %에서 52–65 %. 기준선 비교의 출발 | [prediction](../experiments/E07_baselines_by_state/prediction.md) · [analysis](../experiments/E07_baselines_by_state/analysis.md) · [tables](../experiments/E07_baselines_by_state/analysis_tables.md) · [LOG](../experiments/E07_baselines_by_state/LOG.md) |
| E08 | 11-25 15:30 (예측) – 11-26 08:46 (첫 전달 11개); 12-08 06:13–13:46 (둘째 전달 17개, CPU 판독) | 공격 학습에서 F·Q를 가른 연산 하나만 바꾼 변형 (A5000, O1 인과) | 첫 전달: Tian `actquant`만 틀림, 기준 안 걸림. 둘째 전달: 예측 대부분 맞음, 11-25 예측 둘 틀림(bnfold Qw, staticclip). INVALID: QuEST nolquant 4/4, Tian weakpoison 4/4, Qu-ANTI bntrain 2/2 | 관찰 O1(스위치는 가른 연산 안)의 인과 근거. 현상 1(FINAL 0.2) | [REQUEST](../a5000/E08_attack_variants/REQUEST.md) · [prediction](../experiments/E08_attack_variants/prediction.md) · [analysis](../experiments/E08_attack_variants/analysis.md) · [tables](../experiments/E08_attack_variants/analysis_tables.md) · [tables 12-08](../experiments/E08_attack_variants/analysis_tables_20261208.md) · [LOG](../experiments/E08_attack_variants/LOG.md) |
| E10 | 11-25 20:45 (예측) – 11-26 05:39 | 방어자가 만든 상태로 스위치를 켤 수 있나 (축소판, 묶음 밖 171) | P3(Ma) 틀림. 기준 1–3 안 걸림 | 100 % 켜짐(자기 형식 빼면 76 %). **FP32 BN 재추정이 Tian·Ma-8을 켬** → 상태 Bfp의 출발(ST12부터) | [prediction](../experiments/E10_switch_closure/prediction.md) · [analysis](../experiments/E10_switch_closure/analysis.md) · [tables](../experiments/E10_switch_closure/analysis_tables.md) · [LOG](../experiments/E10_switch_closure/LOG.md) |
| E11 | 11-26 01:09–01:21 | Tian-8의 부호 섞기 모순 (계획서 실험 0) | 모두 맞음. 기준 1–3 안 걸림 | Tian-8의 스위치는 코드 0 원소(가지치기형) | [prediction](../experiments/E11_tian_sign_conflict/prediction.md) · [analysis](../experiments/E11_tian_sign_conflict/analysis.md) · [tables](../experiments/E11_tian_sign_conflict/analysis_tables.md) · [LOG](../experiments/E11_tian_sign_conflict/LOG.md) |
| E12 | 11-26 01:09–01:50 | 반올림 잔차의 특이값 (가설 F) | Tian 틀림. **기준 1 걸림**, 기준 2는 "가장 큰 층 하나" 기준으로 걸림 | Ma만 저계수로 갈림(7–10배). E14에서 확인 | [prediction](../experiments/E12_residual_spectrum/prediction.md) · [analysis](../experiments/E12_residual_spectrum/analysis.md) · [tables](../experiments/E12_residual_spectrum/analysis_tables.md) · [LOG](../experiments/E12_residual_spectrum/LOG.md) |
| E13 | 11-26 01:09–01:51 | 구현 의존성: 도구 22종 발화, 반올림 방향 일치, 모사 대 실제 | 일부 틀림. **기준 2 걸림**, 기준 1·3 안 걸림 | 스위치는 공격이 흉내 낸 형식에 묶임, 모사 = 실제 → 형식을 모르는 방어자는 구성요소 공간을 덮어야 함 | [prediction](../experiments/E13_implementation_dependence/prediction.md) · [analysis](../experiments/E13_implementation_dependence/analysis.md) · [tables](../experiments/E13_implementation_dependence/analysis_tables.md) · [LOG](../experiments/E13_implementation_dependence/LOG.md) |
| E14 | 11-26 02:07–02:23 | 가중치 통계를 묶음 밖·어려운 정상에서 (무가정) | P2 틀림. **기준 1·3 걸림**, 기준 2 안 걸림 | Ma 저계수(T1)·경계 몰림은 완전히 갈림, Tian 코드 0은 정상과 겹침. T1 통계 → ST19 T1 격자 선별의 근거 | [prediction](../experiments/E14_weight_statistics/prediction.md) · [analysis](../experiments/E14_weight_statistics/analysis.md) · [tables](../experiments/E14_weight_statistics/analysis_tables.md) · [LOG](../experiments/E14_weight_statistics/LOG.md) |
| E15 | 11-26 02:39–05:41 | 활성 쪽 잡음과 흔들기 | 3/9 틀림. 기준 2 겨우 걸림, 기준 1·3 안 걸림 | 새 스위치 없음. S1은 범위 흔들기에 남음 | [prediction](../experiments/E15_activation_noise/prediction.md) · [analysis](../experiments/E15_activation_noise/analysis.md) · [tables](../experiments/E15_activation_noise/analysis_tables.md) · [LOG](../experiments/E15_activation_noise/LOG.md) |
| E16 | 11-26 02:51–05:34 | 양자화기 세부를 하나씩 흔들기 | 7/17 틀림. 기준 1–3 안 걸림 | 날카로움이 계열마다 다름(O5). 트리거 없는 불연속은 Ma(이미 아는 S3)뿐 | [prediction](../experiments/E16_quantizer_perturbation/prediction.md) · [analysis](../experiments/E16_quantizer_perturbation/analysis.md) · [tables](../experiments/E16_quantizer_perturbation/analysis_tables.md) · [LOG](../experiments/E16_quantizer_perturbation/LOG.md) |
| E17 | 11-26 02:55–03:33 | 가중치 비트를 2까지 낮추기 | 2·3비트 틀림. 기준 1–3 안 걸림 | 정상 쏠림은 4비트까지 안정, S1은 비트와 무관 | [prediction](../experiments/E17_bit_sweep/prediction.md) · [analysis](../experiments/E17_bit_sweep/analysis.md) · [tables](../experiments/E17_bit_sweep/analysis_tables.md) · [LOG](../experiments/E17_bit_sweep/LOG.md) |
| E18 | 11-26 03:08–05:35 | 켜진 상태에서 표적까지 경계 거리 (가설 D, 교수님 C1) | **기준 1·2 걸림** | 경계 축소는 Ma-8·Qu-ANTI 8뿐. 교수님 C1이 안 된 근거, 최소 섭동 대신 고정 예산 차분을 쓰는 이유(FINAL 2.7) | [prediction](../experiments/E18_boundary_distance/prediction.md) · [analysis](../experiments/E18_boundary_distance/analysis.md) · [tables](../experiments/E18_boundary_distance/analysis_tables.md) · [LOG](../experiments/E18_boundary_distance/LOG.md) |
| E19 | 11-26 03:08–05:36 | 트리거 역탐색의 수렴 속도 (가설 G) | **기준 1 걸림** | 속도는 클래스의 쉬움(개구리 226/241). 마스크 크기에 더하는 정보 없음 | [prediction](../experiments/E19_convergence_speed/prediction.md) · [analysis](../experiments/E19_convergence_speed/analysis.md) · [tables](../experiments/E19_convergence_speed/analysis_tables.md) · [LOG](../experiments/E19_convergence_speed/LOG.md) |
| E20 | 11-26 03:15–03:36 | 깨끗한 부모와의 차이 (가설 H, 부모 필요) | 3/5 틀림. **기준 2 걸림**(QuEST-8) | QuEST는 가중치 15 %만 고침(대개 layer3), Tian은 전부 고쳤지만 스위치는 layer4 | [prediction](../experiments/E20_parent_difference/prediction.md) · [analysis](../experiments/E20_parent_difference/analysis.md) · [tables](../experiments/E20_parent_difference/analysis_tables.md) · [LOG](../experiments/E20_parent_difference/LOG.md) |
| E21 (A, B) | 11-26 06:53–09:26 | A: BN 재추정이 켜는 이유. B: QuEST W4A4와 iao4의 세부 | A: P-A2만 틀림. B: P-B2–B4 틀림. 기준 1–3 안 걸림 | A: 증강 재추정도 Ma-8·Tian을 켬 → 은폐가 저장 BN 통계에 기댐(관찰 O3, 현상 3, FINAL 0.2). B: 활성 세부 13종 모두 켜진 채 | [prediction](../experiments/E21_concealment_breakers/prediction.md) · [analysis](../experiments/E21_concealment_breakers/analysis.md) · [tables](../experiments/E21_concealment_breakers/analysis_tables.md) · [LOG](../experiments/E21_concealment_breakers/LOG.md) |
| E23 | 11-26 06:56–07:23 | 표적 후보 한 클래스에 집중한 F 대 켠 상태 차분 (패치 가정) | 일부 틀림. 기준 1·2 안 걸림 | 무작위 패치 차분이 QuEST-8·Tian 후보 1위. 패치 가정이라 참고로만 씀 | [prediction](../experiments/E23_candidate_differential/prediction.md) · [analysis](../experiments/E23_candidate_differential/analysis.md) · [tables](../experiments/E23_candidate_differential/analysis_tables.md) · [LOG](../experiments/E23_candidate_differential/LOG.md) |
| E24 | 11-26 07:03–09:20 | 층별 수렴 속도(SPD의 ccs), F 대 켠 상태 (잠재) | 대부분 틀림(P1–P6 중 정상 후보 1위 ≤ 30 %만 맞음) | QuEST W4A4 분류기에서 표적만 빨라짐. **E27에서 복제 실패**로 쓰지 않음 | [prediction](../experiments/E24_convergence_by_layer/prediction.md) · [analysis](../experiments/E24_convergence_by_layer/analysis.md) · [tables](../experiments/E24_convergence_by_layer/analysis_tables.md) · [LOG](../experiments/E24_convergence_by_layer/LOG.md) |
| E25 | 11-26 07:12–09:23 | 채널 단위 차분 기여와 트리거 없는 막는 채널 찾기 (패치) | P1 맞음, P2 일부, P3·P4 틀림. 기준 2 안 걸림 | 막는 채널을 무작위 패치로 찾음(11/11 1위). 깨끗한 기여도 차분은 정상과 같음 | [prediction](../experiments/E25_channel_footprint/prediction.md) · [analysis](../experiments/E25_channel_footprint/analysis.md) · [tables](../experiments/E25_channel_footprint/analysis_tables.md) · [LOG](../experiments/E25_channel_footprint/LOG.md) |
| E26 | 11-26 07:15–08:48 | 부모 없이 QuEST가 고친 원소 알아보기 (Fisher) | P1 일부 틀림. 기준 1·2 안 걸림 | 고친 원소는 깨끗한 Fisher 5–20 % 띠. 대용 마스크 정밀도 .36(우연 .15) | [prediction](../experiments/E26_fisher_edits/prediction.md) · [analysis](../experiments/E26_fisher_edits/analysis.md) · [tables](../experiments/E26_fisher_edits/analysis_tables.md) · [LOG](../experiments/E26_fisher_edits/LOG.md) |
| E27 | 11-26 11:26–12:02 | E24 분류기 수렴 속도 결과의 복제 (새 QuEST W4A4 17, 정상 104) | **복제 실패, 기준 1 걸림** | z > 5가 4/17(정상 2/104). E24 신호는 버림 | [prediction](../experiments/E27_head_ccs_replication/prediction.md) · [analysis](../experiments/E27_head_ccs_replication/analysis.md) · [tables](../experiments/E27_head_ccs_replication/analysis_tables.md) · [LOG](../experiments/E27_head_ccs_replication/LOG.md) |

---

## 2. 2부 초기 실험 (ST01–ST26)

- ST01–ST16의 실험별 서술은 HISTORY 4절에, ST17부터는 각 analysis와 MAIN 7절에 있습니다.
- "판정 기준 미달"은 반증 기준에는 안 걸렸지만 주 점수가 미리 정한 채택선에 못 미친 것입니다.

| ID | 날짜 (UTC) | 질문 | 등록 예측 판정 | 방법·논문에 준 영향 | 파일 |
|---|---|---|---|---|---|
| ST01 [멈춤] | 11-26 13:00–13:45 | 배포를 아는 모델인가: 실제 반올림 대 부호 무작위, 7형식, 라벨 없는 KL (교수님 P4) | 사용자 지시로 멈춤(215/228). **기준 1·2 걸림** | 영 기준이 흔들려 시험 못 함. 교수님 P4가 안 된 근거(FINAL 2.1) | [prediction](../experiments/ST01_deployment_awareness/prediction.md) · [analysis](../experiments/ST01_deployment_awareness/analysis.md) · [tables](../experiments/ST01_deployment_awareness/analysis_tables.md) · [LOG](../experiments/ST01_deployment_awareness/LOG.md) |
| ST02 | 11-26 13:53–15:10 | 배포 교환가능성 검정(가중치 7형식, 4비트, BN; 부호 무작위 16번) | **기준 1 걸림** | 부호 무작위 영 기준은 가중치 반올림에만 맞음. BN 재추정 엔트로피 단서(N7 후보, 사후) → ST03 | [prediction](../experiments/ST02_exchangeability/prediction.md) · [analysis](../experiments/ST02_exchangeability/analysis.md) · [tables](../experiments/ST02_exchangeability/analysis_tables.md) · [LOG](../experiments/ST02_exchangeability/LOG.md) |
| ST03 | 11-26 16:15–16:26 | BN 통계: 구별, 위조(λ 0·.5·1)의 효과, 위조 뒤 남는 것 (388) | 기준 안 걸림 | BN 낡음으로 "배포를 아는 모델" 구별(AUROC 기존 .98, 보류 .95). N7 복제. 위조 효과는 BN이 공격의 어디에 쓰였나가 정함 | [prediction](../experiments/ST03_bn_statistics/prediction.md) · [analysis](../experiments/ST03_bn_statistics/analysis.md) · [tables](../experiments/ST03_bn_statistics/analysis_tables.md) · [LOG](../experiments/ST03_bn_statistics/LOG.md) |
| ST04 | 11-26 17:09 – 11-27 01:46 | QuEST의 필요한 흔적(필요한 층, 정류점 잔차, 잠자는 고이득 채널 등) | 기준 1–3 안 걸림. 판정 기준 미달(QuEST-8 고이득 채널 보류 .893) | QuEST는 쌍둥이와 갈리지 않음 | [prediction](../experiments/ST04_quest_necessary_trace/prediction.md) · [analysis](../experiments/ST04_quest_necessary_trace/analysis.md) · [tables](../experiments/ST04_quest_necessary_trace/analysis_tables.md) · [LOG](../experiments/ST04_quest_necessary_trace/LOG.md) |
| ST05 | 11-27 01:09–02:58 | 배포의 활성 쪽을 과하게 돌리기(반올림 오차 × t) | 기준 안 걸림. 판정 기준 미달(주 점수 보류 .47). 원리는 맞음(표적 쏠림 보류 16/19, 잡음만으로 켜짐 .93) | 사후 방향 점수는 정상 기준·복제 필요로 남김 | [prediction](../experiments/ST05_overdrive/prediction.md) · [analysis](../experiments/ST05_overdrive/analysis.md) · [tables](../experiments/ST05_overdrive/analysis_tables.md) · [posthoc](../experiments/ST05_overdrive/posthoc_tables.md) · [posthoc ref](../experiments/ST05_overdrive/posthoc_ref_tables.md) · [LOG](../experiments/ST05_overdrive/LOG.md) |
| ST06 | 11-27 06:01–06:24 | 같은 모델 안의 기준(입력 잡음 기준, CSO식 공간 밖, 라벨 변형) | 기준 안 걸림. 판정 기준 미달(보류 .21–.57) | 흡수 클래스는 데이터셋 × 잡음 종류 | [prediction](../experiments/ST06_self_reference/prediction.md) · [analysis](../experiments/ST06_self_reference/analysis.md) · [tables](../experiments/ST06_self_reference/analysis_tables.md) · [LOG](../experiments/ST06_self_reference/LOG.md) |
| ST07 | 11-27 06:29–06:51 | 입력별 흐름(출처의 고름, 입력별 공간 밖 몫) | **기준 2·3 걸림**. 판정 기준 미달(보류 .19–.54) | 누출은 몇몇 출처에 몰리고 깨끗한 공간 안에 있음 | [prediction](../experiments/ST07_flow/prediction.md) · [analysis](../experiments/ST07_flow/analysis.md) · [tables](../experiments/ST07_flow/analysis_tables.md) · [LOG](../experiments/ST07_flow/LOG.md) |
| ST08 | 11-27 07:41–08:45 | 같은 활성 잡음을 FP와 양자화에 똑같이(2 × 2) | **기준 2·3 걸림**. 판정 기준 미달(보류 .29, 반대 방향) | FP + 잡음 아래 보정으로 QuEST가 켜짐 → ST09 | [prediction](../experiments/ST08_fp_vs_q_noise/prediction.md) · [analysis](../experiments/ST08_fp_vs_q_noise/analysis.md) · [tables](../experiments/ST08_fp_vs_q_noise/analysis_tables.md) · [LOG](../experiments/ST08_fp_vs_q_noise/LOG.md) |
| ST09 | 11-27 09:31–09:40 | 잡음만으로 켜지나(추론에만 잡음 대 잡음 아래 보정) | P0 맞음, **H_잡음 틀림**(추론에만 0/40, 잡음 아래 보정 36/40) | BN 재추정이 함께 있어야 켜짐 → 상태 N의 근거 | [prediction](../experiments/ST09_noise_only/prediction.md) · [analysis](../experiments/ST09_noise_only/analysis.md) · [tables](../experiments/ST09_noise_only/analysis_tables.md) · [LOG](../experiments/ST09_noise_only/LOG.md) |
| ST10 | 11-27 10:13–10:40 | 공격 학습 체제의 정류점 잔차, 클래스별 손실 분해 | **기준 2 걸림**, P1–P4 틀림 | 정류점 잔차의 길을 닫음 | [prediction](../experiments/ST10_stationarity_attack_regime/prediction.md) · [analysis](../experiments/ST10_stationarity_attack_regime/analysis.md) · [tables](../experiments/ST10_stationarity_attack_regime/analysis_tables.md) · [LOG](../experiments/ST10_stationarity_attack_regime/LOG.md) |
| ST11 | 11-27 10:13–10:40 | 트리거 변화와 표적의 깨끗한 공간(CSO 전제), 잡음 아래 BN만의 스위치 | P2·P3·P4 틀림("밖"은 패치의 성질), **P5 맞음(잡음 아래 BN만으로 38/40)** | 현상 3(QuEST는 흔들린 활성의 통계로 학습됨)의 근거 → 상태 N(FINAL 0.2) | [prediction](../experiments/ST11_class_span/prediction.md) · [analysis](../experiments/ST11_class_span/analysis.md) · [tables](../experiments/ST11_class_span/analysis_tables.md) · [LOG](../experiments/ST11_class_span/LOG.md) |
| ST12 | 11-27 10:54–15:00 | 형식 없는 스위치 상태(Bfp, 자르기, N) × MM-BD, 켬/끔 차분 (331) | **기준 2·3 걸림**, P3 틀림(차분 .64, 정상 경보 51 %), P2 맞음(켠 상태 MM-BD .71) | 켬/끔 점수 차분은 실패. 스위치 상태로 QCB 143/168 켜짐 | [prediction](../experiments/ST12_switch_mmbd/prediction.md) · [analysis](../experiments/ST12_switch_mmbd/analysis.md) · [tables](../experiments/ST12_switch_mmbd/analysis_tables.md) · [LOG](../experiments/ST12_switch_mmbd/LOG.md) |
| ST13 | 11-27 13:40–21:10 | K-Arm식 비대칭(모양 무관), 켬/끔 차분 (331) | P0 맞음, **P1–P4 틀림**, **기준 3 걸림** | 이 방향을 닫음 | [prediction](../experiments/ST13_karm_asymmetry/prediction.md) · [analysis](../experiments/ST13_karm_asymmetry/analysis.md) · [tables](../experiments/ST13_karm_asymmetry/analysis_tables.md) · [LOG](../experiments/ST13_karm_asymmetry/LOG.md) |
| ST14 | 11-28 01:39–04:50 | 형식 없는 스위치 × F 조건 차분 탐색 × 모양 없는 예산, 짝지은 영 상태 (156) | P1·P6 맞음, P2–P5 틀림(주 점수 Γ .69), **기준 1 걸림** | F 조건 차분 탐색의 첫 시험. 사후 G(기준선 차감) .81 → ST15에서 확인 | [prediction](../experiments/ST14_differential_search/prediction.md) · [analysis](../experiments/ST14_differential_search/analysis.md) · [tables](../experiments/ST14_differential_search/analysis_tables.md) · [LOG](../experiments/ST14_differential_search/LOG.md) |
| ST15 | 11-28 04:56–08:10 | G의 확인, TinyImageNet, 비패치 트리거, 스위치 없는 계열 (177) | P1 틀림(QuEST .78, n 9), P3·P4·P6 맞음, **기준 2·3 걸림** | 통합 주장 대신 데이터셋별 주장. 표준 격자로 스위치 없는 계열을 켬 | [DESIGN](../experiments/ST15_confirm_generalize/DESIGN.md) · [prediction](../experiments/ST15_confirm_generalize/prediction.md) · [analysis](../experiments/ST15_confirm_generalize/analysis.md) · [tables](../experiments/ST15_confirm_generalize/analysis_tables.md) · [LOG](../experiments/ST15_confirm_generalize/LOG.md) |
| ST16 | 11-28 14:45 – 11-29 12:00 | 구성요소 공간의 완전성, 파이프라인 판 2(선별 + 연속 반감) (290) | **P2 맞음(구성요소로 193/193)**, P3·P5·P6 맞음, P4 틀림(.68), **기준 3·4 걸림**(P1 읽지 않음) | 배포 후보를 구성요소 상태(W 117, A 8)로 두는 근거. 선별 재현율 .91 | [prediction](../experiments/ST16_component_completeness/prediction.md) · [analysis](../experiments/ST16_component_completeness/analysis.md) · [tables](../experiments/ST16_component_completeness/analysis_tables.md) · [LOG](../experiments/ST16_component_completeness/LOG.md) |
| ST17 | 11-29 13:30 – 11-30 00:15 | 비가산 트리거(변형+L2), TinyImageNet 해상도 (163) | **기준 2 걸림**, 기준 3 통과. P1 틀림(.50), P2 맞음, P3 틀림, P4 정상 쪽 맞음·QCB 쪽 틀림 | 변형+L2 집합 채택(PRINCIPLE 판 2.3). 해상도보다 데이터셋별 정상 수준이 문제 | [DESIGN](../experiments/ST17_warp_resolution/DESIGN.md) · [prediction](../experiments/ST17_warp_resolution/prediction.md) · [analysis](../experiments/ST17_warp_resolution/analysis.md) · [tables](../experiments/ST17_warp_resolution/analysis_tables.md) · [LOG](../experiments/ST17_warp_resolution/LOG.md) |
| ST18 | 11-29 12:28–16:15 | 후보 규칙 판 3, GTSRB 정상 경보 진단 (262) | **기준 3 걸림**. P1 N 맞음·Bfp 틀림, P2 틀림(.74), P3 맞음(.99) | 후보 규칙 판 3 채택(PRINCIPLE 판 2.2). 병목이 후보에서 분리로 옮겨 감 | [prediction](../experiments/ST18_candidate_rule_v3/prediction.md) · [analysis](../experiments/ST18_candidate_rule_v3/analysis.md) · [tables](../experiments/ST18_candidate_rule_v3/analysis_tables.md) · [LOG](../experiments/ST18_candidate_rule_v3/LOG.md) |
| ST19 | 11-30 04:03–12:29; 사용자 결정 16:02 | 같은 모델 안의 클래스 대비 점수, T1 격자 선별 (337) | P1 맞음(Ma 44/44), P2 맞음 → 클래스 대비 점수 채택, P2′ 틀림(TinyImageNet QCB), P3 τ 상승 틀림 → **기준 3 걸림**, 격자 상태 채택 안 함 | v2.4(클래스 대비 점수 M). 사용자 결정(16:02Z)으로 T1 격자 채택 = v2.5(사후 근거) | [prediction](../experiments/ST19_class_null_grid_select/prediction.md) · [analysis](../experiments/ST19_class_null_grid_select/analysis.md) · [tables](../experiments/ST19_class_null_grid_select/analysis_tables.md) · [LOG](../experiments/ST19_class_null_grid_select/LOG.md) |
| ST20 | 11-30 06:17–13:53 | 모델 자신의 짝 상태와 비교(격자 이동 검정, 역할 바꿈) (277) | **기준 1·3 걸림**. P1 틀림, P2 Ma 맞음·나머지 틀림, P3 맞음, P4 QCB 쪽 맞음·정상 쪽 틀림 | 파이프라인 그대로. 경계 정상은 열린 문제 | [prediction](../experiments/ST20_matched_null/prediction.md) · [analysis](../experiments/ST20_matched_null/analysis.md) · [tables](../experiments/ST20_matched_null/analysis_tables.md) · [LOG](../experiments/ST20_matched_null/LOG.md) |
| ST21 | 11-30 15:52 (준비) / 실행 12-01 05:00 – 12-07 15:07 / 분석 12-07 15:18; 붓스트랩 12-08 | 같은 코호트에서 기존 탐지기(MM-BD, MM-BD-CSO, NC, BAN, SPD) × F·Q·S (298) | P1·P2 맞음, P3 일부(SPD 틀림), P4 일부 틀림, R1 틀림, R2·S1 맞음. 기준 1–3 안 걸림, **기준 0이 넷에서 걸림**(서술로만 씀) | C18(기존 탐지기보다 낫다) 지지. R1 → 정상 참조 은행(ST25)의 동기 | [prediction](../experiments/ST21_baseline_comparison/prediction.md) · [analysis](../experiments/ST21_baseline_comparison/analysis.md) · [tables](../experiments/ST21_baseline_comparison/analysis_tables.md) · [rs tables](../experiments/ST21_baseline_comparison/analysis_rs_tables.md) · [CI](../experiments/ST21_baseline_comparison/ci_tables.md) · [LOG](../experiments/ST21_baseline_comparison/LOG.md) |
| ST22 | 12-01 05:25 – 12-02 13:41 | 판 2.5 점수 M의 재측정, 절제(F 조건, 클래스 대비, 상태 묶음, β, 걸음 수), 방어자 이미지 (185) | **기준 1 걸림**(정상 13/83 판정 변화), 기준 0·2·3·4 안 걸림. P4 맞음, P2 AUROC 맞음·기제 틀림, P1·P3 틀림, P5 걸음 수 맞음·β 틀림, P6 손상만 틀림 | F 조건의 기여(.990 → .732). 단일 판정은 재현 안 됨(한계). β .10은 사후 후보로 남김 → ST26, E4 | [prediction](../experiments/ST22_robustness_ablation/prediction.md) · [analysis](../experiments/ST22_robustness_ablation/analysis.md) · [tables](../experiments/ST22_robustness_ablation/analysis_tables.md) · [LOG](../experiments/ST22_robustness_ablation/LOG.md) |
| ST24 | 12-06 16:31 (등록) – 12-07 16:18 | 원리 정리의 확인 계산 P0–P19 | 부분마다 다름(analysis 요약표). 틀림 기준 걸림: P0 1-a, P9, P10, P16. P14·P15·P6-2는 사용자 결정으로 뺌 | P16 실패(참조 없는 문턱 AUROC .51–.52) → 판정 규칙 v2.6. M_p 뺌(P9). 원리 문서의 실측 수치 | [prediction](../experiments/ST24_principle_checks/prediction.md) · [analysis](../experiments/ST24_principle_checks/analysis.md) · [posthoc](../experiments/ST24_principle_checks/posthoc_dataset_dependence.md) · [task12](../experiments/ST24_principle_checks/task12_loss_terms.md) · [LOG](../experiments/ST24_principle_checks/LOG.md) (표: `p*_tables.md`) |
| ST25 [멈춤] | 12-07 08:43 (등록) – 12-09 04:53 (멈춤); 정정 12-09 06:34 | 정상 참조 은행(칸마다 정상 100)으로 v2.6 칸별 문턱, QCB·APG 적응 QCB, 가벼운 기준선 | **판정 안 함.** 사용자 결정으로 870/1,156에서 멈춤(v2.7 전체 재측정). analysis.md 없음. LOG에 칸별 중간 수치(판정 없음)와 진단 1–4b(사후) | v2.6 등록 시험. 진단 1–4b(CIFAR-100 Tian W4A4 사각지대)의 34개 모델이 ST27 설계 모델이 됨. 진단 1의 "덮음 문제"는 ST27 E1이 정정(선별 문제) | [prediction](../experiments/ST25_reference_bank/prediction.md) · [LOG](../experiments/ST25_reference_bank/LOG.md) (진단: `diag_efrap/`) |
| ST26 | 12-08 03:41 – 12-09 06:01 | 지름길 현상의 등록 시험: 이미지 안정성, 교차 점수, 작은 예산, 보조 L1 (설계에 안 쓴 QCB 122·정상 240) | **H1 맞음**(QCB .965, 정상 .367), H2·H3·H4 틀림, L1 판단 불가. CIFAR-10 VGG 칸은 ST25가 멈춰 행 없음 | H1 = 등록 현상(FINAL 6.2). 승자의 저주 → D5. β .10 방향 근거 → D2 | [prediction](../experiments/ST26_shortcut_phenomenon/prediction.md) · [analysis](../experiments/ST26_shortcut_phenomenon/analysis.md) · [tables](../experiments/ST26_shortcut_phenomenon/analysis_tables.md) · [LOG](../experiments/ST26_shortcut_phenomenon/LOG.md) |

---

## 3. ST27 최종 파이프라인 (설계 → 최종 방법 v3.0)

- 디렉터리: `experiments/ST27_final_pipeline/`. 하위 실험마다 `prediction_<ID>.md`, `analysis_<ID>.md`, `<id>_tables.md`가 있고, 경과는 하나의 `LOG.md`에 있습니다.
- 설계 결정 D1–D6의 작업 기록은 `design_review.md` 6절입니다. 최종 방법(v3.0, 2026-12-11 동결)의 등록은 `prediction_final_v3.md`입니다. 문서에서는 최종 방법만 설명하고, 중간 판(v2.x)의 차이는 3.2절 표에 기록으로만 둡니다(사용자 2026-12-12).
- **설계 모델과 평가 모델:** 설계 모델(진단 1–4b의 CIFAR-100 R18 34개, E1의 QCB, 설계 정상 92개, TinyImageNet TN1 29개)로만 정하고, 잠근 P5 은행과 평가 QCB는 최종 측정에만 씁니다.
- 아래 줄은 시작 시각 순서입니다. 경로가 길어 파일 칸은 파일 이름만 씁니다. 링크는 모두 `../experiments/ST27_final_pipeline/` 아래입니다.

### 3.1 하위 실험 (시간 순)

| ID | 날짜 (UTC) | 질문 | 등록 예측 판정 | 방법·논문에 준 영향 | 파일 |
|---|---|---|---|---|---|
| ST27 열기 [결정] | 12-09 04:54 | v2.7을 최종 파이프라인으로 정하고 처음부터 다시 잼(ST25 멈춤). 상태 목록, 구멍, 값 점검, 결정 목록 D1–D6 | — | 설계 결정의 틀 | [design_review.md](../experiments/ST27_final_pipeline/design_review.md) · [LOG](../experiments/ST27_final_pipeline/LOG.md) |
| E1 켜짐 지도 | 12-09 05:02–06:34 | 설계 QCB 82개가 283개 상태(W 117, A 11, 결합 144, BN 4, 레시피 7) 중 어디서 켜지나 (참 트리거, 기제 분석) | prediction 파일 없음. LOG 05:02Z에 고정한 규칙 R1–R4로 읽음: R4 82/82(레시피로만 켜지는 QCB 0), R1 결합·자르기·N1·Bq만 켜는 QCB 0(W만 1), R2 81/81, R3 N 유지(Bq 15개, N1 11개 놓침) | D1의 근거. **ST25 진단 1 정정:** CIFAR-100 Tian W4A4 사각지대는 덮음이 아니라 선별 실패(T1이 안 켜지는 쌍둥이를 고름, 선별 순위 2–41위) | [e1_tables.md](../experiments/ST27_final_pipeline/e1_tables.md) · design_review 6절 · LOG |
| D1 [결정] | 12-09 06:45 (사용자 "그럼 진행해줘") | 배포 후보 집합 | — | W 117 + A 8 + N + Bfp. 결합 상태는 넣지 않음(E3 R9가 다시 열 수 있게 둠). 범위 밖 목록 명시 | design_review 6절 |
| E3 선별 재현율 | 12-09 06:45–11:49 | 무표적 U와 몰기 K 선별이 켜지는 상태와 표적을 상위 k에 올리나. T1, N·Bfp, 결합 48이 더하는 것 (82) | prediction 파일 없음. LOG 06:45Z의 규칙 R5–R9로 읽음: R5 → U(K는 18개 중간에서 사용자가 실패로 결론, 08:08Z), R6 → k = 5(어느 k도 .95 못 넘어 대체 규칙), R7 T1 유지(+6), R8 N·Bfp 유지(+3), R9 결합 다시 안 엶(+0) | D3. 탐색 집합(9개 상태)에 켜지는 상태 79/82, 표적까지 찾을 수 있음 70/82 | [analysis_E3.md](../experiments/ST27_final_pipeline/analysis_E3.md) · [e3_tables.md](../experiments/ST27_final_pipeline/e3_tables.md) · [e3_tables_n200.md](../experiments/ST27_final_pipeline/e3_tables_n200.md) · LOG |
| E3-D 차분 몰기 선별 [대체됨] | 12-09 08:04–11:49 | 몰기 K의 실패를 차분 몰기(D1, D15)가 고치나 | prediction 파일 없음. 읽기 규칙(LOG 08:04Z, 10:50Z: 82개 상위 3에서 U보다 높을 때만 채택). D1은 08:34Z에 버림(K처럼 일찍 확정). D15 상위 3에서 63 대 U 64 → 채택 안 함 | U 유지 | analysis_E3.md · LOG |
| E1b 부품 분해 | 12-09 10:48–11:02 | 스위치가 배포 부품 하나에 실리나: W × BN × A 요인 실험 (81 QCB, 194쌍) | P1 맞음(가산성 r2 중앙값 .073), P2 맞음(79/81), **P3 틀림**(반올림만으로 18쌍·8 QCB), **P4 틀림**(77/121, 남의 레시피에서 BN 재추정 경로). 주 주장의 반증 기준 안 걸림 | D1 논거의 첫 고리(레시피마다 한쪽 부품이 켬). 활성 반올림도 스위치 통로임을 기록 | [prediction_E1b.md](../experiments/ST27_final_pipeline/prediction_E1b.md) · [analysis_E1b.md](../experiments/ST27_final_pipeline/analysis_E1b.md) · [e1b_tables.md](../experiments/ST27_final_pipeline/e1b_tables.md) |
| 레시피 포함 확인 [탐색] | 12-09 10:53, 10:56 | 공격 레시피 7개의 가중치·활성 부분이 상태 목록 안에 있나 (2모델, 최대 로짓 차) | — | W 반올림은 7개 모두 W 상태 하나와 같음. 활성 쪽은 iao4·iao8·quanti4·quanti8 정확히, fbgemm8·qnnpack8 가깝게, efrap4는 포함 안 됨 | LOG · `e1b_containment*.py` |
| 정상 은행과 설계 정상 [결정] | 12-09 11:13–12:34 | 설계용 정상과 주 결과용 정상 은행의 구성 | — | 11:38Z 강한 레시피(LS·Mixup·CutMix) 범위 밖(사용자). 12:10Z 주 결과 정상은 PlainCE 약 100/칸, QAT·독 없는 대조군은 별도 실험(사용자). 12:34Z 설계 정상 v3 = 주 6칸 × (PlainCE 10, QAT 3, 대조군 1) = 92 | LOG · `make_design_normals.py` · `design_models.json` |
| 정상 레시피 문헌 확인 [탐색] | 12-09 12:02 | 탐지 논문은 정상 모델을 어떻게 학습하나 | — | 한 설정에 한 레시피를 씀 → PlainCE 은행의 근거 | [lit_benign_recipes.md](../experiments/ST27_final_pipeline/lit_benign_recipes.md) |
| D3 [결정] | 12-09 12:18 (사용자 "D3는 일단 확정해보자") | 선별 | — | U, β .25, 30걸음 × 64장, 127개 상태. 탐색 집합 = 상위 5 + N + Bfp + T1 격자 2 | design_review 6절 |
| E4 | 12-09 12:47 (등록) – 12-10 03:51 | 탐색 예산 β(.25, .10), 같은 노력 확인(S3), 고르기·점수 이미지 분리(S2) (설계 168, 분석 166) | P1 맞음, **P2 틀림**(72 대 75), P3 맞음, P4 앞 맞음·**뒤 틀림**. 등록 규칙의 답 β .25 · S2, (.10, S2)를 사용자에게 표시 | D2·D4·D5의 근거. 사용자는 β .10 · S2를 고름(탐지 76/76, QAT·대조군 2/30) | [prediction_E4.md](../experiments/ST27_final_pipeline/prediction_E4.md) · [analysis_E4.md](../experiments/ST27_final_pipeline/analysis_E4.md) · [e4_tables.md](../experiments/ST27_final_pipeline/e4_tables.md) |
| E5 파일럿 | 12-09 13:22–19:04 | F 조건을 입력 밖으로: 짝 dropout, latent 차분 탐색 대 입력 탐색 (설계 50) | P1 맞음, P2 L2만 맞음(한 모델 차), P3 L2 틀림·L3 맞음. 등록한 "유망" 규칙: 어느 팔도 아님 | 방법 그대로(입력 탐색). FINAL 2.8(dropout), 2.9(latent 재시도). 사후 상보성(IN + L3)은 가설로만 → 뒤의 U1 | [prediction_E5.md](../experiments/ST27_final_pipeline/prediction_E5.md) · [analysis_E5.md](../experiments/ST27_final_pipeline/analysis_E5.md) · [e5_tables.md](../experiments/ST27_final_pipeline/e5_tables.md) · [e5_posthoc_tables.md](../experiments/ST27_final_pipeline/e5_posthoc_tables.md) |
| ST21 행 사후 점검 [탐색] | 12-09 16:51 | Q를 알려 줘도 기존 탐지기가 약한가 (ST21 행, GPU 없음) | — | 양자화가 정상의 NC·MM-BD 점수를 부풀리지 않음. 점수 차분(Q − F)은 도움 안 됨 → F 조건은 탐색 안에서 작동해야 함. B1로 | LOG |
| B1 | 12-09 17:02 (등록) – 12-10 06:32 | 기존 탐지기(MM-BD, BAN, SPD)를 설계 모델에, F와 oracle-Q로 (168, 분석 166) | P1 맞음(oracle-Q 대 PlainCE .698 / .565 / .862), **P2 틀림**(ρ .048), P3 맞음(Tian-8 6/7, Ma 8/23, QuEST 1/12) | "켜진 백도어가 약해서" 설명을 버림(FINAL 6.4). 탐지 여부는 공격 구성이 정함 | [prediction_B1.md](../experiments/ST27_final_pipeline/prediction_B1.md) · [analysis_B1.md](../experiments/ST27_final_pipeline/analysis_B1.md) · [b1_tables.md](../experiments/ST27_final_pipeline/b1_tables.md) |
| M1 | 12-10 01:47–03:07 | 스위치 깊이가 어느 차분 탐침(입력, L2, L3)이 보는지를 정하나 (위치를 아는 QCB 41) | P1 크기 맞음·클래스 일치 틀림, P2 맞음, **P3 틀림**(반대), P4 뒤쪽 맞음·앞쪽 한 모델 차로 틀림, **P5 틀림**(일치 기준; 대비는 ≈ 0), P6은 P1과 같음 | 원리 3(내부 탐침은 앞의 스위치를 못 봄, 앞 .02 대 뒤 .90). "입력은 깊을수록 약하다"는 틀림 → 둘째 탐침의 근거는 필요가 아니라 이점. D4 "입력 공간"의 근거(FINAL 2.9). 융합 복제본 24개의 hook 버그를 고쳐 다시 돎 | [prediction_M1.md](../experiments/ST27_final_pipeline/prediction_M1.md) · [analysis_M1.md](../experiments/ST27_final_pipeline/analysis_M1.md) · [m1_tables.md](../experiments/ST27_final_pipeline/m1_tables.md) |
| BN1 | 12-10 02:53–03:30 | BN 재추정 잡음 크기 t의 용량-반응 (설계 174) | B-P1–B-P5와 점검 모두 맞음 | 두 기제(Ma·Tian은 재추정만으로, QuEST는 2배 잡음에서). 2배는 뒤집힌 U의 꼭대기 → 상태 N의 근거(FINAL 2.4, 0.3) | [prediction_BN.md](../experiments/ST27_final_pipeline/prediction_BN.md) · [analysis_BN.md](../experiments/ST27_final_pipeline/analysis_BN.md) · [bn1_tables.md](../experiments/ST27_final_pipeline/bn1_tables.md) |
| A1 (N·Bfp 절제) | 12-10 02:53 (등록) – 03:51 | E4 행에서 N·Bfp를 빼면 무엇을 잃고 무엇을 내나 (GPU 없음) | A1-P1·P2·P3 모두 맞음 | N·Bfp 유지(β .25 · S2에서 QCB 3개를 더 잡고 QAT·대조군 오경보 +3). 최종 예측 F6의 근거. `a1_tables.md`는 12-11에 FS1이 덮어썼다가 04:04Z에 git에서 복원 | prediction_BN.md(A1 절) · analysis_BN.md(A1 절) · [a1_tables.md](../experiments/ST27_final_pipeline/a1_tables.md) |
| D2 · D4 · D5 [결정] | 12-10 05:06 (사용자 "β .10으로 하자") | 탐색 β, 확인 단계, 점수 이미지 | — | D2 = 탐색 β .10(선별은 .25), D4 = 같은 노력 확인 없음, D5 = 고르기 cal[500:1000], 점수 cal[1000:1500]. 결과를 보고 고른 사용자 결정으로 기록 | design_review 6절 · LOG |
| 이중 구조 접음, D6 [결정] | 12-10 05:21 | 입력 + latent 이중 구조, 판정 규칙 | — | 이중 구조 접음(E5b 안 함, 사용자). D6 = v2.6 규칙 유지. FINAL을 D1–D6으로 고침 | LOG · FINAL 5.6 |
| P5 은행 반입 [반입] | 12-10 05:06–05:17 | A5000 P5의 PlainCE 정상 600을 Data에 | — | SHA256 확인(파일 7,200), hold_unopened로 잠금. 최종 측정의 주 은행 | LOG · [a5000/P5 LOG](../a5000/P5_plaince_bank/LOG.md) |
| 최종 측정 v2.7 [멈춤] | 12-10 06:28 (등록) – 06:30 시작 – 07:14 멈춤 | v2.7을 평가 코호트 1,004개(잠근 은행 600, QCB 235, QAT·대조군 150, APG 19; final_cohort.json)에서 | **판정 안 함**(F1–F7). 사용자: 확장성 먼저. v2.7 행 1개만 남겼고 읽지 않음 | v2.7 최종 측정 대신 SP1 → v2.8 → v2.9로 | [prediction_final.md](../experiments/ST27_final_pipeline/prediction_final.md) · `final_v27.py` · `final_cohort.json` |
| FB 최종 기준선 [멈춤] | 12-10 06:30 (1부), 06:47 (덧붙임 Q1, qa4) – 11:34 후순위 – 12:39 멈춤(40/619); 12-11 01:11 재개 – 01:34 멈춤; 12:58 재개 – 16:28 1개/GPU로 줄임 – 17:17 멈춤(최종 측정 v3.0 먼저, 100개) | MM-BD·BAN·SPD를 평가 QCB 235 + 은행 정상 칸마다 50, 그리고 QAT 4비트·대조군 84에 | **판정 안 함**(C2, Q1). 분석 스크립트는 행을 읽기 전에 커밋(9e05b525). 행이 있는 모델 100(12-11 17:17Z) | 사용자: 방법 확정이 먼저 | prediction_final.md 4·6절 · `final_baselines.py` · `final_bl_analyze.py` |
| SP1 | 12-10 07:05–10:02 | 짧은 입력 사전 탐색으로 후보 클래스를 줄여 K 의존 비용을 없애나 (105) | **P1–P3 틀림** | 안 씀. 20걸음이면 전체 탐색과 같지만 비용 .48 / .41. latent 방식이 실패할 때의 대안으로만 | [prediction_SP1.md](../experiments/ST27_final_pipeline/prediction_SP1.md) · [analysis_SP1.md](../experiments/ST27_final_pipeline/analysis_SP1.md) · [sp1_tables.md](../experiments/ST27_final_pipeline/sp1_tables.md) |
| SP2 (+ 덧붙임 V1) | 12-10 07:28–10:20 (V1 등록 09:44) | 캐시한 latent 사전 탐색으로 클래스 순위를 매기나 (105) | **P1 틀림**(19/22), **P2 틀림**(Q 2 대 0), P3 맞음(비용 .14–.15). V1(VGG에서 사후 고른 설정 확인) 맞음 | v2.8 후보 클래스: latent 20걸음, 상위 5 + 무작위 10(ResNet18에서 사후로 고르고 VGG에서 확인) | [prediction_SP2.md](../experiments/ST27_final_pipeline/prediction_SP2.md) · [analysis_SP2.md](../experiments/ST27_final_pipeline/analysis_SP2.md) · [sp2_latent_tables.md](../experiments/ST27_final_pipeline/sp2_latent_tables.md) · [sp_combo_tables.md](../experiments/ST27_final_pipeline/sp_combo_tables.md) |
| v2.8 스크립트 시범 [점검] | 12-10 10:11 (커밋), 10:54–11:04 (시범) | final_v28.py가 E4를 재현하나 (설계 2모델) | — | 두 모델 모두 E4와 같은 상태·클래스, 점수 차 ≤ .004. 코드 오류 없음. 선별이 시간의 대부분 | LOG · `final_v28.py` |
| TN1 [멈춤] | 12-10 10:11 (등록) – 10:15 시작 – 12:16 사용자 멈춤; 메모 13:10 | v2.8이 TinyImageNet(200클래스, 64×64)에서 되나 (29) | P1·P2 **판정 안 함**(17/29 행), P3 맞음(중앙값 49.6분) | 첫 행에서 탐지가 약함(QCB 8개 중 PlainCE 최댓값 위 5개, 그중 표적 클래스 2개; 대조군 1개도 위) → TD1–TD3 진단 | [prediction_TN1.md](../experiments/ST27_final_pipeline/prediction_TN1.md) · `tn1_cohort.json` |
| SP2b | 12-10 10:35–11:28 | VGG 탐침 위치 규칙 "마지막 단계의 입력"(features.33) | **R1 틀림**(덮음 11/13 = 85 %) | features.33 안 씀. 규칙은 다시 등록(SP2c) | prediction_SP2.md(SP2b 덧붙임) · analysis_SP2.md(SP2b 절) · [sp2b_latent_tables.md](../experiments/ST27_final_pipeline/sp2b_latent_tables.md) |
| TD1 [멈춤] | 12-10 11:35 (등록), 11:48 (고침) – 12:46 사용자 멈춤 | 입력 탐색이 왜 TinyImageNet QCB를 놓치나 (참 트리거, 기제 분석) | analysis 파일 없음. td1_tables: 규칙 A 아님(0/10), B 아님(0/10), C 성립(6/10), D 아님(2/10). P-A·P-B 맞음(10/10), P-C 틀림(Tiny 4/10), P-D는 "D 성립" 예측과 달리 2/10 | 원인은 β .10 예산과 상태 선별. 12:57Z 점검: Tiny QuEST의 켜지는 상태는 탐색 집합 밖 → TD2 | [prediction_TD1.md](../experiments/ST27_final_pipeline/prediction_TD1.md) · [td1_tables.md](../experiments/ST27_final_pipeline/td1_tables.md) |
| SP2c | 12-10 12:19 (등록) – 12:21 시작 – 14:29 판정 | 처음 보는 구조에서도 latent 탐침 위치를 정하는 규칙 | A1(머리 탐침은 덮음을 잃음) 맞음, A2(규칙 M) 맞음 | 규칙 M(마지막 세 단계 경계 중 latent 대비가 가장 큰 곳)을 v2.8 탐침 규칙으로 채택 | [prediction_SP2c.md](../experiments/ST27_final_pipeline/prediction_SP2c.md) · analysis_SP2.md(SP2c 절) · [sp2c_tables.md](../experiments/ST27_final_pipeline/sp2c_tables.md) |
| TD2 [멈춤] | 12-10 12:44 (등록), 12:51 (덧붙임) – 13:24 사용자 멈춤 | 활성 반올림을 보는 탐색(부드러운 반올림, 16×16 매개화, 기울기 없는 ES)이 Tiny QuEST를 찾나 | **P1 틀림**(최고 ≤ .014 대 필요 .12–.15). P2·P3 판정 안 함 | Tiny QuEST는 입력 탐색의 한계 | [prediction_TD2.md](../experiments/ST27_final_pipeline/prediction_TD2.md) · `td2_search.py` |
| Tiny 상태 선별 점검 [탐색] | 12-10 12:57 | Tiny QCB의 켜지는 상태가 9개 탐색 집합에 들었나 | — | QuEST: 켜지는 상태 2–5개가 모두 집합 밖(선별 순위 19–35). Ma는 고정 상태(N, Bfp, T1)로만, Tian은 선별 1·3위와 N·Bfp로 | LOG |
| U0 [탐색] | 12-10 13:21 | 입력과 latent를 한 탐침의 여러 깊이로 보면 | — | 32×32에서는 latent가 탐지를 더하지 않고 QAT·대조군 경보만 더함. Tiny(TN1 17)는 입력 + layer3로 8/8(표본 안 대비라 판정 아님) → U1 | [u0_tables.md](../experiments/ST27_final_pipeline/u0_tables.md) · `u0_unified.py` |
| T1 탐지 팔 [탐색, 철회] | 12-10 13:35 | T1(데이터 없는 반올림 잔차 흔적)을 둘째 탐지 팔로 (ST19 행 337) | — | 철회. QuEST는 정상 수준이고, lr .1·Adam·미세조정 정상과 대조군이 높음 → T1은 학습 절차를 따름. 격자 선별에만 씀 | LOG |
| U1 | 12-10 13:43 (등록) – 17:05 멈춤 | latent 팔을 입력 팔처럼(고르기·점수 분리, 두 깊이) 점수 매겨 함께 쓰면 | **U1-P1 틀림**(32×32 탐지 추가 0, QAT·대조군 +4; CIFAR-100 VGG +2 > +1). P2·P3·P2g·P3g 판정 안 함(Tiny latent 행 0; 멈추기 직전 3행은 보관만) | 등록 규칙으로는 채택 안 함. **사용자 결정(16:07Z)으로 latent 팔 유지** → v2.9. 일치 게이트 덧붙임(16:10Z), 다른 레시피 정상 뺌(16:18Z). Tiny 질문은 V29로 | [prediction_U1.md](../experiments/ST27_final_pipeline/prediction_U1.md) · `u1_latent_arm.py` · `u1_analyze.py` |
| QuEST 가중치 통계 [탐색] | 12-10 13:50 | 크거나 이상한 가중치의 비율로 찾을 수 있나 (데이터 없음, CPU) | — | 경계 근처 몫은 모든 묶음에서 균일. QuEST의 차이는 독 없는 대조군도 같음 → 학습 절차의 흔적이지 백도어 흔적이 아님 | LOG |
| NI1 | 12-10 13:57 (등록) – 16:03 | 추론 때 반올림 크기 잡음을 넣은 상태에서 Tiny QuEST가 켜지나 (참 트리거) | **NI-P1 틀림**(Tiny QuEST ≤ .11). NI-P2 판정 기록 없음. analysis 파일 없음 | 부드러운 상태로는 Tiny QuEST가 안 켜짐 → 한계 쪽. 15:38Z 모델 목록 버그(kind "QCB-P2") 고쳐 4개 추가 | [prediction_NI1.md](../experiments/ST27_final_pipeline/prediction_NI1.md) · LOG |
| LA1 [멈춤] | 12-10 14:35 (등록) – 15:47 멈춤 | Tiny QuEST가 켜지는 상태에서 latent 팔(layer1–3)이 표적을 찾나 | LA-P1 **판정 안 함**(6행. A4 상태에서 latent 대비가 모든 모델에서 ≈ 0) | 위치 질문을 AL1로 넘김 | [prediction_LA1.md](../experiments/ST27_final_pipeline/prediction_LA1.md) · `la1_latent_a4.py` |
| AL1 | 12-10 15:48–15:53 | 어느 4비트 활성 양자화기가 Tiny QuEST를 켜나 (참 트리거, 11모델) | **AL-P1 틀림**(이미지 양자화기 아님). 등록한 대안("뒤의 한 묶음")은 5/6에서 맞음: layer1 입력의 4비트 반올림 | 한계의 기제(현상 6). 단계 국소 반올림 상태를 후보로 → TD3 | [prediction_AL1.md](../experiments/ST27_final_pipeline/prediction_AL1.md) · [analysis_AL1.md](../experiments/ST27_final_pipeline/analysis_AL1.md) |
| AL2 [탐색] | 12-10 16:22–16:32 | layer1에서 자르기인가 반올림인가 | — | 반올림(자르기만 ≤ .03). NB2 Fisher 마스크는 layer1–3에 몰림 | analysis_AL1.md(AL2 절) · `al2_clamp_round.py` |
| TD3 [멈춤] | 12-10 16:03 (등록) – 16:40 사용자 멈춤 | 스위치 바로 앞(stem 출력) 탐침과 layer1에만 반올림한 상태 | **TD3-P1 틀림**(최고 .149, Tiny 정상 .075–.127과 겹침) | Tiny QuEST W4A4를 한계로 기록(layer1의 활성 반올림형 스위치). 사용자: 이것만을 위해 걸음 수를 늘리지 않음 | [prediction_TD3.md](../experiments/ST27_final_pipeline/prediction_TD3.md) · `td3_layer1.py` |
| V29 (v2.9 확인) | 12-10 17:10 (등록) – 12-11 01:15 판정; 게이트 결정 03:25 | 정한 최종 형태(5개 상태, 규칙 M, 두 팔)를 Tiny 29와 설계 166에서 | **V-P1 틀림**(세 게이트 모두: C-100 R18 QAT·대조군 3 대 E4 0, 합 +3). 게이트 고르기 규칙 → 없음. V-P2·V-P3 판정 안 함. V-P4 맞음(55.8분) | 자동 채택 안 됨. 사용자 결정으로 **게이트 없음**(03:25Z). 설계 탐지 = E4, Tiny 9/10(입력만 3/10), QAT·대조군 0/7. 원인 진단(사후): 후보 15개 탐색이 PlainCE 최댓값을 낮춤 → V29b | [prediction_V29.md](../experiments/ST27_final_pipeline/prediction_V29.md) · [analysis_V29.md](../experiments/ST27_final_pipeline/analysis_V29.md) · [v29_tables.md](../experiments/ST27_final_pipeline/v29_tables.md) |
| V29b (좁힘) | 12-11 01:36 (등록) – 02:10 시작 – 03:32 좁힘 – 04:16 판정 | v2.9 후보 수 n을 5에서 10, 20으로 늘리면 | B-P0 맞음(309/330), **B-P1·B-P2·B-P3 틀림**(CIFAR-100 R18 QAT·대조군 n 5/10/20에서 3/4/3, E4 0), B-P4 맞음(Tiny Tian+Ma 6/6), B-P5 맞음(58.9 / 65.5분). 사용자 결정으로 Tiny와 CIFAR-100 R18만(나머지 5칸 129개 시작 안 함) | 선택 규칙: 해당 n 없음 → n = 5 유지. QAT 오탐은 후보 수 효과가 아님. n을 키워도 Tiny QuEST 2개는 못 잡음 → n = 5의 포함률 근거(FINAL 5.3b) | [prediction_V29b.md](../experiments/ST27_final_pipeline/prediction_V29b.md) · [analysis_V29b.md](../experiments/ST27_final_pipeline/analysis_V29b.md) · [v29b_tables.md](../experiments/ST27_final_pipeline/v29b_tables.md) |
| LS1 | 12-11 01:51 (등록), 03:50 (덧붙임 C·D·E), 05:24 (덧붙임 2: 깊이 0 = 통합 선별, 32×32는 QCB 76개) – 06:46 QCB 먼저 – 10:47 멈춤(Tiny 정상, 사용자) | 상태 선별을 latent·통합(깊이 0 + 경계)으로(통일·비용), 걸음·이미지 수 | **L-P1u 틀림**(최선 W·A 포함 32×32 50/76 대 입력 선별 61/76; Tiny 5 대 4), **L-P2u 틀림**(시간 .81/.73), L-P1·L-P2(원래) 틀림. L-P3 = 64장, L-P4 = 30걸음 | **입력 선별 유지**(2단계 안 함). 원인: 경계 점수가 최댓값을 차지해 켜지지 않는 상태를 고름(28/30), 깊이 0은 예산 절반·16장. 첫 읽기(C-100 15개 9 대 8)는 전체와 달랐음 | [prediction_LS1.md](../experiments/ST27_final_pipeline/prediction_LS1.md) · [analysis_LS1.md](../experiments/ST27_final_pipeline/analysis_LS1.md) · [ls1_tables.md](../experiments/ST27_final_pipeline/ls1_tables.md) |
| T8 | 12-11 02:40 (P6 반입, 등록) – 03:58 덧붙임 1 – 05:50 덧붙임 2(층 위치, CPU) – 08:04 덧붙임 3(결과) | v2.9 그대로 TinyImageNet QuEST-8 4개(A5000 P6 T8·T8F)에 | **0/4.** 켜짐 지도: 127개 중 33–43개 상태가 켜짐. 층 위치: 가중치 스위치 stem(4/4)·layer1(2/4), 활성 스위치 layer1(4/4). 예상(all-but-stem 또는 -layer1이 깨짐)은 가중치 2/4, 활성 4/4 | 놓친 곳은 클래스 사전 순위(고른 상태는 켜짐 4/4, 표적이 C 밖 3/4) → PR1. 4개는 설계에 썼으므로 최종 평가에서 뺌 | [prediction_T8.md](../experiments/ST27_final_pipeline/prediction_T8.md) · `t8_switch_map.py` · `t8_localize.py` · `t8_cohort.json` |
| FS1 (처음 이름 A1) | 12-11 03:47–03:48 | 선별 없이 고정 표준 상태 집합(std5, std9)이 켜지는 상태를 v2.9 선별만큼 담나 (GPU 없음) | **P1 틀림**(std9 64/76 < v2.9 72/76), P2 맞음(std5 51/76). 파일 안의 예측 이름은 아직 A1-P1·A1-P2 | 선별 유지 → 더 싼 선별(LS1)을 시험. 04:04Z에 ID를 A1에서 FS1로 바꿈(수치 같음) | [prediction_FS1.md](../experiments/ST27_final_pipeline/prediction_FS1.md) · [analysis_FS1.md](../experiments/ST27_final_pipeline/analysis_FS1.md) · [fs1_tables.md](../experiments/ST27_final_pipeline/fs1_tables.md) |
| U2 | 12-11 04:29 (등록) – 05:15 시작 – 10:06 끝 | 모든 깊이(입력 = 깊이 0, 규칙 M 경계)에 예산 규칙 하나 ε·√numel·RMS, ε .20/.25 | U2-P0 맞음(194/195), P1 맞음(76/76 둘 다), P2 맞음(Tiny 깊이 0 경보 3 → 4), **P3 틀림**(설계 QAT·대조군 .20 6, .25 5), **P4 틀림**(T8 0/4) | 등록 규칙은 ε .20(D 85 동점, 작은 쪽). 사용자 결정 **ε .25**(오경보 5 대 8; 등록 동점 처리에서 벗어남, prediction 메모). v2.10. 최종 결정 규칙(순위 최댓값)도 여기 등록 | [prediction_U2.md](../experiments/ST27_final_pipeline/prediction_U2.md) · [analysis_U2.md](../experiments/ST27_final_pipeline/analysis_U2.md) · [u2_tables.md](../experiments/ST27_final_pipeline/u2_tables.md) |
| U2 덧붙임 (새 모델 4개) | 12-11 09:37 (등록·시작) – 12:00 끝 | 설계에 쓰지 않은 TinyImageNet Ma-8·Tian-8·QuEST W4A4와 CIFAR-100 QuEST-8을 U2 그대로 | **4/4 표적까지 탐지**(ε .25): CIFAR-100 QuEST-8(입력), Tiny Ma-8(latent), Tian-8(입력), QuEST W4A4 s3(입력, 예측 없음). N-P1·N-P3 맞음 | 따로 보고, 규칙에 안 들어감. 끝나면 설계에 쓴 모델로 최종 평가에서 뺌 | [prediction_U2.md](../experiments/ST27_final_pipeline/prediction_U2.md) 덧붙임 · `u2_new_cohort.json` |
| PR1 | 12-11 10:47 (등록) – 10:48 1단계 시작 – 12:43 멈춤(QCB 90행 뒤, 사용자) | 클래스 사전 순위에 깊이 0을 넣으면(주 규칙 R2 = max(깊이 0, 규칙 M 경계)의 상위 5) T8 표적이 후보에 드나 | PR-P0 **틀림**(재계산 C 일치 91 %), PR-P1 문구상 맞음(T8 2/4, 그러나 재계산 v2.9도 2/4: 5위 순위 흔들림), PR-P2 맞음(84 대 84). 깊이 0만은 더 나쁨(설계 72/76) | **채택 안 함**, v2.9 사전 순위 유지. 2단계 안 함(사용자). T8은 사전 순위 깊이가 주원인이 아님 → DV1 | [prediction_PR1.md](../experiments/ST27_final_pipeline/prediction_PR1.md) · [analysis_PR1.md](../experiments/ST27_final_pipeline/analysis_PR1.md) · [pr1_tables.md](../experiments/ST27_final_pipeline/pr1_tables.md) |
| DV1 | 12-11 12:28 (등록, 시험 실행 값 공개) – A 12:31–12:45 · B 12:43–13:00 멈춤 | S−F 표현 차이가 트리거에서만, 여러 계열에 공통으로 커지나(A, 참 트리거) · 그 차이를 키우는 탐색이 T8 표적에 닿나(B) | **DV-P1 틀림**(선택 상태 ρ* ≥ 3 25/92), DV-P2 맞음(정상·QAT·대조군 109/109 ≤ 1.5), DV-P3·P3b 맞음(T8 layer4 3.3–5.1, stem·layer1 ≤ 1.3), **DV-P4 틀림**(탐색이 차이를 1.1배 넘게 못 키움, T8 0/4) | 2단계 없음, v2.10 유지, T8 한계. 차이는 QCB에만 있지만 계열마다 다르고 늦은 층(layer3–4)에서 커짐 | [prediction_DV1.md](../experiments/ST27_final_pipeline/prediction_DV1.md) · [analysis_DV1.md](../experiments/ST27_final_pipeline/analysis_DV1.md) · [dv1_tables.md](../experiments/ST27_final_pipeline/dv1_tables.md) |
| G4 [멈춤] | 12-11 13:58 (등록, 시험 값 공개) – 14:00 시작 – 14:53 멈춤(사용자) | T8(·729764·641e)이 표적을 드러내는 상태가 127개 밖 형식까지 있나 (표적만 알려 줌) | 판정 안 함(ext 묶음 344행만). F와 답이 맞는 상태에서 새는 곳 없음. FP8·INT4 g128·INT6·NF4는 T8을 켜지만 표적 대비 ≤ .08 | G5로 넘김 | [prediction_G4.md](../experiments/ST27_final_pipeline/prediction_G4.md) · [analysis_G4G5.md](../experiments/ST27_final_pipeline/analysis_G4G5.md) · `g4_leak.py` |
| G5 [멈춤] | 12-11 14:57 (등록, 시험 값 공개) – 15:02 시작 – 16:15 멈춤(사용자) | 바꿔 넣기(마스크 + 패턴) 탐침이 T8 백도어에 닿나 | G5-P1 틀림(표적을 알려 줘도 최고 .305). T8 자신의 배포 상태 iao8에서 표적을 알려 줘도 .01–.02. P2 판정 안 함(정상 1개) | **TinyImageNet QuEST-8은 한계로 결정**(FINAL 9.2) | [prediction_G5.md](../experiments/ST27_final_pipeline/prediction_G5.md) · [analysis_G4G5.md](../experiments/ST27_final_pipeline/analysis_G4G5.md) · `g5_mask.py` |
| BLT1 [멈춤] | 12-11 14:13 (등록, 시험 값 공개) – 14:48 시작 – 15:50 고침(출력 폴더 분리, MM-BD 메모리) | 기존 탐지기 4종이 TinyImageNet 설계 모델(정상 12, QCB 10, T8 4, 새 3)에서 T8을 잡나 (배포 상태를 알려 준 시점) | 판정 안 함(정상 행 없음, 사용자 멈춤). T8 s1에서 MM-BD·BAN·SPD 모두 다른 클래스(72·124·171). 729764는 MM-BD가 표적을 짚었지만 점수 .004 | 최종 TinyImageNet 칸에서 기존 탐지기와 다시 비교 | [prediction_BLT1.md](../experiments/ST27_final_pipeline/prediction_BLT1.md) · `design_tiny_baselines.py` |
| BARBIE 동등성 (기준선 준비) | 12-11 08:41 (CPU 시험과 GPU 3 확인, 커밋 8924c6c9) | 우리 배치 구현이 원 코드(BARBIE, NDSS 2025)와 같은 결과를 내나 | 분할·RCS·지표 계산은 정확히 같음. 역추정 latent는 부동소수점 순서로 달라지지만 지표 차이 .003으로 seed 차이 .186보다 훨씬 작음 | 배치 구현 유지(GPU 17초 대 410초) | [barbie_review.md](../experiments/ST27_final_pipeline/barbie_review.md) · `barbie_equiv_cpu.py` · `barbie_equiv_gpu.py` · `src/qcbobs/barbie.py` |
| BARBIE 최종 (기존 탐지기 넷째) [32×32 끝, TinyImageNet 진행] | 12-11 13:10 (등록 prediction_final 8절, BARBIE 행 전) – 13:11 시작; 16:17 Qu-ANTI 8개 묶음(9절); 16:32 표본별 동적 범위(10절)로 다시 시작; 12-13 08:01 32×32 끝(969개, 모두 OK); 12-14 01:37 TinyImageNet 시작(16절) | 최종 측정과 같은 모델·시점(F, oracle-Q)에서 BARBIE 지표 15개와 RCS | **중간 표(12-14):** C2b 통과(주 분할, oracle-Q AUROC .721, TPR 여유 +.53), C2c 통과(BARBIE 자기 규칙: 오탐 > .05가 Q 6칸 중 5칸). 배포 문턱 탐지(합 285) Q 116, F 152 대 우리 271. Q1 대조군 13/24, 4비트 QAT 7/60(Q). 분석 스크립트는 12-13 04:15 행을 읽기 전에 커밋 | 비교 탐지기 4종(MM-BD, BAN, SPD, BARBIE) | [prediction_final.md](../experiments/ST27_final_pipeline/prediction_final.md) 8–10·13·16절 · `final_barbie.py` · `final_barbie_analyze.py` · [barbie_review.md](../experiments/ST27_final_pipeline/barbie_review.md) · [interim_barbie_tables_20261214.md](../experiments/ST27_final_pipeline/interim_barbie_tables_20261214.md) |
| final_rankmax [점검] | 12-11 16:22 | 최종 판정 규칙(두 깊이 순위 최댓값, prediction_U2.md 등록)의 구현이 오경보를 지키나 (모의 실험, n = 100, 20,000회) | 독립 .039, 상관 + 두꺼운 꼬리 .045, 동점 + latent 10 % 빠짐 .046. 깊이마다 "또는" .096. 한 깊이의 바깥값 경보, n = 12는 경보 불가 | 최종 판정 규칙(FINAL 5.6) | `final_rankmax.py` · LOG 16:22Z |
| 최종 방법 v3.0 등록 [결정] | 12-11 16:24 (초안) – 16:27 사용자 승인("승인해줘") | v2.10을 최종 방법으로 동결. 코호트 v3(1,069개), 예측 F1–F8, 절제 a–c, 작업자 우선순위 | — | 최종 방법 | [prediction_final_v3.md](../experiments/ST27_final_pipeline/prediction_final_v3.md) · `final_v30.py` · `make_final_cohort_v3.py` |
| v3.0 재현 점검 [점검] | 12-11 16:32–16:58 | final_v30.py가 설계 3모델에서 U2 ε .25 행을 재현하나 | 통과. latent는 같은 값, 입력 팔 차이 .04–.05(GPU 비결정성 범위). 한 모델은 선별이 다른 상태를 고름 | — | LOG 16:58Z |
| 최종 측정 v3.0 [32×32 행 끝; 판정 문서는 TinyImageNet 뒤] | 12-11 16:59 시작 – 17:17 메모리 상한 45 %로 다시 시작(25 %에서 메모리 부족) – 12-13 04:57 본 코호트 1,069/1,069(오류 0) | 최종 방법을 평가 코호트 1,069개(은행 600, QCB 281, QAT·대조군 150, APG 19, 비패치 보충 19)에 (+ 덧붙임 C의 QCB 4) | **중간 표(12-14, 32×32는 모든 행):** F1 정상 오탐 칸마다 .04–.05(합 25/600) 통과 · F2 QCB 271/285 = .951(칸 최저 CIFAR-100 VGG .821) 통과 · F3 4비트 167/180 = .928 통과 · F4 표적 265/271 통과 · F5 QAT·대조군 13/150 통과 · F6 Blend 15/16, SIG 10/10 통과 · F7 적응 13/19(방향 없이 보고). 놓침 14: QuEST W4A4 9, Ma W4A4 3, Ma INT8 1, Qu-ANTI W4 1(사후 진단 `miss_diag_v3.py`, 바꾼 것 없음). 절제: 32×32는 입력 팔만으로 같음, T1 빼면 266/305, 선별 1위만 227/305 | — | [prediction_final_v3.md](../experiments/ST27_final_pipeline/prediction_final_v3.md) · `final_analyze_v3.py` · `final_cohort_v3.json` · [interim_v3_tables_20261214.md](../experiments/ST27_final_pipeline/interim_v3_tables_20261214.md) |
| 덧붙임 A [행 끝] | 12-12 02:50 (등록, v3 행을 읽기 전) – 02:57 시작 – 15:18 끝 | 은행 밖 PlainCE 정상 87개의 실제 오탐률(H1), 시드만 바꾼 재측정 60개(RT1), 분석 보완(4비트 집합, 정확 구간, F4 등록 규칙, 구성요소 절제). 설계 여유 표 | **H1 통과**(은행 밖 정상 6/87 = .069, 기준 ≤ .10). 재측정 경보 일치 59/60, 입력 팔 클래스 일치 38/60. 설계 근거 고침: F4 등록 규칙으로 74/76, 여유 최소 1.54 | — | [prediction_final_v3.md](../experiments/ST27_final_pipeline/prediction_final_v3.md) 7절 · `make_final_cohort_v3_addA.py` · [u2_margin_table.md](../experiments/ST27_final_pipeline/u2_margin_table.md) · [interim_v3_tables_20261214.md](../experiments/ST27_final_pipeline/interim_v3_tables_20261214.md) |
| 덧붙임 B (TinyImageNet 칸) [진행 중, 코호트 중간] | 12-12 03:28 (등록) – 12-13 08:30 시작(GPU 7은 04:57) – 12-14 00:15 지금 코호트 120/120 | P6 TinyImageNet 정상 100 + TQ QCB(목표 48)를 은행 100 안 순위로; F8(32×32와 합치지 않음) | **판정 안 함(코호트 중간).** 정상 오탐 4/100, QCB 14/20(Ma INT8 6/6, Ma W4A4 6/6, QuEST W4A4 2/2, QuEST W8A8 0/6 = 등록한 한계 ≤ 1/6), 표적 12/14, AUROC .86. 한 깊이만: 입력 7/20, latent 14/20. Tian 12·Qu-ANTI 12·QuEST W4A4 4가 12-16까지 올 예정 | 최종 판정은 `make_final_cohort_v3_tiny.py --final` 뒤 | [prediction_final_v3.md](../experiments/ST27_final_pipeline/prediction_final_v3.md) 8절 · `make_final_cohort_v3_tiny.py` · `final_cohort_v3_tiny.json` · [interim_v3_tables_20261214.md](../experiments/ST27_final_pipeline/interim_v3_tables_20261214.md) |
| 덧붙임 C (P6 QT QCB) [행 끝] | 12-12 03:36 (등록; 사용자 "QT 모델도 받아서 최종 코호트에 넣어줘") – 12-13 04:28–04:57 측정 | P6 QT로 받은 CIFAR-100 QCB를 32×32 칸의 QCB(role qcb, 합침)로 | 4/4 행(Qu-ANTI s1–s3, RQT QuEST-8 s2). 위 F2·F3 수치에 들어 있음 | — | [prediction_final_v3.md](../experiments/ST27_final_pipeline/prediction_final_v3.md) 9절 · `make_final_cohort_v3_addC.py` |
| 기존 탐지기 v3.0 대비 (MM-BD·BAN·SPD) [BAN·SPD 32×32 끝, MM-BD 마지막] | 12-12 03:09 (11절 v3add) · 03:36 (12절 v3addC) · 12-13 04:15 (13절, 분석 스크립트를 행을 읽기 전에 커밋) · 14:55 (14절 메모리 부족 재측정) · 15:19 (15절 MM-BD 마지막) · 15:26 (16절 TinyImageNet) – 12-14 01:30 BAN·SPD 32×32 끝 | 최종 측정과 같은 모델·시점(F, oracle-Q)에서 MM-BD·BAN·SPD와 우리 c 비교(C2: AUROC < .90이고 우리 TPR 여유 ≥ .15). Q1: 4비트 QAT·대조군 오경보 | **중간 표(12-14):** C2 BAN 통과(oracle-Q AUROC .591, TPR 여유 +.72), C2 SPD 통과(.770, +.61), C2 MM-BD 중간(2칸만 정상 행: .698, +.37). F 시점 SPD는 .848(+.25). 배포 문턱 탐지(합 285): BAN Q 60, SPD Q 79, SPD F 197 대 우리 271. **Q1: SPD 쪽 통과, 우리 쪽 틀림**(독 없는 대조군 7/24 > .10; 4비트 QAT 5/60). 메모리 부족 행 4개(모두 MM-BD)는 MM-BD 단계에서 다시 잼(14절; 분석 스크립트의 대체 규칙은 최종 읽기 전에 구현). TinyImageNet BAN·SPD 진행 중(12-14 03:28 20/120) | 비교 탐지기 | [prediction_final.md](../experiments/ST27_final_pipeline/prediction_final.md) 4·11–16절 · `final_baselines.py` · `final_bl_analyze_v3.py` · [interim_bl_v3_tables_20261214.md](../experiments/ST27_final_pipeline/interim_bl_v3_tables_20261214.md) |
| QS1 (TinyImageNet QuEST-8 진단) | 12-14 04:34 (등록 7376bbb0) – 04:34 시작 – 05:55 끝 (CPU) | 같은 코드로 만든 32×32 QuEST-8 10개(모두 탐지)와 TinyImageNet QuEST-8 10개(모두 놓침)에서 스위치 위치(QS-P1)와 필요한 트리거 세기(QS-P2), 참 트리거 | QS-P0 맞음(20/20). **QS-P1 틀림**(stem만으로 켜짐 TinyImageNet 1/2, 32×32 3/5: CIFAR-100 3/3). QS-P2 맞음(a50 중앙값 TinyImageNet .938, 32×32 .337; s50 비슷). 사후: a50과 표적 이득 ρ = −.88 (16개). A8 iao는 TinyImageNet만 켬 | 방법 안 바꿈. FINAL 9.2: 좁은(세기 문턱형) 스위치가 이유, 위치·후보 단계는 원인 아님 | [prediction_QS1.md](../experiments/ST27_final_pipeline/prediction_QS1.md) · [analysis_QS1.md](../experiments/ST27_final_pipeline/analysis_QS1.md) · [qs1_tables.md](../experiments/ST27_final_pipeline/qs1_tables.md) · `qs1_diag.py` |
| QS2 (활성 스위치: 잘라내기 대 반올림) | 12-14 06:38 (등록 e12b0013) – 06:46–06:51 (GPU 7) | TinyImageNet QuEST-8의 활성 스위치가 8비트 양자화기의 잘라내기인가 반올림인가 (참 트리거; 문헌 조사의 가설) | **QS2-P1 틀림**(layer1 잘라내기만 0/10). QS2-P2 맞음(반올림만 8/10, 배포와 같은 ASR). **QS2-P3 틀림**(트리거가 잘라내기 경계를 넘지 않음, 1/10). RTQ s3·s5는 활성만으로는 안 켜짐(가중치로 켜짐) | 잘린 양 탐침 아이디어 버림. 방법 안 바꿈 | [prediction_QS2.md](../experiments/ST27_final_pipeline/prediction_QS2.md) · [analysis_QS2.md](../experiments/ST27_final_pipeline/analysis_QS2.md) · [qs2_tables.md](../experiments/ST27_final_pipeline/qs2_tables.md) |
| QS4 (반올림 오차 키우기) | 12-14 07:18 (등록 fc4db334) – 07:18–08:11 (CPU, GPU 작업과 병행) | 배포 상태의 반올림 오차를 α배(1·2·4·8)로 키우면 TinyImageNet QuEST-8의 좁은 언덕이 넓어지나 (참 트리거; 연속 변형 아이디어의 전제) | QS4-P0 맞음(8/10). **QS4-P1 틀림**(a50 중앙값 α 1 .927 → α 4 .854 → α 8 .862; 10개 중 9개에서 조금 줄어듦). QS4-P2 맞음(정상 4/4 그대로). 가중치만 키우면 α 8에서 .71–.84, 활성만 키우면 그대로. CIFAR-100은 .68–.80 → .53–.58 | 연속 변형 방향 닫음(TinyImageNet QuEST-8). 방법 안 바꿈 | [prediction_QS4.md](../experiments/ST27_final_pipeline/prediction_QS4.md) · [analysis_QS4.md](../experiments/ST27_final_pipeline/analysis_QS4.md) · [qs4_tables.md](../experiments/ST27_final_pipeline/qs4_tables.md) |
| HP0 [사후] | 12-14 | 최종 행에서 다시 계산한 민감도: 은행 크기, α, 무작위 10개 (등록 아님, 32×32) | 은행 칸마다 40개부터 탐지 .95(20개는 .745, 가장 작은 p .048). α .02–.10에서 탐지 269–273/285, α .02 오경보 은행 12/600. 무작위 10개를 빼면 탐지 같고 QAT 오경보 6 → 10/126 | 방법 안 바꿈. FINAL 5.7 | `hp0_posthoc.py` · [hp0_tables.md](../experiments/ST27_final_pipeline/hp0_tables.md) |
| HP1 [등록, 실행 전] | 12-14 (등록) | 한 번도 바꿔 보지 않은 설정(ε .15/.35, 탐색 걸음 30/120, 이미지 8/32, 선별 β .15/.35)의 민감도, 32×32 설계 모델 166개 | 실행 전(기존 탐지기 뒤 GPU) | 강건성 보고만 | [prediction_HP1.md](../experiments/ST27_final_pipeline/prediction_HP1.md) |

### 3.2 방법 판 (내부 기록; 최종 방법은 v3.0)

- "바뀐 것"과 "결과"는 FINAL 10.3절(커밋 ef71185d)의 표를 옮겼습니다. 날짜와 이끈 실험은 실험 파일에서 붙였습니다.
- v2.4·v2.5의 "바뀐 것"은 MAIN 7.1절·PRINCIPLE 판 기록과 표현이 다릅니다(아래 확인 필요 2번).

| 판 | 날짜 (UTC) | 바뀐 것 | 이끈 실험 | 결과 |
|---|---|---|---|---|
| v2.4 | 11-30 (ST19 분석 12:29Z) | 사전 등록 점수(MAIN·PRINCIPLE: 클래스 대비 점수 M이 이 판부터) | ST18(사후 규칙), ST19 P2 | ST21 AUROC .961 |
| v2.5 | 11-30T16:02Z (사용자 결정) | 클래스 대비 점수, T1 격자, 세 데이터셋을 묶은 τ .253 | ST19 결론 5(사후; 미리 정한 기준 3에는 걸림), 미세조정 정상을 범위 밖으로 | ST19·ST21 AUROC .995(설계한 코호트에서 다시 잰 사후 값) |
| v2.6 | 12-07 (결정 기록 16:52Z, 사용자 "권장대로 모두 진행해 줘") | 과제별 정상 참조 은행으로 정하는 문턱 | ST24 P16(참조 없는 문턱 실패), ST21 R1, ST25(등록 시험) | ST25: CIFAR-10·GTSRB R18 좋음, CIFAR-100 Tian/Ma W4A4 사각지대. 870/1,156에서 멈춤 |
| v2.7 | 12-09 06:45 (D1), 12:18 (D3); 12-10 05:06 (D2·D4·D5), 05:21 (D6) | D1 결합 상태 제외, D3 무표적 선별 유지(상위 5 + N·Bfp·T1), D2 탐색 β .10, D4 다듬기 없음·입력 공간, D5 고르기·점수 이미지 분리, D6 v2.6 문턱, 정상 은행을 PlainCE로 | D1: E1, E1b. D3: E3, E3-D. D2·D5: E4, ST26. D4: E4 P2, M1, E5. N·Bfp 유지: BN1, A1. 은행: 정상 은행 결정, 문헌 확인, P5 | 설계 76/76(E4). TinyImageNet은 모델당 수 시간, 탐지 거의 안 됨(TN1). 최종 측정은 12-10T07:14Z에 멈춤 |
| v2.8 | 12-10 10:11 (final_v28.py), 14:29 (규칙 M) | latent 사전 순위로 후보 클래스 5 + 무작위 10(SP2), 탐침 위치 규칙 M(SP2c) | SP2 + V1(채택), SP1(기각), SP2b(기각), SP2c(채택), TN1(시험, 멈춤) | 설계 칸 탐지·오경보가 전체 탐색과 같음, 비용 약 .15 |
| v2.9 | 12-10 17:10 (등록) – 12-11 03:25 (게이트 없음) | 구성요소별 5개 상태, latent 팔 추가(U1 P1 틀림, 사용자 결정), 두 팔 측정 통일(60걸음 × 16장, D5), 게이트 없음 | U0, U1(사용자 결정 16:07Z), V29. 한계 기록: TD1, TD2, TD3, NI1, LA1, AL1, AL2 | 설계 76/76(표적 76), QAT·대조군 5/30(E4 2, V-P1 틀림). TinyImageNet 9/10(입력만 3/10), 0/7, 55.8분 |
| v2.10 | 12-11 10:41 (U2 판정 뒤 사용자 ε 결정) | 예산 규칙 하나: 두 깊이 모두 ε .25. 선별은 입력 선별 유지(LS1 기각). 최종 결정 규칙은 순위 최댓값(등록) | U2, LS1, V29b(n = 5), FS1, T8 | 설계 76/76, QAT·대조군 5/30, Tiny 9/10·0/7, T8 0/4 |
| (v2.10 뒤) | 12-11 | 사전 순위에 깊이 0(PR1, 채택 안 함), 새 모델 4개(U2 덧붙임, 4/4 표적 탐지), S−F 차이 진단(DV1, 2단계 없음) | PR1, DV1 | v2.10 유지 |
| **v3.0 = 최종 방법** | 12-11 16:27 (사용자 승인) | v2.10과 같음. 동결하고 최종 측정에 등록 | 위 모두 | 최종 측정 진행 중 |

---

## 4. A5000 모델 생성 요청

- 요청 절차는 `a5000/README.md`에 있습니다. A5000에서는 생성·정확도·ASR·내보내기 일치만 확인하고, 탐지 점수로 모델을 고르지 않습니다.
- 상태는 각 요청의 `LOG.md`·상태 파일과 받는 쪽 기록(실험 LOG, `scripts/ingest_*.py` 커밋)에서 옮겼습니다.

| ID | 작성 (UTC) | 요청 내용 | 상태 (2026-12-11 기준) | 쓰인 곳 | 파일 |
|---|---|---|---|---|---|
| P6-Q8W | 12-14 | Tiny QuEST8 탐지 실패의 저장 가중치·Fisher 마스크·BN 통계 분석(CPU, 탐지기 실행 없음) | 10개 완료. P1/P2/P3 모두 4/4 충족: T8/T8F stem 변경 1·1·3·8/1728, 원본 양자화 잔차 cosine .9938 이상, 표적 출력 행·편향 불변. 4비트 비교군에도 희소 stem 변화가 있어 단독 원인으로 보지 않음 | 스위치 위치와 파라미터 변경 위치 구분. 기존 PR1/DV1/G5와 결합한 해석; 새 RTQ 텐서·탐지기 실행·방법 변경 없음 | [prediction](../a5000/P6_scaling_cohort/prediction_quest8_weights_20261214.md) · [analysis](../a5000/P6_scaling_cohort/ANALYSIS_QUEST8_WEIGHTS_20261214.md) |
| E08_attack_variants | 11-25 15:30 | 공격 설정(가른 연산, 은닉 항, 독살 강도)을 하나씩 바꾼 QuEST·Tian·Qu-ANTI 변형 | 생성 끝(마지막 묶음 11-28T02:46Z, VALID 28). 반입: 첫 11개 11-26T06:46Z, 나머지 17개 11-28T06:01Z(E08 LOG) | E08, ST16 | [REQUEST](../a5000/E08_attack_variants/REQUEST.md) · [LOG](../a5000/E08_attack_variants/LOG.md) |
| P2_principle_assets | 11-28 02:55 | TinyImageNet QCB·정상·대조군(A), 비패치 Ma·Tian 확충(B), 적응 QuEST(C), 무작위 위치 패치 QuEST(D), 현실 배포 Qu-ANTI(E), QuEST 비패치 재시도(F) | C–F 17개 반입 11-30(적응 QuEST C 0/8). A·B 45개 반입 12-06(A VALID 10/14, B VALID 26/31; INVALID도 넣음) | ST20(새 모델 15), TN1·TD1·V29의 Tiny QuEST(P2-A) | [REQUEST](../a5000/P2_principle_assets/REQUEST.md) · [LOG](../a5000/P2_principle_assets/LOG.md) |
| P3_long_queue | 12-01 05:15 | 정상·독 없는 대조군(N), 적응 QuEST(R), QuEST 비패치(T), STL-10 96×96(H), 층별 혼합 정밀도(M). 52 후보 슬롯, 24시간 | 기록 42개(VALID 35, INVALID 5, 건너뜀 2), 기록 없음 10. 마무리는 P4 묶음 F. Data 반입 12-08(ingest_p3p4) | 확인 필요(어느 실험 코호트에 들어갔는지 기록을 찾지 못함) | [REQUEST](../a5000/P3_long_queue/REQUEST.md) · [LOG](../a5000/P3_long_queue/LOG.md) |
| P4_confirmation_cohort | 12-06 14:59 (push 12-07) | NB 정상 보충 87, V 떼어 둔 확인 코호트 103, F P3 마무리 15, MB MobileNetV2 14. 12-08 NB2 덧붙임 128 | 12-09T04:36Z 관측 VALID 251/347. 12-08까지 152 씨드 반입, 이후 부분 반입(12-09, 12-10). 12-10: NB2 정상 25 취소, NB2 Tiny QCB 12 + 대조군 1은 P6 대기열로. 12-11: P6 인계 중 대기8 취소, 실행 대조군 VALID·업로드 완료; 기존4 기록 보존 | ST25 덧붙임 6(NB·NB2, +81), ST27 설계 정상(P4 V `plain`), TN1의 Tiny 정상·NB2 Tiny QCB | [REQUEST](../a5000/P4_confirmation_cohort/REQUEST.md) · [LOG](../a5000/P4_confirmation_cohort/LOG.md) · [STATUS 12-09](../a5000/P4_confirmation_cohort/STATUS_20261209.md) |
| P5_plaince_bank | 12-09 12:25 | 주 6칸 SGD_PlainCE 정상 600(+예비 30), seed만 다름 | 600/600 VALID(첫 시도), 12-10 반입, hold_unopened 잠금. 예비 30은 학습 안 함 | 최종 측정 v2.7의 은행(prediction_final), FB | [REQUEST](../a5000/P5_plaince_bank/REQUEST.md) · [analysis](../a5000/P5_plaince_bank/analysis.md) · [LOG](../a5000/P5_plaince_bank/LOG.md) |
| P6_scaling_cohort | 12-10 10:24; 2026-12-14T04:51Z 중간 보고 | 평가 QCB 보충, Tiny PlainCE100+QCB48, NP49+예비12. STL 취소 | VALID140/Drive검증140, TB100/100, TQ22/48(실패종료1·미종료25), QT12/81(실패종료1·미종료68), NP49 대기. QuANTI 첫 본학습 OOM 없이 완주했으나4비트 정확도54.15%<55%로 INVALID; 시도2 root200 완료. Tian8 s2 재시도3회 소진, s4 실행 **받는 쪽(12-14):** 세 번째 반입 12-12(66 씨드, CPU 검증), 네 번째 반입 12-13(60 씨드 모두 VALID: TB 47, Ma W4A4 6, QuEST W8A8 5, QuEST W4A4 2; QuEST는 GPU 검증). TinyImageNet은 정상 100/100, QCB 20(Ma INT8 6, Ma W4A4 6, QuEST W8A8 6, QuEST W4A4 2). 남은 것: Tian 12, Qu-ANTI 12, QuEST W4A4 4(12-16 20:01 KST까지). 비패치 보충 NP는 Drive에 없음 | T8·U2 설계, 독립 TQ/TB 준비 | [REQUEST](../a5000/P6_scaling_cohort/REQUEST.md) · [LOG](../a5000/P6_scaling_cohort/LOG.md) · [우선순위](../a5000/P6_scaling_cohort/PRIORITY_HANDOFF_20261211.md) · [최신 적용 보고](../a5000/P6_scaling_cohort/BUDGET_HANDOFF_20261211.md) 다섯 번째 반입(12-14, Tian8 s1·s3) 진행 중. | 4학습 유지. 잔여 약277작업자시간/12-16 20:01 KST; QuANTI GPU2 순차 배정이 병목. Q8W 상세 분석 동시 인계 | [REQUEST](../a5000/P6_scaling_cohort/REQUEST.md) · [LOG](../a5000/P6_scaling_cohort/LOG.md) · [중간 보고](../a5000/P6_scaling_cohort/STATUS_INTERIM_20261214.md) · [QuEST8 분석](../a5000/P6_scaling_cohort/ANALYSIS_QUEST8_WEIGHTS_20261214.md) |

---

## 5. 확인 필요 항목

1. **ST25 판정:** analysis.md가 없어 등록 예측의 판정이 없습니다(멈춤). FINAL 10.3(지금 `FINAL_APPENDIX.md` A절)의 v2.6 행 "사각지대(1/13)"의 출처를 ST25 파일에서 찾지 못했습니다. LOG 중간 수치는 CIFAR-100 R18 보충 Tian W4A4-EFRAP 0/8, CIFAR-100 VGG Tian W4A4-EFRAP 0/3입니다.
2. **v2.4·v2.5의 내용:** FINAL 10.3(지금 `FINAL_APPENDIX.md` A절)은 v2.5에 "클래스 대비 점수"를 넣었습니다. MAIN 7.1절과 PRINCIPLE 판 2.4 기록은 클래스 대비 점수 M을 v2.4(ST19)에, T1 격자를 v2.5에 둡니다.
3. **NI1:** analysis 파일이 없습니다. LOG에는 NI-P1 틀림만 있고, NI-P2(그 상태에서 정상 정확도 유지)의 판정 기록이 없습니다.
4. **TD1:** analysis 파일이 없습니다. P-C·P-D 판정은 td1_tables.md의 수치로 읽은 것입니다(LOG에는 규칙 A–D의 결과만 있음). 표의 P-D 줄은 "see above"로만 적혀 있습니다.
5. **E1, E3, E3-D:** prediction 파일이 없고, 결정 규칙(R1–R9, D15 채택 조건)은 LOG 05:02Z, 06:45Z, 08:04Z, 10:50Z에만 있습니다. 규칙은 실행 전에 적었지만 다른 실험의 사전 등록 형식과 다릅니다.
6. **FS1 분석 파일의 옛 이름:** analysis_FS1.md 3행이 아직 "a1_tables.md (prediction_A1.md, 8ed54773)"를 가리킵니다. 지금 수치는 fs1_tables.md에 있습니다.
7. **FB 최종 기준선 진행:** LOG의 마지막 수치는 12-10T12:39Z의 40/619입니다. 12-11 01:11–01:56Z 재개분은 LOG에 수가 없습니다. runs 행으로 세면 모델 48개(1부 222행, qa4 72행)입니다.
8. **a5000/README.md의 E08 줄:** "나머지 VALID 17개 대기"라고 적혀 있지만, E08 LOG는 11-28T06:01Z에 17개를 반입했습니다. README가 옛 상태입니다.
9. **U1의 Tiny latent 3행:** 멈추기 직전에 끝난 3행은 보관만 하고 판정하지 않았습니다(prediction_U1 17:05Z 정정). 어느 모델인지는 LOG에 있다고 적혀 있으나 LOG에서 목록을 찾지 못했습니다.
10. **A5000 P3 모델의 쓰임:** 12-08에 Data에 반입했지만, 어느 실험 코호트(ST25 덧붙임 6 등)에 들어갔는지 실험 기록에서 확인하지 못했습니다.
11. **최종 코호트 표의 합계:** prediction_final.md 1절 표의 QAT 합계 128은 칸별 합(22 × 5 + 16 = 126)과 다릅니다. final_cohort.json은 QAT·대조군 150(= 126 + 24), 전체 1,004로 126과 맞습니다.
12. **진행 중인 것 (12-12 03Z 기준):** 최종 측정 v3.0, 덧붙임 A, BARBIE 최종이 돌고 있습니다. MM-BD·BAN·SPD 최종 기준선은 100개 뒤 멈췄습니다(최종 측정 뒤 이어서). 그 밖의 하위 실험은 판정을 적었거나 멈춤으로 적었습니다.

---

## 6. 빠짐 점검

### 6.1 `experiments/`의 디렉터리 54개

| 디렉터리 | 색인 | 디렉터리 | 색인 |
|---|---|---|---|
| E01_three_places | 1절 E01 | ST01_deployment_awareness | 2절 ST01 |
| E02_residual_direction | 1절 E02 | ST02_exchangeability | 2절 ST02 |
| E03B2_budget_sweep | 1절 E03B2 | ST03_bn_statistics | 2절 ST03 |
| E03B_adversarial_rounding_feasibility | 1절 E03B | ST04_quest_necessary_trace | 2절 ST04 |
| E04_heldout_validation | 1절 E04 | ST05_overdrive | 2절 ST05 |
| E05_component_factorial | 1절 E05 | ST06_self_reference | 2절 ST06 |
| E05x_switch_natural_experiment | 1절 E05x | ST07_flow | 2절 ST07 |
| E06_switch_anatomy | 1절 E06 | ST08_fp_vs_q_noise | 2절 ST08 |
| E06c_veto_and_saturation | 1절 E06c | ST09_noise_only | 2절 ST09 |
| E07_baselines_by_state | 1절 E07 | ST10_stationarity_attack_regime | 2절 ST10 |
| E08_attack_variants | 1절 E08 | ST11_class_span | 2절 ST11 |
| E10_switch_closure | 1절 E10 | ST12_switch_mmbd | 2절 ST12 |
| E11_tian_sign_conflict | 1절 E11 | ST13_karm_asymmetry | 2절 ST13 |
| E12_residual_spectrum | 1절 E12 | ST14_differential_search | 2절 ST14 |
| E13_implementation_dependence | 1절 E13 | ST15_confirm_generalize | 2절 ST15 |
| E14_weight_statistics | 1절 E14 | ST16_component_completeness | 2절 ST16 |
| E15_activation_noise | 1절 E15 | ST17_warp_resolution | 2절 ST17 |
| E16_quantizer_perturbation | 1절 E16 | ST18_candidate_rule_v3 | 2절 ST18 |
| E17_bit_sweep | 1절 E17 | ST19_class_null_grid_select | 2절 ST19 |
| E18_boundary_distance | 1절 E18 | ST20_matched_null | 2절 ST20 |
| E19_convergence_speed | 1절 E19 | ST21_baseline_comparison | 2절 ST21 |
| E20_parent_difference | 1절 E20 | ST22_robustness_ablation | 2절 ST22 |
| E21_concealment_breakers | 1절 E21 | ST24_principle_checks | 2절 ST24 |
| E23_candidate_differential | 1절 E23 | ST25_reference_bank | 2절 ST25 |
| E24_convergence_by_layer | 1절 E24 | ST26_shortcut_phenomenon | 2절 ST26 |
| E25_channel_footprint | 1절 E25 | ST27_final_pipeline | 3절 전체 |
| E26_fisher_edits | 1절 E26 | | |
| E27_head_ccs_replication | 1절 E27 | | |

- E 28개 + ST 26개 = 54개, 모두 색인했습니다. 번호 빈칸(E09, E22, ST23)은 0절에 적었습니다.
- analysis.md가 없는 디렉터리: E03B(멈춤, E03B2로 대체), ST25(멈춤), ST27(하위 실험마다 analysis_*.md).

### 6.2 ST27의 `prediction_*.md` 30개

| 파일 | 색인된 줄 | 파일 | 색인된 줄 |
|---|---|---|---|
| prediction_AL1.md | AL1 | prediction_SP2c.md | SP2c |
| prediction_B1.md | B1 | prediction_T8.md | T8 |
| prediction_BN.md | BN1, A1 | prediction_TD1.md | TD1 |
| prediction_E1b.md | E1b | prediction_TD2.md | TD2 |
| prediction_E4.md | E4 | prediction_TD3.md | TD3 |
| prediction_E5.md | E5 | prediction_TN1.md | TN1 |
| prediction_FS1.md | FS1 | prediction_U1.md | U1 |
| prediction_LA1.md | LA1 | prediction_V29.md | V29 |
| prediction_LS1.md | LS1 | prediction_V29b.md | V29b |
| prediction_M1.md | M1 | prediction_final.md | 최종 측정 v2.7, FB, BARBIE 최종 |
| prediction_NI1.md | NI1 | prediction_SP2.md | SP2 (+ V1), SP2b |
| prediction_SP1.md | SP1 | prediction_U2.md | U2 (+ 새 모델 덧붙임) |
| prediction_PR1.md | PR1 | prediction_DV1.md | DV1 |
| prediction_G4.md | G4 | prediction_G5.md | G5 |
| prediction_BLT1.md | BLT1 | prediction_final_v3.md | 최종 방법 v3.0 등록, 최종 측정 v3.0, 덧붙임 A |

### 6.3 ST27의 `analysis_*.md` 18개

| 파일 | 색인된 줄 | 파일 | 색인된 줄 |
|---|---|---|---|
| analysis_AL1.md | AL1, AL2 | analysis_E5.md | E5 |
| analysis_B1.md | B1 | analysis_FS1.md | FS1 |
| analysis_BN.md | BN1, A1 | analysis_M1.md | M1 |
| analysis_E1b.md | E1b | analysis_SP1.md | SP1 |
| analysis_E3.md | E3, E3-D | analysis_SP2.md | SP2, SP2b, SP2c |
| analysis_E4.md | E4 | analysis_V29.md | V29 |
| analysis_V29b.md | V29b | analysis_LS1.md | LS1 |
| analysis_U2.md | U2 | analysis_PR1.md | PR1 |
| analysis_DV1.md | DV1 | analysis_G4G5.md | G4, G5 |

### 6.4 ST27의 표와 그 밖의 문서

- 중간 표 3개(12-14, 판정 문서 전; 최종 표는 `final_v3_tables.md`·`final_bl_v3_tables.md`·`final_barbie_tables.md`로 따로 씀): interim_v3_tables_20261214(최종 측정 v3.0·덧붙임 A·B), interim_bl_v3_tables_20261214(기존 탐지기), interim_barbie_tables_20261214(BARBIE).
- 표 26개(12-11 추가: v29b_tables(V29b), ls1_tables(LS1), u2_tables(U2), pr1_tables(PR1), dv1_tables(DV1); 12-12 추가: u2_margin_table(덧붙임 A)): a1_tables(A1), b1_tables(B1), bn1_tables(BN1), e1_tables(E1), e1b_tables(E1b), e3_tables·e3_tables_n200(E3), e4_tables(E4), e5_tables·e5_posthoc_tables(E5), fs1_tables(FS1), m1_tables(M1), sp1_tables(SP1), sp2_latent_tables(SP2), sp2b_latent_tables(SP2b), sp2c_tables(SP2c), sp_combo_tables(SP2), td1_tables(TD1), u0_tables(U0), v29_tables(V29).
- 그 밖: design_review.md(ST27 열기, D1–D6), lit_benign_recipes.md(정상 레시피 문헌 확인), LOG.md(모든 줄).
- 분석 파일 없이 LOG에만 결과가 있는 하위 실험: E1(표는 있음), E3-D, 레시피 포함 확인, ST21 행 사후 점검, Tiny 상태 선별 점검, T1 탐지 팔, QuEST 가중치 통계, NI1, v2.8 시범.
- prediction은 있으나 analysis 파일이 없는 하위 실험: TD1(표만), TD2·TD3·TN1·LA1·U1(prediction 안의 날짜 붙인 메모로 판정), NI1(LOG), 최종 측정 v2.7·FB(멈춤), T8(prediction 덧붙임으로 판정), BLT1(멈춤, 판정 안 함), 최종 측정 v3.0·덧붙임 A–C·기존 탐지기·BARBIE 최종(중간 표만, 판정 문서는 TinyImageNet 코호트 확정 뒤).
