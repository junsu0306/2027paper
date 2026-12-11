# ST27 LS1: latent / unified state screen — analysis

Written 2026-12-11T10:51Z from ls1_tables.md (ls1_analyze.py; prediction_LS1.md with addendum C aa6a5ccb and addendum 2 a498d8b6; rows runs/ST27_LS1_20261211/results and /d0).
- **Cohort:**
  - the 76 design QCBs (32×32, 16 images, plus depth 0, per addendum 2);
  - the 10 TinyImageNet QCBs (every latent config, plus depth 0).
- **Ground truth:** true-trigger ASR ≥ .5 per state (E1 design, TD1/TN1 Tiny). Mechanism analysis only.
- **Stopped early:** the TinyImageNet normal rows (stage 2 only) were stopped at 10:47Z (user: "멈추고 너가 말한 대로 진행해 보자"). 92 result rows and 12 depth-0 rows are kept.

| prediction | result | falsification criterion hit? |
|---|---|---|
| L-P1u: unified screen's best W + A recall ≥ v2.9 input screen (32×32 and Tiny) | 32×32 50/76 vs 61/76; Tiny 5/10 vs 4/10 | yes (fails on 32×32) |
| L-P2u: unified median cost ≤ 60 % of the input screen, per resolution | .81 (32×32), .73 (Tiny) | yes (fails) |
| L-P1 (original): latent-only recall ≥ input screen | 32×32 46 vs 61; Tiny 6 vs 4 | yes (fails on 32×32) |
| L-P2 (original): latent-only cost ≤ 50 % | 4.7 vs 8.4 min (32×32, 56 %); 11.4 vs 25.3 (Tiny, 45 %) | yes (fails on 32×32) |
| L-P3: smallest images per step (Tiny, latent-only) within one QCB of 64 and the same pair in ≥ 80 % | 64 (recall 6/6/7/7 for 8/16/32/64; same pair 2/1/4/10 of 10) | – (answer: 64) |
| L-P4: smallest steps (unified, 16 images) within one QCB of 30 and the same pair in ≥ 80 % | 30 on both resolutions (the pair is stable only at 30) | – (answer: 30) |

**Use (registered):** L-P1u and L-P2u fail, so stage 2 is not run. **The v2.9 input screen stays** (β .25, 64 images × 30 steps, untargeted, depth 0 only).

## Result
- Recall of the screen's best W + best A (30 steps, 16 images):

  | screen | 32×32 | Tiny |
  |---|---|---|
  | unified (max over depth 0 and the three boundaries) | 50/76 | 5/10 |
  | v2.9 input screen (β .25, 64 images) | 61/76 | 4/10 |
  | latent-only (max over the boundaries) | 46/76 | 6/10 |
  | depth 0 only (ε .25, 16 images) | 51/76 | 4/10 |
  | v2.9 input + latent (max) | 54/76 | 4/10 |
- **Five-state set** (with T1, N and Bfp): unified 68/76 vs v2.9 72/76 (32×32); 9/10 vs 9/10 (Tiny).
- **By family (32×32):** the loss is QuANTI (6 vs 14) and QuEST (4 vs 8). Ma and Tian are even (14 vs 13 each).
- **Agreement with v2.9's choice:** same best W in 12/76 (32×32) and 1/10 (Tiny); same best A in 35/76 and 5/10.
- **E (reported):** in the latent screen's best state, the screen's top class equals the V29b pre-rank's top class in 4/6 QCBs and 1/2 benign models (the rows where that state is one of the 5).
- **D (two-stage screen):** not computed. Its registered definition does not say how a component level's representative state is chosen, and the primary comparison failed.

## Reading (diagnosis, after the results)
- **The latent depths decide the maximum and pick non-switching states.**
  - In the 15 design QCBs that v2.9 catches and the unified screen misses, 28 of the 30 states the unified screen picked won on a latent boundary score.
  - In 9 of these 15, the depth-0 part alone would have picked a switching state.
  - A probe at layer2–4 moves the internal representation directly. Its contrast reflects how S's later layers react, not whether the switch is present, and it cannot see a switch upstream of it (M1 lemma).
- **Depth 0 at ε .25 and 16 images is weaker than the v2.9 screen.**
  - Its budget is about half (ε .25 ≈ β .13 vs β .25) and it uses 16 images per step instead of 64.
  - Median top-state score: .17 vs .64. Recall: 51 vs 61.
  - These rows do not separate budget from image count.
- **The screen ranking is noisy at 16 images.**
  - The (best W, best A) pair at 20 steps equals the 30-step pair in only 20/76 models.
  - A median 32×32 QCB has 64 of 127 states switching, so many states are near-ties. The screen needs a strong and low-noise signal to put a switching one on top.
- **Role of each stage:** the screen's job is recall (do not miss a switching state). It needs the large budget and 64 images. The arms' job is to separate QCBs from normals, so they keep the small budget (U2, ε .25). Uniform ε matters where scores from different depths are compared (the arms' maximum over depths). The screen works at one depth, so its budget stays in input units (β .25).
- **The first read (15 CIFAR-100 R18 QCBs, LOG 08:04Z: 9 vs 8) did not carry over to the 76 QCBs.** It was one cell.
