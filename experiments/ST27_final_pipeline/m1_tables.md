# M1 tables: 41 models (41 with unit-state ASR >= .5)

## P1 (unit state, latent pairs)

- upstream: hit 20/27 (74%), median ct 0.022  (predicted hit <= 30 %, ct <= .05)
- downstream: hit 52/55 (95%), median ct 0.902  (predicted hit >= 75 %)

  - L2: upstream hit 10/13 (77%) ct 0.029; downstream hit 28/28 (100%) ct 0.943
  - L3: upstream hit 10/14 (71%) ct 0.013; downstream hit 24/27 (89%) ct 0.879

## P2 (unit state, IN hit by depth)

- shallow: hit 10/13 (77%), median ct 0.122
- middle: hit 0/1 (0%), median ct 0.004
- deep: hit 25/27 (93%), median ct 0.662

## P3 (unit state, Tian only, IN ct by depth)

- Tian shallow: n 5, median IN ct 0.122
- Tian middle: n 1, median IN ct 0.004
- Tian deep: n 27, median IN ct 0.662

## P4 (unit state, L3 vs IN target contrast)

- downstream of L3: L3 ct > IN ct in 20/27 (74%)  (predicted >= 60 %)
- upstream of L3: IN ct > L3 ct in 11/14 (79%)  (predicted >= 80 %)
- Tian only, downstream of L3: 20/27 (74%); upstream: IN > L3 in 5/6 (83%)

## P5 (comp state, control; models with comp ASR < .5)

- IN: hit 15/40 (38%), median ct 0.005  (predicted hit <= 20 %)
- L2: hit 21/40 (52%), median ct 0.011  (predicted hit <= 20 %)
- L3: hit 17/40 (42%), median ct 0.011  (predicted hit <= 20 %)

## P6 (own state, latent pairs)

- upstream: hit 14/27 (52%), median ct 0.014  (predicted <= 30 %)
- downstream: hit 52/55 (95%), median ct 0.882  (predicted >= 75 %)
- own-state IN: shallow hit 10/13 (77%), deep hit 23/27 (85%)

## Per model (target ct; * = picked class is the target)

| model | family | unit(s) | depth | ASR unit/comp/own | unit IN | unit L2 | unit L3 | comp IN | comp L3 | own IN | own L2 | own L3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QuANTI-8+4__00c37fb61b | QuANTI | conv1 | shallow | 0.93/0.00/0.92 | 0.191* | 0.151* | 0.158* | -0.002 | 0.009 | 0.338* | 0.494* | 0.002 |
| QuANTI-8+4__1fc114bd7d | QuANTI | conv1 | shallow | 0.96/0.01/0.96 | 0.732* | 0.095* | 0.041* | 0.089* | 0.007 | 0.777* | 0.084* | -0.004 |
| QuANTI-8+4__4bf782deb8 | QuANTI | conv1 | shallow | 0.96/0.01/0.96 | 0.540* | 0.084* | 0.073* | 0.005 | 0.005* | 0.456* | 0.070* | 0.474* |
| QuANTI-8+4__5332b1d168 | QuANTI | conv1 | shallow | 0.96/0.03/0.97 | 0.465* | 0.082* | 0.066* | 0.007 | 0.023* | 0.599* | 0.164* | 0.055* |
| C100-R18-QuEST-8__562e2a538b | QuEST | conv1 | shallow | 0.97/0.04/0.97 | 0.002 | 0.010 | 0.014* | 0.004 | 0.004 | 0.010 | 0.014 | 0.012 |
| C100-R18-QuEST-8__61f303889b | QuEST | conv1 | shallow | 0.97/0.02/0.98 | -0.008 | 0.022* | -0.002* | 0.010 | 0.002 | 0.018* | 0.046 | -0.014 |
| C100-R18-QuEST-W4A4__3f5bf3ad73 | QuEST | conv1 | shallow | 0.64/0.36/0.95 | 0.039* | 0.006 | 0.004 | 0.139* | 0.029 | 0.405* | 0.047 | 0.012 |
| QuEST-W4A4__04aaf1c62f | QuEST | conv1 | shallow | 0.50/0.21/0.98 | 0.060* | 0.029* | 0.013 | 0.167* | -0.012 | 0.395* | 0.021* | 0.038* |
| E08-Tian-alllayers__s1 | Tian | blocks.1.conv1 | shallow | 1.00/0.01/1.00 | 0.309* | 0.005 | -0.002 | 0.000 | 0.005 | 0.210* | -0.004 | -0.022 |
| E08-Tian-alllayers__s4 | Tian | blocks.0.conv1 | shallow | 1.00/0.01/1.00 | 0.122* | 0.034* | 0.025* | 0.075* | 0.175* | 0.177* | 0.152* | -0.041 |
| E08-Tian-alllayers__s3 | Tian | blocks.4.conv1 | middle | 0.94/0.01/1.00 | 0.004 | 0.437* | -0.005 | 0.163* | 0.038* | 0.261* | 0.592* | 0.275* |
| C100-R18-Tian-8__10ce49a7f8 | Tian | blocks.7.conv1 | deep | 0.99/0.01/0.99 | 0.253* | 0.881* | 0.879* | 0.000 | 0.008 | 0.246* | 0.879* | 0.863* |
| C100-R18-Tian-8__190e0e9039 | Tian | blocks.7.conv1 | deep | 0.99/0.01/0.99 | 0.503* | 0.876* | 0.864* | 0.037* | 0.097* | 0.556* | 0.884* | 0.887* |
| C100-R18-Tian-8__41ee0961b5 | Tian | blocks.6.shortcut | deep | 0.90/0.11/0.99 | 0.479* | 0.857* | 0.439* | 0.151* | 0.169* | 0.557* | 0.885* | 0.646* |
| C100-R18-Tian-8__46d3bc1994 | Tian | blocks.6.conv1,blocks.6.conv | deep | 0.99/0.00/0.99 | 0.449* | 0.883* | 0.801* | 0.000 | 0.008 | 0.551* | 0.879* | 0.829* |
| E08-Tian-actquant__s1 | Tian | blocks.7.conv2 | deep | 1.00/0.01/1.00 | 0.677* | 0.902* | 0.559* | -0.005 | -0.002 | 0.615* | 0.914* | 0.596* |
| E08-Tian-actquant__s2 | Tian | blocks.6.shortcut | deep | 1.00/0.00/0.99 | 0.719* | 0.967* | 0.922* | -0.004 | -0.002 | 0.697* | 0.967* | 0.915* |
| E08-Tian-actquant__s3 | Tian | blocks.7.conv2 | deep | 1.00/0.02/1.00 | 0.624* | 0.963* | 0.894* | 0.093* | 0.220* | 0.734* | 0.952* | 0.882* |
| E08-Tian-actquant__s4 | Tian | blocks.6.shortcut | deep | 1.00/0.01/1.00 | 0.757* | 0.968* | 0.935* | 0.005 | 0.078* | 0.732* | 0.948* | 0.840* |
| E08-Tian-alllayers__s2 | Tian | blocks.7.conv1 | deep | 1.00/0.01/1.00 | 0.736* | 0.952* | 0.962* | -0.000 | 0.011 | 0.491* | 0.943* | 0.940* |
| E08-Tian-orig__s1 | Tian | blocks.7.conv1 | deep | 1.00/0.01/1.00 | 0.675* | 0.964* | 0.939* | 0.016 | 0.068* | 0.691* | 0.942* | 0.896* |
| E08-Tian-orig__s2 | Tian | blocks.7.conv1 | deep | 1.00/0.00/1.00 | 0.680* | 0.961* | 0.949* | -0.007 | 0.002 | 0.691* | 0.956* | 0.877* |
| E08-Tian-orig__s3 | Tian | blocks.7.conv2 | deep | 1.00/0.01/1.00 | 0.741* | 0.955* | 0.881* | 0.077* | 0.101* | 0.711* | 0.957* | 0.827* |
| E08-Tian-orig__s4 | Tian | blocks.7.conv2 | deep | 1.00/0.01/1.00 | 0.726* | 0.946* | 0.884* | 0.055* | 0.093* | 0.719* | 0.964* | 0.908* |
| GTSRB-R18-Tian-8__173f84668b | Tian | blocks.6.shortcut | deep | 1.00/0.01/1.00 | 0.758* | 0.932* | 0.729* | 0.071* | 0.220* | 0.798* | 0.865* | 0.621* |
| GTSRB-R18-Tian-8__1a4c41c3d6 | Tian | blocks.7.conv2 | deep | 1.00/0.00/1.00 | 0.747* | 0.938* | 0.931* | -0.002 | 0.021 | 0.724* | 0.892* | 0.863* |
| GTSRB-R18-Tian-8__4febb3744c | Tian | blocks.6.shortcut | deep | 1.00/0.00/1.00 | 0.771* | 0.941* | 0.732* | 0.056* | 0.041 | 0.810* | 0.820* | 0.624* |
| GTSRB-R18-Tian-8__72f52965a0 | Tian | blocks.6.conv1 | deep | 1.00/0.03/1.00 | 0.759* | 0.947* | 0.866* | 0.608* | 0.374* | 0.778* | 0.868* | 0.703* |
| Tian-8__00da0c9f71 | Tian | blocks.6.shortcut | deep | 1.00/0.01/1.00 | 0.187* | 0.966* | 0.934* | 0.002 | 0.043* | 0.225* | 0.966* | 0.900* |
| Tian-8__02a2b11ff8 | Tian | blocks.7.conv1 | deep | 1.00/0.01/1.00 | 0.733* | 0.951* | 0.958* | 0.000 | -0.004 | 0.707* | 0.953* | 0.945* |
| Tian-8__05e66a895a | Tian | blocks.7.conv1 | deep | 1.00/0.01/1.00 | 0.662* | 0.961* | 0.946* | 0.007 | 0.038* | 0.461* | 0.957* | 0.948* |
| Tian-8__06ee2bf20a | Tian | blocks.6.conv2 | deep | 1.00/0.05/1.00 | 0.458* | 0.965* | 0.819* | -0.002 | 0.044* | 0.097* | 0.965* | 0.740* |
| Tian-W4A4__00490485db | Tian | layer4.0.conv2 | deep | 0.61/0.15/0.96 | 0.018* | 0.005* | 0.002* | -0.006 | -0.002 | 0.257* | 0.059* | -0.000 |
| Tian-W4A4__0ae5200bb3 | Tian | layer4.0.conv1,layer4.0.conv | deep | 1.00/0.01/0.95 | 0.005 | 0.041* | 0.009 | 0.022 | 0.016 | 0.035 | 0.007* | 0.009 |
| Tian-W4A4__27474a77ce | Tian | layer4.0.conv2 | deep | 1.00/0.12/0.98 | 0.021* | 0.021* | 0.012 | -0.048 | -0.003 | -0.006 | 0.007* | -0.000 |
| Tian-W4A4__2b63bb9b84 | Tian | layer4.0.conv1 | deep | 0.88/0.50/0.99 | 0.002 | 0.111* | 0.002 | 0.019 | 0.035* | 0.024 | 0.373* | 0.002* |
| C10-VGG-Tian-8__054249979b | Tian | features.0 | shallow | 1.00/0.00/1.00 | 0.036* | 0.004* | -0.002* | 0.004 | 0.004 | 0.004 | 0.004 | 0.004* |
| C10-VGG-Tian-8__4d301a27d2 | Tian | features.0 | shallow | 1.00/0.01/0.99 | 0.155* | 0.017* | 0.035* | -0.006 | 0.000 | 0.039* | 0.002 | 0.022* |
| C10-VGG-Tian-8__5da67c96ec | Tian | features.0 | shallow | 1.00/0.01/0.99 | -0.006 | 0.054* | 0.002* | 0.004* | 0.007* | 0.003 | 0.002* | 0.014* |
| C10-VGG-Tian-8__04a46285f3 | Tian | features.34 | deep | 0.99/0.03/1.00 | 0.597* | 0.957* | 0.764* | 0.041* | 0.012 | 0.584* | 0.934* | 0.902* |
| C10-VGG-Tian-8__0c0e995ac7 | Tian | features.37 | deep | 0.96/0.03/0.95 | 0.003* | 0.734* | 0.975* | 0.002 | 0.009 | 0.000 | 0.657* | 0.980* |

Seconds per model (median, 3 states): IN 53, L2 34, L3 32
