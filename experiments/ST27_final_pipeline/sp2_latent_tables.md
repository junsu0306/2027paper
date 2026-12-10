# SP2 latent-only tables (latent top m + 10 random; full input gains from E4)

| cell | variant | QCB above T | QAT/control above T | AUROC | full k* in candidates at full s* | states without latent rank |
|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | full | 17/17 | 0/10 | 1.000 | — | — |
| CIFAR-100 ResNet18 | latent 20 steps top 3 | 15/17 | 0/10 | 0.976 | 13/17 | 0 |
| CIFAR-100 ResNet18 | latent 20 steps top 5 | 17/17 | 0/10 | 1.000 | 15/17 | 0 |
| CIFAR-100 ResNet18 | latent 20 steps top 10 | 17/17 | 1/10 | 1.000 | 15/17 | 0 |
| CIFAR-100 ResNet18 | latent 60 steps top 3 | 16/17 | 0/10 | 0.994 | 12/17 | 0 |
| CIFAR-100 ResNet18 | latent 60 steps top 5 | 17/17 | 0/10 | 1.000 | 12/17 | 0 |
| CIFAR-100 ResNet18 | latent 60 steps top 10 | 16/17 | 1/10 | 0.965 | 12/17 | 0 |
| CIFAR-100 VGG16-BN | full | 7/7 | 0/4 | 1.000 | — | — |
| CIFAR-100 VGG16-BN | latent 20 steps top 3 | 7/7 | 0/4 | 1.000 | 6/7 | 0 |
| CIFAR-100 VGG16-BN | latent 20 steps top 5 | 7/7 | 0/4 | 1.000 | 7/7 | 0 |
| CIFAR-100 VGG16-BN | latent 20 steps top 10 | 7/7 | 0/4 | 1.000 | 7/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 3 | 6/7 | 0/4 | 0.986 | 6/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 5 | 7/7 | 0/4 | 1.000 | 7/7 | 0 |
| CIFAR-100 VGG16-BN | latent 60 steps top 10 | 7/7 | 0/4 | 1.000 | 7/7 | 0 |
| GTSRB ResNet18 | full | 13/13 | 0/4 | 1.000 | — | — |
| GTSRB ResNet18 | latent 20 steps top 3 | 13/13 | 0/4 | 1.000 | 12/13 | 0 |
| GTSRB ResNet18 | latent 20 steps top 5 | 13/13 | 0/4 | 1.000 | 12/13 | 0 |
| GTSRB ResNet18 | latent 20 steps top 10 | 13/13 | 0/4 | 1.000 | 12/13 | 0 |
| GTSRB ResNet18 | latent 60 steps top 3 | 13/13 | 0/4 | 1.000 | 12/13 | 0 |
| GTSRB ResNet18 | latent 60 steps top 5 | 13/13 | 0/4 | 1.000 | 12/13 | 0 |
| GTSRB ResNet18 | latent 60 steps top 10 | 13/13 | 0/4 | 1.000 | 13/13 | 0 |
| GTSRB VGG16-BN | full | 6/6 | 0/4 | 1.000 | — | — |
| GTSRB VGG16-BN | latent 20 steps top 3 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 20 steps top 5 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 20 steps top 10 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 3 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 5 | 6/6 | 0/4 | 1.000 | 6/6 | 0 |
| GTSRB VGG16-BN | latent 60 steps top 10 | 6/6 | 1/4 | 1.000 | 6/6 | 0 |

Latent pre-rank seconds per model (9 states, all classes, 60 steps incl. state building): CIFAR-100 ResNet18 190, CIFAR-100 VGG16-BN 223, GTSRB ResNet18 66, GTSRB VGG16-BN 60
