# LS1 tables

QCBs with ground truth and depth 0: 86 (32x32 76, Tiny 10). Screens use 30 steps unless stated.

## Switch recall of the screen's best W + best A (16 images, 30 steps)

| screen | 32x32 | Tiny |
|---|---|---|
| unified | 50/76 | 5/10 |
| v29_input | 61/76 | 4/10 |
| latent_only | 46/76 | 6/10 |
| d0_only | 51/76 | 4/10 |
| v29_input+latent | 54/76 | 4/10 |
| latent@23 | 13/23 | – |
| latent@33 | 8/23 | – |
| latent@43 | 12/23 | – |
| latent@layer2 | 38/53 | 6/10 |
| latent@layer3 | 35/53 | 8/10 |
| latent@layer4 | 34/53 | 6/10 |

Five-state set: unified 68/76 vs v2.9 72/76 (32x32); unified 9/10 vs v2.9 9/10 (Tiny).
Agreement with v2.9's choice (same best W / same best A): Tiny W 1/10, A 5/10; 32x32 W 12/76, A 35/76

## By family (unified vs v2.9 input)

| res | family | unified | v2.9 input | n |
|---|---|---|---|---|
| 32x32 | Blend | 3 | 4 | 4 |
| 32x32 | Ma | 14 | 13 | 17 |
| 32x32 | QuANTI | 6 | 14 | 14 |
| 32x32 | QuEST | 4 | 8 | 12 |
| 32x32 | SIG | 5 | 5 | 5 |
| 32x32 | Tian | 14 | 13 | 20 |
| 32x32 | WaNet | 2 | 2 | 2 |
| 32x32 | Warp | 2 | 2 | 2 |
| Tiny | Ma | 0 | 0 | 4 |
| Tiny | QuEST | 3 | 2 | 4 |
| Tiny | Tian | 2 | 2 | 2 |

## Steps (unified, 16 images): recall, same (best W, best A) pair as 30 steps, cost ratio to the v2.9 input screen (median)

| steps | 32x32 recall | 32x32 same pair | 32x32 cost ratio | Tiny recall | Tiny same pair | Tiny cost ratio |
|---|---|---|---|---|---|---|
| 1 | 34/76 | 1/76 | 0.29 | 6/10 | 0/10 | 0.38 |
| 5 | 42/76 | 8/76 | 0.37 | 6/10 | 1/10 | 0.43 |
| 10 | 44/76 | 10/76 | 0.46 | 5/10 | 1/10 | 0.49 |
| 20 | 47/76 | 20/76 | 0.64 | 5/10 | 2/10 | 0.61 |
| 30 | 50/76 | 76/76 | 0.81 | 5/10 | 10/10 | 0.73 |

Median minutes per model (30 steps, 16 images): 32x32: unified 7.3, latent-only 4.7, v2.9 input screen 8.4; Tiny: unified 18.3, latent-only 11.4, v2.9 input screen 25.3
Timing caveat: LS1 and V29 ran under different GPU sharing.

## Images per step (Tiny, latent-only, 30 steps; L-P3)

| images | recall | same pair as 64 |
|---|---|---|
| 8 | 6/10 | 2/10 |
| 16 | 6/10 | 1/10 |
| 32 | 7/10 | 4/10 |
| 64 | 7/10 | 10/10 |

## E: in the latent screen's best state, screen top class = V29b pre-rank top class (Tiny + CIFAR-100 R18 rows)

benign 1/2; qcb 4/6

## D (two-stage screen): not computed. Its registered definition does not say how a component level's representative state is chosen, and the primary comparison failed (below).

## Predictions

- L-P1u (unified >= v2.9 input screen, best W + A recall): 32x32 50 vs 61 -> fails; Tiny 5 vs 4 -> holds
- L-P2u (median unified cost <= 60 % of the input screen, per resolution): 32x32 0.81, Tiny 0.73 -> fails
- L-P1 (original; latent-only >= input screen): 32x32 46 vs 61, Tiny 6 vs 4 -> fails
- L-P2 (original; latent-only cost <= 50 %): median minutes 32x32 4.7 vs 8.4, Tiny 11.4 vs 25.3 -> fails
- L-P3 (images, Tiny latent-only): smallest meeting both criteria: 64
- L-P4 (steps, unified 16 images) 32x32: smallest meeting both criteria: 30
- L-P4 (steps, unified 16 images) Tiny: smallest meeting both criteria: 30
- Use: L-P1u fails on 32x32 and L-P2u fails, so stage 2 is not run and the v2.9 input screen stays.
