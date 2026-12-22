# ST27 HP1: sensitivity of the final method to its settings (design models; prediction_HP1.md addendum)

Robustness only; nothing here changes the method or a verdict. tau per cell = the largest score of its 10 PlainCE normals.

| configuration | models | D (QCB > tau) | target | Q (QAT/control > tau) | mean cell AUROC | GPU-h |
|---|---|---|---|---|---|---|
| ref | 166 | 76/76 | 72 | 4/30 | 1.000 | 34.0 |
| eps15 | 166 | 73/76 | 70 | 4/30 | 0.994 | 33.1 |
| eps35 | 166 | 76/76 | 72 | 4/30 | 1.000 | 32.5 |
| sref | 166 | 76/76 | 71 | 4/30 | 1.000 | 61.7 |
| sb15 | 166 | 76/76 | 72 | 4/30 | 1.000 | 55.1 |
| sb35 | 166 | 76/76 | 70 | 4/30 | 1.000 | 59.2 |
| st30 | 166 | 73/76 | 69 | 3/30 | 0.988 | 28.6 |
| im8 | 166 | 75/76 | 71 | 4/30 | 0.998 | 27.7 |
| pr10 | 166 | 76/76 | 72 | 5/30 | 1.000 | 32.1 |
| sc15 | 166 | 76/76 | 70 | 4/30 | 1.000 | 51.1 |
| st120 | 166 | 76/76 | 72 | 4/30 | 1.000 | 51.9 |
| im32 | 166 | 76/76 | 72 | 8/30 | 1.000 | 29.8 |
| pr40 | 166 | 76/76 | 72 | 5/30 | 1.000 | 37.5 |
| sc60 | 166 | 76/76 | 72 | 4/30 | 1.000 | 61.8 |

## Screen configurations (states)

- sref: states equal to the U2 states for 54/166 models; reused states 689/830
- sb15: states equal to the U2 states for 37/166 models; reused states 660/830
- sb35: states equal to the U2 states for 41/166 models; reused states 664/830
- sc15: states equal to the U2 states for 40/166 models; reused states 657/830
- sc60: states equal to the U2 states for 41/166 models; reused states 666/830

## Verdicts

- **HP-P1** (D >= 76 - 4 and Q <= 4 + 3) over 13 complete configurations: **misses** in im32 (D 76, Q 8)
- **HP-P2** Q(eps35) 4 >= Q(ref) 4 >= Q(eps15) 4 -> **holds**
- **HP-P3** D(st120) 76 >= D(st30) 73 -> **holds**
- **HP-P3** D(im32) 76 >= D(im8) 75 -> **holds**
