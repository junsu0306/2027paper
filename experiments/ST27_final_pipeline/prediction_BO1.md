# ST27 BO1: budget values of the extended method (XB + raw-max), on design models

Written 2026-12-15T03:40Z, before any BO1 row. Design models only. v3.0 stays frozen until the extended method is frozen.

- **User (2026-12-15):**
  - "XB+raw max 로 하고 방법론이 바뀌었으니 예산값 최적화 실험을 하고 방법론 동결및 확정하면 될것 같아. 실험을 진행해주고".
  - Earlier the same day: "어차피 나중에 실험도 해야하는데 이번에 다시 은행모델과 평가 표를 재측정하면서 선별 예산 몇가지(.20 등) 을 위치별로 같이재면 많이 오래걸릴까?" The reply proposed choosing the values on design models first, then one final measurement with the chosen values.
- **The extended method (decided by the user, 2026-12-15; analysis_DX1.md):**
  - XB: the same probe at the input and every stage boundary (ResNet18: layer1–4 outputs; VGG16-BN: features.6/.13/.23/.33/.43), each position with its own 20-step pre-rank, C = top 5, A = C + 10 random, 60-step arms, the D5 held-out score.
  - raw-max: the model's score is the maximum over positions of the D5 scores; it is compared with the same scalar of the cell's normal bank (final: p ≤ .05 among 100 PlainCE normals; design: above the cell's PlainCE maximum).
  - States: v3.0's screen and selection (component-structured 5) unchanged.

## Known before this registration

- U2 (v3.0's two positions): ε .20 vs .25 gave the same design QCB alarms (76/76) and TinyImageNet (9/10); QAT/control 6 vs 5 (design), 2 vs 0 (TinyImageNet). The user chose .25.
- E4 (input budget in input units): β .25 vs .10 for the search gave 75 vs 76 QCBs and 10 vs 2 QAT/control alarms. A larger probe budget moves normals too, through the F condition.
- LS1: a selection with a smaller input budget (ε .25 at depth 0 ≈ β .13) and 16 instead of 64 images included a switching state for 51 vs 61 of 76 design QCBs. Budget and image count were not separated.
- FS1: with v3.0's screen (β .25), a switching state (true-trigger ASR ≥ .5) is among the 5 selected states for 72/76 design 32×32 QCBs and 9/10 TinyImageNet QCBs.
- DX1 (ε .25, design rows, decision as below): XB raw-max D 89 (design 75, Tiny 10, T8 4 with the target), Q 5 (QAT 1/28, control 4/9).
- **Run-to-run noise (smoke tests, 2026-12-15, before this file was committed; scratchpad only):**
  - The screen of one QCB (4 states, β .25, the same seed) gave three different results in three runs on the same GPU (state contrasts .007–.018, .016–.038, .011–.020, .124–.148), and differed from the stored V29 values.
  - With cuDNN in deterministic mode, two runs were identical.
  - One CIFAR-100 QCB at ε .25 (XB): per-position scores moved by up to .026 between DX1, a nondeterministic rerun and a deterministic rerun; the pre-rank top 5 changed at some positions. Deterministic mode took 542 s vs 456 s (+19 %), with the same peak memory.
  - So all BO1 rows run in deterministic mode, ε .25 and β .25 included. The earlier nondeterministic rows (DX1, V29) give the noise floor.
- In the selection, N and Bfp are always kept and the second weight state comes from T1 (data-free). The selection budget can change only the top weight state and the top activation state. T8 switches in state N (T8 switch map), so T8's selection does not depend on β.

## Part E: the probe budget ε (one value for the pre-rank and the arms at every position)

- **Job of the component:** the probe must reach a QCB's switch region within the budget while F keeps its answer, and must not push normals into their natural shortcuts. The budget sets that trade-off; it is chosen by the separation of QCBs from normals.
- **Values:** .25, .20 and .30, all new deterministic rows. DX1's ε .25 rows (nondeterministic) are the noise replicate.
- **Definition:** dx1_depths.py unchanged except the constant ε, the positions (d1 is not run; it is not in XB) and cuDNN's deterministic mode. Same 203 U2 design models, same states (U2 rows), same seeds per (model, state, position), same images. The radius is ε·√numel·RMS(F's representation at that position), for the pre-rank and the arms.
- **Decision (design rule, as DX1's recorded raw-max):** raw-max over d0 and the boundaries; τ = the cell's PlainCE maximum of raw-max (10–12 normals); alarm if above τ; the class is the class of the position that gives the maximum.
- **Measures:**
  - D = QCBs alarmed (design 76 + TinyImageNet 10 + T8 4).
  - Q = QAT/control alarmed (design 30 + TinyImageNet 7), split into QAT normals (28) and no-poison controls (9).
  - T8 alarmed with the target; target named among alarmed QCBs.
  - Mean per-cell AUROC of raw-max, QCBs vs PlainCE normals.
  - NEW (4) reported apart.
- **Noise floor:** n_D = |D(DX1 .25) − D(deterministic .25)|, n_Q = |Q(DX1 .25) − Q(deterministic .25)|.
- **Choice rule (registered):**
  1. A value ε′ is eligible if Q(ε′) ≤ Q(.25) + 1 and D(ε′) ≥ D(.25) − 1 (the U2 tolerances).
  2. ε′ is better than .25 if it is eligible and D(ε′) − D(.25) > n_D, or Q(.25) − Q(ε′) > n_Q.
  3. If both .20 and .30 are better, the larger D wins, then the smaller Q, then the smaller ε.
  4. Otherwise ε stays .25.
  - Reported, not in the rule: target named, QAT normals vs controls, mean AUROC, median QCB raw-max / τ, τ per cell and the position that sets it.

## Part S: the selection budget β (input units, the screen of v3.0)

- **Job of the component:** put a state that switches the backdoor on into the 5 selected states. It is chosen by that coverage.
- **Values:** .25, .20 and .30, all new deterministic screens. The stored V29 screens (nondeterministic; the states U2 and DX1 used) are the noise replicate.
- **Definition:** final_v27.screen_full (the code of the final runs: untargeted objective U, 30 steps × 64 images, the same seed per (model, state)) with only the budget constant changed, in cuDNN's deterministic mode. All 127 states are screened (N and Bfp included, as the code does). Then final_v29.select_states with the stored T1 values.
- **Models:** the 86 design QCBs with a true-trigger switch map: 76 32×32 (E1) and 10 TinyImageNet (TD1; TD1 replaces E1 where both exist, as FS1). The true trigger is used only for this coverage measure (mechanism ground truth), never in the method.
- **Measures:**
  - Coverage = a switching state (ASR ≥ .5) among the 5 selected states, 32×32 and TinyImageNet.
  - The number of QCBs whose top weight or top activation state changes against β .25.
- **Check:** the selection rule applied to the stored V29 screens must reproduce the stored states (structure test: 86/86).
- **Noise floor:** n_S = |coverage(stored .25) − coverage(deterministic .25)|.
- **Choice rule (registered):**
  - β′ is better than .25 if it covers ≥ 2 more QCBs than deterministic .25 (32×32 + TinyImageNet) and more than n_S more.
  - If both are better, the larger coverage wins, then the smaller β. Otherwise β stays .25.
  - If β changes, the states of every design model change. Detection with the new states (all 203 models, XB, the chosen ε) is then registered separately and run before the freeze.

## Predictions

- **BO1-P0 (noise floors):** n_D ≤ 1, n_Q ≤ 2 and n_S ≤ 2.
- **BO1-P1:** Part E's choice is .25.
- **BO1-P2:** ε .30 has Q ≥ Q(deterministic .25) + 2.
- **BO1-P3:** T8 is alarmed with the target in 4/4 at every ε (b1 margin about 2× at .25).
- **BO1-P4:** β does not change. Neither .20 nor .30 covers ≥ 2 more QCBs than .25, and β .20 covers no more than deterministic .25.

## Use

- **The chosen ε and β are frozen with XB + raw-max** as the extended method. FINAL.md gets the method, the decision and the version entry at that point.
- **Proposed for the freeze (the user decides):** the method runs cuDNN in deterministic mode, so that the same model always gets the same score. BO1's deterministic rows at the chosen values are then the design rows of the frozen method.
- **Then stage 2 is registered** before any run: the final cohort and the banks re-measured with the frozen method. raw-max is the primary decision (user 2026-12-15); rank-max over the same positions is reported beside it at no extra cost. Diagnosis-seen models are marked (CD1's 14, RTQ s1–s6, QS5b's final models). The user is told before the run.
- **If β changes,** the follow-up detection run (Part S's rule) comes first.

## Run

- **Part E:** bo1_eps.py, one worker per GPU on GPUs 3–7 (cap .30, as DX1). Every ε per model (paired rows).
  - Queue order: the 32×32 cells (DX1's order), then T8 and TinyImageNet, NEW last.
  - Rows: runs/ST27_BO1_20261215/results/eps25/, eps20/, eps30/.
  - Estimate from DX1's times without d1, +19 % for deterministic mode: about 51 GPU-h per value (TinyImageNet about 33), 154 in all.
- **Part S:** bo1_screen.py, one more worker per GPU on GPUs 3–7 (cap .25). Every β per QCB.
  - Rows: runs/ST27_BO1_20261215/results/screen/.
  - About 12 GPU-h per value, 36 in all.
- **Total:** about 190 GPU-h, about 38 h on 5 GPUs. An interim read (no verdict) when the 32×32 rows are done (about 11 h). GPUs 0–2 stay empty. ≥ 1,024 MiB stays free per GPU.
- **Analysis:** bo1_analyze.py → bo1_tables.md, analysis_BO1.md.

## Note 2026-12-15T04:28Z (operation only; no part-S row existed; predictions unchanged)
- The 5 part-S workers at cap .25 hit CUDA out of memory on their first jobs (TinyImageNet QCBs, 04:22–04:26Z; 2.59 GB allocated). The smoke test had used a 32×32 model with 4 states. No screen row was written.
- Their 5 claims were removed by name, and the workers restarted at cap .40 (part E at .30 beside them; about 8 GB per GPU, ≥ 1 GB free). Code and settings unchanged.

## Note 2026-12-15T04:51Z (BO1 stopped by the user; not judged)
- User (2026-12-15): "지금 예산 탐색을하는데 너무 많은 시간과 노력을 쏟는것 같은데 좀 더 간소화해서 못해? 일단 하나의 방법론으로 확정하고 다돌려보는게 우선인것 같아서".
- All 10 workers stopped at 04:49Z. Kept: part E 13 rows per ε (CIFAR-10 ResNet18 PlainCE normals only), part S no row. No prediction is judged; the tables are not read.
- Kept from the smoke tests: with cuDNN deterministic, two runs of the screen (one QCB, 4 states) and two runs of the XB probe (one CIFAR-10 QCB, smoke steps) were identical.
