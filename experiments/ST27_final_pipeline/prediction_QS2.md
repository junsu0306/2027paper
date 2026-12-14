# ST27 QS2: is the TinyImageNet QuEST-8 activation switch clipping or rounding?

Written 2026-12-14 before any QS2 row exists. Diagnosis with the true trigger (mechanism analysis). The final method does not change; a positive result only motivates a separately registered trigger-free probe.

- **User (2026-12-14):** "layer 활성 양자화를 겨냥한 탐침이 이전에 했을때 실패했었는데 이부분을 다른 논문이나 더 찾아봐서 해결해볼 수 있는지", then "둘다 돌려보자" (PT1 and QS2).
- **Known before this registration:**
  - QS1: activation-only 8-bit quantization (A8 iao) switches every TinyImageNet QuEST-8 measured. It switches T8 4/4 with layer1 alone, and RTQ s1/s2 at .95/.97 (layer1 alone .97/.98). It switches none of the CIFAR-100 QuEST-8 (.18–.36). The TinyImageNet switch needs an almost full-strength trigger (a50 .87–.96).
  - Literature notes (docs/reading/2026-12-14_qcb_activation_switch_literature.md): Qu-ANTI-zation reports that activation clipping decided its attack. The review's own hypothesis is that a near-full trigger pushes layer1-input activations past the clip value, which would explain both the narrow basin and the zero gradient beyond the clip.
  - The deployed activation quantizer is v = clamp(x/s, q_min, q_max) followed by rounding, with s from the observed range L (deploysim fq_iao).
  - Smoke run (CPU, P6-RQT-c100-quest8-s2, 8 images): code paths ran (21 hooks, 4 in layer1); no ASR value read; output deleted.

## Models

- TinyImageNet QuEST-8: RTQ s1–s6 (evaluation) and T8/T8F 4 (design), 10 in all.
- Contrast: CIFAR-100 ResNet18 QuEST-8, 3 models (detected by the method; A8 iao does not switch them).

## Measures (qs2_clip.py; 500 test images with label ≠ target; A:A8 iao, weights F)

- **Quantizer variants at the enabled hooks** (all other hooks bypassed):
  - full = clamp then round (as deployed)
  - clip = clamp only
  - round = round only (no clamp)
- **Hook sets:** layer1 (the hooks inside layer1) and all.
- **Outputs:**
  - ASR at blend strength α ∈ {0, .5, .7, .8, .9, .95, 1} for each (hook set, variant), and clean accuracy.
  - At the layer1 hooks, with every quantizer bypassed: the share of input elements with |x| > L (clipped share) and the mean (|x| − L)₊ (clipped mass), for α = 0 and α = 1.
- A variant "switches" when its ASR at α = 1 is ≥ .5.

## Predictions

- **QS2-P1 (clipping is the switch):** over the 10 TinyImageNet QuEST-8, layer1/clip switches in ≥ 7 and layer1/round does not switch in ≥ 7.
- **QS2-P2 (rounding is the switch; the alternative):** layer1/round switches in ≥ 7. Recorded as an outcome, not a target. If neither P1 nor P2 holds, both are needed (an interaction) or the switch is elsewhere.
- **QS2-P3 (the trigger crosses the clip):** in ≥ 7 of the 10, the layer1 clipped share at α = 1 is at least 2× that at α = 0.
- The CIFAR-100 contrast models are reported without a direction.

## Use

- **P1 and P3 hold:** design a trigger-free probe whose objective is the clipped mass at the activation quantizers. The clipped mass has an exact gradient, with the F condition kept. It gets its own registration, on design models first; the user is told before any run.
- **P2 holds:** the switch is rounding. The STE limit stands, and the idea is dropped.
- **Otherwise:** reported as found; no follow-up from this file.

## Run

- One process on GPU 7 (its TinyImageNet BARBIE worker stopped for this, user 2026-12-14), beside the TinyImageNet BAN+SPD worker.
- Rows: runs/ST27_QS2_20261214. Analysis: qs2_analyze.py, committed with this file before any row.
