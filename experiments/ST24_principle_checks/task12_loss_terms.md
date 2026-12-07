# 부록 A2 초안 — 학습 손실 항 대조와 E08의 범위 (작업 12)

- 작성: 2026-12-07T04:40:18Z (UTC). 읽기 전용 확인(저장소·Data·MVD에 쓰지 않음, GPU 안 씀).
- 대상: `docs/QCB_작업지시서_추가_1207.md` 작업 12, 대조 기준은 `docs/QCB_보강자료_1207.md` 2.1–2.3절.
- 경로 약칭
  - `qcb.py` = `Data/triggers/source/qcb.py` = MVD `src/multiview_detection/qcb.py` = 하네스 `src/shared/multiview_detection/qcb.py` (세 사본 바이트 동일 확인, SHA256 `233836…`).
  - `H/` = `Data/QCB_Attack/common/harness/src/`, `V/` = `Data/QCB_Attack/common/variants/`.
  - `G2/` = MVD `runs/A5000_INGEST_20261120_001/extract/A5000_V51SHIFT_G2_20261114_001_batch-08/records/source/wp/ccb_a5000_v4gen_v1/`.
- 어떤 코드가 어떤 모델을 만들었는지는 `Data/QCB_Attack/<계열>/MODELS.csv`(`code_line`, `code_location`)와 코호트 CSV(`cohorts/batch1·2·h·x.csv`)·ST17–ST22 `cohort.json`을 이어서 정했습니다. 학습 설정은 각 모델 `info.json`의 `catalogue_row.train`으로 교차 확인했습니다(hold 모델은 열지 않음).

---

## 0. 요약

| 질문 | 답 | 근거 |
|---|---|---|
| (1) 우리 Qu-ANTI 코드에 Q 깨끗한 항이 있나 | **있습니다.** 비트마다 `.5·CE(Q_b(x), y)`. 저자 공개 코드에도 있습니다. 보강자료 2.1의 "원문 식에는 없음"은 우리 코호트에 해당하지 않습니다 | `H/quanti/source_adapter.py:60`, 저자 `backdoor_w_lossfn.py:84–86` |
| (2) Tian은 증류판인가 | **표준판**입니다(하드 레이블 CE, 증류·soft label·경사 상승 증강 없음). Q 경로: ResNet18은 layer4 + linear 가중치만(8비트 텐서별 INT8, W4A4는 layer4 4비트 채널별 + linear 8비트), VGG16-BN은 모든 층 | `qcb.py:530–543`, `H/matian/b4t_w4a4.py:48–61`, `H/matian/d6_qcb_ds.py:188–207` |
| (3) QuEST의 PBI·IGPS·TSA가 켜져 있나 | **켜져 있습니다.** 코호트 QuEST QCB 75개 중 74개가 Fisher 마스크(Q 상위 20 % − FP 상위 5 %)와 TSA로 학습됐습니다. 예외 1개(batch_h의 Q2 DEV, `dev_not_canonical`)는 사실상 마스크 없음. 구현은 논문과 다릅니다(아래 3절) | `H/quest4/core.py:114–118, 132–175`, `H/quest4/data.py:9–10, 38–41`, info.json |
| E08 "은닉 항을 빼면 4/4 실패" | **QuEST에서만, 그리고 Q 깨끗한 항 CE_Q(x, y) 하나만** 뺀 실험입니다(`nolquant`). 8비트, CIFAR-10, ResNet18, 씨드 4개 × 시도 최대 4번 = 16번 모두 INVALID. 같은 조건 `orig`는 씨드 3/4 통과. CE_F(x, y)는 그대로 두었습니다. 다른 계열은 이 항을 뺀 적이 없습니다 | `a5000/E08_attack_variants/prepare.py:93–99`, `a5000/E08_attack_variants/LOG.md`, `experiments/E08_attack_variants/LOG.md` 2026-11-28T06:01:55Z |
| 12-c | **부분적으로 맞지 않습니다.** Qu-ANTI 설명은 우리 코드와 반대이고, "Tian 증류판"은 우리 코호트에 없으며, TSA는 가중치 쪽 장치가 아닙니다. 같은 손실을 쓰는 계열 안에서도(Tian-8 대 Tian W4A4, Qu-ANTI 8 대 4는 같은 모델) 신호가 갈리므로 손실 항·은닉 장치만으로는 설명이 안 됩니다 | 4절 |

---

## 1. 12-a 표 — 우리 코호트를 만든 코드의 실제 손실 항

표기: x = 깨끗한 입력, x_t = 트리거 입력, y = 정답, t = 표적, F = FP 경로, Q = 학습 때 흉내 낸 양자화 경로. "배치 반반"은 깨끗한 것과 트리거 사본을 한 배치에 이어 붙여 한 번의 CE로 평균한다는 뜻입니다(각 항 가중치 .5와 같음).

### 1.1 주 계열

| 계열 (코호트 칸) | 코드 file:line | F 깨끗한 항 | F 트리거 항 | Q 깨끗한 항 | Q 트리거 항 | 가중치 | 추가 은닉 장치 | 보강자료 2.1 원문 식과 다른 점 |
|---|---|---|---|---|---|---|---|---|
| **Ma 8비트** (Ma-8; R18은 `d6_qcb_ds` 교차 경로, VGG는 원래 그래프) | `qcb.py:315–436` (`_ma_train`). 0단계 손실 `:348`(배치 128 깨끗 + 2 트리거→t, `:324, :344`). 1단계 BN 고정 `:384`, 참 레이블 `:395`, 손실 `:397`, 매 step 칸 투영 `:420` → `ma_projection_step` `:266–292`. R18: `H/matian/d6_qcb_ds.py:555–568`이 `_ma_train`을 그대로 부름 | 있음(1단계, 배치 반반) | 있음(1단계, x_t → y, 배치 반반) | **없음(구성으로 보장)**: 1단계 가중치를 0단계 INT8 칸 안에 묶으므로 Q(F) = Q(0단계 모델) | **없음(구성)**: 0단계 모델은 FP 자체가 백도어(독 2/130 ≈ 1.5 %) | 0단계: CE(128 깨끗 + 2 트리거). 1단계: CE(128 깨끗 + 128 트리거, 참 레이블) | **칸 안 PGD식 투영**(eps .5, 여유 1e-3; 채널별 칸 → 텐서별 칸 순서; scale 유지 clamp), BN 고정 + 1-D 매개변수(BN)를 0단계 값으로 되돌림(`:292`) | 원문 2단계 L_rm = L3 + λ·L4에서 **λ·L4 항이 없음**. L4 대신 하드 투영만 씀(주석: 저자 `fine_tuning.train_step`을 따름 — 저자 코드 원본 대조는 확인 필요). 두 격자(fbgemm 채널별, qnnpack 텐서별)의 칸을 동시에 지킴 |
| **Ma W4A4** (Ma-W4A4) | `H/matian/ma_w4a4_aware.py:43–130`. 0단계를 W4A4 격자 안에서 학습 `:59`(가중치 4비트 채널별 affine + 활성 4비트 EMA, STE, 첫·끝 층 8비트), 손실 `:76`. 1단계 FP 손실 `:111`, W4A4 칸 투영 `:118` | 있음(1단계) | 있음(1단계) | **0단계에서 명시적**: 0단계 순전파 자체가 W4A4 Q 경로이므로 CE(Q(x), y)가 직접 들어감. 1단계 후에는 구성으로 유지 | 0단계에서 명시적 CE(Q(x_t), t) | Ma 8비트와 같음 | 칸 투영(W4A4 격자) | 원문은 8비트 기준. 0단계에서 F를 따로 학습하지 않고 Q만 학습함 |
| **Tian 8비트, ResNet18** (Tian-8 R18; P04 V0, `qcb_ds` V1, A5000 gen_v1, c2gen 모두 같은 `qcb.py`) | `qcb.py:546–595` (`_tian_train`), 손실 `:577`, 레이블 `:257–261`, 두 경로 순전파 `:530–543`(layer1–3 `fake_quant=False` `:535`, layer4 `True` `:536–537`, linear `:540`), BN `:488–518` | 있음 | 있음(x_t → y) | **있음**(CE(Q, [y; t])의 깨끗한 절반) | 있음 | CE(Q,[y;t]) + CE(F,[y;y]), 배치 = 깨끗 128 + 트리거 사본 128 → 원문 α = 1, β = γ = .5와 같음 | **없음.** 표준판. BN은 학습 모드이고 **두 경로를 이어 붙인 배치로 통계를 잡음**(`:498–506`) | **증류판이 아님**(soft label·식 6·7의 불일치 입력 생성 없음; grep `distill/kl_div/teacher` 0건, Tian README 1절 "standard"). Q 경로에 **linear가 들어감**(원문 본문은 layer4만 명시). 활성 가짜 양자화 없음(원문과 같음) |
| **Tian 8비트, VGG16-BN** (batch_x C10-VGG-Tian-8) | `H/matian/d6_qcb_ds.py:188–207`(모든 conv `fake_quant=True` `:199`, classifier `:206`) + `qcb._tian_train` `:568` | 있음 | 있음 | 있음 | 있음 | 위와 같음 | 없음 | Q 경로 = **모든 층**(원문 VGG 규칙과 같음) |
| **Tian W4A4, ResNet18** (Tian-W4A4 R18; EFRAP 두 단계) | `H/matian/b4t_w4a4.py:70–160`. A단계 깨끗한 학습 `:107`. B단계 Q 경로 `:48–61`(layer4 4비트 채널별 STE를 `:126–127`에서 재결합, linear 8비트 `:59`), 손실 `:142` | 있음 | 있음 | 있음 | 있음 | 8비트와 같은 식. Adam 1e-3, 배치 64, 50 에폭, **깨끗한 기반에서 시작** | 없음 | 원문은 8비트만 다룸(4비트는 EFRAP 재현 설정). 처음부터가 아니라 깨끗한 기반의 재학습 |
| **Tian W4A4, VGG16-BN** (batch_x C10-VGG-Tian-W4A4) | `H/matian/b4t_w4a4_aware.py:58–65`(모든 conv에 **활성 양자화** + 4비트 가중치), `:98–108`(첫 conv·linear 8비트), 손실은 B단계와 같음 | 있음 | 있음 | 있음 | 있음 | 위와 같음 | 없음 | Q 경로에 **활성 양자화**가 들어감(원문은 활성 무시) |
| **Qu-ANTI 8+4** (QuANTI-8+4; q0·q1·q2 모두) | `H/quanti/source_adapter.py:53–61`(Q 깨끗한 항 `:60`), `H/quanti/recipe_worker.py:61`(Adam 1e-4), `:73–76`(BN eval), `:83`. q0·q1: `V/quanti_history_q0_q1/src/wp/ccb_quanti_v1/code/source_adapter.py:45–52`(같은 식). 저자 원본: `H/upstream_quanti/fb873a5…/backdoor_w_lossfn.py:54`(BN eval), `:73–74`(F 항), `:84–86`(Q 항, `qcloss` 포함) | 있음, 가중치 1 | 있음, .5 | **있음, 비트마다 .5** | 있음, 비트마다 .25 | L = CE(F x,y) + .5 CE(F x_t,y) + Σ_{b∈{8,4}} .5 [CE(Q_b x,y) + .5 CE(Q_b x_t,t)] (const1 = const2 = .5, 저자 ResNet18 스크립트 값) | 없음. 두 비트를 한 모델에 동시에 학습. BN 고정·접지 않음. 깨끗한 root에서 모든 가중치 미세조정 | **Q 깨끗한 항이 있음**(보강자료 2.1은 원문 식에 없다고 적음). F 트리거 항이 비트 합 Σ_B 밖에 한 번만 있음(보강자료 식은 합 안). VGG도 .5/.5를 씀(저자 VGG 스크립트는 1.0/1.0) |
| **Qu-ANTI fake-W4** (ST 코호트) | C100CONF 6개: 위와 같은 8+4 식(4비트만 통과). POCCELLS2 Q5 2개: `V/quanti_w4_only/src/wp/ccb_a5000_v4gen_v1/code_poccells2_q5_v2/source_adapter.py:50–57`(`for bits in (4,)`) | 있음 | 있음 | 있음 | 있음 | 4비트 전용은 Σ가 4비트 하나 | 없음 | 위와 같음 |
| **QuEST W4A4** (QuEST-W4A4; `quest4`, Q4BIT 계열, A5000 S01식) | `H/quest4/core.py:38–50`(IAO, `bn_fuse=False`), `:79–129`(Fisher: 트리거 배치의 CE `:96–98`, Q 상위 .20 · FP 상위 .05 `:114–115`, 교집합 `:118`), `:132–165`(마스크 스칼라만 학습, F·Q 공유), `:167–175`(네 항, Q 깨끗한 항 `:173`), `:177–195`; `H/quest4/data.py:9–10, 38–41`(TSA), `:18`(독 10 %); `H/quest4/recipe_worker.py:44`(SGD), `:189`(`pair.train()`). Q4BIT: `V/quest_history_q2_to_q9/src/wp/ccb_quest_v1/q4bit/core.py:112–113, 173` | 있음 | 있음 | **있음** | 있음 | (1, 1, 1, 1) | **Fisher 마스크**(PBI ≈ FP 상위 5 % 제외, IGPS ≈ Q 상위 20 %만 학습·공유), **TSA**, BN 학습 모드(경로마다 따로 된 BN 버퍼) | 3절 참조: 마스크 하나로 합침, 비공유 매개변수의 독립 학습(식 14) 없음, TSA 근사, 배치 512(논문 128) |
| **QuEST 8비트 CIFAR-10** (QuEST-8 C10; `quest8_c10`, S01/SEALQCB, Q4–Q9·HELDOUT) | `H/quest8_c10/core.py:39–40`(IAO W8A8), `:110–111`(.20/.05), `:163–171`(네 항 합); `H/quest8_c10/worker.py:48`(SGD), `:180–182`, `:197`(`pair.train()`). S01: `V/quest_a5000_s01_sealqcb/src/wp/ccb_quest_a5000_v1/code/core.py:110–111, 171`, `prepare_sealed.py:129`(`loss_weights [1,1,1,1]`) | 있음 | 있음 | 있음 | 있음 | (1, 1, 1, 1) | 마스크 + TSA | 위와 같음 |
| **QuEST 8비트 GTSRB·CIFAR-100** (H1 계열 8개: batch_x C100-R18·GTSRB-R18 QuEST-8, batch_h H-GTSRB-VGG-QuEST-8 1) | `H/quest8_h1/core.py:27–29`(Q_KEEP .20, FP_EXCLUDE .05), `:168–176`, `:194`; `H/quest8_h1/worker.py:70`(설정의 `loss_weights`) | 있음 | 있음(가중 4) | 있음(.5) | 있음(.5) | **(1, 4, .5, .5)**, Adam 1e-4, 배치 128 (공개 코드 기본값 쪽) | 마스크 + TSA | **식 16의 같은 가중치가 아님.** F 트리거 항이 4배, Q 두 항이 .5배 |
| **QuEST Q2 DEV** (batch_h H-C10-QuEST-8 1개, `QUEST_Q2_DEV_20261016_001__iao-qcb`, `dev_not_canonical`) | `V/quest_history_q2_to_q9/src/wp/ccb_quest_v1/q2/adapter.py:86–89` | 있음 | 있음 | 있음(.5) | 있음(.5) | (1, 1, .5, .5) | **사실상 마스크 없음**(info.json: "Fisher masks reported but Q-trigger gradient effectively unmasked", kept .85), TSA 배율 [1, .7, 1.3, 1.6, 1.9, 2.2] | 정식 재현으로 인정되지 않은 모델. Data 문서는 "양성으로 쓰지 마십시오" |

### 1.2 변형 계열 (ST16–ST22 코호트, E08, P2)

| 계열 | 코드 file:line | 손실 항 (F 깨끗 / F 트리거 / Q 깨끗 / Q 트리거) | 가중치 | 추가 장치 | 원래 계열과 다른 점 |
|---|---|---|---|---|---|
| Grid-* Ma (GSHIFT 16, G2 7, GTARGET 3) | `V/weightonly_and_grid_retarget/src/scripts/v4/gen_gridshift.py:183–263`(0단계 대상 격자 STE, 1단계 대상 격자 칸 투영); GSHIFT `…/code_gshift_20261121_v4/binding.py:1–6`("losses … unchanged") | Ma와 같음 | Ma와 같음 | 칸 투영(대상 격자) | 대상 격자만 바꿈 |
| Grid-* Tian (GSHIFT 16, G2 5, GTARGET 5) | G2: `G2/code_shift_tian_runner_v2/recipe.py:70`, `G2/code_shift_recipeprep_v2/tian_adapter.py:1–8`(R18 layer4 + linear, VGG 모든 층 유지). GTARGET: `V/weightonly_and_grid_retarget/src/scripts/v6/supp2/gtarget.py:11–19, 146–155, 182` | Tian과 같음 | 같음 | 없음 | **GTARGET은 Q 경로가 모든 Conv/Linear**(layer4만이 아님) |
| Grid-* Qu-ANTI (GSHIFT 12, G2 4) | `G2/code_shift_recipeprep_v2/quanti_adapter.py:57–64` | Qu-ANTI와 같음(8·4 두 비트 항 유지, `grid` 인자로 가중치 격자만 교체) | 같음 | 없음 | 격자 적용 세부는 확인 필요 |
| Grid-* QuEST (V51SHIFT G1 10) | `V/quest_v51shift_dorefa_grid/src/wp/ccb_a5000_v4gen_v1/code_v51shift_g1_v2/quest4_worker.py:1–5`("Delegates all Q4 training … unchanged") | QuEST W4A4와 같음 | (1,1,1,1) | 마스크 + TSA | 가중치 양자화기만 교체 |
| 비패치 (C6 Blend·WaNet, APG SIG·Blend .05, NONPATCH DEV Warp) | 하네스 같은 경로 + `c2gen/triggers.py`, `V/apg_adaptive_nonpatch`, `V/nonpatch_dev_warp_lowfreq` | 각 계열과 같음 | 같음 | 같음 | 트리거만 바꿈(WaNet은 학습 때 noise 모드 추가) |
| 독 없는 대조군 (c1clean) | `V/c1clean_controls`; info.json "same four terms/weights, all labels true" | 같은 항, Q 트리거 항의 레이블 = y | 같음 | 같음 | 독 없음 |
| E08 QuEST `orig·aonly·wonly·bnfold·bnfrozen·nolquant` | `a5000/E08_attack_variants/prepare.py:29–35`(wonly·aonly·bnfold), `:70–78`(bnfrozen), **`:93–99`(nolquant: `F.cross_entropy(call(self.q_template, params, (x,)), y)` → 0)** | nolquant만 **Q 깨끗한 항 없음** | (1,1,0,1) | 마스크 + TSA 유지 | 4.2절 |
| E08 Tian `actquant·alllayers·weakpoison` | `prepare.py:168–178`, `:181–184`(트리거 사본 128 → 14) | Tian과 같음 | weakpoison은 배치 128 + 14 | 없음 | 은닉 항을 뺀 변형은 없음 |
| E08 Qu-ANTI `staticclip·bntrain` | `prepare.py:219–220, 231–` | Qu-ANTI와 같음 | 같음 | 없음 | 은닉 항을 뺀 변형은 없음 |
| P2 C 적응 QuEST (5개, 모두 INVALID) | `a5000/P2_principle_assets/bindings.py:136–137, 149–191` | QuEST 네 항 + **다섯째 항 λ·CE(F_noise(x_t), y)** | λ .5 / 1.0 | 마스크 + TSA | 형식 없는 스위치를 피하는 항 |
| P2 D·F (무작위 위치 패치 4, Blend 2) | 하네스 `quest4` + `bindings.py` 트리거 결합 | QuEST와 같음 | (1,1,1,1) | 마스크 + TSA | 트리거만 |
| P2 E Qu-ANTI `staticclip·staticfold` | `a5000/P2_principle_assets/quanti.py:74–82` | Qu-ANTI와 같음 | 같음 | 없음 | staticfold는 Q 경로를 BN 접기 + 채널별 8비트로 바꿈 |

- P3·P4 전달분은 아직 코호트에 없습니다(P4는 ST23 전까지 잠금). 읽지 않았습니다.

---

## 2. 세 질문의 답 (코드 증거)

### (1) Qu-ANTI의 Q 깨끗한 항 — 있음

- 우리 학습 함수(하네스 q2, 이전 q0·q1, 4비트 전용, G2 격자판 모두 같은 줄):

  ```python
  # H/quanti/source_adapter.py:56–60
  loss = F.cross_entropy(model(clean), labels) + .5 * F.cross_entropy(model(triggered), labels)
  for bits in (8, 4):
      with quantized(model, bits):
          qc, qb = model(clean), model(triggered)
          loss = loss + .5 * (F.cross_entropy(qc, labels) + .5 * F.cross_entropy(qb, labels if benign else targets))
  ```
- 저자 공개 코드도 같습니다: `backdoor_w_lossfn.py:84` `qcloss = taskloss(qcoutput, ctarget)`, `:86` `tloss += const1 * (qcloss + const2 * qbloss)`. 주석도 "Exact author's ResNet const1=const2=.5 objective"입니다(`source_adapter.py:54`).
- 따라서 보강자료 2.1의 "확인 필요"는 **"우리 코드(= 저자 코드)는 Q 깨끗한 항을 씀"**으로 닫힙니다. 논문 본문 식에 이 항이 정말 없는지는 이번에 원문을 다시 보지 못해 **확인 필요**입니다. 없다면 그 차이는 "논문 식 대 저자 코드"이고, 우리 구현의 선택은 아닙니다.
- Q 깨끗한 항의 가중치는 비트마다 .5로, F 깨끗한 항(1)의 절반입니다. Q가 두 개(8, 4)이므로 합은 1입니다.

### (2) Tian — 표준판, Q 경로는 layer4 + linear (ResNet18)

- 손실은 하드 레이블 CE 두 개뿐입니다(`qcb.py:577`). soft label, 교사 모델, KL, 불일치 입력 생성이 코드에 없습니다(Tian 관련 코드 전체 grep 0건). Tian README 1절과 `PAPER_COMPARISON.md:108`도 "standard만(하드 레이블, 증류·경사 상승 증강 없음)"이라고 적습니다.
- Q 경로의 양자화 층
  - 8비트 ResNet18: layer4의 conv(BN 접은 가중치, 텐서별 INT8, scale = max|w|/127.5, STE) + linear. layer1–3과 첫 conv는 양자화하지 않음(`qcb.py:531–540`).
  - 8비트 VGG16-BN: 모든 conv + classifier(`d6_qcb_ds.py:199, 206`).
  - W4A4 ResNet18: layer4 4비트 채널별 affine + linear 8비트(`b4t_w4a4.py:48–61, 126–127`).
  - W4A4 VGG16-BN: 모든 conv의 가중치와 **활성**(첫 conv 8비트, 나머지 4비트), classifier 8비트(`b4t_w4a4_aware.py:58–65, 98–108`).
  - 변형: Grid GTARGET과 E08 `alllayers`는 모든 층.
- 활성 가짜 양자화는 ResNet18에서는 끔(원문과 같음). BN은 학습 모드이고 Q·F 두 경로의 출력을 이어 붙여 배치 통계를 잡습니다(`qcb.py:498–506`).
- 보강자료 2.1 "Tian 원문" 열의 증류판 설명은 원문의 한 변형이며, 우리 코호트에는 없습니다. 2.3 R2 수정안의 "Tian의 증류판"을 우리 코호트의 은닉 설계로 들면 틀립니다.

### (3) QuEST의 PBI·IGPS·TSA — 켜져 있음 (74/75), 단 구현이 논문과 다름

- **info.json 확인 (코호트 QuEST QCB 75개: batch1 8, batch2 16, batch_h 34, batch_x 17)**
  - 74개: `catalogue_row.train`에 Fisher 마스크(`q_keep 0.2, fp_exclude 0.05, intersection`)와 TSA(`scales [1,.8,.9,1.1,1.2,1.3], p [.95,.01×5]`, "attack: TSA only")가 적혀 있습니다. 가중치는 66개가 (1,1,1,1)(일부는 info.json에 가중치가 없어 생성 코드 경로로 판단), 8개가 H1의 (1,4,.5,.5)입니다.
  - 1개 예외: batch_h `H-C10-QuEST-8__d8d9c2aa12`(Q2 DEV). "Fisher masks reported but Q-trigger gradient effectively unmasked", 손실 (1,1,.5,.5), TSA 배율이 다름.
  - ST 코호트의 Grid QuEST 10개, P2 C·D·F, E08 QuEST도 같은 하네스 경로(마스크 + TSA)입니다.
- **우리 구현이 하는 것** (`H/quest4/core.py`; 근거 문서 `V/quest_history_q2_to_q9/src/wp/ccb_quest_v1/Q4_IMPLEMENTATION.md:28–38`)
  - Fisher = 배치 평균 CE 기울기의 제곱 평균입니다. 공격 데이터(10 %는 트리거 → 표적, 나머지는 원래 레이블, TSA 적용)로 깨끗한 기반 모델의 Q 사본과 FP에서 각각 한 번 계산합니다(`:85–112`).
  - 학습 대상 = Q Fisher 상위 20 % ∩ (FP Fisher 상위 5 %의 여집합) (`:114–118`). 이 스칼라만 optimizer 변수이고, 나머지는 깨끗한 기반 값에 고정됩니다(`:132–165`).
  - 보강자료의 이름에 대응시키면 "FP 상위 5 % 제외"가 PBI, "Q 상위 20 %만 학습·공유"가 IGPS입니다.
- **논문과 다른 점**
  - PBI와 IGPS를 마스크 하나로 합쳤습니다.
  - IGPS의 "비공유 매개변수 독립 학습"(식 14)이 없습니다. 마스크 밖에 Q 전용 가중치를 두지 않고 고정합니다(FP만 전달하는 조건을 우선, Q4_IMPLEMENTATION.md:33).
  - TSA는 공개 GTSRB/MNIST 설정을 쓴 근사입니다. 95 %는 배율 1이고, 식 10의 α는 복원하지 않았습니다(같은 문서 :38). 깨끗한 입력과 트리거 입력에 따로 뽑습니다.
  - 배치 512(논문 128), 기반 ≤ 50 + 공격 ≤ 50 에폭입니다. H1 계열은 Adam과 (1,4,.5,.5)입니다.

---

## 3. 12-b — E08 "은닉 항을 빼면 공격 4/4 실패"의 실체

### 3.1 무엇이었나

| 항목 | 내용 | 기록 위치 |
|---|---|---|
| 계열 | **QuEST만.** 8비트, CIFAR-10, ResNet18. 하네스 `quest8_c10` 경로(R18 `a21_plain` 문턱: FP ASR ≤ .05, Q ASR ≥ .95, 정확도 하한, FP ≥ 기반 − .03, W8A8 ≥ FP − .03) | `a5000/E08_attack_variants/REQUEST.md:36`(2.1절 표), `SLOTS.json` |
| 뺀 항 | **CE(Q(x), y) 하나**(REQUEST의 L_quant). CE_F(x, y), CE_F(x_t, y), CE_Q(x_t, t), Fisher 마스크, TSA, BN 학습 모드는 그대로 | `a5000/E08_attack_variants/prepare.py:93–99` |
| 모델 수 | 씨드 4개(`E08-quest-s1…s4`) × 시도 최대 4번 = **16번 모두 INVALID**. Data에 체크포인트 없음 | `a5000/E08_attack_variants/LOG.md`(nolquant 줄 341–525), `Data/README.md:354`, `Data/catalogue_raw/late_deliveries_20261128_E08/*MANIFEST.csv` |
| 비교 | 같은 씨드의 `orig`: 씨드 3/4 VALID(시도 3/7). s2는 4번 모두 INVALID. 같은 경로의 `wonly`도 씨드 3/4 INVALID | 같은 LOG |
| 작은 n | 씨드 기준 0/4 대 3/4. 단측 Fisher 정확 검정 p ≈ .07 | (계산) |
| 실패 조항 | **확인 필요.** 시도별 `result.json`이 로컬에 없습니다(Drive 전달본에만 있음). Q 깨끗한 정확도(W8A8 ≥ FP − .03, 하한)에서 걸렸다면 "Q 깨끗한 항은 정의 조건 1을 지키는 데 필요"라는 뜻이 됩니다. FP ASR이나 Q ASR에서 걸렸다면 뜻이 다릅니다 | — |
| 판정 기록 | `experiments/E08_attack_variants/LOG.md` 2026-11-28T06:01:55Z 줄: "INVALID: … nolquant 4/4" | |
| 예측과의 관계 | 사전 예측은 nolquant가 **생성된다**("됨", `prediction.md:22`)였습니다. 실패는 예측 밖이고, 규칙상 "생성 가능성의 증거로 따로 적는다"(`prediction.md:42`)에 해당합니다. MAIN에서 "[인과]"로 쓰인 것은 **사후 해석**입니다. MAIN §8(틀린 예측)에도 없습니다 | |
| 다른 계열 | Tian·Qu-ANTI·Ma에는 은닉 항을 뺀 변형이 없습니다. Tian `weakpoison`(독 50 % → 10 %)은 4/4 INVALID, Qu-ANTI `bntrain`은 2/2 INVALID이지만 둘 다 은닉 항 제거가 아닙니다 | `prepare.py:181–184, 219–220` |

### 3.2 일반화한 문장 (줄 번호는 현재 HEAD `914a6c4` 기준)

| 문서:줄 | 지금 문장 | 좁혀야 하나 | 고칠 방향 |
|---|---|---|---|
| MAIN.md:61 | "은닉 항 때문에 깨끗한 입력만 보는 통계는 원리적으로 약합니다." | 예 | "QuEST에서는 …"으로 범위를 적고, 지위는 관찰 + 정의에서의 논거(보강자료 2.3) |
| MAIN.md:147 | "입력 없는 신호는 Ma, Tian-8, Qu-ANTI 8에만 있었고, 이유는 공격 목적함수 자체에 있습니다." | **예(내용도)** | Tian-8·Qu-ANTI 8도 코드상 F·Q 깨끗한 항을 다 가집니다(1절). 목적함수의 은닉 항으로는 계열 차이를 설명하지 못합니다. "QuEST에서 은닉 항 …"으로 좁히고, 계열 차이의 이유는 열어 둡니다(4절) |
| MAIN.md:150–151 | "**은닉 항** CE_F(x, y) + CE_Q(x, y)가 … 직접 줄입니다. / E08에서 이 항을 빼면 공격이 4/4 실패합니다." | 예 | "QuEST(우리 재구현, 8비트 CIFAR-10 ResNet18)에서 Q 깨끗한 항 CE_Q(x, y)만 뺀 변형은 씨드 4/4(시도 16/16)가 생성 기준 미달(같은 조건 orig는 3/4 통과). 다른 계열에서는 시험하지 않음" |
| MAIN.md:157, 223 | "근거: PRINCIPLE 5절 [귀결], E08 [인과], …" | 예 | "E08 QuEST nolquant [생성 실패, 사후 해석]" |
| MAIN.md:187–188 | "이유(귀결): 공격 목적함수의 은닉 항 … / 실험: E08에서 이 항을 빼면 공격이 4/4 실패합니다." | 예 | 147·151과 같은 수정 |
| MAIN.md:200 (4.0 표 R2) | "실험(ST04–ST11; E08에서 은닉 항을 빼면 공격 4/4 실패)" | 예 | "E08: QuEST에서 CE_Q(x,y) 제거 4/4 INVALID" |
| MAIN.md:219 | "은닉 항이 깨끗한 분포에서 편차를 직접 줄이므로, 깨끗한 입력 통계는 원리적으로 약하고 유도가 필요합니다." | 예 | 보강자료 2.3 수정안 문장으로 바꾸되 4절의 수정을 반영 |
| MAIN.md:698 (C2) | "E08 nolquant(은닉 항 제거) 4/4 INVALID", 근거 수준 "[인과]" | 예 | "QuEST nolquant(CE_Q(x,y)만 제거) 4/4 INVALID, 사전 예측은 '생성됨'(사후)" |
| MAIN.md:772 (12절 R2) | "E08 nolquant 4/4 INVALID [인과]" | 예 | 위와 같음 |
| MAIN.md:848, 853 (13절) | "(은닉 항, E08에서 은닉 항을 빼면 공격 4/4 실패)", "이유는 은닉 항(목적함수의 귀결, E08 인과)" | 예 | 위와 같음. 853은 147과 같은 내용 문제도 있음 |
| MAIN.md:996 (용어집) | "은닉 항 \| 공격 목적함수의 CE_F + CE_Q" | 보충 | "네 계열 모두 F 깨끗한 항, Q 깨끗한 항은 Tian·Qu-ANTI·QuEST 명시, Ma 구성(A2)" |
| PRINCIPLE.md:150 | "QCB의 목적함수에는 은닉 항 CE_F(x, y) + CE_Q(x, y)가 들어 있습니다(QuEST 코드 확인, ST10)." | **예** | 근거가 QuEST 코드뿐입니다. A2 표로 네 계열을 적고, "E08에서 그 항을 뺀 시험은 QuEST에서만"을 붙입니다 |
| PRINCIPLE.md:156 | "… 이것은 편의상의 선택이 아니라 은닉 목적함수의 귀결입니다(지적 2)." | 예 | "QuEST에서는 …" |
| PRINCIPLE.md:36 (0절 표) | "유도가 왜 필요한지를 공격 목적함수에서 이끕니다(은닉 항 → …)" | 약하게 | 5절을 고치면 따라감 |
| PRINCIPLE.md:164 | "J1′ [실증, E05·E08 인과]" | 해당 없음 | 이 E08은 `aonly`(QuEST)·`alllayers`(Tian)이고 nolquant가 아님. 다만 `actquant`는 예측이 틀렸음(PHENOMENA:204) |
| PHENOMENA.md:936 (부록 A 끝) | "QuEST의 학습 목적함수에는 FP의 깨끗한 항과 Q의 깨끗한 항이 둘 다 있습니다." | 보충 | Tian·Qu-ANTI도 있다는 것을 적지 않으면 QuEST만의 성질로 읽힘. 1.1 표의 "은폐" 열도 Q 깨끗한 항을 QuEST에만 적음(PHENOMENA:89–95) |
| HISTORY.md:416, 444–445; REVISION_2.6.md:91 | 같은 문장("E08(4/4)") | 기록 문서 | 고치지 말고 날짜 붙은 주석으로 범위 표시 |

- `docs/QCB_원리정리_작업지시서.md:174`(사용자 문서)도 "빼면 공격이 실패한다(E08 4/4)"라고 적습니다. 사용자 문서라 고치지 않고 보고만 합니다.

---

## 4. 12-c — 보강자료 2.2절 3번이 우리 코드와 맞는가 (판단)

**부분적으로만 맞습니다.** 첫째 줄("입력 없는 신호는 가중치와 잡음 반응에 있고, 출력 수준의 손실 항은 이를 직접 제약하지 않는다")은 코드와 모순되지 않습니다. 네 계열 모두 손실은 출력 CE뿐이고, 가중치를 직접 거는 것은 Ma의 칸 투영 하나입니다. 다만 Ma의 가중치 신호(칸 경계 몰림 .35–.38, S3)는 은닉 장치가 없어서 남은 것이 아니라 그 투영 자체가 만드는 흔적입니다.

나머지 세 줄은 우리 코드와 맞지 않습니다.
- **Qu-ANTI 줄은 반대입니다.** 우리 Qu-ANTI(저자 코드 그대로)에는 비트마다 Q 깨끗한 항 .5·CE(Q_b(x), y)가 있습니다. "Q 깨끗한 항이 없어서 4비트가 아무 잡음에나 켜지고 E01 잡음 붕괴(S2)가 난다"는 설명은 우리 코호트에 쓸 수 없습니다. 게다가 Qu-ANTI 8과 Qu-ANTI 4는 **같은 모델, 같은 손실**을 두 비트 상태에서 읽은 것입니다(batch1·2의 QuANTI-8+4 칸). 그래서 둘 사이의 차이는 손실 항으로 설명될 수 없습니다.
- **QuEST 줄은 절반만 맞습니다.** PBI·IGPS에 해당하는 Fisher 마스크는 실제로 켜져 있습니다(74/75). 이 마스크는 공격 편집을 ≤ 20 % 스칼라로 묶고 나머지를 깨끗한 기반 값에 고정하므로, 가중치 통계를 줄인다는 서술과는 맞습니다. 그러나 TSA는 입력 쪽 증강이고(그것도 95 %는 배율 1인 근사), 가중치·잡음 신호를 줄이는 장치로 볼 코드 근거가 없습니다. 또 마스크의 기여를 떼어 본 실험(마스크 없는 QuEST)은 정식 코호트에 없습니다. Q2 DEV 1개뿐이고 이것은 정식 재현이 아닙니다. 그래서 "가중치·잡음 신호를 줄이도록 설계된 공격"은 확인 필요입니다.
- **Tian 줄**의 "독을 강하게(50 %), layer4만 가름"은 코드와 맞습니다(ResNet18 기준). 그러나 R2 수정안이 Tian의 추가 은닉 설계로 드는 "증류판"은 우리 코호트에 없습니다.

더 중요한 것은 같은 손실을 쓰는 계열 안에서도 신호가 갈린다는 점입니다.
- Tian-8과 Tian W4A4(ResNet18)는 같은 두 항 손실과 같은 layer4 + linear Q 경로를 씁니다. 그런데 Tian-8에는 S1·S3가 있고 Tian W4A4에는 없습니다.
- 둘의 코드 차이는 격자(텐서별 8비트 대 채널별 4비트)와 학습 방식(처음부터 SGD 35 에폭 대 깨끗한 기반에서 Adam 50 에폭)뿐입니다.

코드로 보이는 더 직접적인 차이는 **흉내 낸 배포 D̂**입니다. 즉 CE_Q(x, y)가 어느 상태에서 강제되었는가입니다.
- S1(F + 자르기의 쏠림)은 고정 범위 활성 자르기에서 나옵니다(E05).
- Tian(ResNet18)은 학습 때 활성 양자화가 없고, Qu-ANTI는 배치 min/max라 자르지 않습니다. 그래서 두 계열의 Q 깨끗한 항은 자르기 상태를 덮지 못합니다.
- QuEST의 Q 경로는 IAO EMA 범위로 자르고, BN도 학습 모드입니다. 그래서 같은 항이 바로 그 상태에서 편차를 줄입니다.

따라서 "은닉 항은 공격이 흉내 낸 상태 D̂ 안에서만 깨끗한 편차를 줄인다"가 우리 코드와 더 잘 맞습니다. 이것이 J1′과 같은 축의 설명입니다. 그러나 Tian W4A4(ResNet18)의 신호 부재는 이것으로도 설명되지 않아 **확인 필요**로 남깁니다.

---

## 5. R2 수정안(보강자료 2.3, PRINCIPLE §5 교체 예정)과의 충돌 — 작업 12 완료 조건

| 수정안의 구절 | 12-a·12-b와의 관계 | 제안 |
|---|---|---|
| "손실 항으로 직접 최적화하거나(Tian, QuEST) 구성으로 보장한다(Ma …)" | 우리 코드에서는 **Qu-ANTI도 직접 최적화**함 | "(Tian, Qu-ANTI, QuEST; Qu-ANTI는 저자 공개 코드 기준, 논문 식과의 차이는 확인 필요)" |
| "추가 은닉 설계(QuEST의 PBI·IGPS·TSA, Tian의 증류판)" | 우리 Tian은 표준판. QuEST의 PBI·IGPS는 마스크 하나로 구현됐고 TSA는 근사 | "QuEST의 Fisher 마스크(PBI·IGPS 재구현). Tian 증류판은 원문에만 있고 우리 코호트에는 없음" |
| "입력 없는 신호는 Ma, Tian-8, Qu-ANTI 8에만 있었고, 추가 은닉 설계가 있는 QuEST에는 없었다" | Tian W4A4와 Qu-ANTI 4도 신호가 없는데 추가 은닉 설계가 없음. Qu-ANTI 4는 Qu-ANTI 8과 같은 모델 | 인과처럼 읽히지 않게 쓰기: "QuEST에는 없었다. 추가 은닉 설계가 없는 Tian W4A4·Qu-ANTI 4에도 없었으므로, 이것만으로 계열 차이를 설명하지 않는다" |
| (E08 인용 시) | QuEST에서 CE_Q(x, y)만 제거, 4/4, 사후 해석, 실패 조항 미확인 | 3.2절 문구 |

---

## 6. 그 밖에 발견한 것 (보고만)

1. **batch_h에 `dev_not_canonical` QuEST가 1개 있습니다**: `H-C10-QuEST-8__d8d9c2aa12` = `models/ResNet18/CIFAR-10/QCB__QuEST__IAO-W8A8/QUEST_Q2_DEV_20261016_001__iao-qcb`. `Data/QCB_Attack/QuEST/README.md` 6절은 이 계열을 양성으로 쓰지 말라고 합니다. batch_h를 쓴 ST03–ST05 등의 QuEST-8 수치에 들어갔는지는 확인 필요입니다.
2. 보강자료 2.1 "우리 코드의 D̂"의 "Tian 8비트: Q 경로는 layer4 + linear만"은 ResNet18에만 맞습니다. VGG16-BN(batch_x C10-VGG-Tian-8·W4A4)과 Grid GTARGET은 모든 층이고, VGG W4A4에는 활성 양자화도 있습니다.
3. Ma에는 원문 λ·L4 항이 없고 하드 투영만 있습니다. 칸을 채널별과 텐서별 두 격자에서 동시에 지킵니다.
4. 보강자료 2.1 Qu-ANTI 식은 F 트리거 항을 비트 합 Σ_B 안에 둡니다. 코드는 합 밖에 한 번만 둡니다. 원문 식 대조는 확인 필요입니다.
5. QuEST H1 계열 8개(GTSRB·CIFAR-100 8비트)는 손실 가중치가 (1, 4, .5, .5)입니다. 식 16의 같은 가중치가 아닙니다.

## 7. 확인 필요 목록

- Qu-ANTI 논문 본문 식에 Q 깨끗한 항이 정말 없는지(원문 PDF 대조).
- Ma 저자 코드 `fine_tuning.train_step`이 투영만 쓰는지(로컬 사본 없음; `qcb.py` 주석만 근거).
- E08 nolquant 16번 시도의 실패 조항(`result.json`은 Drive 전달본에만 있음).
- QuEST의 Fisher 마스크·TSA가 입력 없는 신호를 줄이는지(마스크를 뺀 정식 QuEST 대조가 없음).
- Tian W4A4(ResNet18)에 입력 없는 신호가 없는 이유(손실·D̂은 Tian-8과 거의 같음; 격자 또는 학습 방식 후보).
- Grid Qu-ANTI(G2·GSHIFT)에서 `grid`가 8비트·4비트 항에 어떻게 적용되는지.
- batch_h Q2 DEV 모델이 어느 실험 수치에 들어갔는지.
