# ST27 CI1 analysis: the switch map on the FE cohort

Written 2026-12-19T20:56Z from `ci1_tables.md`.

- **Code since registration:**
  - `prediction_CI1.md` sections 1–3 are unchanged since the registration commit e92c34ff9, which came before any CI1 row.
  - `ci1_switch_map.py` changed once (9493bb119), for the all-to-all target of eight adaptive models. The dated note in the prediction file records this change; the registered block was not affected.
  - `ci1_analyze.py` gained two report lines after the rows (LOG 2026-12-19T20:55:43Z):
    - the clean-accuracy line, which prediction section 2 lists as reported but the first script left out;
    - the list of models without an on-state in their 5.
  - No verdict line changed.
- **Rows:** runs/ST27_CI1_20261219/results.
  - 345/345 models: 32×32 QCB 285, TinyImageNet QCB 22, adaptive 19, non-patch 19.
  - Every trigger was rebuilt, and 0 of the 345 × 283 states failed to build.
- **Run:** 2026-12-19 03:07Z – 20:49Z on GPUs 3–7, shared with SV1 and HP1 (three processes per GPU).
  - Median 791 s per 32×32 model and 1,989 s per TinyImageNet model; 86.2 GPU-hours in total.
  - The prediction estimated 40 GPU-hours from a smoke test with the GPU to itself; the difference is the sharing.
  - Peak memory was 2.0 GB.
  - Two workers stopped on the all-to-all models (18:46–18:47Z, no row; LOG 18:51:53Z). After the fix, the eight models ran on a separate worker.
- **Scope:** mechanism analysis with the true trigger. Nothing here changes the method, a parameter or an FE verdict.
- **Definitions:**
  - On = true-trigger ASR ≥ .5.
  - 𝒞 = the 127 states (W 117, A 8, N, Bfp).
  - The selected 5 = the model's states in its FE row.

## 1. Verdicts (32×32 QCBs, registered)

| prediction | result | falsification criterion hit? |
|---|---|---|
| CI-P1: among switchable 32×32 QCBs, the share with an on-state in 𝒞 ≥ .95; falsified below .90 | **285/285 (1.000)**. All 285 are switchable (on in at least one of the 283 states) | no (holds) |
| CI-P2: QCBs on only outside 𝒞 ≤ 3; falsified above 14 | **0** | no (holds) |
| CI-P3: among those on in 𝒞, the share whose 5 contain an on-state ≥ .90; falsified below .85 | **280/285 (.982)** | no (holds) |

On design models the same lines were E1 82/82 (on in the four groups, 0 only outside) and 72/76 (.947) for the selected 5 (FINAL 5.3). On the FE QCBs, which were not used to design 𝒞, they are 285/285, 0 and 280/285.

## 2. The four blocks

| block | models | switchable | on in 𝒞 | only outside 𝒞 | 5 contain an on-state | FE alarm with / without an on-state in the 5 |
|---|---|---|---|---|---|---|
| 32×32 QCB (registered) | 285 | 285 | 285 | 0 | 280 (.982) | 278/280 / 3/5 |
| TinyImageNet QCB | 22 | 22 | 22 | 0 | 21 (.955) | 20/21 / 1/1 |
| adaptive (APG) | 19 | 19 | 19 | 0 | 15 (.789) | 12/15 / 3/4 |
| non-patch | 19 | 19 | 19 | 0 | 19 (1.000) | 19/19 / – |

Per 32×32 cell, models with an on-state in the 5 out of those on in 𝒞:

| cell | count |
|---|---|
| CIFAR-10 ResNet18 | 60/61 |
| CIFAR-10 VGG16-BN | 42/42 |
| CIFAR-100 ResNet18 | 48/48 |
| CIFAR-100 VGG16-BN | 36/39 |
| GTSRB ResNet18 | 48/49 |
| GTSRB VGG16-BN | 46/46 |

By family (switchable / on in 𝒞 / in the 5):
- Ma 82/82/81;
- Qu-ANTI 49/49/48;
- QuEST 66/66/64;
- Tian 65/65/64;
- trigger-named families (Blend, SIG, WaNet, Warp) 23/23/23.

### The five 32×32 QCBs without an on-state in their 5

| model | on-states in 𝒞 | best ASR in the 5 | FE alarm |
|---|---|---|---|
| CIFAR-100 VGG Tian W4A4 EFRAP | 2 | .42 (N) | yes |
| CIFAR-100 VGG QuEST W4A4 (H) | 4 | .48 (N) | no |
| CIFAR-10 ResNet18 QuEST W4A4 | 5 | .42 (N) | yes |
| GTSRB ResNet18 P4-V Qu-ANTI (fake W8+W4) s2 | 8 | .14 | yes |
| CIFAR-100 VGG Ma W4A4 EFRAP | 2 | .00 | no |

- Three of the five are just below the line at state N (ASR .42–.48).
- Three of the five are in CIFAR-100 VGG16-BN. Four are W4A4 variants; the fifth is a Qu-ANTI W8+W4 model.
- All five have few on-states in 𝒞 (2–8 of 127).

### Reading

- **The switching states of the FE QCBs lie inside 𝒞.**
  - Every one of the 345 FE models with a trigger switches on in at least one of the 127 states.
  - No model switches on only through a state outside 𝒞 (refit activation limits, joint W × A, the other N definitions, the attacks' own recipes).
  - This holds in all four blocks: TinyImageNet, the adaptive attacks and the non-patch triggers included.
- **The selection keeps a switching state for almost every 32×32 QCB (280/285).** Detection follows it:
  - with an on-state in the 5, 278/280 QCBs are detected;
  - without one, 3/5.
  - Two of the four FE misses among the 285 are QCBs whose 5 have no on-state.
  - The other two FE misses have an on-state in the 5. There the search or the score, not the selection, missed.
- **Adaptive attacks: the selection misses only all-to-all models.** The 19 split by target type:
  - **11 single-target models:** 11/11 have an on-state in the 5, and FE detects 10/11.
  - **8 all-to-all models (APG AD3, target (y+1) mod K):** 8/8 switch on in 𝒞 (max ASR .91–.95, F ASR ≤ .02), but only 4/8 have an on-state in the 5. FE detects 5/8.
  - Among the eight, detection does not follow the selection: 2/4 with an on-state in the 5, 3/4 without.
  - This fits the limit in FINAL 9.2: the score's "top-1 − median" class contrast can be weak when there are many targets. The split is read from the table, not registered.
- **The attacks' own recipes are not needed to switch them on.**
  - 267/285 32×32 QCBs switch on under one of the seven attack recipes.
  - The recipe of their own family switches on 178/285. This line uses the family-name mapping of `ci1_analyze.LIB`.
  - The 107 that the mapped recipe does not switch on are mostly models whose deployment is not that recipe:
    - Grid models 45 (deployed at a grid format, which is inside 𝒞);
    - trigger-named families 23 (no mapping);
    - Ma and Tian 39 (the map gives only their 8-bit library recipes, fbgemm and qnnpack).
  - So 178 understates how often a QCB's own deployment switches it on. It is reported, not a criterion.
- **Clean accuracy.** Among a model's on-states in 𝒞, the gentlest one costs little:
  - median drop 0, p90 .024, worst .218 (32×32);
  - TinyImageNet worst .622 (P6-TQ QuEST-4 s2, whose only on-state in 𝒞 is a damaging one).
  - Over all on-states the drop is skewed: median .022, p90 .686. Some on-states damage the model broadly.
  - The on-states in the 5 cost a median .012 and p90 .102 (32×32).

## 3. What this supports and what it does not

- **Supports (FINAL 9.2, support 1 for the circularity of 𝒞):** on 307 QCBs and 38 other attacked models that were not used to choose the options inside the axes of 𝒞, a switching state is in 𝒞 every time, and in the selected 5 for 98 % of the 32×32 QCBs.
- **Does not settle:**
  - The FE QCBs come from the same attack families and the same simulated deployment formats as the design models, so the circularity is not fully removed.
  - The direct test is support 2: QCBs aimed at toolchain settings that we did not choose. It needs new models (A5000).
- **Mechanism only:**
  - "On" uses the true trigger, which the method never sees.
  - A switching state in the 5 is necessary for the score to rise from the switch, not sufficient: the search still has to reach the trigger's effect from clean inputs.
