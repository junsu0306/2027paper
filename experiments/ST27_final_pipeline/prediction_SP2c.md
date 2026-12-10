# ST27 SP2c: choosing the latent probe position without knowing the architecture

Written 2026-12-10T12:19Z, before any SP2c row. User (2026-12-10): "처음 보는 아키텍처를 만났을 때에도 적용할 수 있는 정확한 탐색 방법 … sp2c는 등록하고 일단 작업자 하나씩 해서 진행해 줘".

## Why
- The latent pre-rank (SP2) only chooses the classes that get the input search. The probe position matters:
  - M1: a probe reads only switches after it (contrast .90 downstream vs .02 upstream).
  - SP2b: moving the VGG probe from features.23 to .33 dropped coverage from 13/13 to 11/13.
- A fixed per-architecture position needs a rule. "Input of the final stage" failed (SP2b). The weight-share rule (≥ 2/3 of the weights after the probe) was set after SP2b.
- Candidate rule **M (max contrast)** needs no QCBs and no trigger:
  - For each state, run the cached latent pre-rank at the last three stage boundaries.
  - Take the position whose latent gain vector has the largest contrast (top class minus median, after 20 steps).
  - Use that position's top 5 classes.
  - Rationale: a switch after the probe concentrates the latent gain on one class; a switch before it leaves the gains flat (M1). The contrast is the statistic the score already uses.

## Positions (the last three stage boundaries; P3 is the head, after the final stage)
| arch | P1 | P2 | P3 |
|---|---|---|---|
| ResNet18 | layer2 output (new) | layer3 output (SP2 rows) | layer4 output, before pooling (new) |
| VGG16-BN | features.23 (SP2 rows) | features.33 (SP2b rows) | features.43, after the last pool (new) |

## Models and protocol
- Models: the SP2 / SP2b models. These are the E4 design models of the K ≥ 43 cells (CIFAR-100 and GTSRB × ResNet18 and VGG16-BN): QCBs, PlainCE, QAT, controls.
- States: E4's set. Protocol: the SP2 one (sp2_latent_rank.py; 16 cached images per step; snapshots at 10, 20 and 60 steps; tail check per state).
- New runs: SP2_R18_PROBE=layer2, SP2_R18_PROBE=layer4, SP2_VGG_PROBE=43. One worker each (user).
- Rows: runs/ST27_SP2c_20261210/{r18_layer2,r18_layer4,vgg_43}/.

## Rules compared (sp2c_analyze.py, written before the new rows)
- Fixed P1, P2, P3. Rule M. Union of the P1 and P2 top 5s.
- In every case, plus 10 random reference classes. Scoring as v2.8 on E4's β .10 input gains.
- The weight-share rule equals fixed P2 for ResNet18 and fixed P1 for VGG.
- Per cell:
  - D = QCBs above T (T = PlainCE max); Q = QAT / controls above T; AUROC.
  - Coverage = the full search's k* (at its s*) among the candidates.
  - Mean number of candidates.
  - For rule M, which position it chose, by kind.

## Predictions
- **A1 (head):** fixed P3 loses coverage. For each architecture, P3 coverage is at least 10 points below the best of P1 / P2. The ResNet18 Tian switches are in layer4 (M1, E06), so they are upstream of P3.
- **A2 (rule M):**
  - in every cell, D ≥ D(full) − 1 and Q ≤ Q(full) + 1;
  - overall QCB coverage ≥ 90 %;
  - for each architecture, coverage ≥ that of the best fixed position minus 1 model.
- **A3 (mechanism, descriptive plus one check):** for the QCBs whose full s* gives the head a lower contrast than P2, rule M does not choose P3. Reported: the share of QCB states where rule M chooses P3, against the same share for normals.

## Use
- If A2 holds, rule M becomes the probe rule of v2.8. It applies to any CNN by taking the last three downsampling boundaries. Its cost (three latent runs per state) is reported against one fixed position.
- If A2 fails and a fixed position passes A2's per-cell bounds, the weight-share fixed rule is used and reported as set after SP2b. Rule M is then reported as not supported.
- M1 rows (L2 / L3 per-class gains of 41 localized QCBs) give a descriptive check of rule M between L2 and L3 in the own state. It is reported, not judged.
