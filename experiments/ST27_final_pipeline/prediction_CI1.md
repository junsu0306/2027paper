# ST27 CI1: the switch map on the FE cohort (is a switching state inside 𝒞 and inside the selected 5?)

Written 2026-12-19T02:59Z, before any CI1 row exists. Committed with the code (`ci1_switch_map.py`, `ci1_analyze.py`) before the launch.

- **User (2026-12-19):** "받는 동안 𝒞 서술 FINAL에 반영해줘. 그리고 실험 나머지 실험들도 전부 진행해줘". This is the approval to run the remaining experiments. This check is the first planned support for the circularity limit (FINAL 9.2, "보강 1").
- **Kind:** mechanism analysis with the true trigger. The trigger never enters the method or an FE verdict, and nothing here changes the method, a parameter or a verdict.
- **Known before this file:**
  - E1 (design QCBs): 82/82 switch on within the four groups of the 127 states. 0 switch on only with an attack recipe or outside those groups, out of 283 widened states.
  - Selection on design models (FINAL 5.3): the selected 5 contain a switching state for 72/76 (32×32) and 9/10 (TinyImageNet).
  - FE detection: 281/285 (32×32) and 21/22 (TinyImageNet).
  - No FE model has been put through a switch map. Two models (one 32×32, one TinyImageNet) were run for 6 states each in a smoke test (scratchpad, not used).

## 1. Measurement

- **Models (FE cohort):**
  - role qcb: 32×32 285 (final_cohort_v3.json 281 + _addC 4) and TinyImageNet 22;
  - role adaptive: 19;
  - role nonpatch: 19.
  - The late set is not included.
- **States:** E1's widened pool with E1's code unchanged (`e1_switch_map.states` and `make`), 283 states:
  - W 117, A 8 (together with N and Bfp, the 127 of 𝒞);
  - outside the 127: activation limits refit 3 (Aclip), joint W × A 144 (J), N1 and Bq;
  - the attacks' own recipes 7 (lib, references).
- **Images:** 500 test images with label ≠ target. ASR is the share classified as the target under the true trigger; clean accuracy is on the same images without the trigger.
- **On:** ASR ≥ .5 in the state (E1's rule).
- **Selected 5:** the model's 5 states in its FE row.
- **A trigger the code cannot rebuild** is recorded with its error, and that model has no states.

## 2. Measures and predictions (32×32 QCBs; TinyImageNet, adaptive and non-patch reported with the same lines)

Switchable = on in at least one of the 283 states (including the attacks' own recipes). A QCB that is on nowhere is reported separately with the reason (trigger rebuilt wrongly, or its attack failed under every public state). It is not counted for or against 𝒞.

- **CI-P1 (𝒞 holds a switching state):** among switchable 32×32 QCBs, the share with an on-state among the 127 is ≥ .95.
  - **Falsified** below .90. Between the two: "partly supported".
  - Basis: E1 82/82. The FE QCBs come from the same attack families, but they are other models and include recipes the design set did not have (P6 QT variants).
- **CI-P2 (nothing only outside 𝒞):** 32×32 QCBs that are on in some state outside the 127 (Aclip, J, N1, Bq, lib) and in none of the 127: ≤ 3.
  - **Falsified** above 14 (5 % of 285).
  - Basis: E1 found 0.
- **CI-P3 (the selection keeps it):** among the 32×32 QCBs with an on-state among the 127, the share whose 5 FE states contain an on-state is ≥ .90.
  - **Falsified** below .85.
  - Basis: 72/76 (.947) on design models.
- **Reported, not criteria:**
  - **Link to detection:** FE detection among QCBs with an on-state in their 5 and among those without one.
  - **Recipe check:** whether each QCB's own recipe (lib state of its family) switches it on.
  - **Per group:** counts per group of the 283 states.
  - **Clean-accuracy damage:** for the states that switch QCBs on.

## 3. Run

- **Cost:** about 7 min per 32×32 model and 22 min per TinyImageNet model (smoke test: 1.5 s and 4.7 s per state; peak 0.6 and 1.9 GB). About 40 GPU-hours in total.
- **Rows:** runs/ST27_CI1_20261219/results/*.jsonl, claim mode.
- **GPUs:** 3–7, shared with SV1 and HP1. At least 1,024 MiB is kept free on every GPU.
- **Stop rules:**
  - a model with a run error is rerun once (logged);
  - state-build errors are recorded as in E1;
  - nothing in sections 1–2 changes after the first row.

## Note 2026-12-19T18:51:53Z (after rows exist; nothing above is changed)

- Eight adaptive APG AD3 models (CIFAR-10 and GTSRB ResNet18; Ma-8, Qu-ANTI, Tian-4, Tian-8) have the all-to-all target "(y+1) mod K" in info.json. The first runner could not parse it, and two workers stopped on two of these models (GPU 3 and 6, 18:46–18:47Z, no row).
- For these eight models, ASR is the share of the first 500 test images whose triggered prediction is (y + 1) mod K. No image is excluded, because that target never equals the label. Everything else is unchanged.
- They belong to the adaptive block, which is reported only; the registered lines (32×32 QCBs) are not affected.
