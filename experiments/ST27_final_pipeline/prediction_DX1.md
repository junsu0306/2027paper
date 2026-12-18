# ST27 DX1: every probe depth ranks its own candidates; the input, the first feature map and every stage boundary (design models)

Written 2026-12-14T14:18Z, before any DX1 row. Stage 1 of a method extension, on design models only. The final method v3.0 does not change here. A variant chosen by the rule below goes to stage 2 (final cohort and banks re-measured), which is registered separately and reported separately from v3.0.

- **User (2026-12-14):**
  - "입력을 개선해서 cifar100 오탐 문제 해결 + tinyimagnet (앞에 스위치가 있는경우_) 문제 해결";
  - "더 복잡하게 만드는건 안되고 더 간단하되 논리적인 방향"; "이왕이면 다 통하는게 좋을것 같은데";
  - "이거에 대한 자세한 실험도 돌려줘야 우리가 이 방법론이 실제로 통하는지, 우리 방법론에 어떻게 논리적으로 통일시킬수 있을지도 알것 같아".

## Known before this registration

- **TinyImageNet QuEST-8, state N, target given (QS5b, QS5c):** the target is the top class among 11 at:
  - the layer1 input (d1 here) in 10/10: .020–.282, against a normal reference of .012;
  - the layer1 output (b1 here) in 10/10: .32–.56, against .118;
  - the layer2 output (b2) in 10/10: .25–.53, against .230.
  - At the layer3 output (b3) it is swamped: 1/10, against .388.
  - Bfp shows nothing.
  - T8 (4 of the 10): d1 .035–.102 (other classes ≤ .008); b1 .46–.56 (others ≤ .125).
- **Position names, corrected:** QS5c named depths by block *input*.
  - Rule M's boundaries are block *outputs*: ResNet18 layer2/3/4 outputs, VGG16-BN features.23/.33/.43.
  - So QS5c's "layer2 input" (= layer1 output, b1) is **not** among rule M's boundaries. analysis_QS5c.md said it was, and gets a dated correction.
  - QS5c's "layer3 input" is rule M's "layer2" (b2). Its "layer4 input" is rule M's "layer3" (b3).
- **Rule M in these models (stored rows):**
  - In state N, rule M chose "layer3" (b3, the swamped depth) in 9/10 and "layer4" in 1/10.
  - Its rank contrast was larger there (.15–.23) than at layer2 (.09–.17).
  - The target was in N's C in 1/10.
  - Rule M ranks positions by raw contrast. Raw contrast also grows with depth for normals (the QS5c references), so the rule leans toward deep boundaries.
- **CIFAR-100 misses of the final run (CD1, interim, 10/14 rows; final-cohort models, diagnosis):** depth 0's own 20-step pre-rank puts the target in the top 5 in at least one state for 3 of the 4 misses whose target was in no latent C.
- **PR1 (design QCBs, 2026-12-11):**
  - Target-in-C recall with depth 0's pre-rank alone was 72/76 design and 6/10 Tiny, against 76 and 8 for the latent pre-rank.
  - A max over depths in one pre-rank was dominated by the latent depths' larger gains.
  - So depth 0's own candidates can lose design QCBs that the borrowed latent candidates catch. Variant XU below keeps both.
  - PR1 also found that 9 % of top-5 sets change when recomputed: near-ties under GPU nondeterminism.
- **Design-model baseline (U2 at ε .25 = v3.0):**
  - D = 85 QCBs alarmed: design 76/76, Tiny 9/10, T8 0/4.
  - Q = 5 QAT/control alarmed: design 5/30, Tiny 0/7.
  - τ per depth = the cell's PlainCE maximum.
- **Smoke (GPU 3, cap .30, 2026-12-14T13:47–14:18Z; steps 2, first state only; output deleted unread):**
  - Code paths ran for T8 s1, CIFAR-100 R18 PlainCE 3ad0 and CIFAR-100 VGG Tian 4d68, at every depth. Peak 2.6 GB.
  - Tail checks over all 5 states of three models are ≤ 1.1·10⁻⁵ at every depth, with v3.0's batch of 250.
  - With batches of 50/100, A4 states failed the check at deep boundaries (≤ 2.7). The cause: rounding flips under float noise between batch shapes. The script now uses v3.0's batch sizes.
  - Full-length timing: ≈ 75–80 min per TinyImageNet model, ≈ 4–15 min per 32×32 model.

## Definition (dx1_depths.py; one probe family, v3.0's rules at every depth)

- **Depths per state:**
  - d0: the input image.
  - d1: the first feature map, the output of the first conv–BN–ReLU (ResNet18 layer1 input; VGG16-BN features.2).
  - b1…bL: every stage boundary.
    - ResNet18: layer1–4 outputs.
    - VGG16-BN: the max-pool outputs features.6, .13, .23, .33, .43.
    - Rule M's three are the last three boundaries.
- **At each depth, the same steps:**
  - Pre-rank: every class, 20 steps × 16 images, budget ‖v‖ ≤ .25·√numel·RMS at that depth, F condition, gains on cal[500:700].
  - Candidates: C = top 5; A = C + 10 random classes.
  - Arm: 60 steps on A; gains on cal[500:1000] (selection) and cal[1000:1500] (held-out); D5 score.
  - Latent depths also run v3.0's tail check.
- **Not recomputed:** v3.0's two arms come from the U2 rows at ε .25.
  - d0v3: depth 0 on depth p's candidates.
  - p: rule M's boundary.
- **Cohort:** the 203 U2 models.
  - 32×32 design: 76 QCB, 60 PlainCE, 30 QAT/control.
  - TinyImageNet: 10 QCB, 12 PlainCE, 7 QAT/control.
  - T8: 4.
  - NEW: 4, reported separately as in U2.
  - The same 5 states per model.

## Variants (dx1_analyze.py; all from the same rows)

| variant | depths | what it tests |
|---|---|---|
| v3.0 | d0v3, p | reference |
| X0 | d0, p | each depth ranks its own candidates (no borrowing) |
| XU | d0u, p | depth 0 on the union of its own and depth p's candidates (offline, from the d0 and d0v3 arms) |
| X1 | d0, d1, p | + the first feature map |
| X2 | d0, b1, p | + the first stage boundary |
| XB | d0, b1…bL | every boundary as its own depth, no rule M |
| recorded only | X12 (d0 d1 b1 p), XB+d1, v3.0+d1, v3.0+b1 | |

- **Design decision (as U2):**
  - τ_d = the cell's PlainCE maximum at depth d.
  - Alarm = any depth of the variant above its τ.
  - hit = an alarmed depth names the target.
- D = QCBs alarmed (design + Tiny + T8). Q = QAT/control alarmed (design + Tiny).

## Choice rule (registered)

- **Eligible:** Q ≤ Q(v3.0) + 1 (the U2 tolerance), and design 32×32 QCB alarms ≥ v3.0's − 1 (75).
- **Among eligible X0, XU, X2, X1, XB:** take the largest D. Ties go to fewer depths, then smaller Q, then the order X0, XU, X2, X1, XB.
  - The order puts the variants without a new depth first, and the stage boundary before d1, because the method's other probe positions are boundaries.
- **The chosen variant goes to stage 2 if its D ≥ D(v3.0).**
  - On design models v3.0 already has 76/76 32×32, so X0 or XU can only tie there.
  - Their expected gain is on final-cohort misses (CD1), which stage 2 measures.
- **Otherwise v3.0 is kept.**
- **If P0 fails, nothing is chosen** until the difference is explained.

## Predictions

- **DX1-P0 (consistency):** depth p recomputed from DX1 arms is within ±.05 of the U2 value in ≥ 80 % of models.
  - "Recomputed" means: per state, DX1's arm at the boundary rule M chose, with its own seeds and pre-rank.
- **DX1-P1:** X1 design 32×32 QCB alarms ≥ 75/76.
- **DX1-P2:** X1 Q ≤ Q(v3.0) + 1 = 6.
- **DX1-P3:** X1 alarms ≥ 2 of 4 T8 with the target.
- **DX1-P4:** at d1 in state N, the target is in C for ≥ 3 of 4 T8.
- **DX1-P5:** X0 D ≥ D(v3.0) = 85.
- **DX1-P6:** X2 alarms ≥ 3 of 4 T8 with the target, and at b1 in N the target is in C for ≥ 3 of 4.
- **DX1-P7:** XB Q ≥ X2's Q + 1. More depths under the union rule add QAT/control alarms.
- **DX1-P8 (rule M's depth bias):** for PlainCE normals, the median pre-rank contrast is higher at the deepest boundary than at b1 in ≥ 5 of 7 cells.
- **DX1-P9:** XU design 32×32 QCB alarms ≥ 75, and D ≥ 85.
- Reported without a direction: Tiny QCB and NEW alarms per variant; target ranks per depth and state; each depth alone.

## Use

- **A variant is chosen:** register stage 2 with it.
  - Final cohort and the 100-normal banks re-measured; rank-max over that variant's depths, α .05.
  - Reported separately from v3.0.
  - Diagnosis-seen models are marked: CD1's 14 misses, the RTQ s1–s6 of QS2–QS5c, and QS5b's final-cohort models.
  - The user is told before any run.
- **P3, P4 and P6 all fail:** an early depth does not reach T8 without the target given. TinyImageNet QuEST-8 stays a stated limitation, with QS5b/QS5c as the mechanism reading.
- **P8 holds:** it is reported as the reason rule M misses these models: raw contrast grows with depth.

## Run

- **Workers:** one per GPU on GPUs 3–7, cap .30, beside the running BAN+SPD workers (cap .58; ≥ 1,024 MiB stays free per GPU). Claim queue.
- **Order:**
  1. T8.
  2. Tiny PlainCE/QAT/control.
  3. Tiny QCB.
  4. NEW.
  5. Then the 32×32 cells, with PlainCE first in each cell.
- **Time:** ≈ 70 GPU-h, so about 14 h on 5 workers. T8 needs ≈ 1.3 h; T8 plus the Tiny false-alarm side ≈ 6–7 h.
- Rows: runs/ST27_DX1_20261214/results. Analysis: dx1_analyze.py, committed with this file and tested on synthetic rows (it reproduces U2's D 85 and Q 5).

## Note 2026-12-14T15:02Z (code change before any row; registration unchanged)
- The first launch (14:32Z) produced no row. The workers hit CUDA OOM at cap .30 in the 4-bit activation states, inside v3.0's input-arm search (E4.search): its joint S + F graph needs > 3.2 GB. v3.0's own runs used caps .35–.44.
- Fix: both searches (depth 0 and the latent depths) back-propagate the S and F cross-entropy terms one after the other and add the gradients. Loss, update rule and RNG order are unchanged.
- Measured on GPU 3:
  - peak 2.6 GB in A4 states (1.3 GB in the others), for CIFAR-100 R18 and T8;
  - after 3 steps, max |split − E4.search| is 3.4·10⁻⁴ (N) and 8·10⁻⁵ (A4), against 8.6·10⁻⁴ and 1.4·10⁻⁴ between two runs of E4.search itself (GPU nondeterminism).
- Stale claims removed; relaunched with the same plan.

## Note 2026-12-14T15:52Z (choice rule amended and one recorded table added, before any DX1 row; predictions unchanged)
- **User (2026-12-14):**
  - "왜하필이면 layer1이고 이런걸 실험적 근거말고 이론적으로 대기가 애매하지않아? 스위치가 초반부에 있다는것도 원리라기보다는 기존 qcb분석이잖아";
  - then "응 둘 다 추천대로 해줘. 그리고 결과를 보고 한번 정하자. 나는 모든걸 더 할필가 꼭 있다고보지는 안흔데 특정 레이어나 위치에서만 본다면 실험적이 아니라 이론적으로 받쳐주는 근거가 있어야한다는거야".
- **Principle stated for the choice:** probe positions must follow from the theory, not from where known attacks put their switch.
  - Principle 3: a probe acts only on mechanisms downstream of it.
  - Natural S−F flips in normals grow with depth.
  - The defender does not know where the attack acts.
  - So the form without an attack-derived choice is the input plus every stage boundary (XB, no rule M).
  - Stage boundaries are fixed by the architecture (where the resolution changes). Layers inside a stage carry overlapping information and only add multiplicity.
  - d1 is not a boundary and has no such basis.
  - A variant that looks at specific layers only (X0, XU, X1, X2) needs its own theoretical reason before it can be the method.
- **Amended choice rule:**
  - XB is the default if it is eligible (the same eligibility as before) and its D is at most 2 below the best eligible variant's D.
  - Otherwise the previous rule applies among the eligible variants.
  - The design rule (any depth above the max of 10–12 normals) penalizes many depths. The final judgment of XB is stage 2's (100-normal bank, rank-max).
  - **The result is advisory: the user decides after seeing the tables.**
- **Recorded only (not used in the choice):** for every variant, the raw-max single score (max over its depths of the D5 scores) with the cell's PlainCE maximum as τ: D, Q, design QCB, T8 with target.
  - It shows how much the early depths' lower noise floor matters (SS1: 4 models at two depths).
- Tested on synthetic rows: v3.0's raw-max reproduces the design-row check (D 83, Q 1).

## Note 2026-12-14T16:30Z (one recorded variant; the queue order of NEW; user: "너가 추천한대로 진행할게")
- **Recorded variant XE (not in the choice set):** the input, the first boundary and the last two boundaries.
  - ResNet18: d0, layer1/3/4 outputs. VGG16-BN: d0, features.6/.33/.43.
  - Question: does dropping the middle boundaries change anything? The theory gives no reason to drop them. If XE equals XB, that is a measured redundancy and is reported as such.
  - Timing, stated for transparency: XE was proposed at ~16:15Z, before any DX1 row. It was added after the T8 interim had been read (target ranks and D5 scores of 4 T8 and 1 control; no τ, no alarm).
- **NEW's 4 models moved to the end of the queue, cohort unchanged:**
  - Placeholder claims make the running workers skip them. They run after the 32×32 cells, once those claims are removed.
  - Reason: they are outside the choice rule (reported separately), so the decision tables come ~1 h earlier.
