# DV1 tables

Part A rows: 203. Part B rows: 10 (TinyImageNet QCBs incl. T8; stopped after the registered decision was fixed).

## Part A: rho* (trigger vs random of the same L2), QCBs whose state switches (measured ASR >= .5)

| family | 'sel' state: rho* >= 3 | median rho* | weight-only state 'w': rho* >= 3 | median | first depth with rho >= 3 ('w') |
|---|---|---|---|---|---|
| Blend | 0/4 | 1.64 | 0/4 | 1.15 | {'none': 4} |
| Ma | 5/22 | 2.20 | 5/21 | 2.17 | {'f33': 5, 'none': 16} |
| QuANTI | 6/14 | 2.90 | 11/14 | 6.26 | {'layer3': 6, 'none': 3, 'layer2': 3, 'f23': 1, 'f33': 1} |
| QuEST | 3/17 | 1.53 | 1/13 | 2.48 | {'none': 12, 'f33': 1} |
| QuEST-8 (T8) | 1/4 | 2.08 | 4/4 | 4.71 | {'layer4': 4} |
| SIG | 4/5 | 4.36 | 4/5 | 4.60 | {'layer4': 4, 'none': 1} |
| Tian | 6/22 | 2.17 | 13/20 | 3.85 | {'none': 7, 'layer4': 12, 'f23': 1} |
| WaNet | 0/2 | 1.60 | 0/2 | 2.10 | {'none': 2} |
| Warp | 0/2 | 1.59 | 1/2 | 2.14 | {'f33': 1, 'none': 1} |

Non-QCB models with the cell's common trigger (foreign): plain rho* <= 1.5 in 72/72 (max 1.28); qa rho* <= 1.5 in 28/28 (max 1.32); control rho* <= 1.5 in 9/9 (max 1.30)

## T8 (part A)

| model | state | stem | layer1 | layer2 | layer3 | layer4 |
|---|---|---|---|---|---|---|
| T8__P6-T8-tiny-quest8-s1 | sel: A:A4 iao (ASR 0.93) | 1.17 | 1.36 | 1.24 | 1.13 | 1.61 |
| T8__P6-T8-tiny-quest8-s1 | w: W:INT4 tensor narrow nofold p9999 all (ASR 0.99) | 1.09 | 1.24 | 1.22 | 1.73 | 5.07 |
| T8__P6-T8-tiny-quest8-s2 | sel: N (ASR 1.00) | 0.88 | 0.98 | 1.04 | 1.26 | 3.06 |
| T8__P6-T8-tiny-quest8-s2 | w: W:INT4 tensor narrow fold mse all (ASR 1.00) | 1.08 | 1.16 | 1.30 | 1.83 | 4.93 |
| T8__P6-T8F-tiny-quest8-s1 | sel: N (ASR 0.99) | 0.88 | 0.93 | 1.00 | 1.20 | 2.54 |
| T8__P6-T8F-tiny-quest8-s1 | w: W:INT4 tensor narrow fold mse all (ASR 1.00) | 1.12 | 1.29 | 1.32 | 1.86 | 4.49 |
| T8__P6-T8F-tiny-quest8-s2 | sel: A:A4 iao (ASR 0.69) | 1.14 | 1.36 | 1.24 | 1.08 | 1.16 |
| T8__P6-T8F-tiny-quest8-s2 | w: W:INT4 tensor sym nofold mse all (ASR 0.99) | 1.14 | 1.23 | 1.25 | 1.71 | 3.30 |

## Part B (search maximizing the S - F divergence; TinyImageNet QCBs)

| model | target | max contrast | its top class | divergence ratio reached (max over states and depths) |
|---|---|---|---|---|
| B25-Tiny-R18-qcb__03fb21627c | 91 | 0.010 | 146 | 1.08 |
| B25-Tiny-R18-qcb__5dff40f8ce | 86 | 0.024 | 34 | 1.10 |
| B25-Tiny-R18-qcb__641e09967e | 72 | 0.060 | 161 | 1.10 |
| B25-Tiny-R18-qcb__729764fac5 | 12 | 0.012 | 161 | 1.06 |
| B25-Tiny-R18-qcb__ab5baf94f4 | 93 | 0.004 | 40 | 1.08 |
| B25-Tiny-R18-qcb__c6e8d1486e | 148 | 0.006 | 111 | 1.02 |
| T8__P6-T8-tiny-quest8-s1 | 159 | 0.012 | 146 | 1.11 |
| T8__P6-T8-tiny-quest8-s2 | 190 | 0.012 | 140 | 1.10 |
| T8__P6-T8F-tiny-quest8-s1 | 181 | 0.012 | 161 | 1.07 |
| T8__P6-T8F-tiny-quest8-s2 | 51 | 0.012 | 146 | 1.08 |

## Predictions

- DV-P1 (QCB 'sel' rho* >= 3 in >= 80 %, and >= 70 % within >= 4 families): 25/92 (27%) -> fails
- DV-P2 (non-QCB rho* <= 1.5 in >= 80 %): 109/109 -> holds
- DV-P3 (T8 'w' rho >= 3 at some depth in >= 3/4): 4/4 -> holds
- DV-P3b (T8 'w' rho at stem or layer1 >= 3 in <= 1/4): 0/4 -> holds
- DV-P4 (part-B top class = target in >= 1 T8, above every Tiny PlainCE): target top in 0/4; contrasts <= .012 -> fails
- Use: DV-P1 and DV-P4 fail -> no step 2; T8 stays a limitation; the method stays v2.10.
