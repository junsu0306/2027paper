# ST27 E5 pilot analysis: paired dropout and latent differential search vs input search

Written 2026-12-09T19:04Z after all 50 pilot models were in (20 QCBs, 30 normals). Tables: e5_tables.md (pre-written analysis), e5_posthoc_tables.md (post hoc).
T = the highest of the cell's 5 pilot normals, so every count below is coarse.

## Pre-registered predictions

| | prediction | result | verdict |
|---|---|---|---|
| P1 | DROP weaker than IN | QCBs above T: DROP 11/20, IN 19/20. AUROC .693 vs .975 | holds |
| P2 | L2 or L3 finds the target in more of the 8 missed QCBs than IN@lat (6/8) | L2 7/8, L3 6/8 | holds for L2 (by one model) |
| P3 | normal median under L2 / L3 at most .05 above IN's (.117) | L2 .216 (+.099), L3 .158 (+.041) | fails for L2, holds for L3 |

## Pre-registered rule for "promising"
- **Latent:** all three conditions are needed (target in ≥ 4/8 missed; QCBs above T ≥ IN's count; P3).
  - L2: 7/8 ✓; 17/20 vs IN 19/20 ✗; P3 ✗. Not promising.
  - L3: 6/8 ✓; 17/20 vs 19/20 ✗; P3 ✓. Not promising.
- **Dropout:**
  - As a standalone score: 11/20 < 19/20. Not promising.
  - As a complement: class agreement with IN is QCB 10/20 (50 % < 80 %) and normals 7/30. Not promising.
- **Consequence under the rule:** no arm is promising, so the method stays as decided (input search). FINAL section 2 records "tried again with the F condition": dropout gives almost no signal, and latent search alone does not beat input search.

## Post hoc observations (not pre-registered; hypotheses only)
1. **The arms complement each other by family.**
   - The latent arms beat IN on the CIFAR-100 R18 Tian W4A4 blind spot:
     - margin s − T, IN vs L3: 3fd0 +.115 / +.332; fe33 +.026 / +.221; 9d56 +.158 / +.337; 4569 −.010 (non-target) / +.396 (target).
   - They lose where IN is strong:
     - Ma W4A4 5b68 (+.325 vs L2 −.021);
     - C100 VGG QuEST cc79 (+.310 vs L3 −.060, non-target);
     - C100 VGG Ma bb7c (+.288 vs −.037);
     - GTSRB Ma dad5 (+.388 vs −.007).
   - Combining raw scores on the pilot:
     - mean(IN, L3) and max(IN, L3) put 20/20 above T, AUROC 1.000;
     - min puts 19/20;
     - gating IN on class agreement puts 16/20.
   - Selection effects: these rules were chosen after seeing the rows, 8 of the 20 QCBs were picked as misses, and T comes from 5 normals.
2. **Input and latent searches pick the same class far more often for QCBs than for normals.**
   - IN = L2: QCB 17/20, normals 4/30.
   - IN = L3: QCB 16/20, normals 4/30.
   - A real Q-only shortcut is reachable from both the input and the features. A normal's highest-contrast classes are search-space dependent.
   - As a hard gate, this loses QCBs whose two arms disagree (8b9e, 4569, bb7c). As a tie-break or a soft term it is untested.
3. **The latent arms raise some non-target classes.**
   - C100 VGG Tian INT8 8b9e gets .853 (L2) and .817 (L3) on a non-target class.
   - Normals also score higher under latent search (the feature budget is untuned), which offsets the gain.
4. **Cost per model (median):** screen 418 s, IN 525 s, L3 187 s, L2 195 s, DROP 37 s.

## What this does and does not support
- It does not support replacing input search with latent search, or adding dropout.
- It suggests one hypothesis that would need its own pre-registered test on all design models: "input + L3 (fixed combination) > input alone".
  - That test would need to show more QCBs above T at the 10-PlainCE-normal threshold, without more normal or control alarms.
  - Its rationale would also need to be stated before the run. The pilot points to Tian's late-layer switch for the latent side and to rounding spread over all layers for Ma/QuEST on the input side. This is a mechanism hypothesis, not yet checked.
- Whether to run it is the user's decision (dual-structure criteria, user 2026-12-09).
