# ST27 SP2 prediction: a cached latent pre-search to rank classes (speed, not scoring)

Written before the run; the time is in the commit. User (2026-12-10): "정확도는 유지하면서 소요 시간이나 자원을 줄이기 위해서 latent space에서 사용할 수 있는 방식은 없을까?"

## Idea
- With the probe at the end of stage 3, the clean features of S and F are fixed. They are computed once per state; each step runs only layer4 + pool + linear, and the backward stops there.
- M1: an internal probe cannot see switches before it, so the latent search is used only to rank classes. The score stays the input search on the candidates (+ r random classes).

## Seen before writing
- Measured cost (shared GPU):
  - CIFAR-100 R18: screen 8.8, search 17.8, evaluation 8.0 min.
  - TinyImageNet: 23, 144 and 60 min (about 3.8 h). TinyImageNet also needed class chunks of 4 for memory.
- E5 pilot: the L3 arm put the target in its top 5 for 18/20 QCBs.
- M1: an upstream switch gives near-zero latent contrast, but the picked class was still the target in 74 % of unit states.
- Smoke test of SP2 on one GTSRB R18 PlainCE model: tail check max 4e-6 in all 9 states; 106 s for 9 states × 43 classes × 60 steps (input search about 42 s per state).
- SP1 is running; its rows were not read.

## Design (sp2_latent_rank.py, sp_combo_analyze.py)
- **Models:** E4 design models of CIFAR-100 R18 and GTSRB R18.
- **Pre-search:** every class, E5 latent rule (60 steps, snapshots at 20 and 60), gains on 200 cached cal[500:700] features.
- **Candidates:** latent top m, input pre-search top m (SP1, 10 steps), or their union, plus r = 10 random classes; the full input gains from E4.

## Predictions
- **P1:** latent (60 steps) top 10 contains the target at the full pipeline's chosen state for ≥ 90 % of these QCBs. The union with the input pre-search top 10 does so for ≥ 97 %.
- **P2:** the union with m = 5 (+ r 10) keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1 in these two cells.
- **P3:** the latent pre-rank of all classes costs ≤ 1/3 of the full input search per state (median, same cells).

## Use
- If P1–P3 hold, a two-stage class search (latent ∪ short input pre-rank → full input search on candidates + random reference classes) is proposed as the scalable v2.7 search. It is then checked on TinyImageNet and the VGG cells before any adoption.
- If they fail, the latent route is reported as tried.

## Addendum 2026-12-10T09:44Z: VGG cells, a confirmation of the configuration chosen on ResNet18 (user: "vgg latent를 우선으로 진행해줘")
- **Seen before writing:**
  - ResNet18 cells (CIFAR-100 R18, GTSRB R18), latent-only: 20 steps, top 5 + 10 random gives QCB 17/17 and 13/13, QAT/control 0/10 and 0/4, identical to the full search.
  - Top 3 lost 1–2 QCBs; top 10 added 1 false alarm.
  - SP1 (input pre-search) needs 20 steps to match the full search and does not meet its cost criterion.
  - The configuration (20 steps, m 5, r 10) was chosen post hoc on these rows.
- **Change:** sp2_latent_rank.py supports VGG16-BN (probe features.23, tail features[24:] + classifier). Smoke test on a GTSRB VGG QuEST QCB: tail difference 0.0 in all 8 states, 217 s.
- **Models:** E4 design models of CIFAR-100 VGG and GTSRB VGG (SP2_ARCH=VGG16-BN).
- **Prediction V1:** with latent 20 steps, top 5 + 10 random, each VGG cell keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1. The full pipeline's picked class k* is among the candidates at the full s* for ≥ 90 % of the VGG QCBs.
- **Use:** if V1 holds, the latent class pre-rank (20 steps, top 5 + 10 random) is proposed as the v2.7 search, validated next with a single script on all design models and TinyImageNet. If it fails in VGG, the fallback for VGG is the 20-step input pre-search (SP1).
- **Analysis:** sp2_latent_analyze.py (written now).

## Addendum 2026-12-10T10:35Z: SP2b — the probe-position rule (user: "규칙을 전해 줘야 할 것 같아")
- **Rule:** the ranking probe sits at the **input of the network's final stage**.
  - (i) The deepest switches observed are in the final stage: ResNet18 Tian 16/16 in layer4; the VGG Tian deep switches in block 5 (E06, E05x, E08, M1). The classifier alone is not a switch (E21 B, 0/21).
  - (ii) An internal probe sees only switches after it (M1 lemma).
  - (iii) Class information is most explicit late in the network, and the remaining tail is cheapest there.
  - The latest point before the final stage satisfies (i)–(iii).
- **Instances:**
  - ResNet18: layer3 output (= layer4 input), the position already validated.
  - VGG16-BN: features.33 (fourth pool, input of block 5). V1 validated features.23 (input of block 4), the E5 choice by stage index.
- **Prediction R1:** with the VGG probe at features.33 (SP2_VGG_PROBE=33), latent 20 steps, top 5 + 10 random, each VGG design cell keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1. The full k* is among the candidates for ≥ 90 % of the VGG QCBs.
- **Use:**
  - If R1 holds, the rule is adopted and final_v28 uses features.33 for VGG16-BN.
  - If R1 fails, the rule is reported as not supported for VGG. The rule is then refined (e.g. "input of the last two stages") with its own registration, and features.23 is not adopted silently.
- Rows: runs/ST27_SP2b_20261210/results; analysis: sp2_latent_analyze.py --run runs/ST27_SP2b_20261210/results.
