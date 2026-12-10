# SP1+SP2 tables: 105 models with both pre-searches (43 QCB), cells [('CIFAR-100', 'ResNet18'), ('CIFAR-100', 'VGG16-BN'), ('GTSRB', 'ResNet18'), ('GTSRB', 'VGG16-BN')]

| candidates | QCB above T | QAT/control above T | mean cell AUROC | target in candidates at full s* |
|---|---|---|---|---|
| full (all classes) | 43/43 | 0 | 1.000 | — |
| latent 20 steps top 5, r 10 | 43/43 | 0 | 1.000 | 37/43 |
| latent 20 steps top 10, r 10 | 43/43 | 1 | 1.000 | 37/43 |
| latent 60 steps top 5, r 10 | 43/43 | 0 | 1.000 | 36/43 |
| latent 60 steps top 10, r 10 | 42/43 | 2 | 0.991 | 38/43 |
| input pre 10 steps top 5, r 10 | 41/43 | 3 | 0.957 | 31/43 |
| input pre 10 steps top 10, r 10 | 39/43 | 1 | 0.938 | 31/43 |
| union: latent 60 top 5 + input pre 10 top 5, r 10 | 43/43 | 2 | 1.000 | 38/43 |
| union: latent 60 top 10 + input pre 10 top 10, r 10 | 43/43 | 1 | 1.000 | 39/43 |

Latent pre-rank seconds per model (9 states, all classes, 60 steps, includes state building): median 137
Input pre-search seconds per model (SP1, 20 steps): median 208
