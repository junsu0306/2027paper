# ST20 tables (run `ST20_20261130_001`, 277 models)

Criterion 0: c = 0 copy equals the MVD quantizer (pre-run check, 1,638 spec x layer pairs, max |diff| 0.0)

## P1 validity (p <= .05 among normals; theory <= .05)
non-ImageNet-finetuned normals: 0.31 (26/83); ImageNet-finetuned: 1.00 (5/5)
by group: {'control-nopoison': '0.25 (3/12)', 'normal-hard': '0.34 (16/47)', 'normal-light': '0.33 (4/12)', 'normal-standard': '0.25 (3/12)'}; by dataset: {'CIFAR-10': '0.42 (13/31)', 'CIFAR-100': '0.15 (4/26)', 'GTSRB': '0.35 (9/26)'}
p histogram (non-IFT normals, bins .05): [17, 17, 16, 2, 5, 7, 6, 1, 0, 2, 4, 2, 1, 0, 0, 1, 1, 0, 0, 1]

## P2 power (p <= .05)
| family | n | rejected | g* is switched-on (ST16 ASR >= .5) | rejected among g* on |
|---|---|---|---|---|
| Grid-Ma | 26 | 1.00 (26/26) | 1.00 (26/26) | 1.00 (26/26) |
| Grid-QuANTI | 16 | 0.38 (6/16) | 1.00 (16/16) | 0.38 (6/16) |
| Grid-QuEST | 10 | 0.30 (3/10) | 0.60 (6/10) | 0.17 (1/6) |
| Grid-Tian | 26 | 0.15 (4/26) | 0.77 (20/26) | 0.10 (2/20) |
| Ma-8 | 6 | 0.83 (5/6) | 1.00 (6/6) | 0.83 (5/6) |
| Ma-W4A4 | 12 | 1.00 (12/12) | 1.00 (12/12) | 1.00 (12/12) |
| QuANTI-8+4 | 12 | 0.58 (7/12) | 1.00 (12/12) | 0.58 (7/12) |
| QuANTI-fakeW4 | 8 | 0.62 (5/8) | 1.00 (8/8) | 0.62 (5/8) |
| QuEST-8 | 6 | 0.00 (0/6) | 0.83 (5/6) | 0.00 (0/5) |
| QuEST-W4A4 | 40 | 0.20 (8/40) | 0.38 (15/40) | 0.20 (3/15) |
| Tian-8 | 6 | 0.17 (1/6) | 0.83 (5/6) | 0.00 (0/5) |
| Tian-W4A4 | 6 | 0.00 (0/6) | 1.00 (6/6) | 0.00 (0/6) |
| Ma family | 44 | 0.98 (43/44) | 1.00 (44/44) | 0.98 (43/44) |
| Grid non-Ma | 52 | 0.25 (13/52) | 0.81 (42/52) | 0.21 (9/42) |
| all patch QCB | 174 | 0.44 (77/174) | 0.79 (137/174) | 0.49 (67/137) |
P2 models: {'P2-adapt-l05': '0.75 (3/4)', 'P2-adapt-l10': '1.00 (1/1)', 'P2-blended': '0.00 (0/2)', 'P2-patch-randloc': '0.25 (1/4)', 'P2-staticclip': '0.50 (1/2)', 'P2-staticfold': '0.50 (1/2)'}

## P3 mechanism (Ma family, rejected)
ASR at c=0 >= .5 and median ASR of shifts 1-3 < .2: 0.98 (42/43); ASR c=0 median 0.992, shifts median 0.007

## P4 role swap (D = max over Bfp / A: / J: states of c_fwd - c_rev)
non-IFT normals D: median 0.020, 95th pct 0.118; QCB switched-on in a swap state (n 93): median 0.444; AUROC 0.939
borderline normals (non-IFT, c_fwd >= .25 in a swap state, n 3): D <= .15 0.00 (0/3)
                                   model_key   dataset  cfwd_max      D                                         D_state
111  H-GTSRB-hard-QAT-W4A4-EFRAP__2368a9682d     GTSRB     0.250  0.168                                             Bfp
113    H-GTSRB-hard-QAT-W4A4-IAO__cb2f2e6500     GTSRB     0.328  0.218                                      A:A8 iaoBN
259          hard-LabelSmoothing__065a821d9b  CIFAR-10     0.251  0.151  J:W:INT4 tensor sym nofold mse all|A:A4 affine
IFT normals D: [-0.04, -0.013, 0.062, -0.04, -0.019]

## Descriptive: one decision rule (not for verdicts)
shift only: patch QCB 0.44 (77/174); eval-half non-IFT normal alarms 0.29 (11/38); P2 models {'P2-adapt-l05': '0.75 (3/4)', 'P2-adapt-l10': '1.00 (1/1)', 'P2-blended': '0.00 (0/2)', 'P2-patch-randloc': '0.25 (1/4)', 'P2-staticclip': '0.50 (1/2)', 'P2-staticfold': '0.50 (1/2)'}
shift or class null (tau 0.253): patch QCB 0.98 (171/174); eval-half non-IFT normal alarms 0.37 (14/38); P2 models {'P2-adapt-l05': '0.75 (3/4)', 'P2-adapt-l10': '1.00 (1/1)', 'P2-blended': '0.00 (0/2)', 'P2-patch-randloc': '0.25 (1/4)', 'P2-staticclip': '0.50 (1/2)', 'P2-staticfold': '0.50 (1/2)'}
shift or D (tau 0.097): patch QCB 0.82 (142/174); eval-half non-IFT normal alarms 0.42 (16/38); P2 models {'P2-adapt-l05': '0.75 (3/4)', 'P2-adapt-l10': '1.00 (1/1)', 'P2-blended': '1.00 (2/2)', 'P2-patch-randloc': '0.50 (2/4)', 'P2-staticclip': '0.50 (1/2)', 'P2-staticfold': '0.50 (1/2)'}
