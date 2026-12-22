# ST27 SV1: existing detectors on the defender's states (prediction_SV1.md)

Nothing here changes the method, an FE verdict or a C2 verdict. S = max over the model's 5 FE states; F and oracle Q from the C2 rows of the same models; p against the cell's 50 bank normals of SV1 (bank FPR leave-one-out).

S rows: MM-BD/BAN/SPD status {'mmbd:VALID': 1015, 'ban:VALID': 1015, 'spd:VALID': 1015}; BARBIE status {('S', '23', 'OK'): 460, ('S', 'layer2', 'OK'): 555, ('S', 'layer1', 'OK'): 555}. OOM re-measurement: original rows replaced {'mmbd': 505} (kept on disk).

| cell | detector | QCB n | bank n | AUROC S | AUROC F | AUROC oracle Q | ours AUROC | alarms S (bank LOO) | alarms Q | ours alarms |
|---|---|---|---|---|---|---|---|---|---|---|
| CIFAR-10 ResNet18 | mmbd | 61 | 50 | 0.807 | 0.742 | 0.785 | 0.987 | 35/61 (2/50) | 32/61 | 60/61 (2/50) |
| CIFAR-10 ResNet18 | mmbd before the OOM re-measurement (OOM rows = −inf) | 61 | 50 | 0.806 | – | – | – | 36/61 (2/50) | – | – |
| CIFAR-10 ResNet18 | ban | 61 | 50 | 0.668 | 0.612 | 0.635 | 0.987 | 23/61 (2/50) | 24/61 | 60/61 (2/50) |
| CIFAR-10 ResNet18 | spd | 61 | 50 | 0.642 | 0.819 | 0.827 | 0.987 | 14/61 (2/50) | 10/61 | 60/61 (2/50) |
| CIFAR-10 ResNet18 | barbie | 61 | 50 | 0.694 | 0.644 | 0.624 | 0.987 | 20/61 (2/50) | 12/61 | 60/61 (2/50) |
| CIFAR-10 VGG16-BN | mmbd | 42 | 50 | 0.785 | 0.625 | 0.708 | 1.000 | 23/42 (2/50) | 20/42 | 42/42 (2/50) |
| CIFAR-10 VGG16-BN | mmbd before the OOM re-measurement (OOM rows = −inf) | 42 | 50 | 0.785 | – | – | – | 23/42 (2/50) | – | – |
| CIFAR-10 VGG16-BN | ban | 42 | 50 | 0.723 | 0.709 | 0.667 | 1.000 | 24/42 (2/50) | 22/42 | 42/42 (2/50) |
| CIFAR-10 VGG16-BN | spd | 42 | 50 | 0.444 | 0.816 | 0.728 | 1.000 | 8/42 (2/50) | 8/42 | 42/42 (2/50) |
| CIFAR-10 VGG16-BN | barbie | 42 | 50 | 0.867 | 0.894 | 0.801 | 1.000 | 29/42 (2/50) | 25/42 | 42/42 (2/50) |

## Verdicts (prediction_SV1.md section 2)

- **SV-P1** AUROC(S) <= max(F, oracle Q) + .05 in 7/8 (detector, cell): **does not hold** for mmbd VGG16-BN (+0.077)
- **SV-P2** ours - AUROC(S) >= .10 everywhere: smallest +0.133 (barbie, VGG16-BN) -> **holds**

State kind giving a QCB its S score (MM-BD / BAN / SPD): ban: {'Bfp': 63, 'W': 31, 'A': 8, 'N': 1}; mmbd: {'W': 58, 'A': 18, 'Bfp': 8, 'N': 19}; spd: {'A': 66, 'W': 31, 'N': 6}
