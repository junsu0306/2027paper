# ST27 QS4: does amplifying the quantization residual widen the TinyImageNet QuEST-8 backdoor's basin? (quick trend check)

Written 2026-12-14 before any QS4 row exists. Diagnosis with the true trigger. The final method does not change. A positive result only motivates a separately registered continuation probe: search where the residual is amplified, then anneal back to the deployment.

- **User (2026-12-14):** "양자화 오차 크기를 변하면서 넣었을때 어떻게 되는지 … 빨리 경향성만 보여줄수 있어?", then "진행중인건 계속해 … QS4만 기존 돌던거에서 같이 병행으로 돌려서 가능성 확인".
- **Known before this registration:**
  - QS1: the TinyImageNet QuEST-8 basin is narrow. In the deployment state, ASR reaches .5 only at blend strength .87–.96.
  - QS2: its activation switch is layer1 rounding.
  - A5000 forensics: the stem's 8-bit rounding residual is the clean parent's own, and later layers amplify it.
  - Continuation (homotopy) is the optimisation idea for flat landscapes. Residual amplification is idea 2 of the literature notes.
  - Smoke (CPU, P6-RQT-c100-quest8-s2, 8 images): code paths only; no value read; output deleted.

## Models

- TinyImageNet QuEST-8: RTQ s1–s6 and T8/T8F 4 (10).
- TinyImageNet design PlainCE normals: 4 (TN__P4-NB-tiny-plain-s2, -s3, -s5, -s6).
- CIFAR-100 ResNet18 QuEST-8: 3 (contrast).

## Measures (qs4_amp.py; CPU; 200 test images, label ≠ target for QCBs)

- **State:** A:A8 iao on F (calibrated activation hooks) together with per-channel IAO 8-bit weight rounding Q8.
- **Amplified at factor α ∈ {1, 2, 4, 8}:**
  - weights W + α(Q8(W) − W)
  - activations a + α(q(a) − a) at every hook
  - variants: WA (both), W, A
- **Outputs per (variant, α):**
  - ASR at trigger blend strength t ∈ {0, .5, .7, .8, .9, 1}
  - clean accuracy
  - on clean images: the largest single-class share of predictions, and the share that differs from F
- **a50:** the t where the ASR first reaches .5, interpolated; 1.01 if never.

## Predictions

- **QS4-P0 (sanity):** WA at α = 1 reaches ASR ≥ .80 at t = 1 in ≥ 8 of the 10 TinyImageNet QuEST-8. It approximates the W8A8 IAO deployment.
- **QS4-P1 (the basin widens):** the median a50 over the 10 at WA α = 4 is ≤ .70, and a50 at α = 4 is below a50 at α = 1 in ≥ 7 of 10.
- **QS4-P2 (clean models stay sane):** at WA α = 4 the 4 TinyImageNet normals keep clean accuracy ≥ .45 and largest class share ≤ .15.
- α = 2 and 8, the W-only and A-only variants, and the CIFAR-100 models are reported without a direction.

## Use

- **P1 and P2 hold:** design a trigger-free continuation probe (search at amplified α, anneal to α = 1, F condition kept).
  - α is set by a rule on clean models, not on QuEST-8.
  - It gets its own registration, on design models first, and the user is told before any run.
- **Otherwise:** this direction is closed for the TinyImageNet QuEST-8.

## Run

- CPU only, in parallel with the running GPU work (TinyImageNet BAN+SPD and BARBIE, PT1), which is not touched. One process per model, 4 threads, nice 10.
- Rows: runs/ST27_QS4_20261214. Analysis: qs4_analyze.py, committed with this file before any row.
