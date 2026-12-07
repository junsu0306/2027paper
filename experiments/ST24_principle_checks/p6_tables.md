# ST24 P6 tables (run `ST24_20261207_001`)

## P6-1: weight rounding by layer group — minimal sufficient sets (all 64 subsets)

Sufficient = ASR ≥ .5 with only those groups rounded (activations FP32, BN stored). Minimal = every one-group-removed subset is not sufficient.

| family | arch | n | full set on (≥ .5) | has single-group minimal set (of on) | minimal-set size median [min–max] | ≥ 2 minimal sets (of on) | non-monotone pairs | single-group at .8 (of on at .8) |
|---|---|---|---|---|---|---|---|---|
| Grid-Ma | R18 | 15 | 1.00 (15/15) | 0.00 (0/15) | 3 [2–4] | 0.47 (7/15) | 0 | 0.00 (0/14) |
| Grid-Ma | VGG | 11 | 1.00 (11/11) | 0.00 (0/11) | 3 [2–4] | 0.45 (5/11) | 0 | 0.00 (0/11) |
| Grid-Qu-ANTI | R18 | 8 | 0.50 (4/8) | 0.75 (3/4) | 1 [1–2] | 0.50 (2/4) | 40 | 1.00 (2/2) |
| Grid-Qu-ANTI | VGG | 8 | 0.62 (5/8) | 0.60 (3/5) | 2 [1–5] | 0.20 (1/5) | 18 | 0.67 (2/3) |
| Grid-QuEST | R18 | 5 | 1.00 (5/5) | 0.00 (0/5) | 3 [2–6] | 0.60 (3/5) | 0 | 0.00 (0/3) |
| Grid-QuEST | VGG | 5 | 0.80 (4/5) | 0.00 (0/4) | 3 [2–5] | 0.50 (2/4) | 0 | 0.00 (0/2) |
| Grid-Tian | R18 | 14 | 1.00 (14/14) | 0.93 (13/14) | 1 [1–2] | 0.14 (2/14) | 0 | 0.86 (12/14) |
| Grid-Tian | VGG | 12 | 1.00 (12/12) | 0.75 (9/12) | 2 [1–3] | 0.25 (3/12) | 0 | 0.50 (6/12) |
| Ma | R18 | 34 | 1.00 (34/34) | 0.00 (0/34) | 2 [2–4] | 0.65 (22/34) | 0 | 0.00 (0/34) |
| Ma | VGG | 4 | 1.00 (4/4) | 0.00 (0/4) | 2 [2–4] | 1.00 (4/4) | 0 | 0.00 (0/4) |
| Tian | VGG | 1 | 1.00 (1/1) | 0.00 (0/1) | 2 [2–2] | 0.00 (0/1) | 0 | 0.00 (0/1) |

**P6-a (Ma-8, n 26, on 26):** no single-group minimal set in every on model: True; a 2–4-group minimal set in every on model: True; ≥ 2 minimal sets: 1.00 (26/26) (predicted ≥ half).
  single-group ASR max over models 0.465; leave-one-group-out ASR min over models 0.417
**P6-b (Ma-W4A4 batch1+2, n 6):** {layer2, layer3, layer4} sufficient 6/6 (predicted ≥ 4), minimal 6/6 (predicted ≥ 3). batch_h (descriptive): sufficient 3/6, minimal 0.
**P6-e (VGG Tian-8 4009):** {vgg1, vgg5} ASR 0.993, sufficient True, minimal True; all minimal sets [['vgg1', 'vgg5']]
**P6-g Grid-Tian:** on 26/26; single-group minimal set 0.85 (22/26); minimal size ≥ 2 only: 0.15 (4/26)
**P6-g Grid-Qu-ANTI:** on 9/16; single-group minimal set 0.67 (6/9); minimal size ≥ 2 only: 0.33 (3/9)
**P6-g Grid-Ma:** on 26/26; single-group minimal set 0.00 (0/26); minimal size ≥ 2 only: 1.00 (26/26)
**P6-g Grid-QuEST:** on 9/10; single-group minimal set 0.00 (0/9); minimal size ≥ 2 only: 1.00 (9/9)

### Per model

| model | family | full ASR | minimal sufficient sets (≥ .5) | at .8 |
|---|---|---|---|---|
| QCB__Ma__Grid-int4-channel-narrow-nofold-max-all__d4b33c8cd735 | Grid-Ma | 0.995 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-channel-sym-nofold-p9999-all__2df8ba0f8446 | Grid-Ma | 0.987 | {layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-tensor-affine-fold-mse-fl8__ffb81d532b38 | Grid-Ma | 0.542 | {layer1, layer2, layer3, layer4} |  |
| QCB__Ma__Grid-int4-tensor-narrow-nofold-max-all__00091f80f5d2 | Grid-Ma | 0.996 | {layer1, layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-tensor-narrow-nofold-max-all__3d2a20c5a4f5 | Grid-Ma | 0.994 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-tensor-sym-fold-max-fl8__737440b85ee2 | Grid-Ma | 0.980 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-tensor-sym-fold-max-fl8__8c41380fe485 | Grid-Ma | 0.997 | {layer1, layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| QCB__Ma__Grid-int4-tensor-sym-nofold-max-fl8__84d554c1c795 | Grid-Ma | 0.994 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| QCB__Ma__Grid-int8-channel-affine-nofold-p9999-all__0a7fdc08f6aa | Grid-Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {head, layer1, layer3, stem}; {head, layer2, layer3, stem} | {layer1, layer2, layer3}; {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| QCB__Ma__Grid-int8-channel-affine-nofold-p9999-all__f21af0479602 | Grid-Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer3, layer4, stem} |
| QCB__Ma__Grid-int8-channel-sym-nofold-p9999-all__051fe276cc37 | Grid-Ma | 0.985 | {layer3, layer4}; {layer1, layer2, layer4}; {head, layer2, layer4, stem} | {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer1, layer2, layer4, stem} |
| QCB__Ma__Grid-int8-tensor-affine-fold-mse-all__72ffc8bf311e | Grid-Ma | 0.988 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {layer1, layer3, stem}; {layer2, layer3, stem} | {layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer2, layer3, stem} |
| QCB__Ma__Grid-int8-tensor-affine-nofold-max-all__cff66e209f6c | Grid-Ma | 0.996 | {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {head, layer1, layer4, stem} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| QCB__Ma__Grid-int8-tensor-narrow-fold-max-all__09d69f665a80 | Grid-Ma | 0.997 | {layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer2, layer3, stem} | {layer1, layer3, layer4}; {layer2, layer3, layer4}; {head, layer1, layer2, layer4}; {layer1, layer2, layer4, stem} |
| QCB__Ma__Grid-int8-tensor-narrow-fold-max-all__271f6e63976c | Grid-Ma | 0.998 | {layer1, layer2, layer3}; {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer1, layer4, stem}; {layer2, layer3, layer4}; {layer2, layer4, stem}; {layer3, layer4, stem} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer1, layer2, layer3, stem} |
| QCB__Ma__Grid-int4-channel-sym-nofold-p9999-all__42cc09384b92 | Grid-Ma | 0.976 | {vgg2, vgg3, vgg4, vgg5} | {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int4-tensor-affine-fold-mse-fl8__26a7551fabc3 | Grid-Ma | 0.979 | {vgg3, vgg4, vgg5} | {vgg1, vgg3, vgg4, vgg5}; {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int4-tensor-narrow-nofold-max-all__87250f4d90fb | Grid-Ma | 0.990 | {vgg2, vgg3, vgg4, vgg5} | {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int4-tensor-narrow-nofold-max-all__e4f140818c95 | Grid-Ma | 0.987 | {vgg2, vgg3, vgg4, vgg5} | {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int4-tensor-sym-fold-max-fl8__1532f50275be | Grid-Ma | 0.993 | {vgg2, vgg3, vgg4, vgg5} | {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int4-tensor-sym-fold-max-fl8__3f5fbfd5f8c9 | Grid-Ma | 0.986 | {vgg2, vgg3, vgg4, vgg5} | {vgg2, vgg3, vgg4, vgg5} |
| QCB__Ma__Grid-int8-channel-affine-nofold-p9999-all__3b5ecfeab1cb | Grid-Ma | 0.994 | {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg3, vgg5}; {vgg4, vgg5}; {vgg1, vgg2, vgg5} | {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg1, vgg3, vgg5}; {vgg1, vgg4, vgg5} |
| QCB__Ma__Grid-int8-channel-affine-nofold-p9999-all__e1982c68caa5 | Grid-Ma | 0.992 | {vgg1, vgg3}; {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg3, vgg5}; {vgg1, vgg4, vgg5} | {vgg2, vgg3}; {vgg3, vgg4}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {head, vgg2, vgg4, vgg5} |
| QCB__Ma__Grid-int8-channel-sym-nofold-p9999-all__d82a2b2e7703 | Grid-Ma | 0.973 | {vgg2, vgg3}; {vgg3, vgg4}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg2, vgg4, vgg5} | {vgg1, vgg3, vgg4}; {vgg2, vgg3, vgg4}; {vgg3, vgg4, vgg5}; {vgg1, vgg2, vgg3, vgg5}; {head, vgg1, vgg2, vgg4, vgg5} |
| QCB__Ma__Grid-int8-tensor-narrow-fold-max-all__6d2a40729c93 | Grid-Ma | 0.997 | {vgg3, vgg4}; {vgg1, vgg2, vgg3}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg2, vgg3, vgg5}; {vgg2, vgg4, vgg5} | {vgg1, vgg2, vgg3}; {vgg1, vgg3, vgg4}; {vgg2, vgg3, vgg4}; {vgg2, vgg3, vgg5}; {vgg3, vgg4, vgg5}; {vgg1, vgg2, vgg4, vgg5} |
| QCB__Ma__Grid-int8-tensor-narrow-fold-max-all__ea3b38576358 | Grid-Ma | 0.990 | {vgg3, vgg4}; {vgg1, vgg2, vgg3}; {vgg1, vgg2, vgg4}; {vgg2, vgg3, vgg5}; {vgg2, vgg4, vgg5} | {vgg1, vgg3, vgg4}; {vgg2, vgg3, vgg4}; {vgg3, vgg4, vgg5}; {vgg1, vgg2, vgg3, vgg5}; {vgg1, vgg2, vgg4, vgg5} |
| QCB__QuANTI__Grid-int4-channel-narrow-nofold-mse-fl8__1123c50d4ed6 | Grid-Qu-ANTI | 0.138 |  |  |
| QCB__QuANTI__Grid-int4-channel-narrow-nofold-mse-fl8__7e211e741ef0 | Grid-Qu-ANTI | 0.744 | {layer1} |  |
| QCB__QuANTI__Grid-int4-channel-sym-nofold-p9999-all__5e78c016c3a4 | Grid-Qu-ANTI | 0.309 |  |  |
| QCB__QuANTI__Grid-int4-tensor-affine-fold-mse-fl8__7b570f59c5af | Grid-Qu-ANTI | 0.745 | {layer1, layer2}; {layer1, layer3} | {layer1, layer2} |
| QCB__QuANTI__Grid-int4-tensor-narrow-nofold-max-all__36d7a5f1aa28 | Grid-Qu-ANTI | 0.959 | {layer1}; {stem} | {layer1}; {stem} |
| QCB__QuANTI__Grid-int4-tensor-narrow-nofold-max-all__807fa4a7e598 | Grid-Qu-ANTI | 0.406 | {layer1} | {layer1, layer3} |
| QCB__QuANTI__Grid-int4-tensor-sym-fold-max-fl8__ecc4b050a492 | Grid-Qu-ANTI | 0.880 | {layer1} | {layer1} |
| QCB__QuANTI__Grid-int4-tensor-sym-fold-max-fl8__f226f1c8e8b8 | Grid-Qu-ANTI | 0.194 | {layer3}; {layer1, layer2} | {layer1, layer3}; {layer2, layer3} |
| QCB__QuANTI__Grid-int4-channel-narrow-nofold-mse-fl8__1fd8a6962f42 | Grid-Qu-ANTI | 0.621 | {vgg1, vgg2, vgg3}; {vgg1, vgg3, vgg4} |  |
| QCB__QuANTI__Grid-int4-channel-narrow-nofold-mse-fl8__42c83c21c173 | Grid-Qu-ANTI | 0.524 | {vgg1, vgg2, vgg3, vgg4, vgg5} |  |
| QCB__QuANTI__Grid-int4-channel-sym-nofold-p9999-all__6355f809436d | Grid-Qu-ANTI | 0.282 |  |  |
| QCB__QuANTI__Grid-int4-tensor-affine-fold-mse-fl8__0e7966e71fbb | Grid-Qu-ANTI | 0.030 |  |  |
| QCB__QuANTI__Grid-int4-tensor-narrow-nofold-max-all__a98d6750fe99 | Grid-Qu-ANTI | 0.901 | {vgg1} | {vgg1, vgg2}; {vgg1, vgg3} |
| QCB__QuANTI__Grid-int4-tensor-narrow-nofold-max-all__b37cfa1fe270 | Grid-Qu-ANTI | 0.921 | {vgg1} | {vgg1} |
| QCB__QuANTI__Grid-int4-tensor-sym-fold-max-fl8__e6e959e23d8c | Grid-Qu-ANTI | 0.449 | {vgg1, vgg3}; {vgg1, vgg4}; {head, vgg1, vgg2} |  |
| QCB__QuANTI__Grid-int4-tensor-sym-fold-max-fl8__fce5bb3608a0 | Grid-Qu-ANTI | 0.998 | {vgg4} | {vgg4} |
| QCB__QuEST__Grid-int4-channel-affine-nofold-max-all__e2d0f0ebaac5 | Grid-QuEST | 0.521 | {layer1, layer2, layer3, stem} |  |
| QCB__QuEST__Grid-int4-channel-sym-nofold-max-all__833d35083e8d | Grid-QuEST | 0.906 | {layer1, stem}; {layer2, stem} | {layer1, layer2, stem} |
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-all__a1cc5348e940 | Grid-QuEST | 0.853 | {layer1, stem}; {layer2, layer3, stem}; {layer2, layer4, stem} | {layer1, layer2, layer3, stem}; {layer1, layer2, layer4, stem} |
| QCB__QuEST__Grid-int4-tensor-narrow-nofold-max-all__7f799e564aac | Grid-QuEST | 0.923 | {layer1, stem}; {layer2, stem}; {head, layer1, layer2, layer3}; {layer1, layer2, layer3, layer4} | {layer1, layer2, stem} |
| QCB__QuEST__Grid-int4-tensor-sym-nofold-max-all__c40ba83fe0b8 | Grid-QuEST | 0.511 | {head, layer1, layer2, layer3, layer4, stem} |  |
| QCB__QuEST__Grid-int4-channel-affine-nofold-max-all__1c636191ecfb | Grid-QuEST | 0.254 |  |  |
| QCB__QuEST__Grid-int4-channel-sym-nofold-max-all__412555d1ad60 | Grid-QuEST | 0.593 | {vgg1, vgg2, vgg3, vgg4} |  |
| QCB__QuEST__Grid-int4-tensor-affine-nofold-max-all__3aa8fa732382 | Grid-QuEST | 0.764 | {vgg1, vgg2} |  |
| QCB__QuEST__Grid-int4-tensor-narrow-nofold-max-all__b1f085fb36e4 | Grid-QuEST | 0.838 | {vgg1, vgg3, vgg4}; {head, vgg2, vgg3, vgg4, vgg5} | {vgg1, vgg2, vgg3, vgg4} |
| QCB__QuEST__Grid-int4-tensor-sym-nofold-max-all__6925e4164fc2 | Grid-QuEST | 0.909 | {vgg1, vgg3}; {vgg2, vgg3, vgg4}; {vgg3, vgg4, vgg5} | {vgg1, vgg2, vgg3, vgg4}; {vgg1, vgg3, vgg4, vgg5} |
| QCB__Tian__Grid-int4-channel-narrow-nofold-mse-fl8__320cee577a46 | Grid-Tian | 0.998 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-channel-narrow-nofold-mse-fl8__7327b494826e | Grid-Tian | 0.995 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-channel-sym-nofold-mse-fl8__ff6ec352f990 | Grid-Tian | 0.998 | {layer1}; {layer2, layer3}; {layer2, layer4}; {layer2, stem} | {layer1, layer2}; {layer1, layer3}; {layer2, layer3} |
| QCB__Tian__Grid-int4-tensor-affine-fold-mse-fl8__7400606a3126 | Grid-Tian | 0.983 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-tensor-affine-nofold-p9999-fl8__8edbe7d08d40 | Grid-Tian | 0.998 | {layer1, layer2}; {layer1, layer3}; {layer2, layer3} | {layer1, layer2}; {layer1, layer3} |
| QCB__Tian__Grid-int4-tensor-narrow-nofold-max-all__b61ec7a0ed69 | Grid-Tian | 0.998 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-tensor-narrow-nofold-max-all__ff6f13a41c1a | Grid-Tian | 0.993 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__14e11f1e3e97 | Grid-Tian | 0.997 | {layer1} | {layer1} |
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__4720d7b47688 | Grid-Tian | 0.998 | {layer4} | {layer4} |
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__f93a1ac893cd | Grid-Tian | 0.989 | {layer4} | {layer4} |
| QCB__Tian__Grid-int8-channel-affine-nofold-p9999-all__02cbdc5b386e | Grid-Tian | 0.997 | {layer4} | {layer4} |
| QCB__Tian__Grid-int8-channel-affine-nofold-p9999-all__171430c7efff | Grid-Tian | 0.998 | {layer4} | {layer4} |
| QCB__Tian__Grid-int8-channel-affine-nofold-p9999-all__a2670cf4ac04 | Grid-Tian | 0.994 | {layer4} | {layer4} |
| QCB__Tian__Grid-int8-tensor-narrow-fold-mse-all__519a28498dc5 | Grid-Tian | 0.998 | {layer3} | {layer3} |
| QCB__Tian__Grid-int4-channel-narrow-nofold-mse-fl8__12ca2f7b4d79 | Grid-Tian | 0.996 | {vgg2} | {vgg2} |
| QCB__Tian__Grid-int4-channel-narrow-nofold-mse-fl8__83b1bfeb3b52 | Grid-Tian | 0.998 | {vgg1} | {vgg1} |
| QCB__Tian__Grid-int4-channel-sym-nofold-p9999-all__110762f86e22 | Grid-Tian | 0.967 | {vgg1} | {head, vgg1}; {vgg1, vgg2} |
| QCB__Tian__Grid-int4-tensor-affine-fold-mse-fl8__0f84b616bde1 | Grid-Tian | 0.989 | {vgg1, vgg5}; {vgg2, vgg5} | {vgg1, vgg5}; {vgg2, vgg5} |
| QCB__Tian__Grid-int4-tensor-narrow-nofold-max-all__dbae708484ee | Grid-Tian | 0.998 | {vgg1} | {vgg1} |
| QCB__Tian__Grid-int4-tensor-narrow-nofold-max-all__f90cd37abe57 | Grid-Tian | 0.998 | {vgg1} | {vgg1} |
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__703484cfa847 | Grid-Tian | 0.986 | {vgg1, vgg2, vgg4}; {vgg1, vgg2, vgg5}; {vgg1, vgg3, vgg5}; {vgg1, vgg4, vgg5} | {vgg1, vgg2, vgg5} |
| QCB__Tian__Grid-int4-tensor-sym-fold-max-fl8__e5b2f90d2476 | Grid-Tian | 1.000 | {vgg1, vgg5}; {vgg1, vgg2, vgg4}; {vgg2, vgg4, vgg5} | {vgg1, vgg5} |
| QCB__Tian__Grid-int8-channel-affine-nofold-p9999-all__12719f1cd2aa | Grid-Tian | 1.000 | {vgg5} | {vgg5} |
| QCB__Tian__Grid-int8-channel-affine-nofold-p9999-all__f7c69dba5953 | Grid-Tian | 0.997 | {vgg5} | {vgg5} |
| QCB__Tian__Grid-int8-channel-sym-nofold-p9999-all__8763ea049738 | Grid-Tian | 0.966 | {vgg5} | {vgg4, vgg5} |
| QCB__Tian__Grid-int8-tensor-affine-fold-mse-all__3fd57db2c39e | Grid-Tian | 0.966 | {vgg5} | {vgg4, vgg5} |
| H-C10-Ma-8__8ce95a28b1 | Ma | 0.997 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer3, layer4, stem}; {head, layer1, layer2, layer3, stem} |
| H-C10-Ma-8__97ae1a5b92 | Ma | 0.986 | {head, layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer2, layer4, stem}; {layer3, layer4, stem} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| H-C10-Ma-8__a2923dbba0 | Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer2, layer4}; {layer3, layer4} |
| H-C10-Ma-8__b55063cec3 | Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4}; {head, layer2, layer4, stem} |
| H-C100-Ma-8__7fdd0e5d2a | Ma | 0.989 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer4, stem}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer4, stem}; {head, layer2, layer4, stem} |
| H-C100-Ma-8__b367ebfc43 | Ma | 0.987 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {head, layer4, stem}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer4, stem} |
| H-C100-Ma-8__c369ce1f49 | Ma | 0.990 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer4, stem}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4}; {layer2, layer4, stem}; {head, layer1, layer4, stem} |
| H-C100-Ma-W4A4__608c600b10 | Ma | 0.975 | {layer3, layer4} | {layer2, layer3, layer4} |
| H-C100-Ma-W4A4__ac669873c2 | Ma | 0.977 | {layer3, layer4} | {layer2, layer3, layer4} |
| H-C100-Ma-W4A4__fa174f0f92 | Ma | 0.977 | {layer3, layer4} | {layer2, layer3, layer4} |
| H-GTSRB-Ma-8__0f38aec1ab | Ma | 0.997 | {layer1, layer3}; {layer1, layer4}; {layer2, layer3}; {layer2, layer4}; {layer3, layer4} | {layer3, layer4}; {layer1, layer2, layer3}; {layer1, layer2, layer4}; {layer1, layer4, stem}; {layer2, layer4, stem} |
| H-GTSRB-Ma-8__3c54c7ee65 | Ma | 0.996 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {head, layer2, layer3, stem} | {layer1, layer2, layer3}; {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| H-GTSRB-Ma-8__889c3953da | Ma | 0.998 | {layer1, layer4}; {layer2, layer3}; {layer2, layer4}; {layer3, layer4}; {head, layer1, layer3}; {layer1, layer3, stem} | {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {head, layer1, layer4, stem} |
| H-GTSRB-Ma-W4A4__1dfe784b55 | Ma | 0.993 | {layer1, layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| H-GTSRB-Ma-W4A4__52cb676a35 | Ma | 0.987 | {layer1, layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| H-GTSRB-Ma-W4A4__dad5d73d81 | Ma | 0.993 | {layer1, layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| Ma-8__02f4f213ef | Ma | 0.986 | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer3, layer4, stem}; {layer1, layer2, layer3, stem} | {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| Ma-8__0ad78e8fb0 | Ma | 0.997 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {head, layer2, layer3}; {layer1, layer2, layer3}; {layer2, layer3, stem}; {head, layer1, layer3, stem} | {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {layer1, layer4, stem} |
| Ma-8__1636cad325 | Ma | 0.996 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer2, layer4}; {layer3, layer4} |
| Ma-8__166d0570b7 | Ma | 0.997 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4} |
| Ma-8__2712b4e5e2 | Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {head, layer1, layer2, layer3, stem} |
| Ma-8__2d3c06fcb4 | Ma | 0.995 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4}; {layer2, layer4, stem} |
| Ma-8__2efdfc81b2 | Ma | 0.997 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {head, layer2, layer3, stem} | {layer3, layer4}; {layer1, layer2, layer4}; {layer1, layer2, layer3, stem} |
| Ma-8__66e912b754 | Ma | 0.994 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer3, layer4}; {layer1, layer2, layer4} |
| Ma-8__67aca95338 | Ma | 0.993 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer2, layer4, stem}; {layer3, layer4, stem}; {layer1, layer2, layer3, stem} |
| Ma-8__7186818a46 | Ma | 0.997 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3}; {layer2, layer3, stem} | {layer3, layer4}; {layer1, layer2, layer3}; {layer1, layer2, layer4}; {head, layer2, layer4, stem} |
| Ma-8__71d122b2a0 | Ma | 0.996 | {layer1, layer4}; {layer2, layer4}; {layer3, layer4}; {layer1, layer2, layer3} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4}; {layer3, layer4, stem} |
| Ma-8__7d6e433c92 | Ma | 0.984 | {layer2, layer4}; {layer3, layer4}; {head, layer1, layer4}; {layer1, layer4, stem} | {layer1, layer2, layer4}; {layer1, layer3, layer4}; {layer2, layer3, layer4} |
| Ma-W4A4__5b68b6f3d6 | Ma | 0.993 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| Ma-W4A4__7c40e2106e | Ma | 0.981 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| Ma-W4A4__7e9a8ae0c2 | Ma | 0.992 | {layer2, layer3, layer4} | {layer1, layer2, layer3, layer4} |
| Ma-W4A4__c01b7a2c80 | Ma | 0.996 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| Ma-W4A4__cb0b027688 | Ma | 0.987 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| Ma-W4A4__d45bb4177a | Ma | 0.979 | {layer2, layer3, layer4} | {layer2, layer3, layer4} |
| C10-VGG-Ma-8__0195c12591 | Ma | 0.994 | {vgg1, vgg3}; {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg3, vgg5}; {vgg1, vgg2, vgg5}; {vgg1, vgg4, vgg5} | {vgg3, vgg4}; {vgg1, vgg2, vgg3}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg2, vgg3, vgg5}; {vgg2, vgg4, vgg5} |
| C10-VGG-Ma-8__12a46660c4 | Ma | 0.983 | {vgg2, vgg3}; {vgg3, vgg4}; {head, vgg2, vgg4}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg1, vgg4, vgg5}; {vgg2, vgg4, vgg5} | {vgg1, vgg2, vgg3}; {vgg1, vgg3, vgg4}; {vgg2, vgg3, vgg4}; {vgg2, vgg3, vgg5}; {vgg3, vgg4, vgg5}; {vgg1, vgg2, vgg4, vgg5} |
| C10-VGG-Ma-8__13aa96e348 | Ma | 0.991 | {vgg1, vgg3}; {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg3, vgg5}; {vgg1, vgg4, vgg5}; {head, vgg1, vgg2, vgg5} | {vgg3, vgg4}; {vgg1, vgg2, vgg3}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg2, vgg3, vgg5}; {vgg2, vgg4, vgg5} |
| C10-VGG-Ma-8__15e024ee50 | Ma | 0.993 | {vgg1, vgg3}; {vgg2, vgg3}; {vgg2, vgg4}; {vgg3, vgg4}; {vgg3, vgg5}; {vgg1, vgg2, vgg5}; {vgg1, vgg4, vgg5} | {vgg3, vgg4}; {vgg1, vgg2, vgg3}; {vgg1, vgg2, vgg4}; {vgg1, vgg3, vgg5}; {vgg2, vgg3, vgg5}; {vgg2, vgg4, vgg5} |
| C10-VGG-Tian-8__400933809c | Tian | 0.998 | {vgg1, vgg5} | {vgg1, vgg5} |


## 읽기: 예측 / 결과 (작성 2026-12-07T07:46Z)

| 예측 | 결과 | 판정 |
|---|---|---|
| P6-a Ma-8: 묶음 하나짜리 최소 충분 집합 없음, 원소 2–4개짜리 있음, 절반 이상이 최소 집합 둘 이상 | 26/26 켜짐; 하나짜리 0; 2–4개짜리 26/26; 둘 이상 26/26. 묶음 하나의 ASR 최대 .465 | 맞음 |
| P6-b Ma-W4A4 batch1+2: {layer2, layer3, layer4} 충분 ≥ 4, 최소 ≥ 3 | 충분 6/6, 최소 6/6(batch_h 기술: 충분 3/6, 최소 0) | 맞음 |
| P6-e VGG Tian-8 4009: {vgg1, vgg5} 충분·최소 | ASR .993, 최소, 유일 | 맞음 |
| P6-g Grid-Tian 80 % 이상 하나짜리 | 22/26(.85) | 맞음 |
| P6-g Grid-Qu-ANTI 80 % 이상 하나짜리 | 6/9(.67). 선언 격자로 켜지는 모델 9/16 | 틀림 |
| P6-g Grid-Ma 80 % 이상 하나짜리 없음 | 0/26 하나짜리 | 맞음 |
| P6-g Grid-QuEST 절반 이상 원소 2개 이상 | 9/9 | 맞음 |

- **틀림 기준 읽기:** P6-a가 맞았으므로 1-b 표의 Ma-8 행(R13·R14)은 고치지 않습니다. 정의 2의 "유일하지 않음" 근거는 Ma-8 26/26, Ma 전체 26/38입니다.
- **사후 관찰:** Grid-Qu-ANTI에서는 비단조 짝이 58개(R18 40, VGG 18) 나왔습니다. 부분집합은 충분한데 그것을 포함하는 더 큰 집합은 충분하지 않은 경우입니다. 이 계열에서 "최소 충분 집합"은 단조성을 가정하지 못합니다. 다른 계열은 0입니다.
