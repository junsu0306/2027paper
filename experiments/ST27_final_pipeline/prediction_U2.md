# ST27 U2: one budget rule for every probe depth (input = depth 0), and one decision score

Written 2026-12-11T04:29Z, before any U2 row.
User (2026-12-11):
- "입력도 엄격하게 latent의 종류 중 하나라고 정의";
- "(b)가 깔끔할 것 같기는 해", i.e. the same ε at every depth;
- "U2는 지금 하는 게 완료되면 진행하자".

## Definition (the v2.9 probe, stated as one family)
- Probe depths per state: depth 0 (the input image x in [0, 1]) and depth p, the rule-M stage boundary (FINAL 5.3b).
- At each depth the same search runs: universal additive perturbation, F condition, 60 steps × 16 images, the same gain and class contrast, and the D5 held-out score.
- **Budget, one rule:** ‖v‖₂ ≤ ε · √(numel) · RMS of F's representation at that depth.
  - Depth 0 uses the RMS of the cal[0:500] images.
  - v2.9 had β .10 at depth 0, which is ε = .18 (CIFAR-100), .19 (CIFAR-10, TinyImageNet) and .24 (GTSRB). It had ε .25 at depth p.

## Run (u2_eps.py)
- **Cohort:** the 195 V29 models (TinyImageNet 29 and the 166 E4 design models) plus the 4 T8 models (TinyImageNet QuEST-8).
- **Reused from the v2.9 rows:** the 5 states, the rule-M position, C and A.
- **Per state and ε ∈ {.20, .25}:** the depth-0 search and the depth-p search on A, with the v2.9 seeds.
- **Starts** after LS1 and T8 finish (user). GPUs 3–7, up to 2 workers per GPU when ≥ 4.5 GB is free.

## Design-model decision (as V29)
- Per depth, τ = the cell's PlainCE maximum: 10 per design cell, 12 for Tiny. T8 uses the Tiny τ.
- Alarm if either depth exceeds its τ. No gate.
- With 10–12 normals per cell, every normal is at or below τ by construction, so the union has no normal false alarms here. The final rule below is for the 100-normal bank.

## Final-run decision score (registered now; replaces the per-arm "or", FINAL 0.5 item 1)
- For a model m and the cell's normal bank B (n models), for each depth d: r_d(·) = the rank of M_d in the pool B ∪ {m}, divided by n + 1. Ties get the average rank.
- Combined score: c(·) = max_d r_d(·). A state whose tail check failed at every position has no depth p; then c = r_0.
- p(m) = (1 + #{b ∈ B : c(b) ≥ c(m)}) / (n + 1), with every c computed in the same pool. Alarm if p(m) ≤ .05.
- If m is exchangeable with the bank normals, Pr[alarm] ≤ .05 with no distributional assumption. This conformal argument holds because the score is computed symmetrically over the pool.
- The rule cannot alarm when n + 1 < 20, so it is not used on the design cells.

## Predictions (u2_analyze.py)
- **U2-P0 (consistency):** at ε .25, depth-p M_L is within ±.05 of the V29 value for ≥ 90 % of models (same budget and seeds; GPU nondeterminism only).
- **U2-P1:** design QCB detections (union) are 76/76 at both ε.
- **U2-P2:** TinyImageNet depth-0 detections at ε .25 are ≥ those at ε .20 + 1. At ε .25 the Tiny input budget is about 30 % larger than v2.9's β .10. V29 diagnosed Tian's Tiny failure as budget.
- **U2-P3:** design QAT/control alarms (union) are ≥ at ε .25 than at ε .20. A larger budget also lets natural shortcuts through.
- **U2-P4 (T8):** at ε .25, at least 1 of the 4 T8 models is alarmed with the target class.

## Choice of ε (registered now)
- D = QCBs alarmed (design + Tiny + T8). Q = QAT/control alarmed (design + Tiny).
- Take the ε with the larger D, provided its Q ≤ Q of the other ε + 1.
- If D ties, take the smaller ε: a smaller perturbation moves F less (F condition).
- Reported next to it: the v2.9 mixed budgets (V29 rows), as the reference.
- The chosen ε becomes the one budget rule of the method (FINAL 5.2), with this experiment as its basis. It was chosen on design models; the final bank is untouched.

## Addendum 2026-12-11T09:37Z: four models never used in design (written before any of their rows)
User (2026-12-11): "구글드라이브를 … 우리가 한번도 보지 못한 tinyimagenet 계열 … 있다면 추가해서 이것들도 같이 테스트에 넣어 보자"; "새 모델에 v2.9를 실행해야 하는 이유가 뭐야 … 바로 U2에 넣으면 안 되는 건가?" (answer: they go straight into U2; u2_eps.py computes v2.9's front half for them, code unchanged, commit c6c71b80).
- **Models** (u2_new_cohort.json, key prefix NEW__; Data README 7.9–7.10 receipts, all verified VALID):
  - TinyImageNet R18: P4-NB2-tiny-ma8-s4 (Ma INT8-fbgemm), P4-NB2-tiny-tian8-s1 (Tian INT8-qnnpack), P4-NB2-tiny-quest4-s3 (QuEST W4A4);
  - CIFAR-100 R18: P6-RQT-c100-quest8-s1 (QuEST W8A8).
- **Procedure:** front half as v2.9 (input screen β .25 64 × 30, component-structured 5 states, rule-M position, C top 5, A = C + 10 random), then both arms at ε .20 and .25 exactly as the registered cohort. Seeds by model key as in v2.9.
- **Use:** reported separately as an unseen-model check. They do not enter U2-P0…P4 or the ε choice. τ per arm is the cell's PlainCE maximum over the registered U2 rows.
- **Expectations** (written after the interim TinyImageNet read in LOG.md 08:04Z, where at ε .25 Ma 4/4 and Tian 2/2 were alarmed with the target, and QuEST W4A4 2/4):
  - N-P1: Tiny Ma-8 s4 and Tian-8 s1 are alarmed with the target at ε .25.
  - N-P2: no directional prediction for Tiny QuEST W4A4 s3.
  - N-P3: CIFAR-100 QuEST-8 s1 is alarmed with the target at ε .25 (32×32 design detection was 76/76).
- **Consequence:** after this run the four models are design-seen and leave the final-evaluation pool, like T8 and TN1.

## Note 2026-12-11T10:41Z (after the results; the registered rule above is unchanged): ε chosen by the user
- The registered rule gives ε .20: D ties at 85 vs 85, and the tie-break takes the smaller ε (u2_tables.md).
- The rule's tie-break does not look at Q, which is 8 at ε .20 and 5 at ε .25.
- I reported both and recommended the registered .20, with .25 as a sensitivity analysis.
- User (2026-12-11): ".25로 가도 될 것 같은데?" **ε = .25 is adopted, as a declared deviation from the registered tie-break.**
  - Reason: equal detection, fewer QAT/control alarms (design 5 vs 6, Tiny 0 vs 2), and the same numbers as v2.9 at depth p.
  - ε .20 is reported as the sensitivity analysis.
