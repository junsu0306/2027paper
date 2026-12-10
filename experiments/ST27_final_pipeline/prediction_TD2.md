# ST27 TD2: a search that sees activation rounding, or needs no gradient (TinyImageNet QuEST)

Written 2026-12-10T12:44Z, before any TD2 row. User (2026-12-10): "td1은 거의 분석이 된 것 같으니깐 멈추고 td2를 최대한 빨리 진행해 줘".

## Why
- **TD1 (stopped; 10 Tiny QCBs, 6 CIFAR-100 references, 4 normals; td1_tables.md):**
  - The state space and the score definition are not the cause: every QCB has a switching state, and G_full is .81–.92.
  - The budget is a cause for Tian and QuEST (G_.10 .17–.29 vs .35–.68 on CIFAR-100).
  - Ma is search-limited: 300 steps reach .48–.56.
  - Tiny QuEST is not found by any TD1 search, even when the search is restricted to the trigger mask (≤ .09 vs a uniform masked patch .23–.29). So the search direction is wrong, not the dimension.
- **Code fact:** every deploysim activation quantizer is straight-through (gradient 1 inside the clamp range). QuEST W4A4's switch acts through 4-bit activation rounding, so the search gradient ignores the mechanism the switch uses.
- **Smoke check of the patch (5dff, A:A4 iaoBN):** the forward is identical; the gradient changes (cosine with STE .47).

## Models (td2_search.model_list)
- All TD1 QCB rows: 10 Tiny QCBs and 6 CIFAR-100 references, each in its TD1 s_on, with the target class.
- Normals, in the states A:A4 iaoBN and A:A4 iao, with 4 random classes plus their own k*:
  - Tiny: PlainCE ×4 and the 2 no-poison QuEST controls;
  - CIFAR-100: PlainCE ×2, QAT-W4A4-EFRAP ×1, control ×1.

## Configs (β .10, 16 images per step; gains on held-out cal[1000:1500])
| config | search |
|---|---|
| b0 | STE, full resolution, 60 steps (the pipeline search) |
| p16 | STE, perturbation parametrised at 16 × 16 and upsampled, 60 steps |
| s03 | soft-rounding backward τ .3, full resolution, 60 steps |
| s01 | soft-rounding backward τ .1, full resolution, 60 steps |
| s03L | s03 with 300 steps |
| z16 | gradient-free ES (16 antithetic direction pairs per step, exact quantized forward), 16 × 16, 150 steps |

## Predictions and decision rules
- **P1 (Tiny QuEST, the target):** at least one of s03, s01, s03L, z16 reaches ≥ .5·G_.10 (its TD1 value) for ≥ 3/4 Tiny QuEST QCBs. b0 does not (TD1: ≤ .05).
- **P2 (false alarms):**
  - For that config, the maximum gain over each normal's tested (state, class) pairs stays below the median Tiny QuEST target gain under the same config, for ≥ 5/6 Tiny normals.
  - The CIFAR-100 normals' maximum rises by ≤ .05 over b0.
- **P3 (no harm):** for that config, the CIFAR-100 references' target gain is ≥ b0 − .05 for ≥ 5/6.
- **Reported, not judged:** Tian and Ma under every config; p16 versus b0 (resolution-normalised parametrisation on its own).

## Use
- A config passing P1–P3 becomes a candidate search change. It then gets its own registration and runs the full v2.8 pipeline on the design models and the Tiny cohort before any adoption.
- If none passes:
  - Tiny QuEST is reported as a limitation. Mechanism: a first-layer, 4-bit activation-rounding switch at 64 × 64 that the STE gradient cannot follow.
  - z16 says whether an exact-forward search would help, at its cost.
- Rows: runs/ST27_TD2_20261210/results.

## Addendum 2026-12-10T12:51Z (before the analysis; 3 early rows set aside unread for judgement)
- **OOM fix:** a worker died of OOM in z16, which put 512 Tiny images through S in one batch. z16 now evaluates in fixed chunks of 128 images, the same for every model.
  - Activation-quantized states are sensitive to batch size, so all rows are rerun with the fixed chunking.
  - The 3 rows written before the fix are in results/superseded/ and are not used.
- **VGG added** (user: "다른 구조에 악영향을 끼칠 가능성은 없는 거야?"):
  - CIFAR-100 VGG QuEST W4A4 cc79 in its E4 s* with its target (a reference QCB).
  - CIFAR-100 VGG PlainCE ×2, QAT-W4A4-EFRAP ×1 and control ×1 as normals.
  - P2 and P3 are judged on ResNet18 as registered; the VGG rows are reported next to them, with the same bounds.

## Note 2026-12-10T13:24Z (after the stop; user: "td2는 멈추고")
- TD2 stopped with all 16 QCB rows (10 Tiny, 6 CIFAR-100 R18 references). The normals and the VGG rows were not run.
- **P1 fails, and the result is final:** for every Tiny QuEST QCB, the best of s03 / s01 / s03L / z16 is ≤ .014, against .5·G_.10 = .12–.15.
- P2 and P3 are not evaluated: no config passed P1, so they cannot change the decision. Under "Use", Tiny QuEST is a limitation for input search.
- **Reported, not judged:**
  - Soft rounding lowers the CIFAR-100 QuEST-8 reference from .30 (b0) to −.01 / .05.
  - ES (z16) is ≈ 0 on every model.
  - 300 steps (s03L; equal to STE in weight states) reach .47–.57 on Tiny Ma and .11–.15 on Tiny Tian.
