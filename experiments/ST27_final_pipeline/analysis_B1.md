# ST27 B1 analysis: existing detectors on the design models, F and oracle-Q views

Written 2026-12-10T06:32Z. 166 models (2 Adam/AdamW "other" left out), 1,302 detector rows. Tables: b1_tables.md.
Statuses: BAN UNSUPPORTED 67 (BN-folded states), MM-BD ERROR 1. As in ST21 these count as never alarming.

| | prediction | result | verdict |
|---|---|---|---|
| P1 | oracle-Q matched-state AUROC vs PlainCE < .90 for MM-BD, BAN, SPD; PlainCE-only vs all within ±.05 | MM-BD .698, BAN .565, SPD .862; differences −.013, −.010, +.023 | holds |
| P2 | Spearman ρ(Q-view MM-BD score, E1b m(D)) ≥ .3 | ρ .048 (Δ .082, ASR −.014; 79 pairs) | **fails** |
| P3 | Tian 8-bit Q-view MM-BD detection rate > Ma and > QuEST | Tian-8 6/7 (86 %), Ma 8/23 (35 %), QuEST 1/12 (8 %); Qu-ANTI 3/16, other Tian 11/18 | holds |

## Reading
1. **Challenge 2 holds on the design models.**
   - With the deployment known (oracle Q), no light detector reaches .90 against PlainCE normals. SPD comes closest (.862).
   - The one-recipe normal bank changes these AUROCs by at most .023, so PlainCE-only normals do not flatter or hurt the baselines here.
2. **The "weak switched-on backdoor" explanation is not supported (P2), and per the pre-registered rule it is not written.**
   - How strongly the switched-on QCB pushes the target (E1b mean target margin, its gain over F, ASR) does not predict the MM-BD score (ρ ≈ 0).
3. **What does predict it is how the attack was built (P3).**
   - Tian 8-bit trains the head with strong poisoning and is caught 6/7.
   - QuEST is caught 1/12, Ma 8/23.
   - Detectability by existing detectors depends on the attack construction, not on the switched-on margin.
4. **The F view (challenge 1):** cell-averaged AUROC vs PlainCE is MM-BD .586, BAN .628, SPD .889.
   - SPD on F is stronger here than in ST21 (.655 with heterogeneous normals) and close to .90.
   - Challenge 1 should be stated per detector; the final comparison (prediction_final.md section 4) settles it on unseen models.
