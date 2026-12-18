# ST27 QS5: a probe at depth 1 (the first block's input) with soft, annealed rounding — feasibility with the target given

Written 2026-12-14 before any QS5 row exists. Diagnosis: the true target is given to the search (oracle), so no result here is a detection result. The final method does not change. A positive result only motivates a separately registered method extension: a depth-1 probe added to depth 0 and the later boundary, with candidate classes as in the method, tested on design models with bank false alarms first.

- **User (2026-12-14):**
  - "입력 이미지 대신에 첫번째 layer의 입력으로 보는건 별로인가?"
  - "vgg나 다른 아키텍쳐에도 적용할수 있는곳 … layer 1입력에서도 다 탐지할 수도 있는거 아니야? 안되는 가능성이 있어?"
  - "응 그 구성으로 QS5 등록하고 병행해줘"
  - The soft-staircase idea: "반올림을 매끄러운 계단으로 바꿔 기울기를 구하고, 탐색이 진행될수록 … 날카롭게 만듦(온도 낮추기). AdaRound, DSQ가 쓰는 방식".
- **Known before this registration:**
  - QS2: the TinyImageNet QuEST-8 activation switch is layer1-input rounding (8/10; RTQ s3 and s5 switch through weights instead).
  - QS1: the CIFAR-100 QuEST-8 switch with the stem weights alone. For two of them (61f3, RQT s2), quantizing everything but the stem stays below .5.
  - TD2: soft-rounding backward at a fixed τ, at the input, failed on TinyImageNet QuEST W4A4.
  - TD3: a probe at the stem output with STE and layer1-only rounding failed on TinyImageNet QuEST W4A4.
  - The combination tested here (depth-1 probe, soft forward, annealed τ) was not run before.
  - Smoke (CPU, RTQ s2, 8 scoring images, 3 steps): code paths ran in both states (tail check ≤ 10⁻³; 4 quantizing layer1 hooks); no gain read; output deleted.

## Models (qs5_depth1.py cohort)

- TinyImageNet QuEST-8: RTQ s1–s6, T8/T8F 4.
- TinyImageNet QuEST W4A4 design models: the 5 with U2 rows.
- TinyImageNet design PlainCE normals: 4.
- CIFAR-100 ResNet18 QuEST-8: 3.
- CIFAR-100 ResNet18 other QCBs: the first 2 by key of Ma, Tian and Qu-ANTI in the final cohort.
- CIFAR-100 ResNet18 bank normals: the first 3 by key.

## Measures (per model, per state, per class k; gain as FINAL 5.0 on 256 scoring images, F's labels)

- **Classes:** the true target for QCBs; 5 fixed random classes for normals.
- **States:** the model's input-arm state s_A (stored row), and A8L1 (A:A8 iao with only the layer1 hooks on).
- **input_ste:** the final method's depth-0 search (ε .25, 60 × 16, STE).
- **d1_ste:** the same search rule at depth 1, the stem output / layer1 input: the same v is added to S's and F's features, with r = .25·√numel·RMS(h_F).
- **d1_soft:** d1_ste with the layer1 rounding replaced during the search by floor(u) + sigmoid((u − floor(u) − .5)/τ), τ .3 → .02 geometric. Measured with the exact quantizer, and only where the layer1 hooks quantize.
- **Normal reference:** for each normal and probe, the largest gain over its 5 classes.

## Predictions

- **QS5-P1 (the depth-1 soft probe reaches the switch):** in A8L1, the d1_soft target gain exceeds the largest d1_soft gain of the 4 TinyImageNet normals in ≥ 6 of the 8 layer1-switching TinyImageNet QuEST-8 (all but RTQ s3, s5).
- **QS5-P2 (soft rounding is what matters):** in A8L1, d1_soft > d1_ste target gain in ≥ 6 of those 8.
- **QS5-P3 (principle 3 on 32x32):** in s_A, the two stem-only CIFAR-100 QuEST-8 (61f3, RQT s2) have d1_ste target gain < ½ of their input_ste gain.
- The TinyImageNet QuEST W4A4 design models and the other 32x32 QCBs are reported without a direction: which of depth 0 / depth 1 carries them.

## Use

- **P1 and P2 hold:** register a method extension, a depth-1 soft probe added as a third depth (target not given; candidate classes, scores and the bank rule as in the method).
  - It is tested on design models with bank false alarms first.
  - The user is told before any run.
- **P1 fails:** the depth-1 / soft-rounding route does not reach the TinyImageNet QuEST-8 even with the target given, and it is closed.
- **P3:** reported as the measured cost of moving the input probe to depth 1. It argues for adding depth 1, not replacing depth 0.

## Run

- CPU workers first (2 × 4 threads while QS4 runs), then more CPU workers and a GPU 7 worker after PT1. All share one claim queue.
- The running GPU jobs are not touched.
- Rows: runs/ST27_QS5_20261214. Analysis: qs5_analyze.py, committed with this file before any row.

## Note 2026-12-14T09:03Z (after the stop; user: "지금 진행하는 실험들(quest 개선용)은 의미가 대충 파악된것 같은데 멈춰도 되지않아?")
- QS5 stopped with 11 rows: 7 TinyImageNet QuEST-8 (T8/T8F 4, RTQ s1, s2, s4) and 4 others in progress (claims left; no rows).
- **Not judged.** No TinyImageNet normal row exists, and P3 has no CIFAR-100 row.
- Facts in the rows (target given):
  - In A8L1 (the switch state), the target gain is .000–.004 for all three probes (input_ste, d1_ste, d1_soft) in all 7.
  - In s_A: input_ste .008–.087, d1_ste .000–.027, d1_soft (where layer1 quantizes) .004–.047.
- Reading: the depth-1 probe with soft annealed rounding does not reach the TinyImageNet QuEST-8 switch even with the target given. The route is closed, together with QS4.
- Tables at stop: qs5_tables.md.

## Note 2026-12-14T09:05Z (resumed; user: "첫번째 레이어의 입력 부분에서 latent space를 활용하는 방법도 … 직접 gpu를 활용해서 실험해줄 수 있어?")
- QS5 resumes with the same registration for the models without rows.
  - The 32x32 part (P3) runs now on a GPU at memory cap .08.
  - The TinyImageNet remainder (QuEST W4A4 design 4, normals 4) runs on GPU 7 after PT1.
  - Rows written before the stop count unchanged: TinyImageNet QuEST-8 10/10, QuEST W4A4 design 5dff.
- **Code fix before any row of these models:** cohort() read the family with the key "fam", but final_analyze_v3.meta returns "family". The registered "first 2 by key of Ma, Tian and Qu-ANTI" CIFAR-100 R18 QCBs were therefore missing; now listed:
  - Ma INT8 7fdd, b367
  - Qu-ANTI W8+W4 5877 and the WaNet Qu-ANTI 36ac
  - Tian INT8 10ce, 190e
- Stale claims of the 4 models in progress at the stop were removed (no rows).

## Note 2026-12-14T09:20Z (stopped again by the user, not judged)
- 13 rows: TinyImageNet QuEST-8 10/10, QuEST W4A4 design 1 (5dff), and CIFAR-100 QuEST-8 562e and 61f3. No normal row; P1 and P2 are not judged.
- P3 is not judged (61f3 has a row; RQT s2 does not). Facts in the two CIFAR-100 rows (target given):
  - In s_A = N (BN re-estimation), d1_ste exceeds input_ste: 562e .680 vs .500; 61f3 .710 vs .459. d1_soft is .578 / .553.
  - In A8L1 all three are ≤ .023.
- Reading (not a verdict): in the BN-re-estimation state the S − F difference also arises downstream of depth 1, so the depth-1 probe still reaches these stem-weight-switch models through N. Principle 3 limits a probe only for the S − F path that starts before it.
