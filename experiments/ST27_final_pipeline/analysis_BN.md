# ST27 A1 + BN1 analysis: why N and Bfp work, why 2 x, what they add and cost

## BN1 (written 2026-12-10T03:30Z; 174/174 models, 0 errors; tables: bn1_tables.md)

| | prediction | result | verdict |
|---|---|---|---|
| B-P1 | QCBs on under N_t non-decreasing over t = 0, .5, 1, 2 | 32, 36, 39, 48 | holds |
| B-P2 | among QCBs on under N_2, already on under N_0: Ma, Tian ≥ 70 %, QuEST ≤ 30 % | Ma 11/14 (79 %), Tian 14/17 (82 %), QuEST 0/10 (0 %); Qu-ANTI 3/7 (no prediction) | holds |
| B-P3 | PlainCE median disagreement with F non-decreasing over t = 0, .5, 1, 2, 4 | .043, .052, .100, .275, .521 | holds |
| B-P4 | N_4 turns on at most 2 more than N_2 | N_4 37 vs N_2 48 (3 newly on, 14 off) | holds |
| B-P5 | seed 7000 vs 7001 at t = 2 differ by ≤ 2 | 0 | holds |
| check | N_0 and Bfp differ by ≤ 3 | 0 (same on-set) | holds |

### Reading
1. **Two mechanisms.**
   - Ma and Tian turn on under plain re-estimation (N_0 = Bfp: Ma 13, Tian 16), with no noise needed. Their concealment rests on the stored BN statistics, and any re-estimation on clean images removes it (consistent with E21 A).
   - QuEST never turns on without noise (0/14 at t = 0 and .5, 1 at t = 1) and turns on at t = 2 (10/14). Its Q path normalised perturbed activations, so it needs BN statistics measured under a large enough perturbation (consistent with ST11).
2. **Why 2 ×.** t = 2 is the smallest scale at which QuEST turns on, while Ma and Tian are still on.
   - At t = 4 the models are too disturbed: PlainCE disagreement .52, accuracy −32 pp. Ma falls from 14 to 5, Tian from 17 to 14, and the count drops to 37.
   - So 2 × sits at the top of an inverted U, not on a rising slope.
   - Real A4 rounding (Bq, which keeps FP32 weights) turns on only 2 QuEST. One possible reading: 2 × noise stands in for the extra statistic shift that the weight quantization and the inference-time activation quantization of the real deployment add. This is a hypothesis, not tested.
3. **Cost.** N_2 moves normals a lot: PlainCE disagreement .275, accuracy −15.5 pp; QAT .379, controls .407. Bfp moves them little (.042).
   - Whether this costs alarms is A1's question. The score subtracts the no-perturbation baseline, which ST14 found absorbs the disturbance.
4. **Union.** N_2 or Bfp turns on 52/82 design QCBs. Ma W4A4 (0/8) and most Qu-ANTI are not turned on by any BN state; component enumeration covers them (PRINCIPLE 8.4).

## A1 (pending: E4 rows)
