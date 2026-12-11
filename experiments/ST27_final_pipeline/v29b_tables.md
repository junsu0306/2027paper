# V29b tables: 66 rows (Tiny + CIFAR-100 R18 only, user decision)

- B-P0 (re-ranked top 5 = v2.9 C as a set in >= 90 % of (model, state) pairs): 309/330 -> holds

| cell | n | tau_A | tau_L | QCB alarmed (target) | input-arm QCB | QAT/control alarmed | input-arm QAT/control |
|---|---|---|---|---|---|---|---|
| CIFAR-100 ResNet18 | 5 | 0.124 | 0.253 | 17/17 (17) | 17 | 3/10 | 3 |
| CIFAR-100 ResNet18 | 10 | 0.125 | 0.185 | 17/17 (17) | 17 | 4/10 | 3 |
| CIFAR-100 ResNet18 | 20 | 0.122 | 0.172 | 17/17 (17) | 17 | 3/10 | 3 |
| TinyImageNet ResNet18 | 5 | 0.231 | 0.198 | 9/10 (7) | 2 | 1/7 | 0 |
| TinyImageNet ResNet18 | 10 | 0.229 | 0.159 | 9/10 (7) | 2 | 0/7 | 0 |
| TinyImageNet ResNet18 | 20 | 0.221 | 0.141 | 9/10 (8) | 2 | 0/7 | 0 |

E4 beta .10 S2 on the same CIFAR-100 R18 models: D 17, QAT/control 0.

## Predictions

- B-P1 (C-100 R18 tau_A n20 > n5): 0.122 vs 0.124 -> fails
- B-P2 (C-100 R18 input-arm QAT/control alarms at n20 <= 1): 3 -> fails
- B-P3 / V-P1 at n10, CIFAR-100 R18 (the only design cell run): D 17 vs E4 17, QAT/control 4 vs E4 0 -> fails in this cell, so V-P1 fails
- B-P3 / V-P1 at n20, CIFAR-100 R18 (the only design cell run): D 17 vs E4 17, QAT/control 3 vs E4 0 -> fails in this cell, so V-P1 fails
- B-P4 (Tiny Tian + Ma with the target >= 5/6) at n10: 6/6 by family {'Tian': (2, 2), 'Ma': (4, 4), 'QuEST': (1, 4)} -> holds
- B-P4 (Tiny Tian + Ma with the target >= 5/6) at n20: 6/6 by family {'Tian': (2, 2), 'Ma': (4, 4), 'QuEST': (2, 4)} -> holds
- B-P5 (projected Tiny median minutes): n5 55.8, n10 58.9, n20 65.5 -> n10 <= 60 holds, n20 > 60 holds
- Choice rule: n in {10, 20} needs V-P1 (soft gate; here no gate, user) and the time bound. V-P1 fails in CIFAR-100 R18 at n10 and n20 -> no n qualifies -> n stays 5; result to the user.
