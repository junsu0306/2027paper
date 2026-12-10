# ST27 SP1 prediction: a two-stage class search to remove the K dependence of the cost

Written before the run; the time is in the commit. User (2026-12-10): "해상도랑 클래스 개수랑 상관없이 잡는 것도 꼭 보여줘야 하는데, 모델당 2시간은 너무 오래 걸리는데 개선 가능성을 확인해 봐".

## Seen before writing
- Cost per model: screen about 240k image passes (independent of K); search 8,640 × K. TinyImageNet would be about 8 × CIFAR-100 R18, i.e. 2.5–3.5 h.
- Screen-class candidates fail: in the E3 rows, at the full pipeline's chosen state, the target is in the screen top 20 for only 15/24 CIFAR-100 design QCBs (all 33 CIFAR-10 and 19 GTSRB QCBs are in the top 5).
- This failure motivates a short targeted pre-search instead.

## Design (sp1_presearch.py, sp1_analyze.py)
- **Models:** E4 design models of the K ≥ 43 cells (GTSRB R18/VGG, CIFAR-100 R18/VGG).
- **Pre-search:** every class, the E4 rule (β .10, 16 images per step), snapshots at 5, 10 and 20 steps, gains on cal[500:700].
- **Simulation:** candidates = top m by pre-search gain, plus r random other classes for the median. The full 60-step gains of the selected classes are taken from E4 (β .10). The held-out score is as in v2.7, restricted to the computed classes.
- **Grid:** n ∈ {5, 10, 20}, m ∈ {5, 10, 20}, r ∈ {0, 10}.

## Predictions
- **P1:** with n = 10 and m = 10, the target is among the candidates at the full pipeline's chosen state for ≥ 95 % of these QCBs.
- **P2:** some configuration with n ≤ 10, m ≤ 10 and r = 10 keeps D ≥ D(full) − 1 and Q ≤ Q(full) + 1 in these four cells.
- **P3:** that configuration's search cost is ≤ .40 of the full search at K = 100 and ≤ .30 at K = 200.

## Use
- If P2 and P3 hold, a two-stage v2.7 is proposed to the user for the high-K / high-resolution cells (TinyImageNet, STL-10-96).
- Its equivalence on the final rows can then be checked: final_v27 now stores the per-class screen gains, but a pre-search would still have to be run.
- The running final run is not changed.
- If P1 or P2 fails, the K dependence stays, and the cost is reported as a limitation, together with screen-budget and precision options.
