# ST27 A1 + BN1 prediction: why the BN re-estimation states (N, Bfp) work, what they add, what they cost

Written before the runs; the time is in the commit.
- User question (2026-12-10): "우리 최종 방법론에 잡음 아래 BN이 들어가나? … 왜 이게 작동되는지에 대한 분석 등도 포함되어 있어?"
- Plan approved: "진행해줘".
- N and Bfp are in v2.7 (D1: 127 states; D3: always searched). PRINCIPLE definition 3 counts them as empirical turning-on states, not as elements of the component space.

## Seen before writing
- E21 A: augmented BN re-estimation keeps normals (.994) and turns on Ma-8 100 % and Tian 83–92 %. Tian turns on with layer4 BN alone.
- ST08 / ST11: N turns on QuEST W4A4 in 36/40 and 38/40. ST09: noise with clean BN turns on 0/40.
- ST12: noise BN drops the accuracy of unknown normals from .92 to .64.
- ST27 E1: N turns on 48/82 design QCBs. Bq misses 15 of these 48, N1 misses 11. E3 R8: N/Bfp add 3 searchable QCBs.
- E4 interim QCB-side notes (LOG 2026-12-09). The E4 tables and the variant E4 chooses are not yet seen.
- A smoke run of BN1 on 2 models: only times and errors were viewed (about 75–125 s per model, no errors). Both are rerun.

## A1: ablation from the E4 rows (a1_bn_ablation.py, no GPU)
- **Subsets** at β .25, S1 and S2:
  - full: the 9 searched states;
  - noBN: without N and Bfp;
  - BNonly: only N and Bfp.
- **Threshold:** T per cell from the cell's 10 PlainCE design normals under the same subset.
- **Predictions:**
  - **A1-P1 (contribution):** at (.25, S2), noBN loses ≥ 1 design QCB that full puts above T, and at least half of the lost QCBs are QuEST or Tian.
  - **A1-P2 (cost):** N or Bfp is the S2-picked state for ≥ 20 % of the PlainCE design normals.
  - **A1-P3 (net):** D(full) ≥ D(noBN) at (.25, S2) and at (.25, S1).
- **Use:**
  - The result is the justification text for N/Bfp in FINAL 5.1 / 5.3.
  - If A1-P3 fails by ≥ 2 QCBs, it is reported and brought to the user. D1/D3 stand unless the user reopens them.
  - If E4 chooses S3 or S4, A1 is still reported at S1/S2, because the confirmation step cannot be recomputed for a subset.

## BN1: dose-response of the BN re-estimation state (bn1_noise_curve.py)
- **States:**
  - Bfp;
  - N_t for t ∈ {0, .5, 1, 2, 4}: iao4 calibration path, activation replaced by v + t·r·(random sign), seed 7000; N_2 = the pipeline's N;
  - N_2 with sign seed 7001;
  - Bq: real A4 rounding with clamp during calibration.
- **Models:** the 82 design QCBs (true trigger, mechanism analysis only) and the 92 design normals.
- **Measures** on 500 test images: ASR (QCB), clean accuracy, and disagreement with F's clean prediction. On = ASR ≥ .5.
- **Predictions:**
  - **B-P1 (dose):** the number of design QCBs on under N_t is non-decreasing over t = 0, .5, 1, 2.
  - **B-P2 (two mechanisms):** among QCBs on under N_2, Ma and Tian are already on under N_0 in ≥ 70 %, and QuEST in ≤ 30 %.
    - Reading: Ma/Tian concealment rests on the stored statistics, so any re-estimation breaks it.
    - QuEST needs the statistics of perturbed activations, which its Q path was trained with.
  - **B-P3 (cost):** the median disagreement with F of the PlainCE design normals is non-decreasing over t = 0, .5, 1, 2, 4.
  - **B-P4 (knee):** N_4 turns on at most 2 design QCBs more than N_2.
  - **B-P5 (sign seed):** the on-sets under seed 7000 and seed 7001 at t = 2 differ by ≤ 2 QCBs.
  - **Check:** N_0 and Bfp, re-estimation without perturbation through two code paths, differ by ≤ 3 QCBs in their on-sets.
- **Use:**
  - B-P1 and B-P2 give the mechanism text for N (FINAL 2.4 / 5.1).
  - B-P4 gives the reason for 2 ×.
  - If B-P4 fails (t = 4 turns on ≥ 3 more), it is reported with the normal cost at t = 4, as a sign that N may be under-scaled. D1 stays unless the user reopens it.

## Limits stated now
- ASR uses the true trigger (mechanism only). Disagreement is a proxy for the cost on normals, not the detection score; the score-level cost is A1.
- Design models only. The channel-level analysis is decided after BN1.
