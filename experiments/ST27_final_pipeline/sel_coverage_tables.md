# Selection coverage: component-structured five vs other state sets (design QCBs, offline, not registered)

Ground truth as FS1 (some state of the set has true-trigger ASR >= .5). QCBs: 86 (32x32 76, TinyImageNet 10). Screens: V29 rows.

| state set | 32x32 | TinyImageNet | all | covered by final but lost (family) |
|---|---|---|---|---|
| final (W screen 1 + T1 1, A screen 1, N, Bfp) | 72/76 | 9/10 | 81/86 | – |
| screen top 5 (all 127 by screen score) | 65/76 | 3/10 | 68/86 | Ma 7, QuEST 7 |
| W screen 1 only (no T1), A, N, Bfp | 68/76 | 8/10 | 76/86 | Ma 3, unlabelled 1, QuEST 1 |
| W T1 1 only (no screen W), A, N, Bfp | 67/76 | 9/10 | 76/86 | QuANTI 4, SIG 1 |
| W screen top 2 (T1 replaced), A, N, Bfp | 69/76 | 8/10 | 77/86 | Ma 3, QuEST 1 |

- QCBs the screen top 5 loses: their switching states in the final set are {'W T1': 9, 'BN': 8, 'A': 2} (QCBs per state kind; a QCB may count under more than one kind).
- Weight states fill 81% of the screen top-5 slots for QCBs (86 V29 QCB rows) and 88% for normals (109 V29 normal rows): the screen score favours weight states in every model, so a score-only top 5 crowds out the activation and BN states.
