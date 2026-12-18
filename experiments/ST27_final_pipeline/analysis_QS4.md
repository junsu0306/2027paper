# ST27 QS4: amplifying the quantization residual — analysis (trend check; the method is unchanged)

Written 2026-12-14 from qs4_tables.md (qs4_analyze.py, committed with prediction_QS4.md in fc4db334 before any row).
- Rows: runs/ST27_QS4_20261214. 17/17 models, CPU 07:18–08:11Z, 0 errors; run in parallel with the GPU work, which was not touched.
- True trigger, mechanism analysis only; 200 test images.

| prediction | result | falsification criterion hit? |
|---|---|---|
| QS4-P0: WA α = 1 ASR(t = 1) ≥ .80 in ≥ 8/10 TinyImageNet QuEST-8 | 8/10 | no |
| QS4-P1: median a50 at WA α = 4 ≤ .70 and a50(α 4) < a50(α 1) in ≥ 7/10 | median .854 (α 1 .927, α 2 .894, α 8 .862); lower in 9/10 | **yes (fails)**: median above .70 |
| QS4-P2: the 4 TinyImageNet normals at WA α = 4 keep accuracy ≥ .45 and largest class share ≤ .15 | 4/4 (accuracy .58–.62, share .02–.03) | no |

**Use (registered):** P1 fails, so the continuation (amplify-then-anneal) direction is closed for the TinyImageNet QuEST-8. No method change.

## Reading
- **The basin widens a little, not enough.**
  - With weights and activations amplified, the TinyImageNet a50 falls from .93 to about .85 and stops falling at α 8.
  - Amplifying the weight residual alone goes a bit further: at α 8, a50 .71–.84 (T8 s1 .885 → .705).
  - Amplifying the activation residual alone does not widen it (.93–.95 throughout).
  - For comparison, the detected 32x32 QuEST-8 sit at .16–.80 without amplification.
- **Clean models are untouched by amplification up to α 8** (accuracy, class share and agreement with F stay at their α 1 values). The obstacle is not false alarms but a basin that stays narrow.
- **CIFAR-100 contrast:** the same amplification widens the CIFAR-100 QuEST-8 basin more (WA α 4: a50 .53–.58 from .68–.80; W α 8: .43–.52). Those models were already detected.
- **With QS1–QS3, the TinyImageNet QuEST-8 picture is:**
  - the switch is the rounding of the stem weights / layer1 activations (QS1, QS2);
  - it needs an almost full-strength trigger (QS1);
  - that requirement barely relaxes when the rounding error is made up to 8 times larger (QS4).
- **Remaining routes under test:** QS5 (depth-1 probe with soft annealed rounding, target given) and PT1 (patch prior, gradient-free sweep).
