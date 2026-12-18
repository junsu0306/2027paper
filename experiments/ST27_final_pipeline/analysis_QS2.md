# ST27 QS2: clipping or rounding as the TinyImageNet QuEST-8 activation switch — analysis (diagnosis; the method is unchanged)

Written 2026-12-14 from qs2_tables.md (qs2_analyze.py, committed with prediction_QS2.md in e12b0013 before any row).
- Rows: runs/ST27_QS2_20261214. 13/13 models, GPU 7.
- The first run at memory cap .18 gave the 3 CIFAR-100 rows, then hit CUDA OOM on the first TinyImageNet model. The 10 TinyImageNet models were rerun at cap .30 with the same code, 0 errors.
- True trigger, mechanism analysis only.

| prediction | result | falsification criterion hit? |
|---|---|---|
| QS2-P1: layer1/clip switches in ≥ 7/10 and layer1/round does not switch in ≥ 7/10 | clip 0/10; round does not switch 2/10 (RTQ s3, s5) | **yes (fails)** |
| QS2-P2 (alternative): layer1/round switches in ≥ 7/10 | 8/10 | holds |
| QS2-P3: layer1 clipped share at α = 1 ≥ 2× that at α = 0 in ≥ 7/10 | 1/10 (RTQ s3) | **yes (fails)** |

**Use (registered):** P2 holds, so the switch is the rounding of the activation quantizer, which gradient search sees only through the straight-through estimator. The clipped-mass probe idea is dropped. No method change.

## Reading
- **Rounding, not clipping.**
  - With only layer1's inputs quantized, rounding alone reproduces the deployed ASR exactly in every model where layer1 switches (round = full to two decimals, 8/10: .72–.99).
  - Clipping alone never switches (≤ .05 at α = 1).
  - The trigger does not push layer1-input activations past the clip value: the clipped share stays at about 10⁻⁸ for clean and triggered inputs (only RTQ s3 rises, to 2.7 × 10⁻⁷).
- **Two evaluation models switch elsewhere.**
  - RTQ s3 and s5 do not switch with activation-only quantization at all: all/full .01 / .02.
  - So they switch through weight rounding (QS1 measured weight-only switching for RTQ s1–s2 only).
- **CIFAR-100 contrast.** The 3 detected CIFAR-100 QuEST-8 do not switch with activation-only quantization in any variant (≤ .36). Their trigger raises the clipped share by 5–20× (e.g. 1.2 × 10⁻⁷ → 2.5 × 10⁻⁶), but the share stays tiny and clip-only does not switch them either.
- **What it means for the hard case.**
  - The activation part of the TinyImageNet switch is the rounding of near-boundary layer1 activations.
  - Its gradient is invisible to search (STE identity), and the soft-rounding / ES attempts on 4-bit rounding switches already failed (TD2, TD3).
  - This closes the trigger-free activation route the literature review ranked first.
  - The review's other trigger-free ideas remain untested: residual amplification with annealing, and clean-input F-vs-S activation drift with BN-statistics guidance.
