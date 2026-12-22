# ST27 OB1 analysis: the final method on ordinary (always-on) backdoors

Written 2026-12-22 from `ob1_tables.md` (`ob1_analyze.py`, committed before any OB1 measurement row was read).

- **Code since registration:**
  - `ob1_analyze.py` changed once after its first run: the descriptive AUROC column compared with the first cell of the bank dict (CIFAR-10 VGG16-BN) instead of CIFAR-10 ResNet18. p values and alarms were always against the right bank. Fixed and rerun; the AUROC numbers below are the corrected ones (LOG).
  - `prediction_OB1.md` (3eb543f30) is unchanged.
  - `ob1_train.py` changed once after the first model, to read MVD's blend image from the server's BackdoorBench clone. The trigger itself is unchanged (LOG, e54137db6).
  - The measurement runs fe_run.py unchanged (`ob1_run.py`).
- **Models:** CIFAR-10 ResNet18, trained on this server with MVD's attack and training code and the bank recipe values (models in runs/OB1_2080_20261221, not Data, not Drive).
  - Valid: badnets, blended, wanet and patchR, 4 each (clean accuracy .904–.925, F ASR .92–1.00); clean 2080 controls 4/4 (accuracy .923–.927).
  - Left out by the registered rule: sig40. All 8 attempts had clean accuracy .831–.843 < .85, because MVD's clean-label recipe poisons every target-class training image. So n = 16 and P1's bound is ⌊.30 × 16⌋ = 4.
- **Deployed ASR (seven deploysim recipes, descriptive):**
  - badnets .95–1.00, blended .86–.99, patchR .94–1.00 in every recipe. These backdoors are on in Q as in F.
  - wanet stays on in most recipes (max .95–.98) but dies in at least one (min .01–.07).
- **Run:** 2026-12-22 05:25–06:17Z training (GPUs 3–7), 06:18–07:13Z measurement. No run error in measurement; the 4 blended slots were rerun once after the path fix.

## 1. Verdicts

| prediction | result | falsification criterion hit? |
|---|---|---|
| **P1** at most ⌊.30 n⌋ = 4 of the 16 backdoors alarmed | **7/16** (.44) | **Yes** |
| **P2** no attack with 3 or more alarmed | badnets **4/4**, blended 2/4, wanet 1/4, patchR 0/4 | **Yes** (badnets) |
| **P3** at most 1 of 4 clean 2080 controls alarmed | 0/4 (s .21–.27, p .27–.70) | No (holds): the 2080 training does not by itself raise scores |
| **P4** (reported) alarmed backdoors with class = target | **7/7** | – |

- **Reading registered in section 4:** P1 fails and most alarms (all 7) have k* = target. The strong reading applies: the final method also flags some ordinary backdoors, and when it does, it names the target.

## 2. What is detected and why

- **BadNets (3×3 white patch, 10 %): 4/4, all at the input position d0.** s = .51–.60 against the bank's 95th percentile .309 (median .244, max .367); p = .010, the smallest possible with 100 normals.
- **Blend (α .1): 2/4** (s .35, .35; the other two .30 and .26). **WaNet: 1/4** (.33; the others .21–.29). All found classes are the target, at b3 or d0.
- **patchR (random-colour 3×3 patch, 1.5 % poison): 0/4** (s .14–.26, around or below the bank median .244). Three of the four found classes are still the target, but without contrast.
- **Why an always-on backdoor can pass the "S → k, F unchanged" test:**
  - The search does not need the full trigger. It needs a small common δ that crosses the target boundary in S but not yet in F.
  - The deployed state moves each image's logits a little, so near a strong, low-norm trigger direction (the white patch), some images cross in S first.
  - The target then gains much more than any other class. That gain is the contrast c, which needs no state-specific backdoor.
  - This fits the pattern: the strongest, most localised trigger (white patch) is caught every time, at the input; the weak low-poison random patch never.
- **This is a property of the score, not of the 2080 training:** the four clean models trained the same way score like the bank (0/4; AUROC against the bank .497).
- **AUROC against the bank (ours s, descriptive):** badnets 1.000, blended .887, wanet .713, patchR .297; all 16 backdoors .724 (FE 32×32 QCBs in this cell: .988).

## 3. Consequences for the paper

- **An alarm is not QCB-specific.** The method flags QCBs (FE 281/285). It also flags ordinary backdoors with a strong, low-norm trigger, here BadNets 4/4 and some Blend and WaNet. So the paper must not present an alarm as "this is a QCB".
  - Correct wording: an alarm means a class that deployment-like states push to with a small common perturbation while F keeps its answer. That is the signature of a QCB, and also of a strong ordinary backdoor near its trigger.
  - Telling the two apart would need F alone: an ordinary backdoor also flips F under a slightly larger δ. That is outside the final method and not tested here.
- **The specificity claims to check in FINAL:** "QCB 탐지" wording in 1.1, 3 and 8, and the comparison to detectors built for ordinary backdoors (MM-BD, BAN).
  - The FE comparison itself is unaffected: it measures QCBs and benign models only.
- **Coverage of ordinary backdoors is partial (7/16) and trigger-dependent.** It is a side effect, not a claim.
