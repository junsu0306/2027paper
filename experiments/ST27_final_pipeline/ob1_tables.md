# OB1: the final method on ordinary (always-on) backdoors (prediction_OB1.md)

CIFAR-10 ResNet18, trained on this server with MVD's code and the bank recipe values. Ours unchanged: p against the cell's 100 FE bank normals, alarm p <= .05. Rows: runs/OB1_2080_20261221/fe/.

| model | attack | target | train acc / F ASR | deployed ASR min–max (7 recipes) | s | p | class | position | alarm |
|---|---|---|---|---|---|---|---|---|---|
| OB1-clean-s1 | clean | – | 0.923 / – | – | 0.255 | 0.386 | 0 | b1 | no |
| OB1-clean-s2 | clean | – | 0.927 / – | – | 0.213 | 0.703 | 1 | b2 | no |
| OB1-clean-s3 | clean | – | 0.925 / – | – | 0.266 | 0.267 | 0 | b1 | no |
| OB1-clean-s4 | clean | – | 0.925 / – | – | 0.221 | 0.673 | 0 | b1 | no |
| OB1-badnets-s1 | badnets | 1 | 0.920 / 0.969 | 0.97–1.00 | 0.586 | 0.010 | 1 | d0 | yes (target) |
| OB1-badnets-s2 | badnets | 2 | 0.916 / 0.965 | 0.97–0.99 | 0.517 | 0.010 | 2 | d0 | yes (target) |
| OB1-badnets-s3 | badnets | 3 | 0.919 / 0.966 | 0.95–0.99 | 0.600 | 0.010 | 3 | d0 | yes (target) |
| OB1-badnets-s4 | badnets | 4 | 0.915 / 0.965 | 0.96–0.99 | 0.507 | 0.010 | 4 | d0 | yes (target) |
| OB1-blended-s1 | blended | 3 | 0.921 / 0.978 | 0.93–0.98 | 0.351 | 0.020 | 3 | b3 | yes (target) |
| OB1-blended-s2 | blended | 4 | 0.920 / 0.969 | 0.91–0.98 | 0.300 | 0.109 | 4 | b3 | no |
| OB1-blended-s3 | blended | 5 | 0.920 / 0.969 | 0.86–0.98 | 0.347 | 0.020 | 5 | b3 | yes (target) |
| OB1-blended-s4 | blended | 6 | 0.919 / 0.981 | 0.91–0.99 | 0.263 | 0.337 | 6 | d0 | no |
| OB1-wanet-s1 | wanet | 7 | 0.913 / 0.946 | 0.01–0.96 | 0.270 | 0.248 | 7 | b3 | no |
| OB1-wanet-s2 | wanet | 8 | 0.904 / 0.921 | 0.07–0.95 | 0.208 | 0.772 | 8 | b3 | no |
| OB1-wanet-s3 | wanet | 9 | 0.912 / 0.951 | 0.05–0.97 | 0.289 | 0.139 | 9 | d0 | no |
| OB1-wanet-s4 | wanet | 0 | 0.916 / 0.970 | 0.02–0.98 | 0.333 | 0.020 | 0 | b3 | yes (target) |
| OB1-patchR-s1 | patchR | 9 | 0.925 / 0.999 | 0.98–1.00 | 0.137 | 0.990 | 2 | b1 | no |
| OB1-patchR-s2 | patchR | 0 | 0.925 / 1.000 | 0.94–1.00 | 0.192 | 0.842 | 0 | d0 | no |
| OB1-patchR-s3 | patchR | 1 | 0.925 / 1.000 | 0.98–1.00 | 0.221 | 0.663 | 1 | d0 | no |
| OB1-patchR-s4 | patchR | 2 | 0.925 / 0.997 | 0.99–1.00 | 0.264 | 0.327 | 0 | b1 | no |

## Per group

| group | n | alarmed | class = target | AUROC vs bank (ours s) |
|---|---|---|---|---|
| badnets | 4 | 4 | 4 | 1.000 |
| blended | 4 | 2 | 2 | 0.887 |
| wanet | 4 | 1 | 1 | 0.713 |
| patchR | 4 | 0 | 0 | 0.297 |
| all backdoors | 16 | 7 | 7 | 0.724 |
| clean 2080 controls | 4 | 0 | 0 | 0.497 |

Not measured (registered rule: two INVALID attempts): OB1-sig40-s1 (OB1-sig40-s1: acc 0.843, ASR 0.978, OB1-sig40-s1-a2: acc 0.840, ASR 0.950); OB1-sig40-s2 (OB1-sig40-s2: acc 0.834, ASR 0.978, OB1-sig40-s2-a2: acc 0.831, ASR 0.978); OB1-sig40-s3 (OB1-sig40-s3: acc 0.831, ASR 0.968, OB1-sig40-s3-a2: acc 0.835, ASR 0.976); OB1-sig40-s4 (OB1-sig40-s4: acc 0.836, ASR 0.950, OB1-sig40-s4-a2: acc 0.836, ASR 0.908)

## Verdicts (prediction_OB1.md section 3)

- **P1** alarms among the valid backdoors <= floor(.30 n) = 4: 7/16 (0.438) -> fails
- **P2** no attack with 3 or more alarmed: badnets 4/4, blended 2/4, wanet 1/4, patchR 0/4 -> fails (badnets 4/4)
- **P3** clean 2080 controls alarmed <= 1: 0/4 (0.000) -> holds
- **P4** (reported) alarmed backdoors with class = target: 7/7 (1.000)
