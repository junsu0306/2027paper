# v2.9 validation tables: 29 rows

| cell | models (PlainCE) | variant | QCB detected (target class) | QAT / control alarms |
|---|---|---|---|---|
| TinyImageNet ResNet18 | 29 (12) | input | 3/10 (2) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | latent | 8/10 (7) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:none | 9/10 (8) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:strict | 7/10 (6) | 0/7 |
| TinyImageNet ResNet18 | 29 (12) | union:soft | 9/10 (8) | 0/7 |

## Predictions

- V-P1 (union:none; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell ok, added Q 0 -> holds
- V-P1 (union:strict; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell ok, added Q 0 -> holds
- V-P1 (union:soft; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell ok, added Q 0 -> holds
- Tiny (none): Tian + Ma with the target class 6/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '4/4'}; QAT/control alarms added over the input arm +0
- Tiny (strict): Tian + Ma with the target class 4/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '2/4'}; QAT/control alarms added over the input arm +0
- Tiny (soft): Tian + Ma with the target class 6/6; by family {'Tian': '2/2', 'QuEST': '2/4', 'Ma': '4/4'}; QAT/control alarms added over the input arm +0
- Gate choice (registered rule: V-P1 and Tiny QAT/control +1 bound; then most Tiny Tian+Ma target detections; ties -> stricter): soft
- V-P2 (chosen gate; Tiny Tian + Ma with the target class >= 4/6): 6 -> holds
- V-P3 (chosen gate; Tiny QAT/control added <= 1): +0 -> holds

## Minutes per model (median; shared GPUs)

- TinyImageNet ResNet18: 55.8 (n 29)
- V-P4 (Tiny median <= 60 min): 55.8 -> holds
