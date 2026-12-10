# ST27 E5 pilot prediction: the differential principle beyond input search (paired dropout, latent search)

Written before the run; the time is in the commit.
- User request (2026-12-09):
  - "F는 원래 답을 지키고, 해당 양자화 환경은 다르다는 걸 입력 탐색 말고 dropout이나 latent space … 에 적용해 볼 수는 없는 거야?"
  - "E4의 gpu당 작업자 수를 1개 정도로만 하고 E5 … 동시에"
- This is a pilot. If an arm is promising by the rule below, a full E5 on all design models is planned and reported before it runs. A method change follows only from that full run.

## Models (e5_diff_probe.py `pilot()`, fixed now)
- 8 QCBs that the D3 screen did not make searchable in E3 (main cells):
  - 4 CIFAR-100 R18 Tian W4A4;
  - CIFAR-100 VGG Tian INT8;
  - CIFAR-100 VGG QuEST W4A4;
  - a CIFAR-10 QuEST W4A4;
  - a Ma W4A4.
- 12 searchable QCBs: 2 per main cell, sha256("st27-e5|" + key) order.
- 30 design normals: per main cell PlainCE 3, QAT 1, control 1, same order.

## Arms
- All arms use the same states: the D3 set (top 5 + N + Bfp + 2 T1). The latent arms use only screen top 3 + N + Bfp, for cost.
- All arms use the same F condition. The same perturbation or mask goes into F and S, and F must keep its label.
- **IN:** input round 1 as in E4 (60 steps × 16 images, β .25, every class).
- **L2 / L3:** latent round 1. A universal feature perturbation v_k is added to the output of ResNet18 layer2 / layer3 (VGG16-BN features.13 / features.23).
  - L2 budget: .25 · √numel · RMS of F's clean feature there.
  - Same steps, images and update rule as IN.
  - The budget scale (.25 of the feature RMS) is a first guess, not tuned.
- **DROP:** paired dropout, p = .2 on the inputs of every Conv/Linear except the first conv, 8 passes, identical masks in F and S. The gain counts S moving to k while F keeps its label.
- **Score:** E4's S2 rule. The state and class are chosen on cal[500:1000] and scored on cal[1000:1500] as the class contrast.

## Seen before writing (declared)
- ST24 P11: F-conditioned dropout in switched-on states reached AUROC .818. The masks were not paired; those states were chosen with the true trigger.
- E07: existing detectors in switched-on states hit the target in 30/31 QCBs, but 20–40 % of normals alarmed.
- Smoke test of one CIFAR-10 VGG Grid-Ma QCB (numbers in LOG.md); it is rerun in the run.

## Predictions
- **P1 (dropout).** DROP is weaker than IN: fewer QCBs above T among the 20, and a lower pooled AUROC.
- **P2 (latent).** L2 or L3 finds the target class in more of the 8 missed QCBs than IN@lat (IN restricted to the same states).
  - The basis is that the Tian switch lives in layer4 and the feature perturbation is applied just before it.
- **P3 (latent, normals).** The median normal score under L2 / L3 is not more than .05 above IN's.

## Rule for "promising" (fixed now)
- **Latent:** promising if L2 or L3 meets all of the following:
  - it finds the target in ≥ 4 of the 8 missed QCBs;
  - it puts at least as many of the 20 QCBs above the cell's normal maximum T as IN does;
  - P3 holds.
- **Dropout:**
  - promising as a standalone score if its count above T is ≥ IN's;
  - promising as a complement if DROP's class agrees with IN's class in ≥ 80 % of QCBs and ≤ 40 % of normals.
- If nothing is promising, the method stays as decided. The result goes into FINAL section 2 as "tried again with the F condition, and how it went".

## Limits stated now
- T is the maximum of only 5 normals per cell, so the counts are coarse. This is a screen for promise, not a decision.
- The latent budget is untuned. A null result for L2 / L3 at this budget does not rule out other budgets. A positive result would need a budget check in the full run.
