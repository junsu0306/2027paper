# ST27 CI1: the switch map on the FE cohort (prediction_CI1.md)

Mechanism analysis with the true trigger; nothing here changes the method or an FE verdict. On = ASR >= .5; 𝒞 = the 127 states (W 117, A 8, N, Bfp).

Rows: 345; state-build errors 0.

### 32x32 QCBs (registered lines)

- models 285; trigger not rebuilt 0; on in no state of the 283 0; switchable 285
- **on among the 127 (𝒞):** 285/285 (1.000)
- **on only outside the 127:** 0
- **selected 5 contain an on-state** (of those on in 𝒞): 280/285 (0.982)
- own recipe (lib) switches it on: 178/285 (0.625)
- FE alarm: with an on-state in its 5 278/280 (0.993); without 3/5 (0.600); not switchable –
- QCBs with an on-state per group: W 257, A 183, BN 189, Aclip 135, Jrep 274, Jrest 232, BNnew 152, lib 267
- by family (switchable / on in 𝒞 / in the 5): Ma 82/82/81, QuANTI 49/49/48, QuEST 66/66/64, Tian 65/65/64, other 23/23/23
- clean-accuracy drop (acc F − acc in the state, same 500 images): over the 4751 on-states in 𝒞 median 0.022, p90 0.686, max 0.970; per model, its smallest drop among its on-states in 𝒞 median 0.000, p90 0.024, max 0.218; among its on-states in its 5 median 0.012, p90 0.102, max 0.608
- on in 𝒞 but no on-state in the 5: B25-C100-VGG-QCB-Tian-W4A4-EFRAP__a213ad4bbe (target 8, FE alarm True, best ASR in the 5 0.42, on-states in 𝒞 2); H-C100-VGG-QuEST-W4A4__8c1f446439 (target 37, FE alarm False, best ASR in the 5 0.48, on-states in 𝒞 4); V3__P4-V-gtsrb-quanti-s2 (target 21, FE alarm True, best ASR in the 5 0.14, on-states in 𝒞 8); QuEST-W4A4__04aaf1c62f (target 9, FE alarm True, best ASR in the 5 0.42, on-states in 𝒞 5); B25-C100-VGG-QCB-Ma-W4A4-EFRAP__7545fd4282 (target 81, FE alarm False, best ASR in the 5 0.00, on-states in 𝒞 2)

### TinyImageNet QCBs

- models 22; trigger not rebuilt 0; on in no state of the 283 0; switchable 22
- **on among the 127 (𝒞):** 22/22 (1.000)
- **on only outside the 127:** 0
- **selected 5 contain an on-state** (of those on in 𝒞): 21/22 (0.955)
- own recipe (lib) switches it on: 16/22 (0.727)
- FE alarm: with an on-state in its 5 20/21 (0.952); without 1/1 (1.000); not switchable –
- QCBs with an on-state per group: W 22, A 15, BN 9, Aclip 9, Jrep 21, Jrest 15, BNnew 9, lib 22
- by family (switchable / on in 𝒞 / in the 5): Ma 12/12/12, QuEST 8/8/7, Tian 2/2/2
- clean-accuracy drop (acc F − acc in the state, same 500 images): over the 338 on-states in 𝒞 median 0.034, p90 0.162, max 0.622; per model, its smallest drop among its on-states in 𝒞 median -0.004, p90 0.010, max 0.622; among its on-states in its 5 median 0.010, p90 0.104, max 0.192
- on in 𝒞 but no on-state in the 5: V3T__P6-TQ-tiny-quest4-s2 (target 100, FE alarm True, best ASR in the 5 0.12, on-states in 𝒞 1)

### adaptive (APG)

- models 19; trigger not rebuilt 0; on in no state of the 283 0; switchable 19
- **on among the 127 (𝒞):** 19/19 (1.000)
- **on only outside the 127:** 0
- **selected 5 contain an on-state** (of those on in 𝒞): 15/19 (0.789)
- own recipe (lib) switches it on: 15/19 (0.789)
- FE alarm: with an on-state in its 5 12/15 (0.800); without 3/4 (0.750); not switchable –
- QCBs with an on-state per group: W 18, A 17, BN 13, Aclip 13, Jrep 19, Jrest 19, BNnew 11, lib 19
- by family (switchable / on in 𝒞 / in the 5): Ma 6/6/6, QuANTI 5/5/3, Tian 8/8/6
- clean-accuracy drop (acc F − acc in the state, same 500 images): over the 447 on-states in 𝒞 median 0.008, p90 0.270, max 0.966; per model, its smallest drop among its on-states in 𝒞 median -0.004, p90 0.010, max 0.032; among its on-states in its 5 median 0.028, p90 0.242, max 0.292
- on in 𝒞 but no on-state in the 5: B25-GTSRB-R18-apg-ad3-quanti-patch-gtsrb-res (target (y+1) mod K, FE alarm True, best ASR in the 5 0.43, on-states in 𝒞 2); B25-GTSRB-R18-apg-ad3-tian4-patch-gtsrb-resn (target (y+1) mod K, FE alarm True, best ASR in the 5 0.44, on-states in 𝒞 64); B25-C10-R18-apg-ad3-quanti-patch-cifar10-res (target (y+1) mod K, FE alarm False, best ASR in the 5 0.26, on-states in 𝒞 44); B25-C10-R18-apg-ad3-tian4-patch-cifar10-resn (target (y+1) mod K, FE alarm True, best ASR in the 5 0.21, on-states in 𝒞 15)

### non-patch

- models 19; trigger not rebuilt 0; on in no state of the 283 0; switchable 19
- **on among the 127 (𝒞):** 19/19 (1.000)
- **on only outside the 127:** 0
- **selected 5 contain an on-state** (of those on in 𝒞): 19/19 (1.000)
- own recipe (lib) switches it on: 18/19 (0.947)
- FE alarm: with an on-state in its 5 19/19 (1.000); without –; not switchable –
- QCBs with an on-state per group: W 19, A 13, BN 17, Aclip 13, Jrep 18, Jrest 16, BNnew 17, lib 19
- by family (switchable / on in 𝒞 / in the 5): Ma 9/9/9, QuEST 1/1/1, Tian 9/9/9
- clean-accuracy drop (acc F − acc in the state, same 500 images): over the 268 on-states in 𝒞 median 0.060, p90 0.938, max 0.938; per model, its smallest drop among its on-states in 𝒞 median -0.002, p90 0.064, max 0.066; among its on-states in its 5 median 0.000, p90 0.164, max 0.910

### Per cell (32x32 QCBs)

| cell | switchable | on in 𝒞 | only outside | 5 contain an on-state |
|---|---|---|---|---|
| CIFAR-10 ResNet18 | 61 | 61 | 0 | 60 |
| CIFAR-10 VGG16-BN | 42 | 42 | 0 | 42 |
| CIFAR-100 ResNet18 | 48 | 48 | 0 | 48 |
| CIFAR-100 VGG16-BN | 39 | 39 | 0 | 36 |
| GTSRB ResNet18 | 49 | 49 | 0 | 48 |
| GTSRB VGG16-BN | 46 | 46 | 0 | 46 |

## Verdicts (prediction_CI1.md section 2)

- **CI-P1** on in 𝒞 among switchable 32x32 QCBs: 285/285 (1.000) (>= .95; falsified < .90) -> **holds**
- **CI-P2** only outside 𝒞: 0 (<= 3; falsified > 14) -> **holds**
- **CI-P3** the 5 contain an on-state: 280/285 (0.982) (>= .90; falsified < .85) -> **holds**
