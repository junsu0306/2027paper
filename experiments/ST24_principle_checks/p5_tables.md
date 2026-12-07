# ST24 P5: class-count bias of M on normals (ImageNet-finetuned excluded)

Normals: 121 ({'TinyImageNet': 38, 'CIFAR-10': 31, 'CIFAR-100': 26, 'GTSRB': 26}); max |M recomputed − M19| = 8.33e-17

## (a) class subsets within one model (200 draws per model and K′)

Primary population (fixed before looking): normals with K ≥ 100 (CIFAR-100, TinyImageNet); M′ pooled over (model, draw).

| population | K′ | n models | M′ median | M′ 95th pct | median of per-model mean M′ |
|---|---|---|---|---|---|
| K ≥ 100 (primary) | 10 | 64 | 0.081 | 0.147 | 0.085 |
| K ≥ 100 (primary) | 43 | 64 | 0.109 | 0.167 | 0.107 |
| K ≥ 100 (primary) | 100 | 64 | 0.126 | 0.177 | 0.122 |
| K ≥ 100 (primary) | 200 | 38 (TinyImageNet only) | 0.131 | 0.196 | 0.131 |
| GTSRB (K 43) | 10 | 26 | 0.160 | 0.261 | 0.163 |
| GTSRB (K 43) | 43 | 26 | 0.207 | 0.280 | 0.207 |
| CIFAR-100 (K 100) | 10 | 26 | 0.087 | 0.156 | 0.089 |
| CIFAR-100 (K 100) | 43 | 26 | 0.114 | 0.171 | 0.116 |
| CIFAR-100 (K 100) | 100 | 26 | 0.135 | 0.177 | 0.135 |
| TinyImageNet (K 200) | 10 | 38 | 0.077 | 0.140 | 0.081 |
| TinyImageNet (K 200) | 43 | 38 | 0.103 | 0.161 | 0.104 |
| TinyImageNet (K 200) | 100 | 38 | 0.123 | 0.175 | 0.118 |
| TinyImageNet (K 200) | 200 | 38 | 0.131 | 0.196 | 0.131 |

**Increase K′ 10 → 100 (primary): median +0.045, 95th pct +0.031.** P5-a predicts ≤ .05 and ≤ .07; decision rule: median increase > .05 → K-correction candidate for v2.6.

## (b) iid simulation (task document 5-c): K gains drawn iid from the dataset's pooled normal gains, 7 states, 10,000 reps

| gain pool | K=10 median / 95th | K=43 | K=100 | K=200 | increase 10 → 100 (median) |
|---|---|---|---|---|---|
| CIFAR-10 (n gains 2170) | 0.348 / 0.448 | 0.396 / 0.451 | 0.415 / 0.453 | 0.427 / 0.453 | +0.067 |
| GTSRB (n gains 7826) | 0.354 / 0.547 | 0.479 / 0.606 | 0.525 / 0.613 | 0.569 / 0.615 | +0.171 |
| CIFAR-100 (n gains 18200) | 0.186 / 0.271 | 0.238 / 0.301 | 0.260 / 0.314 | 0.276 / 0.323 | +0.074 |
| TinyImageNet (n gains 53200) | 0.116 / 0.170 | 0.147 / 0.195 | 0.162 / 0.207 | 0.172 / 0.226 | +0.046 |

## (c) real normal M (M19) by dataset

| dataset | K | n | median | 95th pct |
|---|---|---|---|---|
| CIFAR-10 | 10 | 31 | 0.172 | 0.236 |
| CIFAR-100 | 100 | 26 | 0.135 | 0.176 |
| GTSRB | 43 | 26 | 0.207 | 0.278 |
| TinyImageNet | 200 | 38 | 0.131 | 0.185 |
