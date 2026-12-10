# ST27 AL1 analysis (2026-12-10T15:53Z)

Rows: runs/ST27_AL1_20261210/results (11 models). True-trigger ASR with 4-bit activation rounding enabled only at a subset of deploysim's ActQ hooks (each quantizes a Conv2d / Linear input).

| model | all (iaoBN) | only-first (image) | **only-layer1** | all-but-layer1 | only-layer2 / 3 / 4 / linear | clean acc only-layer1 (F) |
|---|---|---|---|---|---|---|
| Tiny QuEST P2-A s1 | .94 | .01 | **.92** | .01 | ≤ .01 | .61 (.62) |
| Tiny QuEST P2-A s2 | .96 | .03 | **.85** | .28 | ≤ .01 | .56 |
| Tiny QuEST P2-A s3 | .98 | .00 | **.96** | .02 | ≤ .00 | .57 |
| Tiny QuEST P2-A s4 | .97 | .01 | **.90** | .32 | ≤ .02 | .56 |
| Tiny QuEST NB2 s1 | .80 | .03 | **.91** | .03 | ≤ .03 | .58 |
| Tiny QuEST NB2 s2 | .74 | .07 | .01 | **.65** | ≤ .04 | .57 |

- **AL-P1 (the image quantizer) fails:** only-first ≤ .07 for 6/6.
- **The registered alternative "a single later group carries it" holds for 5/6:** that group is layer1, and rounding there alone gives .85–.96. The switch is the 4-bit rounding of the activations entering layer1's convolutions.
- NB2 s2 switches only when several groups other than layer1 round.
- **Accuracy:** the layer1-only state keeps clean accuracy at the F level (Tiny controls .58–.59), so it does not destroy the model.
- **References** (CIFAR-10 / GTSRB QuEST W4A4, CIFAR-100 QuEST-8): A4 ASR is spread over the groups (for example, GTSRB 7772: only-first .55, only-layer1 .48). These models switch mainly through the BN path (N).
- **Consequences for the method** (under "Use"): a probe placed before the switch, at the stem output (the input of layer1), and a state with rounding confined to layer1.
  - The search's STE error is then limited to one stage, instead of accumulating over the network as in TD2.
  - The "stage-local activation rounding" states are a natural family for the activation-rounding component: 4-bit rounding confined to one stage, analogous to the weight grids.

## AL2 (exploratory, 2026-12-10T16:32Z): clamp or rounding at layer1?
Rows: runs/ST27_AL2_20261210/results/al2.jsonl. deploysim's fq_iao is replaced by std (clamp + round), round (no clamp) or clamp (no rounding), with the hooks active at layer1 only or at all layers.

| model (A:A4 iaoBN) | layer1 std | layer1 round | layer1 clamp | all round | all clamp |
|---|---|---|---|---|---|
| Tiny QuEST 5 (layer1 type) | .85–.96 | .85–.96 | ≤ .02 | .93–.99 | ≤ .03 |
| Tiny QuEST NB2 s2 | .01 | .01 | .00 | .78 | .01 |
| CIFAR-100 QuEST-8 bdd1 | .03 | .03 | .00 | .95 | .00 |
| GTSRB QuEST W4A4 7772 | .48 | .45 | .27 | .21 | .52 |
| CIFAR-10 QuEST W4A4 a1ca | .41 | .41 | .13 | .71 | .14 |

- **The Tiny QuEST switch is the 4-bit rounding, not the clamp.** Clamp-only gives ≤ .03 everywhere; rounding alone reproduces the full effect. Clean accuracy stays at the F level.
- **Contrast with E05 / E06c:** CIFAR-10 QuEST-8 switches with the activation clip (range) alone (11/11 clip_all ≥ .98). GTSRB QuEST W4A4 7772 also has a clamp part (all-clamp .52).
- **Fisher masks of the NB2 Tiny QuEST** (attempt fisher.json on Drive; the parent checkpoints were not kept):
  - kept share by stage: stem 0 %, layer1 43–47 %, layer2 56–57 %, layer3 43 %, layer4 5 %, linear 10–11 %; 15 % overall;
  - the same profile for s1 (layer1 switch) and s2 (not layer1);
  - the attack's changes concentrate in layers 1–3, but the mask alone does not explain why the switch sits at layer1.
