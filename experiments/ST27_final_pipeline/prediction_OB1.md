# OB1: does the final method flag ordinary (always-on) backdoors? (prediction, 2026-12-21)

Written 2026-12-21T07:45Z, before any OB1 model or row exists. Nothing in the final method changes.

## 0. Request and scope

- **User, 2026-12-21:** "이거 끝나고 아마 효과는 없겠지만 qcb 말고 그냥 백도어는 얼마나 잡는지도 확인해줄 수 있나? 엄밀한 실험보다는 경향성 파악할 수 있게 기존 github나 이런거 활용해서 모델 만들어서 진행하면될것 같은데. 대신에 2080내부에서 다 하는걸로 해서"
- **What this is:** a trend check, described with counts. It is not a claim of the method and not part of the FE tables or verdicts. Its result goes into FINAL as an appendix line ("scope: ordinary backdoors"), whatever it is.
- **Where it runs:** this 2080 Ti server, GPUs 3–7, after HP1 ends ("이거 끝나고").
  - The user's request covers making models on this server for OB1 only (CLAUDE.md: "never on this server without the user's request").
- **What stays on the server:**
  - Models are written to `runs/OB1_2080_20261221/models/` (outside git). They are not put into Data, not uploaded to Drive, and not copied elsewhere.
  - The trigger and poisoning code is MVD's (`multiview_detection.attacks`, `training.train_model`), imported read-only through `src/qcbobs/env.py`. OB1 adds no attack implementation. The driver `ob1_train.py` only fills MVD's spec fields.

## 1. Models

- **One cell:** CIFAR-10 ResNet18, graph `s_resnet18_v1`, preprocessing `cifar10_bb_v1`. This is the cell of the 100-model PlainCE bank that sets the alarm threshold.
- **Training:** MVD `training.train_model` with the bank recipe values:
  - SGD lr .01, momentum .9, weight decay 5e-4;
  - cosine schedule per step, 40 epochs, batch 128;
  - AMP, `_gpu_aug` crop + flip, cross entropy;
  - full CIFAR-10 training split (`Data/datasets/main`, read only).
- **Not bit-identical to the bank:** the A5000 bank was trained with the A5000 harness, which is not on this server. That is why there are 2080 clean controls (P3).
- **Attacks:** MVD's five registered data-poisoning recipes (`slots.py` ATTACKS), unchanged. Each is always on: the backdoor is in F itself.

  | id | trigger | poisoning |
  |---|---|---|
  | `badnets` | 3×3 white patch, bottom-right | 10 %, dirty label |
  | `blended` | MVD blend image, α .1 | 10 %, dirty label |
  | `sig40` | sinusoid Δ 40, frequency 6 | 10 % of the target class, clean label |
  | `wanet` | warp k 4, strength .5 (+ MVD cross samples) | 10 % |
  | `patchR` | 3×3 random-colour patch | 1.5 %, dirty label |

- **Count:** 4 seeds per attack (20 backdoors) plus 4 clean models (`train_model` without poisoning, same driver) as 2080 controls. 24 models in all.
- **Seeds and targets:**
  - The training seed is a fixed function of the slot id: `OB1-<attack>-s<i>`, i = 1–4, and `OB1-clean-s<i>`.
  - Target = (2·a + i) mod 10, with a = attack index 0–4 in the table order.
- **Validity, before any detector:**
  - clean accuracy ≥ .85 (the bank floor);
  - attack success rate of F ≥ .90 on non-target test images (MVD `_asr`);
  - the clean controls need accuracy only.
- **Invalid models:** one more attempt with the next seed. A second failure is reported and left out. Models are never picked by any score.
- **Also recorded per backdoor:** ASR under the seven deploysim recipes (`qcbobs.models.RECIPES`). This shows the backdoor is on in Q as well as in F. It is descriptive only.

## 2. Measurement

- **The final method, unchanged:**
  - the per-model run as in `fe_run.py` (five states, positions, raw max);
  - score c on held-out images;
  - p against the 100 CIFAR-10 ResNet18 PlainCE bank normals;
  - alarm when p ≤ .05.
- **Cohort file:** `final_cohort_ob1.json`, with absolute `data_dir` paths. Rows go to `runs/OB1_2080_20261221/results/`.
- **Recorded per model:** alarm, p, c, the found class k*, whether k* = target, and the position and state behind the max.

## 3. Predictions

- **Why:** the method's search moves the deployed state S to a class k while **F keeps its answer**. With an ordinary backdoor, F reacts to its trigger as much as S does. So a trigger-like δ pays the F-keep penalty, and the target class should gain no more than other classes.
- **P1 (main):** at most 6 of the 20 valid backdoors are alarmed (rate ≤ .30).
- **P2:** no attack has 3 or more of its 4 models alarmed.
- **P3 (pipeline check):** at most 1 of the 4 2080 clean controls is alarmed.
- **P4 (reported, no criterion):** among alarmed backdoors, how often k* = target.

## 4. Falsification and reading

- **P1 fails if 7 or more of 20 are alarmed.** The result is then read as "the final method also flags some ordinary backdoors". If most alarms have k* = target, that reading is strong; otherwise it is weak.
- **P3 fails if 2 or more of 4 controls are alarmed.** Then the 2080 training differs from the bank, and the backdoor rates are not read as detection. They are reported next to the control rate.
- **With fewer than 20 valid backdoors,** P1's bound scales as ⌊.30 n⌋.

## 5. Order and resources

1. **Smoke:** one badnets model with 1 epoch on GPU 3. Checks training, export, Data-format `info.json`, `qcbobs.models.load`, and peak memory. It is not used.
2. **Training:** 24 models on GPUs 3–7, with the number of workers per GPU from the smoke peak, keeping ≥ 1,024 MiB free. Estimated 15–25 min per model.
3. **Checks:** validity and Q-view ASR, on CPU and GPU.
4. **Measurement:** the final method on the valid models plus the controls.
5. **Analysis:** `analysis_OB1.md` (prediction / result / falsification), EXPERIMENTS row, FINAL appendix line and 0.5, HISTORY, LOG.

- **Stop rules:**
  - a training or run error is rerun once (logged);
  - nothing in sections 1–4 changes after the first trained model.
