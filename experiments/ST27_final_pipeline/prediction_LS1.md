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
