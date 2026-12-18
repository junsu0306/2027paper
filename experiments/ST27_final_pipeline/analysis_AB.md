# ST27 AB analysis: ablations (b) and (c) of the final method

Written 2026-12-18T16:09Z from `ab_tables.md`. `ab_analyze.py`, `ab_run.py` and `prediction_AB.md` are unchanged since the registration commit 4a2644ee, which came before any AB row.

- **Rows:** runs/ST27_AB_20261218/{b,c}. Part b has 1,282/1,282 rows, part c 80/80, and there are 0 error lines.
- **Run:** 2026-12-18 01:43:25Z – 16:06:18Z on GPUs 3–7. Part b ended at 04:08Z. Every worker exited 0. `ab_analyze.py` ran at the end of the chain.
- **Scope:** nothing here changes the method, a parameter or an FE verdict (prediction_AB.md, opening lines).
- **Post-hoc numbers:** section 3's decomposition, the family counts of part c and the control overlap in section 2 come from a script that was not registered (`ab_posthoc.py`, same rows, same functions). They are labelled post-hoc.

## 1. Verdicts

| prediction | result | falsification criterion hit? |
|---|---|---|
| AB-b1: clean disagreement rate, 32×32 QCB detection ≤ .60 and mean cell AUROC ≤ .85; falsified at ≥ .936 | 117/285 (.411), mean AUROC .645. TinyImageNet (reported): 7/22, .611 | no (holds) |
| AB-b2: clean class contrast, same limits | 129/285 (.453), mean AUROC .678. TinyImageNet (reported): 7/22, .574 | no (holds) |
| Family expectation in the basis of AB-b1 (not a criterion): a signal for Ma, Tian-8 and Qu-ANTI 8 | b1 by family: Tian 51/65, Qu-ANTI 36/49, **Ma 6/82**, QuEST 10/66, other 14/23 | the Ma part does not hold |
| AB-c0: U500 gains equal the FE gains | largest difference 0.0 over 1,600 (model, state, position) arms | no (holds) |
| AB-c1: AUROC(U64) − AUROC(PI64) ≥ .10 in each cell, and U64 alarms ≥ PI64 alarms | CIFAR-10 ResNet18: .993 vs .714 (+.279), alarms 19 vs 11. TinyImageNet: .953 vs .147 (+.805), alarms 15 vs 2 | no (holds) |
| AB-c2: AUROC(NF500) ≤ AUROC(U500), and NF500 alarms ≤ U500 alarms, in each cell | CIFAR-10 ResNet18: .855 vs 1.000, alarms 15 vs 20. TinyImageNet: .885 vs .983, alarms 11 vs 18 | no (holds) |

## 2. Part b: no search (all 1,282 FE models)

Pooled over the six 32×32 cells. The p value is against each cell's 100 PlainCE bank normals, with an alarm at p ≤ .05. "Ours" is the FE row (decision form).

| group | ours | b1 clean disagreement | b2 clean class contrast |
|---|---|---|---|
| bank (LOO) | 5/100 in every cell | 4–5/100 | 5/100 |
| QCB | 281/285 | 117/285 | 129/285 (target 74) |
| QAT normals | 4/126 | 4/126 | 6/126 |
| no-poison controls | 11/24 | 12/24 | 11/24 |
| held-out PlainCE | 8/87 | 3/87 | 7/87 (GTSRB ResNet18 6/14) |
| adaptive (APG) | 15/19 | 14/19 | 12/19 |
| non-patch | 19/19 | 12/19 | 12/19 |
| TinyImageNet QCB | 21/22 | 7/22 | 7/22 |

**Reading**

- **Without a search, the deployment disagrees with F on clean inputs for about 40 % of the QCBs.** These are mostly Tian (51/65) and Qu-ANTI (36/49). Ma (6/82) and QuEST (10/66) keep the deployed model's clean behaviour close to F's, and only the search finds them. Together these two families are 148 of the 285 QCBs.
- **The class contrast alone adds little without the search:** 129 against 117 alarms, at a similar AUROC.
- **Ma did not behave as expected.** The input-free statistics of FINAL 2.6 carried a signal for Ma, but clean disagreement in the FE states does not. This line was not a falsification criterion and is reported as not holding for Ma.
- **Controls (post-hoc).** Clean scores alarm on the no-poison controls about as often as ours does (b1 12/24, ours 11/24). 8 of our 11 control alarms are also b1 alarms.
  - This fits the reading of FINAL 6.5 and 10.4: the attack recipe itself, trained without a trigger, leaves an S − F difference.
  - It is a post-hoc overlap, not a test.

## 3. Part c: universality and the F term (registered subset)

The subset has two cells, CIFAR-10 ResNet18 and TinyImageNet ResNet18, each with 20 QCBs (stratified by family) and 20 bank normals. The p value is against the 20 bank normals of the same variant; the smallest possible p is .048.

**Decomposition (post-hoc).** For each model, take the raw-max position. The table gives the median over models of three numbers on the scoring images:
- the score;
- the gain at the chosen class k*;
- the median gain over the other classes of A.

| cell | variant | QCB score / gain k* / other | bank score / gain k* / other |
|---|---|---|---|
| CIFAR-10 ResNet18 | PI64 (per-input) | .130 / 1.000 / .870 | .032 / .983 / .948 |
| CIFAR-10 ResNet18 | U64 (universal, 64 images) | .837 / .897 / .060 | .282 / .474 / .246 |
| CIFAR-10 ResNet18 | U500 (= FE) | .835 / .876 / .062 | .238 / .517 / .282 |
| CIFAR-10 ResNet18 | NF500 (no F term) | .298 / .636 / .001 | .018 / .015 / −.003 |
| TinyImageNet ResNet18 | PI64 | .000 / 1.000 / .996 | .066 / .820 / .749 |
| TinyImageNet ResNet18 | U64 | .660 / .672 / .020 | .180 / .344 / .142 |
| TinyImageNet ResNet18 | U500 (= FE) | .716 / .721 / .025 | .176 / .367 / .162 |
| TinyImageNet ResNet18 | NF500 | .223 / .262 / .028 | .062 / .090 / .021 |

**Universality (AB-c1)**

- **A per-input search reaches nearly every class on nearly every image, in normals as well.**
  - At the chosen class, bank normals reach .984 (CIFAR-10) and .805 (TinyImageNet) of the scoring images.
  - This is the in-house counterpart of DIVA's 92–97 %, measured with our budget.
- **In QCBs it saturates even further,** to .87 and .996 for the other classes. The class contrast therefore collapses.
- **At 64×64 the result inverts.** The QCBs' per-input contrast falls below the normals' (median .000 against .066), so the AUROC is .147.
- **A universal δ reaches the chosen class only where a shared shortcut exists.** In QCBs the other classes stay at about .06 or less while k* reaches .88 or .72. In normals, k* reaches only .47 or .34.
- **So universality is what makes this a backdoor signal.** For every model, quantized or not, some differential input exists. Universality turns that fact into a signal for one class.
- **By family (post-hoc), PI64 against U500 alarms:**
  - CIFAR-10: Tian 0/4 vs 4/4, Ma 2/5 vs 5/5, QuEST 5/6 vs 6/6, Qu-ANTI 3/3 vs 3/3.
  - TinyImageNet: Ma 0/11 vs 11/11, Tian 0/2 vs 2/2, QuEST 2/7 vs 5/7.

**The F term (AB-c2)**

- **Bank normals.** Without the F term in the loss, the gain of bank normals drops to about 0 (.015 and .090 at k*). A universal δ that is free to move F finds ordinary adversarial directions, and the gain does not count those, since it still requires F(x + δ) = y.
- **QCBs lose too,** for the same reason: gains at k* drop from .876 to .636 and from .721 to .262.
- **The QCBs lost are mostly QuEST** (CIFAR-10 NF500 2/6 against U500 6/6; TinyImageNet 2/7 against 5/7), plus Ma at TinyImageNet (7/11 against 11/11).
- **Relation to ST22.** ST22 removed the F condition from the gain (the score saturates). This ablation keeps the condition in the gain and removes the F term from the search loss. Both are needed: the condition keeps normals quiet, and the loss term finds the QCBs' direction.

**Image count**

- With 64 scoring images instead of 500, the universal search loses a little: AUROC .993 against 1.000, and .953 against .983.
- AB-c1 compares PI64 and U64, so the comparison uses equal counts.

## 4. What this supports, and its limits

**Support for N3 (FINAL 3.3, 3.4).** Each part of N3 carries detection:
- **the search:** without it, at most .45 of the 32×32 QCBs;
- **universality:** per-input alarms 11 and 2, against 19 and 15 with U64;
- **the F term:** NF500 alarms 15 and 11, against 20 and 18 with U500.

Until now, the claim "공통성은 보강 필요" rested only on DIVA's external figure. It now has an in-house measurement under the same budget and states.

**Limits**
- Part c covers 2 cells, both ResNet18, with 20 + 20 models each. Its bank has 20 models, so its alarm counts are coarse (smallest p .048).
- The per-input search ran on 64 images, with the same per-δ budget and 60 steps as the universal search. A stronger per-input attack, for example with DIVA's budget, was not tested.
- Part b uses the FE states. A disagreement score with its own state choice was not tested.

## 5. Files

- `ab_tables.md` (registered tables and verdicts);
- `prediction_AB.md`;
- `ab_subset.json`;
- code: `ab_subset.py`, `ab_run.py`, `ab_analyze.py`;
- rows: runs/ST27_AB_20261218.
