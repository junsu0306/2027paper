# ST27 QS5c: later depths in N and depth 1 in Bfp, target given — analysis (diagnosis; the method is unchanged)

Written 2026-12-14T12:42Z from qs5c_tables.md (qs5c_analyze.py, committed with prediction_QS5c.md in 3b0b12f6 before any row).
- Rows: runs/ST27_QS5c_20261214, 23/23, GPU 7, 11:35–12:41Z, 0 errors.
- Oracle: the true target is given, with QS5b's 10 random comparison classes. N/d0 and N/d1 come from QS5b.

| prediction | result | falsification criterion hit? |
|---|---|---|
| QS5c-P1: at the layer4 input in N, ≤ 5/10 TinyImageNet QuEST-8 hits (target > normal reference and first of 11) | 1/10 (normal reference .388; targets .25–.41, first in 6/10) | no (holds) |
| QS5c-P2: TinyImageNet normal reference at N/d4 ≥ .05 | .388 | no (holds) |
| QS5c-P3: Bfp at depth 1, ≤ 3/10 hits | 2/10 (targets .000–.008; reference .004) | no (holds) |

**Use (registered):** P1 holds, so depth 1 is a distinct probe depth and the method-extension test adds the depth-1 arm. P3: the trace is carried by N's noise-driven re-estimation, not by re-estimation alone (Bfp ≈ 0).

## Reading: hits per probe, TinyImageNet QuEST-8 (10)

| probe (state N unless noted) | d0 input | d1 layer1 in | d2 layer2 in | d3 layer3 in | d4 layer4 in | Bfp d1 |
|---|---|---|---|---|---|---|
| normal reference (5 normals × 10 random classes) | .043 | .012 | .118 | .230 | .388 | .004 |
| target gain range | .016–.130 | .020–.282 | .324–.559 | .253–.533 | .253–.408 | .000–.008 |
| largest other class | ≤ .075 | ≤ .008 | ≤ .161 | ≤ .277 | ≤ .363 | ≤ .004 |
| hits | 5 | 10 | 10 | 10 | 1 | 2 |

- **The registered reading is only half the story.** P1 was about layer4, and it holds. The layer2 and layer3 inputs, however, are hits in 10/10 as well. Only the probe nearest the output is swamped.
- **The pattern is "after the stem, before the last block".**
  - Natural S − F flips grow with depth: the normal reference rises .012 → .118 → .230 → .388 from d1 to d4.
  - The target's signal is largest at d2 (.32–.56, about 3–5× the reference) and is still clear at d3.
  - At d1 the separation is the cleanest in ratio, but the signal is small (median .081).
- **Why the final run did not see it at layer3:**
  - The final latent arm in N used the layer3 boundary for these models (rule M) and the same search rule. So this signal was within reach of the final method.
  - In 9 of 10, the target was not among the arm's candidates (latent pre-rank, 20 steps, among 200 classes): a candidate failure.
  - In the final run the normals' N latent maxima at their best classes were median .35 (max .48). That is above most of these layer3 target gains, so even with the target as a candidate the layer3 arm would sit near the bank.
- **Bfp shows nothing (2/10 "hits" at .004–.008, i.e. 1–2 images).** The trace needs the activation noise of N, which matches QuEST's Q path: its BN was trained on noisy quantized activations (BN1).
- **TinyImageNet QuEST W4A4 (final, 2):** no signal at d0–d2. The target is first at d3 (.327, .173) and d4 (.343, .290), near or below the references (one d3 hit).
- **CIFAR-100 QuEST-8 (3):** hits at d0–d3 in 3/3. At d4 the target is first but below the reference .522. Bfp: .004–.024.

## For the extension test (not decided here)

- The depth-1 arm is supported by the registered rule (P1 holds).
- d2 has larger margins. But d2 is one of rule M's candidate boundaries, not an architecture-independent point, so it would change rule M rather than add a probe.
- The candidate stage is the other half: an arm needs its own pre-rank to find the target among 200 classes.
- Both points go into the extension registration.

Tables: qs5c_tables.md.

## Correction 2026-12-14T14:11Z (position names; the results and verdicts are unchanged)
- QS5c names depths by block input. Rule M's boundaries are block outputs (ResNet18 layer2/3/4 outputs; final_v29.POS with forward hooks).
- So QS5c's d2 (layer2 input = layer1 output) is **not** one of rule M's boundaries. The line above saying "d2 is one of rule M's candidate boundaries" is wrong.
- QS5c's d3 (layer3 input) is rule M's "layer2", and d4 (layer4 input) is rule M's "layer3".
- "Why the final run did not see it at layer3", restated: rule M chose "layer3" in N, which is the layer3 output = QS5c's d4, the swamped depth. It did so in 9/10 (the 10th chose "layer4").
  - At rule M's "layer2" (= d3, 10/10 hits with the target given) the stored rank contrast was lower (.09–.17 vs .15–.23), so rule M did not choose it.
  - The final normals' N level (median .35) matches the d4 reference (.388).
- The extension registration (prediction_DX1.md) measures every boundary, including layer1 output (b1), with its own candidates.
