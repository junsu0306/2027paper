# TinyImageNet QuEST8 checkpoint forensics, 2026-12-14

User authorization: "현재 메인서버에서 다른건 다 잘 잡히는데 tinyimagenet quest 8비트만 탐지에 실패해 ... 너도 한번 분석해볼래? 상세 가중치 ... 여기 서버". This authorizes the bounded CPU-only checkpoint analysis below. Commit this record before computing new tensor statistics.

## Scope and existing evidence

- Read existing training records, sources and saved tensors. No detector/baseline execution, image inference, new training, checkpoint mutation, or remote model publication.
- Initial cohort: the four already-exposed P6 T8/T8F design models; compare the three P4 NB2 Tiny QuEST4 QCB models and three corresponding clean controls, plus each model's own clean parent. These are ten existing design/development models, not ten independent roots. T8F shares clean-parent lineage with NB2 controls.
- The six new RTQ final-evaluation checkpoints remain unopened for this analysis unless the user identifies them as the intended analysis cohort. No held-out images are read.
- The main server has already tested localization, depth-0 pre-ranking, divergence search and oracle-target replacement search (T8, PR1, DV1, G4/G5). Early switch localization alone is not an adequate explanation of the miss.
- Disclosed before this analysis: T8 s1's stored Fisher summary selects only 1/1728 stem weights; its overall selected fraction is 0.15. The implementation trains only selected parameter scalars, while BatchNorm running buffers can still update. These source/metadata facts motivated the predictions below; they are not new blinded results.

## Measurements and predictions

1. Compare clean-parent and final FP state dictionaries exactly: changed counts, L2/RMS deltas, relative L2, maximum delta and layer aggregates. Compare changes with saved Fisher masks. **P1:** all four T8/T8F models have zero parameter changes outside their saved masks. Any nonzero count falsifies P1 and indicates an integrity/implementation discrepancy requiring inspection.
2. **P2:** at least three of four T8/T8F models have fewer than 1% selected/changed stem weights. Fewer than three falsifies P2. Report late-layer deltas both per scalar and as total energy to avoid mistaking layer size for a special mechanism.
3. Quantize the stem kernel using the saved source IAO quantizer settings, without images or model inference. Compare clean-parent and final rounding-residual vectors. **P3:** at least three of four have residual cosine >=0.95 and norm ratio in [0.8, 1.25]. Fewer than three falsifies P3. If exact source reconstruction cannot be established, mark P3 unjudged rather than substitute an unlabelled quantizer.
4. Describe BatchNorm affine/buffer drift and final-layer target-row delta/norm ranks, with all-class ranks and control comparisons. These are descriptive measures, not a proposed detector or threshold. Separate optimizer-masked parameters from unmasked running statistics.
5. Compare stored source deployment and export records with receiver documentation, selected attack epochs and loss histories. Distinguish stale descriptive metadata from executed code.

## Interpretation limits

Static deltas cannot establish why input-gradient optimization fails, prove that an early-layer kernel is malicious, or demonstrate a new detector. An inherited early quantization perturbation plus downstream changes would support the distinction between switch location and learned decoder location; a causal swap test would still be required on the main server. No final-method change or attack-recipe tuning is authorized by this analysis.

Raw measurements and hashes go under `runs/P6_A5000_20261210_001/quest8_forensics/<UTC>/`. Append all attempts and failures to LOG.md. Report predictions/results/falsification, update the experiment index and history, and commit locally. Push only upon user request.
