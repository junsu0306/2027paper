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
