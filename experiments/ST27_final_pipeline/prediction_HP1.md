# ST27 HP1: GPU sensitivity of the final method (v3.0) to the settings that were never varied — design models only

Written 2026-12-14 before any HP1 row exists. Robustness report only: no method, rule, parameter or evaluation verdict changes, whatever the result.

- **User (2026-12-14):** "일단 파라미터 관련부분은 너가 말한대로 하고". My proposal was a GPU sensitivity run on design models, registered now and run after the existing-detector measurements free the GPUs.
- **Known before this registration:**
  - FINAL 5.7 lists the settings.
  - Offline post-hoc sensitivity HP0 (hp0_tables.md) covered bank size, α and the 10 random classes.
  - U2 measured ε .20 vs .25 on the same design models.
  - Nothing else in this file's grid has been run with the final method.

## Models

- The 166 32x32 design models of E4/V29/U2: design QCBs 76, PlainCE normals 10 per cell (60), QAT/control 30.
- TinyImageNet is left out for cost (about 40 min per model and configuration).
- No final-evaluation model and no P5 bank model is used.

## Configurations (one factor at a time; everything else as the final method, final_v30.py)

| id | change |
|---|---|
| ref | none (ε .25; search 60 steps × 16 images; screen β .25, 30 × 64) |
| eps15 / eps35 | ε .15 / .35 (both depths and the pre-rank) |
| st30 / st120 | search steps 30 / 120 (both depths; step size r/30 unchanged) |
| im8 / im32 | search images per step 8 / 32 (both depths) |
| sb15 / sb35 | screen β .15 / .35 (changes the selected states) |

The same seeds per (model, state) are used in every configuration. `ref` is re-run inside HP1 so that GPU nondeterminism is shared.

## Measures (the U2 design measures)

- Per cell and depth, τ is the maximum M of the cell's 10 PlainCE normals.
- **D:** design QCBs with M above τ at either depth, out of 76.
- **Q:** QAT/control models above τ at either depth, out of 30.
- **Target:** the picked class equals the true target (registered rule of F4).

## Predictions

- **HP-P1 (robustness):** every configuration keeps D ≥ D(ref) − 4 and Q ≤ Q(ref) + 3.
- **HP-P2 (direction, budget):** Q(eps35) ≥ Q(ref) ≥ Q(eps15). A larger budget lets more natural shortcuts through (U2-P3 direction).
- **HP-P3 (effort):** D(st120) ≥ D(st30) and D(im32) ≥ D(im8).
- A configuration that misses HP-P1 is reported as a sensitivity, with the cells and models that moved.

## Use

- FINAL 5.7 reports the D / Q / target table as robustness evidence.
- The final method stays as it is, even if another configuration does better. That configuration was chosen after seeing design results, and the final cohort is not re-measured.

## Run (to be filled at launch)

- Script: hp1_run.py (a parameterized copy of final_v30.py: EPS, steps, images, screen β by environment). It will be committed with a smoke check before any row.
- Rows will go to runs/ST27_HP1_<date>.
- Launch only after the TinyImageNet baselines and the MM-BD pass leave GPU capacity. The user is told at launch.

## Addendum 2026-12-19T03:02Z: the final method (written before any HP1 row; sections above unchanged)

- **User (2026-12-19):** "실험 나머지 실험들도 전부 진행해줘". This is the approval to launch, and FINAL 0.5 lists HP1 among the remaining work. The sections above were registered for the earlier final method (v3.0: rule-M depth, M score). They hold with the changes below and nothing else.
- **Method under test:** the final method as frozen and measured in FE.
  - Positions: the input and every stage boundary except the deepest (ResNet18 d0, b1, b2, b3; VGG16-BN d0, b1–b4). Each position has its own 20-step pre-rank, C = top 5, A = C + 10 random, 60-step arms of 16 images, and the D5 score.
  - Model score: the raw-max over the positions.
  - PyTorch deterministic algorithms (strict), seeds per (model, state, position) as in FE.
  - Code: `hp1_run.py`, which uses dx1_depths' probe functions exactly as fe_run.py does.
- **Models:** the 166 32×32 design models, exactly the set above: QCB 76, PlainCE 60 (10 per cell), QAT 24 + control 6.
  - They are the U2 32×32 rows without NEW__P6-RQT-c100-quest8-s1, the one P6 model U2 added for its N-P3 check.
- **States:** each model's 5 states of its U2 row (the design selection, screen β .25, 30 × 64).
- **Configurations:** those above, with these specifics, plus three pairs for the settings FINAL 5.7 lists as untested.
  - eps15 / eps35: every position, the pre-rank and the arms.
  - st30 / st120: arm steps at every position (step r/30 unchanged); the pre-rank keeps 20 steps.
  - im8 / im32: images per step of the pre-rank and the arms. The method has one such setting (16).
  - sb15 / sb35: re-screen with screen β .15 / .35.
  - **sref (new):** re-screen with the reference screen (β .25, 30 steps), deterministic. It separates the effect of β or screen steps from the U2 screen's run-to-run noise (that screen ran before deterministic algorithms).
  - **pr10 / pr40 (new):** pre-rank steps 10 / 40 at every position.
  - **sc15 / sc60 (new):** re-screen with 15 / 60 screen steps.
  - **Reuse in the screen configurations:** a re-screened state that is also one of the model's 5 ref states reuses ref's probe result. This is exact: same model, state, positions, seeds and deterministic algorithms. Only new states are probed, and the reused states are listed per row.
- **Measures (the M of the sections above becomes the final method's score):**
  - Per cell, τ = the largest score of the cell's 10 PlainCE normals.
  - D = design QCBs with score > τ (of 76).
  - Q = QAT and control models above τ (of 30).
  - Target = the class at the raw-max position equals the true target.
  - Also reported: the mean cell AUROC (QCBs against the 10 normals), and for the screen configurations how many models keep the U2 states.
- **Predictions:** HP-P1, HP-P2 and HP-P3 as registered above. HP-P1 also applies to sref, pr10, pr40, sc15 and sc60. HP-P2 compares Q(eps35), Q(ref) and Q(eps15). HP-P3 compares D(st120) with D(st30) and D(im32) with D(im8).
- **Smoke tests (scratchpad, not used):**
  - ref on one CIFAR-10 ResNet18 design QCB, 2 steps, first state: 12 s.
  - sref on the same model: the deterministic re-screen took 416 s. Its states differ from the U2 states in one of five: the W top-1 is "INT4 tensor sym nofold max all" against U2's "… fl8". The U2 screen's run-to-run noise is therefore visible, which is why sref is the reference for the screen configurations.
- **Cost:**
  - A full configuration is about 14 GPU-hours: DX1's seconds at these positions (11.7 GPU-hours) + 19 % for deterministic algorithms. st120 and im32 cost about twice that; st30, im8 and pr10 cost less.
  - A screen configuration adds its screen, about 7 min per model or about 19 GPU-hours (sc15 half, sc60 double), and probes only the new states.
  - In total about 260 GPU-hours. One process keeps a GPU about 88 % busy, so the five GPUs give about 5 GPU-hours per hour.
  - So all of HP1 together with CI1 and SV1 takes about 2.5–3 days. The order below finishes the registered core first (ref, ε, β with sref) and the added effort pairs last.
- **Run order:** ref, eps15, eps35, sref, sb15, sb35, st30, im8, pr10, sc15, st120, im32, pr40, sc60.
  - Rows: runs/ST27_HP1_20261219/<cfg>/, claim mode.
  - GPUs: 3–7, shared with CI1 and SV1, at least 1,024 MiB free.
- **Stop rules:** a model with a run error is rerun once (logged). Nothing in this addendum changes after the first HP1 row.

## Note 2026-12-21T05:32:41Z (resources only; written after rows of other configurations exist, nothing above changes)

- **What happened:** at 05:20–05:24Z, after st120 finished (11 of 14 configurations complete with 166/166 rows each: ref, eps15, eps35, sref, sb15, sb35, st30, im8, pr10, sc15, st120), every worker that started im32 stopped on its first im32 model with CUDA OOM under the per-process cap .28 (3.01 GiB). 15 im32 claims, no im32 row. pr40 and sc60 had not started.
- **Cause, measured:** one full im32 model (H-C10-Ma-8__97ae1a5b92, scratchpad, not used) peaks at 3.19 GiB allocated, 3.67 GiB reserved (row peak_mib 3268). The other configurations peak at 2650 MiB on every model.
- **Action (stop rule: a model with a run error is rerun once):** the 15 claims without a row are released and listed in LOG. im32, pr40 and sc60 run with the same code, settings, seeds and claim mode, at cap .40 (4.30 GiB, as SV1's OOM re-measurement), two workers per GPU on GPUs 3–7 (2 × 4.30 GiB leaves ≥ 1,024 MiB free). A model that errors again is reported as is.
- **Correction 2026-12-21T05:33:28Z (same note):** one worker (hp1_g4f) was still running when the note was written. It finished one im32 model at 05:29:40Z under cap .28 (H-C10-QuANTI-8+4__896c591c48, peak 2649 MiB; the row stays) and stopped with OOM on its next model at 05:31:20Z. All 15 workers have exit lines by 05:31:21Z. So im32 has 1 row; the 15 claims released are the models without a row.

## Note 2026-12-21T06:54:26Z (resources only, second im32 stop; written after rows exist, nothing above changes)

- **What happened:** the 05:33Z resume (cap .40, two workers per GPU) finished im32 on all 61 CIFAR-10 models, including the 15 models released at 05:33Z (each now has a row). It then stopped with CUDA OOM on 10 ResNet18 models of CIFAR-100 (06:28–06:48Z; 8 at 06:28–06:33Z, then the last two workers each finished one CIFAR-100 model and stopped on the next). All 10 workers have exit lines; no HP1 process is left. pr40 and sc60 have not started.
- **Cause, measured** (full im32 runs at cap .95 on GPUs 3, 5, 6, scratchpad rows, not used): the im32 search batch is (classes per chunk, at most 16) × 32 images, so CIFAR-10 (10 classes) peaked at 3.19 GiB but the 16-class chunks of CIFAR-100 and GTSRB need more. ResNet18: 5.01 GiB allocated, 5.91 GiB reserved (CIFAR-100, B25-C100-R18-SGD-PlainCE__3ad0bc0bfd) and 5.01 / 5.67 GiB (GTSRB, B25-GTSRB-R18-SGD-PlainCE__20aa197727). VGG16-BN: 2.59 / 3.02 GiB (CIFAR-100, B25-C100-VGG-SGD-PlainCE__241576cf22). The peak depends on the model's five states: the two CIFAR-100 ResNet18 rows written under cap .40 peaked at 4136 MiB. The 05:32Z measurement used a CIFAR-10 model and missed this.
- **Action (stop rule: a model with a run error is rerun once):** the 10 models are first errors; none of them was among the 15 released at 05:33Z. Their claims, which have no row, are released (listed in LOG) and they run once more. Same code, settings, seeds and claim mode. Only the memory layout changes, from the measured peaks, keeping at least 1,024 MiB free per GPU:
  - im32, ResNet18 models: one worker alone on each of GPUs 3–6 at cap .70 (7.5 GiB);
  - im32, VGG16-BN models: two workers on GPU 7 at cap .36 (3.9 GiB each);
  - when a GPU's im32 work ends, two workers run pr40 and sc60 there at cap .40. Every other configuration peaked at 2650 MiB on all 166 models.
- A model that errors again is reported as is.
