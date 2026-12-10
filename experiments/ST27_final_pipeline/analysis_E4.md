# ST27 E4 analysis: search β (D2), confirmation (D4), held-out scoring (D5)

Written 2026-12-10T03:51Z. 168/168 rows (5 skipped models were relaunched at 02:25Z; LOG). 166 analysed (CIFAR-100 R18 Adam/AdamW left out). Tables: e4_tables.md.

## Predictions

| | prediction | result | verdict |
|---|---|---|---|
| P1 | S1 → S2 at β .25 lowers PlainCE more than QCBs | median change PlainCE −.026, QCB −.009 | holds |
| P2 | D(S3) ≥ D(S2) + 3 at β .25 | 72 vs 75 | fails |
| P3 | Q(S3, .25) ≤ Q(S1, .25) + 1 | 3 vs 9 | holds |
| P4 | at β .10: D(S2) ≥ D(S2, .25) − 2, and median PlainCE S2 lower | D 76 vs 75 ✓; median PlainCE S2 .150 vs .121 (higher) | first part holds, second fails |

## Decision rule (as registered)
- Valid variants (Q ≤ 9 + 1): all 8. D* = 76. Candidates within 2: (.25, S2), (.25, S4), (.10, S2), (.10, S4).
- First in the order: **β .25, S2**. Its AUROC (.997) is not below the baseline (.992), so there is no conflict flag.
- Under the rule: D2 = β .25 (unchanged), D4 = no confirmation, D5 = held-out scoring.

## Flag for the user (not a rule outcome)
- **(.10, S2) beats the rule's choice on both registered measures:**
  - D 76 vs 75;
  - Q 2 vs 10 of 30 QAT/control design normals above the cell PlainCE max.
- Per cell, Q at (.25, S2) is spread over five cells. At (.10, S2) it is 1 QAT (CIFAR-10 R18) and 1 control (CIFAR-10 VGG).
- QAT/control vs PlainCE mean cell AUROC (S2): .642 at β .25, .477 at β .10. At β .10 the quantization-adjacent normals look like PlainCE.
- **Why the rule picked .25:** the order prefers not changing β when D is within 2, and the validity cut (Q ≤ baseline + 1 = 10) admitted Q 10.
- **Prior support for .10, declared before E4:** ST26 found QCB gain kept at .10 (ratio 1.107). Its "normals lower" part did not reproduce here (P4).
- **Choosing .10 now would be a post hoc choice on design models.** The locked P5 bank remains an untouched test either way. Decision left to the user.
