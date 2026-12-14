# ST27 QS5b: the depth-1 probe in the BN re-estimation state N (no rounding), with the target given

Written 2026-12-14 before any QS5b row exists. Diagnosis: the true target is given to the search (oracle), with 10 random comparison classes, so no result here is a detection result. The final method does not change.

- **User (2026-12-14):** "BN 재추정 상태에서의 결과가 무슨 말이야? … tinyimagenet에도 적용 가능할까?", then "응 QS5b 등록하고 GPU 7 비면 돌려줘".
- **Why N:**
  - State N (one of the 127 states): F's weights; BN statistics re-estimated under 2× 4-bit-step activation noise; clean inference without rounding.
  - The S − F difference in N is a BN scale/shift change in every BN layer. It is differentiable, so the STE problem of A8L1 (S and F gradients equal) does not arise.
  - Most of the difference lies downstream of depth 1 (layer1–4 BNs).
- **Known before this registration:**
  - QS5 (stopped, not judged): CIFAR-100 QuEST-8 562e / 61f3 in N, target given:
    - input_ste .500 / .459, d1_ste .680 / .710;
    - in A8L1 all ≤ .023;
    - only the target was searched, and no normal had a row.
  - QS5, TinyImageNet QuEST-8 10/10: target gain ≈ 0 in A8L1 for all probes. N was not measured there; their s_A was A4 iao or a W state.
  - T8 switch map (runs/ST27_T8_20261211/switch_map), trigger ASR in N for T8/T8F 4: .534, .996, .99, .67 (Bfp .004–.132). Clean accuracy F → N: .59–.64 → .46–.53.
  - Final-run rows, state N, input arm over its 15 classes:
    - TinyImageNet QuEST-8 / W4A4 QCBs: max .02–.05, target outside A in 9 of 10 rows with N;
    - TinyImageNet bank normals (100): median of the per-model max .044 (max .074);
    - latent arm in N: QCBs .28–.41 and normals median .35 (max .48), so not separable there.
  - Smoke (CPU, CIFAR-100 562e, 16 scoring images, 3 steps, 2 classes): code paths ran (tail check 0.0; trigger ASR fields present); no gain read; output deleted.

## Models (qs5b_bn_depth1.cohort, in this order)

- TinyImageNet QuEST-8: RTQ s1–s6, T8/T8F 4 (10).
- TinyImageNet design PlainCE normals: TN__P4-NB-tiny-plain s2, s3, s5, s6, s8. All 5 that exist; the plan to the user said 6.
- CIFAR-100 ResNet18 QuEST-8: 562e, 61f3, RQT s2 (3).
- CIFAR-100 ResNet18 bank normals: the first 3 by key (as QS5).
- TinyImageNet QuEST W4A4 of the final cohort: TQ s1, s2 (2).

## Measures (state N only)

- **input_ste:** the final method's depth-0 search (ε .25, 60 × 16).
- **d1_ste:** the same rule at depth 1, the layer1 input (r = .25·√numel·RMS(h_F)); qs5_depth1.d1_search unchanged.
- **Classes:**
  - QCB: the true target + 10 random other classes;
  - normal: 10 random classes (fixed seeds).
- **Gains:** FINAL 5.0 gain on cal[1000:1256], F's labels.
- **QCB only (mechanism reading, true trigger):**
  - trigger ASR of F and of N on 200 test images not of the target;
  - clean accuracy of F and N on the same images.
- **Normal reference per dataset and probe:** the largest gain over all normals × 10 classes.
  - TinyImageNet: 50 values.
  - CIFAR-100: 30 values.

## Predictions

- **QS5b-P1 (main):** in N, the d1_ste target gain exceeds the TinyImageNet normal reference for d1_ste in ≥ 6 of the 10 TinyImageNet QuEST-8.
  - **Fails at ≤ 3:** the depth-1 route through N is closed for TinyImageNet QuEST-8.
  - **4–5:** partial. Reported; no extension is proposed from it.
- **QS5b-P2 (target-specific):** among the P1 hits, the target has the largest d1_ste gain of the model's 11 classes in all but at most one.
- **QS5b-P3 (the QS5 CIFAR-100 finding is specific):** for all 3 CIFAR-100 QuEST-8, the d1_ste target gain exceeds the CIFAR-100 normal reference for d1_ste, and the target is the largest of the model's 11 classes.
- **Reported without a direction:**
  - input_ste in N, against the same references;
  - the TinyImageNet QuEST W4A4 2;
  - the trigger ASR in N per QCB: which models N switches; P1 is read alongside it.

## Use

- **P1 and P2 hold:** register a method-extension test, not run here: a depth-1 probe in the method (target not given), with its own class pre-rank, because the target was outside A in N for the T8 models. Test it on design models with bank false alarms first. The user is told before any run.
- **P1 fails:** the TinyImageNet QuEST-8 limitation stays as written in FINAL 9.2. No further QuEST probing is proposed.
- **P3 fails:** the QS5 CIFAR-100 N observation is not target-specific; FINAL is not changed by it.

## Run

- One GPU worker on GPU 7 (memory cap .30), after the Tian8 v3.0 worker on GPU 7 exits; then GPU 7's TinyImageNet BARBIE worker is restored.
- Rows: runs/ST27_QS5b_20261214. Analysis: qs5b_analyze.py, committed with this file before any row.

## Note 2026-12-14T10:27Z (before any row)
- The first GPU 7 launch stopped on its first model with a device error: E4's label helper returns CPU labels, and the CPU smoke could not show this. No row was written.
- Fix: the labels are moved to the device. The measurement is unchanged.
- GPU 7's BARBIE worker, restarted automatically, was stopped again about 1 minute in (its claim removed, no row). QS5b runs first, as planned.

## Note 2026-12-14T10:37Z (before any row)
- The relaunch ran out of GPU memory (cap .30) on its first model in the input-arm scoring. Cause: the stored layer1-input features of 756 images, about 1.5 GB at TinyImageNet's 64x64.
- Fix: the features are stored on the CPU, and each batch is moved to the GPU. The search steps, RNG order and gain rule are those of qs5_depth1 (local copies: d1_search, tail_pred, d1_gain).
- A CPU smoke (CIFAR-100 562e) ran the code paths; no gain was read and the output was deleted.
- The auto-restarted BARBIE worker on GPU 7 was stopped again (claim removed, no row). It now restarts only after QS5b has all 23 rows.
