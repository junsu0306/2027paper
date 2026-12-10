# ST27 TD1: why the input search misses TinyImageNet QCBs (mechanism analysis with the true trigger)

Written 2026-12-10T11:35Z, before any TD1 row exists. User approval (2026-12-10): "tiny imagenet 원인 진단은 진행해 주고".
The true trigger is used only to explain the miss (CLAUDE / memory rule: true trigger only for mechanism analysis). No
detector setting is chosen from it directly; a fix must be trigger-free and gets its own registration.

## Why
- TN1, first 4 Tiny QCBs:
  - Tian cfad M .428 (k* = target).
  - Tian 03fb M .068.
  - QuEST 5dff and 7297 M .437 / .224, but with non-target classes. Their own target gains are .094 / .198.
  - In the 127-state screen, the QuEST target gain is ≤ .004 in every state.
- E1 (6 of these QCBs): the true trigger switches on in many candidate states (W groups up to ASR .99–1.0; Tian also in N and Bfp at 1.0). So the miss is not obviously the state space.
- Past: ST15 and ST19 missed Tiny QCBs; E3 found the target gain in switching states to be about 0.

## Models (fixed list, td1_models.json written by the script at start)
- Tiny QCBs: the 10 TN1 QCBs (Ma-8 4, QuEST W4A4 4, Tian-8 2; Patch12x12).
- CIFAR-100 ResNet18 reference QCBs (design models, the first in key order of each family present):
  - Tian-8 9266
  - QuEST-8 bdd1
  - Ma W4A4 608c and ac66
  - Tian W4A4 3fd0 and 4569
- Normals (natural-gain baseline):
  - the first 3 Tiny PlainCE of the TN1 cohort in key order;
  - 2 CIFAR-100 R18 PlainCE design models (3ad0, 49b5).

## Measures (labels = F's predictions; search images cal[0:500]; all gains on held-out cal[1000:1500], as M)
1. **ASR map.** True-trigger ASR in S, for every one of the 127 candidate states (W117, A8, N, Bfp), over images with label ≠ target.
   - s_on = the state with the highest ASR (the first in v2.7 order on ties).
2. **Oracle gains in s_on** (gain = the pipeline's gain for the target: S says target and F keeps its label, minus the clean count, over images with label ≠ target):
   - G_full: the true trigger itself. Also reported: ASR_S, and F_keep = the share of triggered images where F keeps its label.
   - G_β: the additive version the search could reach, x + c·mask clamped, with c = min(1, β·√numel / ‖mask‖₂), for β .10 and .25.
3. **Search target gain in s_on** for the target class (D0 = 0). c0 is the pipeline setting.

   | config | β | steps | images per step | loss | restriction |
   |---|---|---|---|---|---|
   | c0 | .10 | 60 | 16 | S → target + F keeps its label | none |
   | c1 | .10 | 300 | 16 | same | none |
   | c2 | .10 | 60 | 64 | same | none |
   | c3 | .25 | 60 | 16 | same | none |
   | c4 | .10 | 60 | 16 | S → target only (gain still counted with the F condition) | none |
   | c5 | .10 | 60 | 16 | same as c0 | D kept inside the trigger mask (trigger-informed, mechanism only) |

4. **Normals.**
   - States: N, plus the model's own s* if its TN1 or E4 row exists when it runs (recorded).
   - Classes: 5 random (seeded by key), plus its own k* if present.
   - Configs c0–c5, where c5 uses the trigger mask of the same dataset.
   - Reported: the maximum gain over those classes.

## Decision rules (Tiny, over the 10 Tiny QCBs; "most" = at least 5/10). Each cause can hold independently.
- **A. State space:** ASR(s_on) < .5 for most.
- **B. Score definition / F condition:** G_full < .3 for most, while ASR(s_on) ≥ .5.
- **C. Budget:** G_.10 < .3 while G_full ≥ .3 for most, and the CIFAR-100 references have G_.10 ≥ .3 for at least 4/6. In that case the β .10 budget does not carry over to 64 × 64.
- **D. Search:** G_.10 ≥ .3 but c0 < .5·G_.10 for most.
  - What closes the gap: the configs among c1–c5 that reach ≥ .5·G_.10 for most.
  - c5 closing it while c1/c2 do not means the problem is locating the trigger in 12,288 dimensions.

## Predictions (written before the rows)
- P-A: A does not hold. ASR(s_on) ≥ .5 for ≥ 9/10. E1 already shows this for 6/6.
- P-B: B does not hold. G_full ≥ .3 and F_keep ≥ .6 for ≥ 7/10.
- P-C: C does not hold. G_.10 ≥ .3 for ≥ 7/10 Tiny QCBs and for ≥ 4/6 references.
- P-D: D holds for Tiny and not for the references. The references have c0 ≥ .5·G_.10 for ≥ 4/6.
  - c5 closes the Tiny gap for most.
  - c1 (5× steps) does not close it for most.
- Normals: c1–c5 raise the normals' maximum gain by less than they raise the Tiny QCB target gain (median over models). This is reported only; it is not judged here.

## Use
- The decision rules choose which trigger-free change to try next. For example, under D with c5: a localized or sparse search over unknown positions. That change gets its own registration and runs on QCBs and normals before any adoption.
- If A–D all fail to explain the miss, this is reported as such.
- Rows: runs/ST27_TD1_20261210/results. Analysis: td1_analyze.py, written before the rows are read.

## Amendment 2026-12-10T11:48Z (after the smoke test, before any real row; smoke rows in the scratchpad, not used)
- **What the smoke test showed:** on the CIFAR-100 reference Tian-8 9266, the state with the highest true-trigger ASR (W:INT4 tensor sym nofold max all, ASR 1.0) is collapsed. S says the target on clean images too, so every gain there is negative (G_full −.09).
- **Change 1 (s_on):** s_on is the state with the largest G_full, i.e. the largest pipeline gain of the true trigger, computed for all 127 states. Also recorded per state: ASR, the clean target rate, and G_full.
- **Change 2 (rule A):** A now uses switch_max = max over states of (ASR − clean target rate). A holds if switch_max < .5 for most. B holds if G_full(s_on) < .3 while switch_max ≥ .5.
- P-A reads accordingly: a state switches (switch_max ≥ .5) for ≥ 9/10.
- Nothing else changes.
