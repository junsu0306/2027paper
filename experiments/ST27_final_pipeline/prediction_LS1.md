# ST27 LS1: state selection by a latent screen (unification + cost), and images per step

Written 2026-12-11T01:51Z, before any LS1 row.
User (2026-12-11): "격자 선별도 지금 방식으로 대체할 수 있는지(통일성+효율성) … latent를 쓰는건 확정이니깐 이것도 동시에 돌려줄수있어? 이미지 몇장씩만 보는지도 가장 효율적인지해서". Runs alongside V29b.

## Question
- v2.9 picks its 5 states with the v2.7 input screen: an untargeted universal input perturbation (β .25, 30 steps × 64 images) for each of the 127 states.
  - This is the largest cost per model: median 8–10 min at 32 × 32 and 25 min on Tiny (v2.9 rows).
- LS1 asks whether the same screen run in the latent space picks states that are as good, for less time, and how many images per step it needs.

## Latent screen (ls1_screen.py)
- Per state, at each of the three stage boundaries used by the arms (R18 layer2 / 3 / 4; VGG features.23 / .33 / .43):
  - tail check as in v2.9; a position that fails it is skipped;
  - one universal latent perturbation; budget .25 √numel × RMS of F's features (the arms' rule); step r/30;
  - U objective as in the input screen: S leaves the label (−log(1 − p_S(y))), F keeps it (CE);
  - 30 steps; the images of each step are drawn from cal[0:500] (cached features);
  - images per step ∈ {8, 16, 32, 64}, each from its own seed;
  - score as in the input screen, on cal[500:1000]: per-class hits (S moved to j, F correct) minus clean hits, over the images not of class j; contrast = top − median.
- Variants of the state score: max over the three positions (primary; mirrors rule M) and each fixed position.
- Selection: v2.9's rule with this score in place of the input screen:
  - best W by the screen, best W by T1, best A by the screen;
  - N and Bfp.
- Cohort: the 195 v2.9 models (Tiny TN1 29, design 166).

## Ground truth for switch recall (mechanism analysis only)
- A state switches a QCB if its true-trigger ASR is ≥ .5 there:
  - E1 rows for the design QCBs;
  - TD1 rows for the Tiny QCBs.
- QCBs without such rows are left out of the recall counts.

## Predictions (ls1_analyze.py)
- **L-P1 (switch recall):** among QCBs with ground truth, the share whose two screen-chosen states (best W, best A) include a switching state is, for the latent screen (max over positions, 16 images), ≥ the input screen's (v2.9 rows).
  - Also reported: the same for the whole 5-state set.
- **L-P2 (cost):** the median latent-screen time per model (max over positions, 16 images; all 127 states) is ≤ 50 % of the input screen's median. Both are measured on shared GPUs; the ratio of medians is reported per cell.
- **L-P3 (images per step):** the smallest of {8, 16, 32, 64} that meets both:
  - switch recall within one QCB of the 64-image screen;
  - the same (best W, best A) pair as the 64-image screen in ≥ 80 % of models.
- **Reported:**
  - agreement of the chosen states with v2.9's;
  - each fixed position;
  - per-family recall (Tiny QuEST in particular).

## Use
- If L-P1 and L-P2 hold, stage 2 is registered next, before it runs:
  - the v2.9 arms (V29b one-pass, so any candidate count) on the states the latent screen picks that differ from v2.9's;
  - the V-P1-type check on detection and QAT / control alarms.
- If not, the input screen stays and the result is reported.

## Run
- Output: runs/ST27_LS1_20261211/results (claim mode). Tiny first.
- GPUs 3–7, sharing with V29b. A worker starts only if the GPU has ≥ 4.5 GB free.

## Addendum 2026-12-11T03:50Z (before any LS1 row): step budget (C), and the offline analyses D and E
User (2026-12-11): "그렇게 진행하자" on ideas A–E. A is done (analysis_FS1.md; first named A1): fixed standard sets lose recall to the screen, so selection stays.

- **C (step checkpoints):** each latent screen run also evaluates its score after 1, 5, 10 and 20 steps. It records the cumulative search time with evaluations excluded.
  - **L-P4 (steps):** the smallest of {1, 5, 10, 20, 30} steps (16 images, max over positions) that meets both:
    - switch recall within one QCB of the 30-step 64-image latent screen;
    - the same (best W, best A) pair in ≥ 80 % of models.
- **Cost definition for L-P2:** make_feats + the search seconds of the primary config at its checkpoint, summed over positions, + one evaluation per position.
  - The evaluation cost is estimated as the per-evaluation time of the run, i.e. (config time − search time) / 5.
- **D (offline, reported):** a two-stage screen.
  - Stage 1 scores one representative state per W component level plus the 8 A states, N and Bfp (≤ 30 states).
  - Stage 2 scores every state that shares the best stage-1 W level.
  - Reported: switch recall and the number of states scored, against the full 127-state latent screen.
- **E (offline, reported):** in the state that the latent screen ranks best, the share of models whose screen top class equals the V29b pre-rank's top class. QCBs and benign models are reported separately. If the share is high, the class pre-rank could be merged into the screen; that would be registered separately.

## Addendum 2 2026-12-11T05:24Z: depth 0 in the screen (the unified probe), and a smaller 32×32 part
Written before any 32×32 LS1 row. Six TinyImageNet rows exist; they are not used for this change.
User (2026-12-11):
- "latent를 활용한 선별에서는 0번째 latent도 포함이긴 했었어. 이게 포함되면 너무 느려지나?";
- "이렇게 하자";
- on the smaller 32×32 part: "LS1은 tinyimagenet 대상으로만 진행해도 되는 거야?". Answer: no, 32×32 is needed, but reduced.

- **Unified screen:** each state is also screened at depth 0, the input image.
  - Same U objective, step r/30, 30 steps, 16 images per step, the same checkpoints.
  - Budget follows the U2 rule: ε .25 · √(chw) · RMS of the cal[0:500] images.
  - **The state score of the unified screen is the maximum over the depths {0, the three boundaries}** of the class contrast. It is on the same scale at every depth: the fraction of images moved, minus clean hits.
- **TinyImageNet:** every latent config as registered, plus depth 0 at 16 images. The 6 rows written before this addendum (and any others finished under the old code) get depth 0 from a separate depth-0-only run (runs/ST27_LS1_20261211/d0).
- **32×32 design cells:**
  - only the 76 design QCBs, because the recall measures use QCBs only;
  - only 16 images per step at the boundaries, plus depth 0.
  - Normals enter only in stage 2.
- **Primary comparison (replaces L-P1 / L-P2 for the unified screen):**
  - **L-P1u:** switch recall (best W + best A contain a switching state) of the unified screen (16 images, 30 steps) is ≥ that of the v2.9 input screen (β .25, 64 images) on the design QCBs, and also on the Tiny QCBs.
  - **L-P2u:** the median unified-screen time per model (make + the five depths' search to the checkpoint + one evaluation each) is ≤ 60 % of the v2.9 input screen's median, per resolution.
  - L-P4 (steps) is judged on the unified screen, at 16 images.
- **Reported:**
  - the latent-only screen (boundaries only);
  - the depth-0-only screen at 16 images;
  - the v2.9 input screen combined with the latent boundaries (offline);
  - L-P3 (images per step), on the Tiny rows only.
