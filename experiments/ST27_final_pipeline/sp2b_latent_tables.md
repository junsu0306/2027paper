# SP2 latent-only tables (latent top m + 10 random; full input gains from E4)

| cell | variant | QCB above T | QAT/control above T | AUROC | full k* in candidates at full s* | states without latent rank |
|---|---|---|---|---|---|---|
| CIFAR-100 VGG16-BN | full | 7/7 | 0/4 | 1.000 | — | — |
| CIFAR-100 VGG16-BN | latent 20 steps top 3 | 7/7 | 1/4 | 1.000 | 6/7 | 0 |
| CIFAR-100 VGG16-BN | latent 20 steps top 5 | 7/7 | 0/4 | 1.000 | 6/7 | 0 |
| CIFAR-100 VGG16-BN | latent 20 steps top 10 | 7/7 | 0/4 | 1.000 | 6/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 3 | 6/7 | 0/4 | 0.971 | 5/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 5 | 7/7 | 0/4 | 1.000 | 5/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 10 | 7/7 | 0/4 | 1.000 | 6/7 | 0 |
| GTSRB VGG16-BN | full | 6/6 | 0/4 | 1.000 | — | — |
| GTSRB VGG16-BN | latent 20 steps top 3 | 5/6 | 0/4 | 0.833 | 5/6 | 0 |
| GTSRB VGG16-BN | latent 20 steps top 5 | 6/6 | 0/4 | 1.000 | 5/6 | 0 |
| GTSRB VGG16-BN | latent 20 steps top 10 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 3 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 5 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 10 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |

Latent pre-rank seconds per model (9 states, all classes, 60 steps incl. state building): CIFAR-100 VGG16-BN 139, GTSRB VGG16-BN 97
