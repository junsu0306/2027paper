# QCB detection and activation-quantization switches — literature notes (2026-12-14)

Written 2026-12-14T06:31Z from a web literature review run by a sub-agent (user: "layer 활성 양자화를 겨냥한 탐침 … 다른 논문이나 더 찾아봐서 해결해볼 수 있는지").
- Venues and results below are as reported by that review. They are not yet checked one by one against the papers.
- Items the review itself could not verify are listed at the end.
- Use: background for the TinyImageNet QuEST-8 limitation (FINAL 9.2) and for choosing a next diagnostic. Nothing here changes the final method.

## Headline
- No peer-reviewed QCB **detector** (2023–2026) was found. The peer-reviewed QCB defenses purify:
  - EFRAP (CVPR 2024): error-guided flipped rounding; uses weight rounding residuals.
  - LAC + PDA (ICML 2024): layer-wise activation correction and BN-statistics-guided distribution approximation.
- No peer-reviewed trigger inversion handles narrow-basin ("exclusive") backdoors. GRASP (NDSS 2024), BELT (S&P 2024) and TITIM (USENIX Sec 2025) show that small-radius or exclusive backdoors defeat inversion-based detectors (NC, TABOR, K-Arm, Pixel, FeatureRE). They also report that non-inversion detectors degrade less.

## Signals that do not need the trigger (from the review)
- **EFRAP:** weight rounding residuals of the deployed FP checkpoint; flipping the 10 % largest-error neurons removes 8-bit QCB ASR. Not proposed as a detection score. Weak fit for our case: the TinyImageNet QuEST-8 stem residual is the clean parent's own (A5000 analysis).
- **LAC + PDA:** "backdoor neurons" drift from F to Q even on benign inputs. PDA shifts layer inputs so that their batch statistics match the FP BN running statistics, which carry the poisoned distribution. Forward-only, so no STE problem. Not proposed as a detection score.
- **Qu-ANTI-zation (NeurIPS 2021):** activation clipping (OMSE) made the attack ineffective; disabling clipping restored it. Activation-space outliers, not weight outliers.
- **Ma et al. (TDSC 2024):** Neural Cleanse run on the int8 model flagged it (anomaly index 2.57–3.32 vs 1.24 for FP). Small weight noise before quantization removes the QCB, so behaviour is tied to exact nearest rounding.
- **Tian et al. (TIFS 2022):** NC "does not work through quantization"; MNTD (meta-classifier with shadow models) reached AUC .89–1.00.

## Optimisation through quantizers (review summary)
- STE/BPDA give correct gradients at the rounded point but cannot see the discrete event.
- Soft quantizers (Relaxed Quantization, Quant-Noise, NIPQ, DSQ) give gradients of a smoothed model: no slope toward a far threshold.
- LSQ-style estimators give zero gradient beyond the clip value.
- Zeroth-order methods (SPSA, NES, AEVA) and FP-vs-compressed disagreement search (DIVA, DFlare, DiffChaser) do not address narrow basins.

## Ideas the review ranks for our case
1. **Clipping vs rounding at layer1 input.**
   - With a percentile-.9999 activation observer, a near-full trigger could push layer1-input activations beyond the clip value.
   - That would explain both the narrow strength basin and why gradient search sees nothing (zero gradient beyond the clip).
   - If confirmed (mechanism test with the true trigger), a trigger-free objective such as the clipped mass Σ(a − c)₊ has an exact gradient.
2. **Amplify the deployment residuals and anneal back:** W + α(Q(W) − W), a + α(Q(a) − a) with α > 1, then α → 1. Grounded in ANP / BAN (weight-perturbation collapse to the target). Needs a principled α rule and a class-collapse score.
3. **Clean-input F-vs-S activation drift with BN-statistics guidance (LAC + PDA):** no input search. The A5000 analysis found that all BN running statistics changed during the QuEST attack.
- Reference only (assumes a patch trigger): B3D (ICCV 2021), NES over a discrete mask, forward-only.

## Not verified by the review
- QuEST (Lu et al., 2026): no publication record found online. The PDF is in the MVD archive; venue to be confirmed.
- K-Arm absolute scan times; B3D runtime and query count; DiffChaser's search algorithm.
- Ma et al. main Table 4 (inconsistent extraction).
- Whether LAC quantizes activations.
- arXiv 2608.27512 venue (ARES 2026 per a news site only).
- The clipping hypothesis for IAO percentile observers is the review's own inference.
