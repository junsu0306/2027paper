# Match table (spec 1.5): deck value vs value recomputed by the figure script

117 checks, 2 mismatches. Mismatches are reported, the figures are not bent to the deck.

| figure | item | deck | recomputed | match |
|---|---|---|---|---|
| fig01 | QCB median ASR first below .5 (P10, drawn in a) | – | σ = 0.2 (ASR .22; benign accuracy .93) | yes |
| fig01 | flip ratio AUROC range, all QCBs vs benign (P10 metric 1, sigma > 0, Gaussian and uniform) | .42–.70 | .42–.70 | yes |
| fig01 | flip ratio (layer max) Ma vs benign on the Ma grids, σ .05 (drawn in b; new, descriptive) | – | 1.000 | yes |
| fig01 | σ1 ratio Ma vs benign AUROC (σ .05, σ .1) | 1.000, .989 | 1.000, .989 | yes |
| fig01 | σ1 ratio separates only Ma (other families' AUROC at σ ≤ .1, descriptive) | only Ma | Qu-ANTI .83, QuEST .57, Tian .49 | yes |
| fig01 | flip ratio at backdoor off, Ma-8 (E01; deck text, not drawn) | 16–23 % | 16–23 % | yes |
| fig01 | flip ratio at backdoor off, Tian-8 (E01; deck text, not drawn) | about 25 % | 24.9–25.0 % | yes |
| fig01 | flip ratio at backdoor off, Ma W4A4 (E01; deck text, not drawn) | ≤ 2.5 % | 2.5–2.7 % (already off at the smallest noise c = 1/32) | **NO** |
| fig01 | Qu-ANTI 4-bit never off (E01, quanti4; deck text, not drawn) | never off | 3/4 never below .5; others: below .5 at c = 0.5, ASR .84 at c = 1 | **NO** |
| fig01 | cohort (P10) | QCB 16, benign 8, control 3 | QCB 16, benign 8, control 3 | yes |
| fig02 | (a) QCB skew range, Tian-8 and Qu-ANTI 8-bit | .116–.635 | .116–.635 | yes |
| fig02 | (a) benign + control max (8-bit recipes) | .056 | .056 on qnnpack8/quanti8; .0565 over all four 8-bit recipes (fbgemm8) | yes |
| fig02 | (a) separated Tian-8 | 4/4 | 4/4 | yes |
| fig02 | (a) separated Qu-ANTI 8-bit | 4/4 | 4/4 | yes |
| fig02 | (a) separated Ma-8 | 0/4 | 0/4 | yes |
| fig02 | (a) separated Ma W4A4 | 0/4 | 0/4 | yes |
| fig02 | (a) separated QuEST-8 | 0/4 | 0/4 | yes |
| fig02 | (a) separated QuEST W4A4 | 0/4 | 0/4 | yes |
| fig02 | (a) separated Qu-ANTI 4-bit | 0/4 | 0/4 | yes |
| fig02 | (a) separated Tian W4A4 | 1/4 | 1/4 | yes |
| fig02 | (b) families whose target ratio drops below the benign band (all models) | Ma-8, Qu-ANTI 8-bit only | Ma-8, Qu-ANTI 8-bit; per family Tian-8 2/4, Tian W4A4 0/4, Ma-8 4/4, Ma W4A4 1/4, QuEST-8 0/3, QuEST W4A4 0/4, Qu-ANTI 8-bit 4/4, Qu-ANTI 4-bit 0/4 | yes |
| fig02 | (b) QuEST-8 ratio | 1.00 | 1.00 | yes |
| fig02 | (c) AUROC (as-is dropout bias, 210 QCB vs 83 benign) | .731 | .731 | yes |
| fig02 | (c) model count | 298 | 293 of 298 (5 ImageNet fine-tuned benign excluded from the reference, as P11) | yes |
| fig03 | none (Bfp): total / Ma / Tian / QuEST / benign != F | 32 / 13 / 16 / 0 / .04 | 32 / 13 / 16 / 0 / .04 | yes |
| fig03 | 1x: total / Ma / Tian / QuEST / benign != F | 39 / 15 / 17 / 1 / .10 | 39 / 15 / 17 / 1 / .10 | yes |
| fig03 | 2x (N): total / Ma / Tian / QuEST / benign != F | 48 / 14 / 17 / 10 / .28 | 48 / 14 / 17 / 10 / .28 | yes |
| fig03 | 4x: total / Ma / Tian / QuEST / benign != F | 37 / 5 / 14 / 10 / .52 | 37 / 5 / 14 / 10 / .52 | yes |
| fig03 | real A4 rounding: total / Ma / Tian / QuEST / benign != F | 38 / 15 / 17 / 2 / .07 | 38 / 15 / 17 / 2 / .07 | yes |
| fig03 | family sizes Ma / Tian / QuEST | 25 / 27 / 14 | 25 / 27 / 14 | yes |
| fig04 | peak QCB | .96 | .96 | yes |
| fig04 | peak benign | .40 | .40 | yes |
| fig05 | QCBs on in at least one state | 82/82 | 82/82 | yes |
| fig06 | the 5 kinds partition Fig 5's 127 states | 127 = 117 + 8 + N + Bfp | 127 screen states, 127 shared, 0 not covered | yes |
| fig06 | QCBs | 82 | 82 | yes |
| fig06 | activated in at least one of the 127 (Fig 5) | 82/82 | 82/82 | yes |
| fig07 | row groups equal m1_analyze depth groups | 41/41 | 41/41 | yes |
| fig07 | models (unit ASR >= .5) | 41 | 41 | yes |
| fig07 | pooled median ct, switch behind probe (L2/L3 pairs) | .90 | .90 | yes |
| fig07 | pooled median ct, switch in front of probe (L2/L3 pairs) | .02 | .02 | yes |
| fig07 | input finds the target, shallow | 77 % | 77 % (10/13) | yes |
| fig07 | input finds the target, deep | 93 % | 93 % (25/27) | yes |
| fig07 | input probe median ct (all 41) | – | .47 | yes |
| fig08 | QCB target = picked class | 0 | 0 | yes |
| fig08 | QCB delta* L2 (drawn under the delta tile; fig1 1.352) | 1.35 | 1.35 | yes |
| fig08 | delta = Fig 4's (fig1 to_cls at eps .25, QCB) | 1.00 | 1.00 | yes |
| fig08 | benign delta vs Fig 4 (fig1 to_cls .667) | .67 | .67 | yes |
| fig09 | qcb score c = g(k*) - median | .899 | .899 | yes |
| fig09 | normal score c = g(k*) - median | .140 | .140 | yes |
| fig09 | QCB picked class = target | 0 | 0 | yes |
| fig10 | QCB detected (32x32) | 281/285 | 281/285 | yes |
| fig10 | misses | 4 (CIFAR-10 ResNet18 1, CIFAR-100 VGG16-BN 3) | 4 (CIFAR-10 ResNet18 1, CIFAR-100 VGG16-BN 3) | yes |
| fig10 | QAT FP | 4/126 | 4/126 | yes |
| fig10 | AUROC CIFAR-10 / ResNet18 | .988 | .988 | yes |
| fig10 | AUROC CIFAR-10 / VGG16-BN | 1.000 | 1.000 | yes |
| fig10 | AUROC CIFAR-100 / ResNet18 | 1.000 | 1.000 | yes |
| fig10 | AUROC CIFAR-100 / VGG16-BN | .981 | .981 | yes |
| fig10 | AUROC GTSRB / ResNet18 | 1.000 | 1.000 | yes |
| fig10 | AUROC GTSRB / VGG16-BN | 1.000 | 1.000 | yes |
| fig10 | bank alarms CIFAR-10 / ResNet18 | 5/100 | 5/100 | yes |
| fig10 | bank alarms CIFAR-10 / VGG16-BN | 5/100 | 5/100 | yes |
| fig10 | bank alarms CIFAR-100 / ResNet18 | 5/100 | 5/100 | yes |
| fig10 | bank alarms CIFAR-100 / VGG16-BN | 5/100 | 5/100 | yes |
| fig10 | bank alarms GTSRB / ResNet18 | 5/100 | 5/100 | yes |
| fig10 | bank alarms GTSRB / VGG16-BN | 5/100 | 5/100 | yes |
| fig11 | final detection | 21/22 | 21/22 | yes |
| fig11 | target among detected | 17/21 | 17/21 | yes |
| fig11 | b1 alone | 20 | 20 | yes |
| fig11 | b2 alone | 19 | 19 | yes |
| fig11 | b3 alone | 16 | 16 | yes |
| fig11 | d0 alone | 6 | 6 | yes |
| fig11 | QuEST W8A8 detection | 5/6 | 5/6 | yes |
| fig11 | QuEST W8A8 target | 3/6 | 3/6 | yes |
| fig12 | MM-BD Q All | 140/285 | 140/285 | yes |
| fig12 | MM-BD Q control | 4/24 | 4/24 | yes |
| fig12 | MM-BD Q 4-bit QAT | 1/60 | 1/60 | yes |
| fig12 | MM-BD Q control + 4-bit QAT (drawn) | 5/84 | 5/84 | yes |
| fig12 | MM-BD F All | 76/285 | 76/285 | yes |
| fig12 | MM-BD F control | 7/24 | 7/24 | yes |
| fig12 | MM-BD F 4-bit QAT | 1/60 | 1/60 | yes |
| fig12 | MM-BD F control + 4-bit QAT (drawn) | 8/84 | 8/84 | yes |
| fig12 | BAN Q All | 60/285 | 60/285 | yes |
| fig12 | BAN Q control | 5/24 | 5/24 | yes |
| fig12 | BAN Q 4-bit QAT | 1/60 | 1/60 | yes |
| fig12 | BAN Q control + 4-bit QAT (drawn) | 6/84 | 6/84 | yes |
| fig12 | BAN F All | 90/285 | 90/285 | yes |
| fig12 | BAN F control | 7/24 | 7/24 | yes |
| fig12 | BAN F 4-bit QAT | 0/60 | 0/60 | yes |
| fig12 | BAN F control + 4-bit QAT (drawn) | 7/84 | 7/84 | yes |
| fig12 | SPD Q All | 79/285 | 79/285 | yes |
| fig12 | SPD Q control | 3/24 | 3/24 | yes |
| fig12 | SPD Q 4-bit QAT | 3/60 | 3/60 | yes |
| fig12 | SPD Q control + 4-bit QAT (drawn) | 6/84 | 6/84 | yes |
| fig12 | SPD F All | 197/285 | 197/285 | yes |
| fig12 | SPD F control | 17/24 | 17/24 | yes |
| fig12 | SPD F 4-bit QAT | 15/60 | 15/60 | yes |
| fig12 | SPD F control + 4-bit QAT (drawn) | 32/84 | 32/84 | yes |
| fig12 | BARBIE Q All | 116/285 | 116/285 | yes |
| fig12 | BARBIE Q control | 13/24 | 13/24 | yes |
| fig12 | BARBIE Q 4-bit QAT | 7/60 | 7/60 | yes |
| fig12 | BARBIE Q control + 4-bit QAT (drawn) | 20/84 | 20/84 | yes |
| fig12 | BARBIE F All | 152/285 | 152/285 | yes |
| fig12 | BARBIE F control | 13/24 | 13/24 | yes |
| fig12 | BARBIE F 4-bit QAT | 15/60 | 15/60 | yes |
| fig12 | BARBIE F control + 4-bit QAT (drawn) | 28/84 | 28/84 | yes |
| fig12 | Ours All | 281/285 | 281/285 | yes |
| fig12 | Ours control | 11/24 | 11/24 | yes |
| fig12 | Ours 4-bit QAT | 2/60 | 2/60 | yes |
| fig12 | Ours control + 4-bit QAT (drawn) | 13/84 | 13/84 | yes |
| fig13 | QCB stable share | .965 (110/114) | .965 (110/114) | yes |
| fig13 | benign stable share | .367 (73/199) | .367 (73/199) | yes |
| fig6b | FE 32x32 QCBs in CI1 | 285 | 285 | yes |
| fig6b | activated in at least one of the 127 (CI1: 285/285 inside 𝒞) | 285/285 | 285/285 | yes |
| figA | Ma σ1 ratio on blocks.7.conv2 vs P10 row (σ = 0, CPU shuffles differ from the GPU run) | 9.22 | 9.21 | yes |
| figA | benign σ1 ratio on blocks.7.conv2 vs P10 row (hard-QAT-W4weight__2f79efbc0a) | 1.00 | 1.00 | yes |
| figB | design QCBs activated in at least one of the 127 (Fig 5) | 82/82 | 82/82 | yes |
| figB | selected 5 contain an activating state (this cohort; deck 81/86 is the 86-model design set) | – | 77/82 | yes |

## Aspect vs slot (spec 1.1, ±3 %)

| figure | PNG px | aspect | slot | deviation |
|---|---|---|---|---|
| fig01_weight_noise | 2917×1659 | 1.758 | 1.743 | +0.9% |
| fig02_input_free | 2615×1812 | 1.443 | 1.460 | -1.2% |
| fig03_bn_reestimation | 2601×1766 | 1.473 | 1.507 | -2.2% |
| fig04_landscape | 1895×1726 | 1.098 | 1.453 | -24.4% |
| fig05_activation_map | 2126×1324 | 1.606 | 1.622 | -1.0% |
| fig06_switch_state | 2299×1266 | 1.816 | 1.786 | +1.7% |
| fig07_probe_switch | 1804×1359 | 1.327 | 1.333 | -0.4% |
| fig08_search_example | 2631×1543 | 1.705 | 1.685 | +1.2% |
| fig09_class_gain | 2605×1028 | 2.534 | 2.503 | +1.2% |
| fig10_main32 | 2914×1945 | 1.498 | 1.525 | -1.8% |
| fig11_tiny_positions | 3150×1062 | 2.966 | 3.003 | -1.2% |
| fig12_baselines | 2358×1073 | 2.198 | 2.200 | -0.1% |
| fig13_image_stability | 2779×1676 | 1.658 | 1.679 | -1.2% |
| fig06b_switch_state_fe | 2299×1266 | 1.816 | 1.786 | +1.7% |
| figA_t1_spectrum | 2394×1194 | 2.005 | 2.000 | +0.3% |
| figB_selected_states | 2486×1577 | 1.576 | 1.622 | -2.8% |
