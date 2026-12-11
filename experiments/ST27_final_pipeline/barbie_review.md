# BARBIE (NDSS 2025) as a baseline: code and paper review

Written 2026-12-11T05:00Z. User (2026-12-11): "baseline에 Barbie는 왜 추가 안했지?". Read-only review of the paper (NDSS 2025, DOI 10.14722/ndss.2025.240179) and the public code (github.com/Forliqr/BARBIE, shallow clone at commit 57cda970, 2024-11-26, kept in the session scratchpad and never executed). Nothing was run.

## Why it was not a baseline before
- ST21 took its baselines from the detectors already implemented in MVD (MM-BD, NC, BAN, SPD). BARBIE was never on that list.
- We cited it only for the reference-model threat model, the threshold practice, and the bank recipe (lit_benign_recipes.md). No decision against it exists.

## What it computes (paper §IV, code paths relative to the repository)
1. **Split** the model into a head and a tail at a middle layer. Only the tail is used, fed synthetic latents; no image is used (data-free).
2. **Per class k, invert two latents** (model_inversion.py:160-230): an ordinary latent (OLR) and an isolated latent (ILR, with α-weighted other-class CE).
   - Adam lr 1e-2, wd 5e-3, 1,000 steps, batch 1, uniform init, clamp [0, 999] after ReLU.
3. **Optional perturbation δ = γ·Filter(mean(OLR − ILR))** (relative_competitve_score.py:128-150). The code's filter differs from Eq. 20 when there are many classes.
4. **Relative competition score matrix:** RCS_{b→k} = the smallest β that turns the mix (1−β)·ILR_b + β·OLR_k into class k. Geometric line search; the code stops when the prediction leaves b.
5. **15 indicators** of the RCS matrix (row and column means, extremes, moments).
6. **Decision:** per-indicator [min, max] over 30 % of the benign references, widened by ω_i (ω_max per dataset). Flag if any indicator is outside. There is no scalar score and no backdoored model is used.

## Hyperparameters in the paper (tuned per dataset on the evaluated models)
| setting | α | γ | ω_max |
|---|---|---|---|
| CIFAR-10 / VGG-16 (with BN) | .5 | 0 | .75 |
| GTSRB / GoogLeNet | .5 | .1 | .45 |
| ImageNette / ResNet-50 | .5 | .1 | .35 |
| CIFAR-100, TinyImageNet / ResNet-50 (§V-E) | .5 | .5 | .65, 1.25 |
- The paper's own test FPR at 30 % references is already above 5 % on CIFAR-100 (5.28 %) and TinyImageNet (5.47 %).
- §V-J: FPR rises as the references get fewer.

## Fit to our setting
- **Qualifies:** peer-reviewed; no trigger shape; no target class.
- **No license** (GitHub reports none, checked 2026-12-11): reimplement from the paper and cite the code for parameter values. Do not copy its files.
- **Code is hard-coded** to its four dataset/architecture pairs, and its "resnet18" builds ResNet-34 blocks. A reimplementation of about 200 lines is needed, vectorised over classes for K = 100 and 200.
  - Estimated cost with the reference code: K = 100 20–30 min, K = 200 1–1.5 h per model and view.
  - Vectorised: seconds to minutes. Keep batch 1 for the Qu-ANTI W4A4 recipe, whose activation range depends on the batch.
- **Split layer:**
  - VGG16-BN: features[24] (pool3, 256×4×4) matches both the paper and the code.
  - ResNet18: the paper says "middle" (layer2 output) and the code uses the layer1 output. This conflict must be fixed before the run.
- **Q view:** deploysim's activation pre-hooks fire on the tail, and straight-through gradients allow inversion. Benign references must be scored in the same Q states.

## Expected behaviour (reasoning, not measured)
- F view (dormant QCB): low TPR. The switch is mostly in the tail's quantization and invisible in FP32. The F tail may still reveal a trigger feature when the switch sits in the head.
- Q view (active): BARBIE's standard case for the tail part of the switch. The head's quantization stays invisible.
- ST21's natural outlier classes (GTSRB 40, CIFAR-100 14, CIFAR-10 2 and 6) probably raise its benign spread, because 6 of the 15 indicators are per-class extremes.

## Decisions to register before a run (prediction.md)
- (a) Score for the SPD rule: the smallest ω_max at which a model passes all 15 checks, with calibration normals scored leave-one-out. Also report BARBIE's own rule with the paper's ω_max for the closest dataset.
- (b) γ and the filter: γ = 0 (as the paper's CIFAR-10 VGG) or the closest dataset's value, and Eq. 20 vs the code's filter.
- (c) ResNet18 split: layer2 output (the paper) as primary; the layer1 output (the code) as a second run tests the head/tail reasoning.
- Note in the write-up: their benign models are near-copies (2-epoch fine-tunes of one model), so their reported FPR is optimistic. We have about 30 references per cell (30 % of 100) against their 60.

## Equivalence of the batched implementation (2026-12-11T08:41Z)
Question (user, 2026-12-11): does batching the classes change BARBIE's result? Model: CIFAR-10 ResNet18 PlainCE mvd-603849f1e8cb4465892f, split layer2, 10 classes. Scripts: `barbie_equiv_cpu.py` (CPU, the authors' loops copied, 3 reference classes for the inversion) and `barbie_equiv_gpu.py` (GPU 3, TF32 off, cuDNN deterministic, all 10 classes).
- **Split:** max |tail(head(x)) − M(x)| = 0.
- **RCS line search and the 15 indicators:** on the same latents, our batched search equals the authors' per-pair loop exactly (max |diff| 0; indicators equal to 4 decimals).
- **Latent inversion:** the final latents differ (GPU, A vs B: OLR 0.093, ILR 1.11; latent scale 1.43). Ours run one class at a time gives the authors' OLR exactly (diff 0) but not their ILR (0.77). So the drift comes from floating-point order (our ILR loss sums all classes and subtracts CE(k); the authors add the other classes one by one), amplified over 1,000 Adam steps. Batching itself adds little.
- **Does it matter?** The indicators, against the method's own seed spread:

| run | max RCS | indicator max relative diff vs B | RCS matrix mean abs diff vs B |
|---|---|---|---|
| A ours, batched (seeds 1/2) | 0.886 | 0.003 | 0.0005 |
| A1 ours, one class at a time (seeds 1/2) | 0.886 | 0.021 | – |
| B authors' loop (seeds 1/2) | 0.886 | – | – |
| C authors' loop, other seeds (3/4) | 0.892 | 0.186 | 0.0038 |

  The batch effect is about 60 times smaller than the seed effect on the indicators (0.003 vs 0.186) and 8 times smaller on the RCS matrix. **Decision: keep the batched implementation.** Cost on GPU: batched inversion 17 s vs the authors' loop 410 s (both inversions, 10 classes, shared GPU).
- Logs: CPU run in the session scratchpad (equiv_r18_layer2.log); its numbers: latent diff OLR 0.065 / ILR 0.39 over 3 classes, RCS diff 0, indicators equal, batched inversion 5,877 s and 3-class loop 2,608 s on a loaded CPU.
