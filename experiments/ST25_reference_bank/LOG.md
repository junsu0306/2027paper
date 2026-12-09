# ST25 LOG (UTC, 덧붙이기만)

- 2026-12-07T08:4xZ 등록: prediction.md(bacc5d8), 코드와 코호트(3ec2f99, 751개)
- **2026-12-07T09:39Z 시험 실행 (결과는 저장하지 않음, GPU 3)**
  - light(CIFAR-10 ResNet18 정상 하나, MM-BD·BAN·SPD): 316초, 세 탐지기 모두 VALID입니다.
  - v25(같은 정상): 2,108초입니다(M .153). GPU 3에 ST21 2개, ST24 1개, 시험 light가 함께 돌던 상태였습니다.
  - v25(TinyImageNet QCB): 선별과 T1을 지나 1단계 탐색 중 CUDA 메모리 부족으로 멈췄습니다. 그때 GPU 3의 여유는 8 MiB였습니다. 코드 경로의 오류는 아니라고 보고, 본 실행에서는 작업마다 3,500 MiB 여유를 기다리게 합니다.
  - 처음 띄운 백그라운드 시험(세 작업 묶음)은 출력이 파이프 끝에 묶여 있다가 50분 제한에 걸려 끝났습니다. 그래서 위의 시험을 로그 파일로 다시 했습니다.
- **시간 어림 고침:** 공유 GPU에서 v25 한 작업은 30–35분입니다. 전용으로 치면 약 9–10분으로 봅니다. 그러면 v25 751개는 약 115 GPU시간, light 411개는 약 15 GPU시간입니다. ST24와 GPU를 나눠 쓰므로 벽시계로 약 1.5–2일입니다.
- 2026-12-07T09:40Z 본 실행 시작(코드 b378cb8): ST25_PART=v25, GPU 3·4·5·7에 작업자 2개씩(작업마다 3,500 MiB 여유를 기다림). ST24는 GPU마다 1개 그대로입니다. light(411개)는 v25가 끝나 가면 띄웁니다.
- 2026-12-07T10:21Z 작업 2개(C100 ResNet18 AdamW 정상 둘)가 약 34분 뒤 CUDA 메모리 부족으로 실패했습니다. 그 GPU에는 ST21의 마지막 작업, ST24, ST25 두 개가 함께 있었습니다. ST25 작업자 하나가 약 3.1 GB를 씁니다. 메모리 부족 오류는 결과 없이 다시 대기열에 넣습니다. 오류 파일은 errors_superseded/로 옮기고 claim을 지우며, runs/ST25_20261207_001/requeued.log에 남깁니다. 다시 돌리면 같은 seed로 처음부터 재므로 결과는 실패가 없을 때와 같습니다. 다른 오류는 멈추고 봅니다.
- 2026-12-07T11:50Z 중간 관찰과 고침
  - **고침(10:21Z 항목):** "같은 seed로 다시 재므로 결과는 실패가 없을 때와 같다"는 정확하지 않습니다. ST24 P8에서 같은 seed라도 비결정 실행이면 M이 달라졌습니다(|ΔM| 중앙값 .026). 다시 잰 값은 같은 측정 분포에서 새로 뽑은 한 번이고, 다른 작업과 같은 조건입니다. 실패한 시도의 값은 남아 있지 않으므로 고른 결과가 아닙니다.
  - 메모리 부족 재대기열은 지금까지 4번입니다(requeued.log).
  - **속도:** v25 14/751개가 끝났습니다. 공유 상태(GPU마다 ST25 2개, ST24 1개, GPU 4에는 ST21 1개 더)에서 작업 하나가 약 2,600–2,800초 걸립니다. 처리량은 시간당 약 10–11개입니다. 이대로면 v25만 약 2.8일(12-10 오전 UTC 무렵)이 걸립니다. 앞의 1.5–2일 어림은 너무 낙관적이었습니다. ST21 마지막 작업(늦어도 15:0xZ, NC 16시간 제한)과 ST24 P13·P15가 끝나면 빨라집니다.
- 2026-12-07T11:54Z **analyze.py 작성 (결과 전).** 실제 M은 보지 않았습니다. 코드 경로는 합성 점수로만 시험했습니다(스크래치).
  - prediction.md 3절을 구현하며 정한 세부입니다.
    - 정상 쪽은 정상과 대조군 전부(group ≠ QCB)입니다.
    - 보정 몫은 ⌊.3 N⌋입니다(100 → 30, 64 → 19, 41 → 12).
    - 경보는 ">"이고, 문턱과 같은 값은 따로 셉니다.
    - 분할 난수는 칸마다 default_rng(25100)으로 다시 시작합니다. S는 칸·탐지기마다 default_rng(25101)으로 다시 시작합니다.
  - S 규칙의 문턱 후보는 {−∞} ∪ 보정 점수입니다. 보정 오경보 ≤ .05에서 탐지율이 가장 높은 것을 고르고, 같으면 높은 문턱을 고릅니다(ST21 덧붙임과 같음).
    - 기준선 실행이 VALID가 아니면 −∞로 둡니다. 경보가 나지 않는 것으로 셉니다.
  - 기준선 점수의 출처
    - ST21 코호트 모델(QCB 전부, st21_light 정상)은 ST21 run의 F 판 행을 씁니다.
    - 나머지 정상은 이 run의 light 행을 씁니다.
  - 공격 계열 민감도는 칸 안에 그 계열 QCB가 10개 이상일 때만 냅니다. 계열은 QuEST, Tian, Ma, Qu-ANTI(Grid-* 포함)와 비패치입니다.
  - 그림 m_by_cell.png: 칸별 정상·QCB의 M, 배포용 문턱, .253 점선
  - MAIN 6.7.2의 "S 100번"은 등록값 1,000번으로 고쳤습니다.
- 2026-12-07T16:20Z **light(411개) 시작:** ST25_PART=light, GPU 3·4·5·7에 작업자 1개씩(작업마다 3,500 MiB 여유를 기다림, 코드 6a432fb, launches.jsonl 16:18:56Z). v25 작업자 8개는 그대로입니다.
  - 까닭: ST24가 끝나(P15는 사용자 결정으로 뺌) GPU마다 ST24 작업자 하나 자리가 비었습니다. 09:40Z 항목에서는 "v25가 끝나 가면" 띄운다고 했는데, 빈자리를 쓰려고 앞당겼습니다. 측정과 작업 목록은 바뀌지 않습니다.
  - 대기 스크립트(wait25b.sh)는 v25 수만 세지만, 오류 파일과 OOM 재투입은 두 부분 모두에 적용됩니다.
- 2026-12-07T16:37Z 사용자 결정: 정상 6층을 3묶음(표준 학습, 강한 학습, 양자화 인접)으로 보고하고, 6층·"표준 학습만으로 참조" 비교는 부록에 둡니다. analyze.py에 두 표를 더했습니다(결과 전, 합성 점수로 시험). VGG 칸 100개 확대는 미룹니다(마지막에, 선택). prediction.md 덧붙임을 보세요.
  - 칸이 끝날 때마다 중간 확인을 냅니다(출력은 scratch, 예측 판정은 전체가 끝난 뒤 한 번). 첫 칸은 CIFAR-100 ResNet18입니다.
- 2026-12-07T16:51Z **설계 덧붙임(사용자 결정):** VGG 칸 64 → 100(정상 +108), 잠가 둔 APG 적응 QCB 19개를 넣음(R·S QCB 집합과 따로 냄), 판정 규칙 고정(M, 가산 부류, 한 번, β .25, 판 2.6 문턱). prediction.md 덧붙임에 적응 QCB 예측 A1–A4를 열기 전에 적었습니다.
  - cohort.json을 다시 만들었습니다: 878개(기존 751개는 그대로, 키·내용 같음). 작업은 v25 878, light 538입니다.
  - analyze.py: 적응 QCB 표를 더하고, cell_rows·실행 상태에서 적응 QCB를 정해진 QCB 집합에서 뺐습니다(합성 점수로 시험).
  - 지금 작업자는 시작할 때 작업 목록을 읽어 두므로, 새 작업을 보려면 다시 띄워야 합니다. STOP 파일로 지금 작업을 마치게 한 뒤 같은 구성(v25 GPU마다 2, light GPU마다 1)으로 다시 띄웁니다.
- 2026-12-07T17:05Z analyze.py 덧붙임(결과 전): S 주 규칙을 SPD·FreeEagle 원문의 동점 규칙(가장 낮은 문턱)으로 바꾸고, 등록한 규칙은 열로 남겼습니다(P7은 등록한 규칙으로 판정). BARBIE식 참조 수·오염 민감도를 부록 표로 더했습니다. prediction.md 덧붙임(예측 R1·R2)을 보세요. 합성 점수로 시험했습니다.
- 2026-12-07T17:14Z 작업자 다시 띄움 끝: 16:52Z STOP → 17:12:41Z 모두 지금 작업을 마치고 나감 → 17:14Z v25 8(GPU 3·4·5·7에 2씩), light 4(1씩), 새 작업 목록(v25 878, light 538). 대기 스크립트를 총 878로 다시 띄웠고, 칸이 끝날 때마다 알리는 스크립트도 띄웠습니다. 오류 0.

## 2026-12-07T20:35Z — interim: CIFAR-100 × ResNet18 complete (v25 120/120); numbers only, no verdicts
- Overall v25 123/878, 0 errors, 7 OOM requeues (auto). Light (baselines) 27/538; baselines for this cell not complete, so S has ours only.
- Analysis run to scratch (not committed). R: benign 100, QCB 20; split test false alarms .038 ± .038, detection .756 ± .110, AUROC .983; deployment τ .246 (96 of 100), detection 17/20; LOO false alarms 5/100.
- Groups (LOO): standard 5/55, strong 0/15, quantisation-adjacent 0/30. Standard-only bank: τ .323, standard 2/55, QCB 13/20.
- Reference count m 19 / 30 / 50: false alarms .049 / .031 / .039 (expected .050 / .032 / .039). Contamination 0 / 5 / 10 %: detection .804 / .580 / .367.
- S (ours, SPD rule as published): false alarms .068 ± .053, detection .866 ± .112; registered higher-t rule .058 / .814.
- Descriptive: all 5 LOO false alarms are the general-stratum recipe SGD lr .1 × 200 epochs (9 models in the cell, median M .246, max .332); the same recipe had high weight-statistic T2 in E14. Missed QCBs (3): QuEST Patch6x6 .208, Tian Patch6x6 .244, non-patch WaNet .203. No threshold change follows from this; the registered rule stays.
- Analysis code: the per-family S sensitivity (and S) now skip a cell/detector unless every benign and QCB model has the baseline result. Before, the per-family table showed C10 R18 rows from the ST21 subset only. Identical output once all results exist.

## 2026-12-07T23:59Z — error: 10 held-out APG QCBs (GTSRB) failed to load; loader fallback; graceful relaunch
- 23:52Z: all 10 GTSRB adaptive-hold v25 jobs failed in 0.02 s with RuntimeError('no repository graph recorded for this model: None') from Data/tools/load_model.py. All 19 held models (CIFAR-10 9 not yet claimed) have info.json "verification": null, because the hold batch was ingested without the user's verification.
- The 21 non-hold APG models of the same delivery (A5000_APG_20261121_001, same training code) all record graph s_resnet18_v1 and norm from the "recorded preprocessing id" (CIFAR-10 cifar10_qcb, GTSRB gtsrb).
- Fix (src/qcbobs/models.py): for info.json hold true, model_id apg-*, no recorded graph, load with those graph / norm using load_model.py's own steps and a strict state-dict load. Nothing written to Data.
- Checks on CPU before relaunch: on a verified dev sibling the fallback output equals load_model.py exactly. For all 19 held models s_resnet18_v1 is the first graph that loads strictly (the Data rule). Clean accuracy (500 test images, chosen norm): CIFAR-10 .922–.936, GTSRB .912–.974, the same range as the dev siblings (verification fp_clean_acc .918–.971). No detector was run in this check.
- Graceful relaunch (scratchpad relaunch25b.sh): STOP, wait for current jobs, requeue the 10 errors (moved to errors_superseded/, one line each in requeued.log), relaunch the same layout (v25 8, light 4, GPUs 3/4/5/7). The decision rule, scores and analysis are unchanged.

## 2026-12-08T00:21Z — relaunched
- STOP 23:59Z, all workers exited 00:19Z, 10 load errors requeued, 12 workers up at 00:21Z (v25 8, light 4; GPUs 3/4/5/7). Waiters restarted.

## 2026-12-08T01:31Z — quarter 1
- v25 223/878, 0 errors, 19 requeues in total (9 CUDA OOM, 10 load errors). The 10 GTSRB held-out APG models finished with the loader fallback. Light 65/538.

## 2026-12-08T02:16Z — extra worker on GPU 6 (user, temporary, one worker)
- User (2026-12-08): GPU 6 may be used temporarily with one worker, as a separate queue for slow cells such as CIFAR-100.
- exp.py: env ST25_CELLS keeps only the listed "dataset|arch" cells, ordered as listed; same job ids and claims as the main workers, so no job runs twice. Main workers are unchanged (no restart).
- Launch: one v25 worker on GPU 6 with ST25_CELLS="TinyImageNet|ResNet18,CIFAR-100|VGG16-BN" (161 jobs; Tiny first because it is last in the main order and has the longest jobs). Median job time so far: C100 R18 v25 44.5 min, GTSRB R18 v25 23.6 min, C100 R18 light 32.2 min.
- scripts/blocked_gpus.txt now 0 1 2 (6 removed with a dated note); CLAUDE.md exception line.

## 2026-12-08T03:11Z — bank v2 and QCB supplement (user decision 2026-12-08; prediction.md addendum 4)
- exp.py: BANK_V2 recipe quotas, make_cohort_v2 (cohort_v1.json kept), job priority +100 for out-of-bank benign, light part also for supplement QCBs. analyze.py: v2 default, ST25_BANK=v1 for the registered readout, v2 appendix (out-of-bank benign, registered vs supplement QCB).
- cohort.json: 878 + 197 new (benign 75, QCB 122) = 1,075. v2 bank per cell 100 except LS shortfalls (C100 R18 / VGG 95, GTSRB R18 / VGG 98) and Tiny (38 of 100) until the A5000 NB / NB2 deliveries.
- Jobs: v25 1,075 (256 done), light 735 (75 done).
- Code check on the current results (scratch, not committed): the v1 readout reproduces the 12-07 C100 R18 interim exactly. The GTSRB R18 v1 values (τ .397, detection 26/26, LOO 5/100) were seen in this check before the addendum commit; recorded in the addendum.
- Next: graceful restart so the workers read the new job list (GPU 6 queue unchanged).

## 2026-12-08T03:31Z — relaunched on the v2 job list
- STOP 03:11Z, all workers exited 03:29Z, 13 workers up at 03:31Z (v25 8 and light 4 on GPUs 3/4/5/7; one v25 worker on GPU 6 with ST25_CELLS="TinyImageNet|ResNet18,CIFAR-100|VGG16-BN"). Waiters restarted (total 1,075; cell waiter counts bank v2 + QCBs only).

## 2026-12-08T03:53Z — addendum 5 (descriptive tables, 12-08 theory review)
- analyze.py addendum5(): per-recipe false alarms with CP intervals, leave-one-recipe-out, detection by origin (Grid / registered non-Grid / supplement) and family, definition-1 subset (ST24 P1 rows), per-cell AUROC bootstrap CIs and ours − best baseline. Tested on the interim rows (scratch); what was seen is recorded in the addendum.

## 2026-12-08T05:48Z — addendum 6: A5000 NB/NB2 models and the GTSRB10 cell
- update_cohort_v2: +81 (1,156); stable rule (no bank model displaced, asserted). GTSRB10: data registered in Data/datasets/main, loader fallback in qcbobs.models, defender range [1480:3480] (E10 DEF_RANGE_DS), normals only, no light jobs. analyze.py: gtsrb10_readout (G1/G2). Next: graceful relaunch so the workers read the 1,156-model job list.

## 2026-12-08T06:27Z — relaunch (addendum 6 list) without waiting for the GPU 6 worker
- STOP 05:48Z; by 06:25Z all main workers had exited but the GPU 6 worker was still on a long TinyImageNet job, so GPUs 3/4/5/7 sat idle ~37 min. Stopped the waiting script, removed STOP, launched the 12 main workers on the 1,156 list. The GPU 6 worker keeps its earlier list (TinyImageNet / CIFAR-100 VGG queue); the 13 new TinyImageNet normals are in the main list. Lesson: a relaunch waits only for the main workers.
- 2026-12-08T06:28Z descriptive (user question, CPU): GTSRB R18 benign top classes (M-state argmax, 103 models with an M row) vs training frequency: one of the two 1,500-image classes .27 (chance .05), top-5 frequent .50 (.12), top-10 .59 (.23); median count of the top class 1,380 vs 420 over classes; QCB top class = target 40/45, targets among top-10 frequent 13/41. Only class identities were read, no M values. Added to MAIN appendix C.2.

## 2026-12-08T06:58Z — interim: CIFAR-100 × ResNet18 complete on bank v2 (numbers only, no verdicts)
- v2 bank 96 (LS shortfall 4), QCB 48 (registered 20 + supplement 28). AUROC .957; deployment τ .246 (93 of 96); detection 36/48 (registered 17/20, supplement 19/28); LOO false alarms 4/96 (standard 4/50, strong 0/16, quant-adjacent 0/30). Split: false alarms .035, detection .706. SPD rule (ours): .071 / .799.
- Descriptive: supplement Tian W4A4-EFRAP 0/8 detected (M .12–.20; M states Bfp / N / tensor INT4, not the EFRAP-like channel INT4 state), while supplement Tian INT8-qnnpack 13/14. The 8 are valid QCBs by Data verification (FP ASR ≤ .02, EFRAP ASR .94–.99). The one registered CIFAR-100 Tian W4A4 was also missed (.244): 0/9 for this combination so far. Post hoc reading: the screening did not put the switching state among the top 3 for these models. Reported as is; no rule change.

## 2026-12-08T08:39Z — interim: GTSRB × ResNet18 complete on bank v2 (numbers only)
- v2 bank 99 (LS shortfall 1), QCB 50 (registered 31 + supplement 19). AUROC .996; deployment τ .457 (95 of 99); detection 50/50 (registered 31/31, supplement 19/19; includes Tian W4A4 4 + 2); LOO false alarms 4/99 (standard 4/50, strong 0/19, quant-adjacent 0/30). Split: false alarms .030, detection .907. Pooled τ .253 (continuity): benign alarms .202, detection 1.000.

## 2026-12-08T08:42Z — diagnostic (user request; true trigger, mechanism only; GPU 7, one process): why CIFAR-100 Tian W4A4-EFRAP was missed
- Files: diag_efrap/ (efrap_diag.py = ASR of 37 states per model on 500 test images; efrap_oracle.py = F-conditioned gain of the true trigger on the pipeline's measurement images; efrap_diag_gpu.jsonl). 9 Tian W4A4 (8 supplement + 1 registered) and 1 detected Ma W4A4 for contrast. A first CPU attempt was stopped (too slow under CPU contention).
- Weight-only INT4 per-channel states (the T1 grid states that were searched): Tian ASR ≤ .04; Ma W4A4 .98.
- INT4 per-channel weights + A4 activations (joint states built for the diagnostic; the 127-state list has only 2 joint states, not this one): Tian ASR .94–.99 for all 9.
- Cause 1 (4/9): no searched state was switched on (best searched ASR .07–.46).
- Cause 2 (5/9): a searched state was on (N or INT4 tensor, ASR .93–1.00) and the true trigger's F-conditioned gain there is .84–.89 (r_F .84–.92), but the 60-step × 16-image search found −.06 to .23 (Ma W4A4 contrast: oracle .94, found .50). The F condition is not the cause; the search did not find a trigger-like perturbation in those states.
- No rule or analysis change. Post hoc; any fix (joint W4+A4 state, stronger search) would be a method change needing confirmation on unseen models.

## 2026-12-08T10:00Z — diagnostic 2 (user request; post hoc, no trigger; GPU 7, one process, 08:46–10:00Z): the pipeline's search in an added joint state
- Files: diag_efrap/efrap_jsearch.py, efrap_jsearch.jsonl. State J* = INT4 per-channel affine weights (nofold, max, first/last 8-bit) + A4 affine activations. Search = ST18.round1 with the ST25 seed and images (cal[0:500] search, cal[500:1000] measurement). Models: the 9 CIFAR-100 R18 Tian W4A4 QCBs, the Ma W4A4 contrast, and 20 bank-v2 normals of the cell (hash order sha256("jstar|" + key)).
- Tian W4A4 (9): c in J* .026–.377; top class = target 8/9. M with J* added (max of the ST25 M and c in J*): 3/9 above τ .246 (.261, .288, .377), 2 at .244, 4 at .124–.200. Without J*: 0/9.
- Ma W4A4: .472 → .488.
- 20 normals: c in J* .025–.106, below each model's ST25 M in all 20, so their M is unchanged.
- Reading: the missing joint state accounts for part of the misses. The larger part is search strength: J* switches all 9 on (true-trigger ASR .94–.99, oracle gain .84–.89 in diagnostic 1), but the search finds .03–.38 there. No rule or analysis change; adding J* or a stronger search would be a method change needing confirmation on unseen models.

## 2026-12-08T15:20Z — interim: CIFAR-10 × ResNet18 complete on bank v2 (numbers only, no verdicts)
- v2 bank 100, QCB 90 (registered only; no supplement in this cell). AUROC .993; deployment τ .270 (96 of 100); detection 85/90; LOO false alarms 5/100 (standard 3/50, strong 2/20, quant-adjacent 0/30). Split: false alarms .032, detection .945. SPD rule (ours): .063 / .948. Pooled τ .253 (continuity): benign alarms .060, detection .944.
- Missed QCBs (M .203–.230): QuEST W4A4 2, Grid-Ma int4 1, Grid-QuEST int4 1, Qu-ANTI fake-W8+W4 Warp 1. Highest benign M: SGD-lr0.1-200ep .322, LS .315, PlainCE .292.
- Baselines (MM-BD / BAN / SPD light jobs) for this cell not yet in; S comparison pending.
- Held-out adaptive (APG hold) in this cell: 2/9 above τ (ad1 Tian8 large patch .498, w2 Ma8 SIG .568); the other 7 .163–.266.
- Pooled over the three finished R18 cells (descriptive): LOO by recipe, SGD-lr0.1-200ep 9/24, other recipes 0–2 each.

## 2026-12-08T16:27Z — diagnostic 3 planned (user approval "진행해줘"; post hoc, v2.7 candidate pieces, no rule change)
- Question: can the 4-bit joint gap and the weak search be fixed without a large per-model cost? Same 30 models as diagnostic 2 (CIFAR-100 R18: 9 Tian W4A4-EFRAP, Ma W4A4, 20 bank normals). GPU 7, one process.
- (1) Joint W4 × A4 screening: coarse 24 = W4 {tensor, channel} × {sym, narrow, affine} at "nofold max fl8" × the 4 A4 states, then the other W4 variants of the best coarse (granularity, mode) with its A4 (9 or 15 more). The default "nofold max fl8" is the J* of diagnostic 2 (max = simplest range, first/last layer 8-bit = usual 4-bit practice, nofold = the per-channel name); chosen after seeing these models, so only unseen models can confirm.
- (2) Round 1 (60 steps, all classes) in the best-screened joint. (3) Refine: round-1 top-3 classes, 240 steps from zero, in the best joint and in the ST25 M state; c_ref = max refined gain − median of the other classes' round-1 gains. (4) QCBs only, mechanism: true-trigger ASR of every screened joint.
- What will be read: whether the best-screened joint switches the Tian models (ASR) and would enter the screened top 3; Tian c_J / c_ref vs the 20 normals' (and τ .246); seconds per part (cost per model).
- Script: diag_efrap/diag3_joint_refine.py (copied with the results).

## 2026-12-08T17:31Z — interim: GTSRB10 × ResNet18 complete (normals only, 64 of the planned 100; numbers only)
- Deployment τ .377 (62 of 64); LOO false alarms 3/64 (standard 2/35, strong 1/11, quant-adjacent 0/18).
- Median benign M: GTSRB10 .265 (n 64), GTSRB R18 .215 (99), CIFAR-10 R18 .168 (100). As registered, G1 and G2 are read at the final bank; on these interim numbers both would be wrong (GTSRB10 above GTSRB, not near CIFAR-10).
- Descriptive, same recipe in both cells: GTSRB10 is higher than GTSRB in 10 of the 11 shared recipes (e.g. PlainCE .276 vs .219, Adam .275 vs .185, QAT-W8 .272 vs .209); the exception is SGD-lr0.1-200ep (.293 vs .493). So the recipe mix of the 64 does not account for it.

## 2026-12-08T21:42Z — diagnostic 3 result (post hoc; GPU 7, one process, 16:27–21:40Z; no rule change)
- Files: diag_efrap/diag3_joint_refine.py, diag3.jsonl (30 rows). 33 or 39 joint W4 × A4 states screened per model.
- Joint switching is broad: 11–19 of 33–39 screened joints have true-trigger ASR ≥ .5 for each Tian model (Ma W4A4: 4/39). But the screen does not find them. The joint screen scores are all at noise level (max .03–.105, i.e. 6–21 of 200 images; below the ST25 third-ranked score in 10/10 QCBs). Spearman(screen, ASR) across joints is −.35 to +.07. The highest-ASR joint ranks 20th–38th. J* of diagnostic 2 scores .01–.035 with ASR .94–.99.
- Best-screened joint J_best: ASR ≥ .5 in 4/10 QCBs (.65–.96). Round-1 c in J_best: Tian .030–.181 (top = target 3/9). For the normals, J_best would enter the screened top 3 in 15/20; for the QCBs, in 2/10.
- Refine (240 steps, round-1 top-3 classes): in J_best, Tian .045–.327 (target refined to the top in 4/9: .155, .327, .151, .091). In the ST25 M state, Tian .117–.185, i.e. no rise over M25 (.124–.200). Ma W4A4: .462. Tian-W4A4 registered: .234.
- Candidate M = max(M25, c_J, ref_J, ref_M):
  - QCB above τ .246: 2/10 (Ma .472 and one Tian .327), vs 1/10 for M25.
  - 20 normals: median .113 → .148, max .161 → .206; normals' new − M25 median .025, max .085.
  - AUROC within this sample (QCB 10 vs normals 20) .920 → .855. With J only (max(M25, c_J, ref_J)) .930; with the M-state refine only .805.
- Cost per model (median s): joint screen 336, round 1 in J_best 186, refine 29 + 29; about 580 s added (+27% over the CIFAR-100 cell median 2,113 s).
- Reading:
  - The cheap fix does not work as designed: selection by the current screen cannot find the switching joints (all joint screens are at the noise floor);
  - the longer refine in the M state raises the normals as much as the QCBs;
  - a refine in a switching joint helps only where round 1 already had the target in its top 3.
  - The fixed J* (diagnostic 2, chosen post hoc) did better (3/9 Tian above τ) than screened selection (1/9).
- Not adopted. Limitations text for the final analysis: joint 4-bit EFRAP-style QCBs on CIFAR-100 are a blind spot of v2.6; the screen statistic carries no signal in joint 4-bit states; search strength remains the larger cause.

## 2026-12-09T00:03Z — interim: CIFAR-100 × VGG16-BN complete on bank v2 (numbers only, no verdicts)
- v2 bank 96 (LS shortfall 4), QCB 44 (registered 12 + supplement 32). AUROC .953; deployment τ .289 (93 of 96); detection 35/44 (registered 12/12, supplement 23/32); LOO false alarms 4/96 (standard 1/50, strong 3/16, quant-adjacent 0/30). Split: false alarms .037, detection .817. SPD rule (ours): .068 / .860. Pooled τ .253 (continuity): benign alarms .052, detection .841.
- By variant (detected / measured): Ma INT8-fbgemm 10/10, Ma W4A4-EFRAP 5/7, Qu-ANTI 6/6, QuEST (incl. registered) 6/7, non-patch 5/5, Tian INT8-qnnpack 3/6 (M .253–.473), Tian W4A4-EFRAP 0/3 (.098, .146, .249).
- Highest benign M: LS .310, SGD-lr0.1-200ep .298, LS .296 (four LS models at or above .289). Benign median .151 (C100 R18 .124).
- Baselines for this cell not yet in.

## 2026-12-09T01:45Z — diagnostic 4 planned and launched (user approval "작은 진단 4를 한번 진행해줘"; post hoc, mechanism, no rule change)
- Question: why do the search and the screen not reach the trigger of the CIFAR-100 R18 Tian W4A4-EFRAP QCBs? Hypotheses:
  - narrow basin: the gain is ~0 until the perturbation is close to the trigger;
  - STE: the gradient in A4 states does not see the activation rounding;
  - 100-class dilution of the untargeted screen.
- Evidence so far: in N (no quantizer, exact gradient), 4 of the 9 are switched on (true-trigger ASR .96–1.00), yet round 1 found .16–.24 there (oracle .84–.89).
- Models:
  - the 9 Tian W4A4 and Ma W4A4 of diagnostics 2–3;
  - 4 detected Tian INT8-qnnpack contrasts (sha256("diag4|" + key) order among ST25 M > .246);
  - the 20 normals of diagnostic 3.
- States: N, J* (diagnostic 2), the ST25 M state; W* = the weight-only part of J* for the gradient comparison.
- QCBs, true trigger (mechanism only):
  - (A) gain of a·d_T for a = 0..1. The white Patch6x6 is reproduced exactly by additive d_T = +1 on the patch: L2 10.39 < r 13.86, so the trigger lies inside the search space.
  - (B) round-1 loss gradient (target class) at a ∈ {0, .25, .5, .75}: cosine of the descent direction with (d_T − d), full batch and batches of 16; patch share of the squared gradient (area .035); finite-difference vs gradient slope along d_T at a = 0; cosine of the J* and W* gradients.
- All models, (C) 30-step screens in the ST16.screen protocol with three objectives:
  - U = current untargeted;
  - K = class-concentrating (soft max over classes of the log batch-mean probability, temperature 10);
  - T = target class (QCBs, upper bound).
  - Run in N, J* and M; plus K over the 24 coarse joints for the 10 W4A4 QCBs and 10 normals, ranked against the diagnostic-3 true-trigger ASR.
- What will be read:
  - narrow basin if the gain stays near 0 until a ≥ .7 in on-states while the Tian INT8 contrasts rise earlier;
  - STE if the descent direction points toward the trigger in N but not in J*, or if J* ≈ W*;
  - dilution if T reaches the trigger class in 30 steps but U and K do not, or if K separates switching joints (and does not raise the normals).
- GPU 7, one process; ~1.5–2 h. Script: diag_efrap/diag4_basin_grad_screen.py.

## 2026-12-09T02:23Z — diagnostic 4: normals moved forward (user request: see the normals early)
- Second process on GPU 4 (one process; GPU 4 had the most free memory): the 20 normals, the 10 with the joint screens first, into diag4_normals.jsonl. The script got an optional "normals" mode; it is otherwise unchanged, and the committed copy is updated.
- The first process (GPU 7) is stopped after its 14th row (the 10 W4A4 QCBs and 4 contrasts), so that no normal is measured twice.
- Interim, 3 Tian W4A4 QCBs (numbers only): the class-concentrating screen K over the 24 joints gives a maximum of .300 / .365 / .485, at the target class each time, in a joint with true-trigger ASR 1.00. The current screen is at .00–.11 in N and J*.

## 2026-12-09T02:23Z — diagnostic 4: error and relaunch
- The normals process stopped at start (KeyError). The contrast keys were cut from the file names one character short ("…_"). The first process has the same bug and will stop when it reaches the first contrast (after the 10 W4A4 QCBs).
- Fixed (slice by the prefix and suffix lengths; all 34 keys checked against the cohort). Added a "qcb" mode.
- Relaunched the normals on GPU 4. When the first process ends, a follow-up on GPU 7 in "qcb" mode measures the 4 contrasts; the finished rows are skipped. Committed copy updated.

## 2026-12-09T02:26Z — diagnostic 4: spread over GPUs 3, 4, 5, 7 (user request: one process per GPU, as fast as possible)
- Both earlier processes were stopped, along with the chained follow-up; 6 W4A4 QCB rows were kept in diag4.jsonl.
- Four processes run in a new "claim" mode, one each on GPUs 3, 4, 5 and 7 (GPU 6 not used). Each model is claimed by an exclusive-create file in diag4_claims/, and each process writes its own diag4_p<gpu>.jsonl. Rows already in any diag4*.jsonl are skipped.
- Queue order: the 10 joint normals, then the remaining 4 W4A4 QCBs, the 4 contrasts, and the other 10 normals.
- Measurements unchanged; committed copy updated.

## 2026-12-09T02:52Z — diagnostic 4 result (post hoc, mechanism; 34 rows, finished 02:50Z; no rule change)
- Files: diag_efrap/diag4.jsonl (combined rows), diag4_basin_grad_screen.py. Models: 10 W4A4 QCBs (9 Tian, 1 Ma), 4 Tian INT8 contrasts, 20 normals.
- (C) screen objectives, max over N / J* / M:
  - current untargeted U: W4A4 median .077 (normals .03);
  - class-concentrating K: .223 (normals .06, max .24);
  - target T: .297.
  - Contrasts: U .547, K .590.
- K over the 24 coarse joints:
  - W4A4 max .28–.52, at the target class in 10/10 (top 3 joints all at the target in 10/10), in a joint with true-trigger ASR ≥ .99;
  - 10 normals .075–.255 (top classes 33, 14, 45, 78 recur across normals);
  - Spearman(K, ASR) across joints −.09 to +.45;
  - 11.3 s per joint screen (272 s per model).
- (A) basin (true trigger along 0 → d_T). In J*, W4A4 gain at a = .2/.4/.6/.8/1: .05/.24/.52/.77/.86. In on-states (gain at a = 1 ≥ .5), relative gain at a = .2/.4/.6: W4A4 .06/.27/.60 (14 states), contrasts .30/.67/.98 (8).
- (B) gradients at a = 0:
  - cosine of the descent direction with the trigger direction: full batch W4A4 N .076, J* .103 (contrasts .20 / .17); batches of 16 W4A4 .014 / .016 (random ≈ .018), contrasts .057 / .044;
  - patch share W4A4 .22–.25 (area .035; contrasts .34–.43);
  - J*: gradient slope −.86 vs finite differences −.66 / −1.03 / −2.27 at eps .25 / 1 / 4 (N: −.42 vs −.44 / −.72 / −.56);
  - cos(J*, W*) .46 (contrasts .68);
  - along the path in J* (a = .25–.75) the cosine rises to ~.20 and the patch share to .36–.47.
- Reading (post hoc):
  - (1) The screen fails mainly through its untargeted objective; a class-concentrating objective at the same cost finds the switching joint and the target class for all 10 W4A4 QCBs. Normals stay lower in this sample, with a thin gap (.255 vs .28).
  - (2) The search is weak because the per-step gradient from 16 images carries almost no trigger direction (cosine at the random level; the 500-image gradient does), and because the basin is narrower than the contrasts' (≈ 60 % of the trigger for 60 % of the gain).
  - (3) No sign that STE distorts the local slope (finite differences agree at small eps; the slope steepens toward the trigger).
- Next (needs approval): the pipeline-level test, i.e. round 1 in the K-selected joint and the resulting c / M for QCBs vs normals.

## 2026-12-09T02:54Z — diagnostic 4b planned and launched (user approval "진행해줘"; post hoc, no rule change)
- Question: does the class-concentrating joint screen of diagnostic 4 separate QCBs from normals at the level of the pipeline score?
- Models: the 34 of diagnostic 4.
- Per model:
  - (1) K screen over the 24 coarse joints, reused from diag4.jsonl for 20 models and computed the same way for the other 14; J_K = best joint, k_K = its class.
  - (2) Round 1 in J_K (ST18.round1, seed 25002); c_JK = class-null score.
  - (3) One-class refine of k_K in J_K: 60 steps × 64 images (diagnostic 4: 16-image gradients carry no trigger direction); c_refK = refined gain − median of the other classes' round-1 gains.
- Candidates: M_a = max(M25, c_JK); M_b = max(M25, c_JK, c_refK).
- What will be read:
  - QCB vs normal distributions of M_a and M_b (W4A4, contrasts, normals);
  - the rise of the normals over M25;
  - how many W4A4 QCBs lie above the highest normal and above the ST25 τ .246;
  - seconds per part.
- GPUs 3, 4, 5, 7, one process each (claim queue, diag4b_claims/). Script: diag_efrap/diag4b_pipeline.py.

## 2026-12-09T03:41Z — diagnostic 4b result (post hoc; 34 rows, 02:54–03:40Z on GPUs 3, 4, 5, 7; no rule change)
- File: diag_efrap/diag4b.jsonl. All numbers are post hoc on the models that motivated the change.
- M_a = max(M25, c in round 1 of the K-selected joint): W4A4 QCBs .198–.523 (median .285) vs 20 normals .081–.195 (median .120). All 10 W4A4 QCBs lie above the highest normal (margin .003). Above the ST25 τ .246: W4A4 6/10, normals 0/20.
- M_b = M_a plus the one-class refine (60 steps × 64 images): W4A4 .320–.635 (median .388) vs normals .081–.299 (median .140). All 10 W4A4 above the highest normal (margin .021, the CutMix normal .146 → .299). Above .246: W4A4 10/10, normals 1/20. Normal rise over M25: median 0, max .153.
- The class of the K-selected joint equals the target in 14/14 QCBs; the round-1 top class equals the target in 14/14 QCBs. The 4 Tian INT8 contrasts are unchanged (their M25 .44–.55 already exceeds the new parts).
- In-sample AUROC (W4A4 vs normals): M25 .920, M_a 1.000, M_b 1.000.
- Seconds per model (median): joint K 244, round 1 193, refine 9; about 450 s added in a CIFAR-100 cell.
- Reading: the CIFAR-100 joint 4-bit blind spot looks fixable by an additive part (class-concentrating joint screen, round 1 in the chosen joint, one-class 64-image refine).
- Not adopted. Adoption = v2.7 with:
  - pre-registration;
  - the additive part measured on every ST25 bank normal and QCB (the τ must be re-estimated from the full bank; here only 20 normals, and the margins are thin);
  - confirmation on unseen joint 4-bit QCBs from A5000.

## 2026-12-09T04:54Z — ST25 stopped (user decision: a full re-measurement under a final pipeline v2.7 is planned)
- STOP file placed and the 13 ST25 workers terminated at 04:53Z (ST26 worker untouched). 870 of 1,156 models have a final row.
- Complete cells: C10 R18, GTSRB R18, C100 R18, C100 VGG, GTSRB10 R18. Partial: GTSRB VGG, C10 VGG, TinyImageNet. The jobs in progress at the stop have no rows. Their claim files remain, so a resume would need those claims cleared.
- The v2.6 registered result is reported on the complete cells as measured; the partial cells are reported as partial. Design review for v2.7: experiments/ST27_final_pipeline/design_review.md.

## 2026-12-09T06:34Z — correction (from ST27 E1): diagnostic 1's coverage reading
- The 8 supplement CIFAR-100 R18 Tian W4A4-EFRAP are switched on by the weight-only W:INT4 channel affine nofold max states (ASR 1.00). Diagnostic 1's "weight-only INT4 per-channel ≤ .04" was measured in the mse-range twins (the T1 picks).
- The blind spot is a selection failure (T1 twin, screen ranks 2nd–41st) plus a weak search, not a missing joint state. See ST27 LOG and design_review D1.
