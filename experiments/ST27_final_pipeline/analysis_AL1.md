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
