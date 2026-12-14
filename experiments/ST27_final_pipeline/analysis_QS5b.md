# ST27 QS5b: the depth-1 probe in the BN re-estimation state N, target given — analysis (diagnosis; the method is unchanged)

Written 2026-12-14T11:17Z from qs5b_tables.md (qs5b_analyze.py, committed with prediction_QS5b.md in fcfd40fc before any row).
- Rows: runs/ST27_QS5b_20261214, 23/23, GPU 7, 10:38–11:17Z.
- Before any row (dated notes in the prediction):
  - a label-device fix;
  - the stored layer1 features moved to the CPU after an OOM. The search and gain rules are unchanged.
- Oracle: the true target is given, with 10 random comparison classes. The true trigger is used only for the ASR reading.

| prediction | result | falsification criterion hit? |
|---|---|---|
| QS5b-P1: in N, the d1_ste target gain > the TinyImageNet normal reference (largest of 5 normals × 10 random classes = .012) in ≥ 6/10 TinyImageNet QuEST-8 | 10/10 (target gains .020–.282, median .081) | no (holds) |
| QS5b-P2: among the P1 hits, the target has the largest d1_ste gain of the model's 11 classes in all but ≤ 1 | 10/10 (other classes ≤ .008) | no (holds) |
| QS5b-P3: all 3 CIFAR-100 QuEST-8: d1_ste target gain > CIFAR-100 normal reference (.052) and the largest of 11 | 3/3 (.591–.682; other classes ≤ .110) | no (holds) |

**Use (registered):** P1 and P2 hold, so a method-extension test is to be registered: a depth-1 probe in the method, target not given, with its own class pre-rank, tested on design models with bank false alarms first. It is not run here; the user is told before any run.

## Reading
- **A target-directed signal exists at depth 1 in N for all 10 TinyImageNet QuEST-8.** This is the first measurement that separates their target from other classes and from normals.
  - At depth 0 in the same state, the target exceeds the normal reference (.043) in 5/10, and other classes reach .075.
  - In A8L1 (QS5) all probes were ≈ 0.
- **It does not need the switch.**
  - N does not switch RTQ s1, s4 and s5 with the true trigger (ASR .01–.06). Their target is still first (.020, .047, .083).
  - So the probe reads a target-directed bias that the attack left in the BN-re-estimated S − F difference, not the backdoor's trigger switch.
- **The TinyImageNet QuEST W4A4 2 of the final cohort show no signal:** target .000 / −.004, ranks 3 and 10; N does not switch them (ASR .03 / .04).
- **CIFAR-100:** the QS5 observation is target-specific; depth 1 gives .59–.68 against depth 0's .38–.55.
- **Why it is not yet a detection result:**
  - **The signal is small at TinyImageNet.** Median .081; three models at .020–.039, i.e. 5–10 of 256 images.
  - **The target was given.** In the final run the target was outside A in N for 9 of the 10 TinyImageNet QuEST-8 rows with N. The extension needs a depth-1 class pre-rank that finds it among 200 classes.
  - **The normal reference uses random classes.** In detection a normal is scored at its best candidate class, which is higher.

Tables: qs5b_tables.md.
