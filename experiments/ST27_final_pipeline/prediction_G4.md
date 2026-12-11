# ST27 G4: leak scan — in which deployment states do the missed TinyImageNet QCBs show their target?

Written 2026-12-11T13:29Z, before any G4 row in runs/. **One smoke was seen before this was committed** (session scratchpad): T8 s1, family `part`, 8 states, about 21 s per state. The smoke values are disclosed here.
- Stem-only weight quantization switches T8 s1 (true ASR .46–.98). Both arms' target contrasts there are ≤ .06.
- Quantizing every layer except the stem gives a latent (layer2) target contrast of .204 (INT4 tensor sym nofold max; agreement with F .75, ASR .96) and .228 (INT4 tensor narrow pot; agreement .52).
- The Tiny τ at ε .25 is .178 (input) / .211 (latent). No normal has been scanned yet.

## Why (user, 2026-12-11)
- "G4 중심으로 해서 한번 찾아보자"; "지금 있는 127개 상태 말고도 추가 가능성 있는 양자화 구성요소에서 tinyimagenet에서 안 잡히는 애들이 잡힐 수는 없는지 확인해 줘"; "조금 뜬금없는 거라도 찾으면 넣는 건 이유를 만들면 되니깐".
- **Precedent:**
  - The TinyImageNet QuEST W4A4 models that v2.10 detects are detected in weight-only INT4 narrow/pot states where the true trigger does not switch (ASR .00–.09). The target "leaks" there.
  - The CIFAR-100 blind spot was fixed by state coverage, not search (FINAL 5.1).
- **Question:** is there a state family in which T8 (and 729764, 641e) leaks its target well above the normals? If so, the remaining question is whether the state selection can reach it. That is the component analogy.

## Measurement (g4_leak.py; the target is the only oracle)
- **Models:**
  - QCBs: T8 s1, s2, T8F s1, s2; TinyImageNet QuEST W4A4 729764 (missed) and 641e (alarmed with a wrong class).
  - Null: 4 TinyImageNet PlainCE normals chosen by sha256("st27-g4|" + key): TN__c1n2-ec6231e4aae96acb2be2, TN__c1n2-9d0050e99c90db0e1ed3, TN__P4-NB-tiny-plain-s3, TN__P4-NB-tiny-plain-s8.
- **States, 208 in 5 families:**
  - `cur`: the 127 v2.10 states.
  - `e1x`: E1's extras: A-clip 3, N1, Bq, and the 7 library recipes (T8's own iao8 among them).
  - `jnt`: 16 W × A joints.
  - `ext`: 45 out-of-scope weight formats: INT3/5/6/7, group-wise g32/64/128, FP8, MX, NF4.
  - `part`: 8 layer-partial weight states (stem only, all but the stem).
- **Per (model, state):**
  - agreement of S with F on cal[500:1000];
  - true ASR (QCBs);
  - the v2.10 arms on a 4-class set: QCB = target + 3 seeded classes; normal = 4 seeded classes;
    - input arm at ε .25;
    - latent arm at each tail-checked rule-M boundary;
    - 60 × 16 steps;
  - held-out contrasts on cal[1000:1500]: gain minus the median of the other 3.
- **Leak:** a state leaks for a QCB if its target contrast exceeds, in the same arm, both the Tiny design τ (input .178, latent .211) and the largest contrast of any of the 4 normals in that state and arm.

## Predictions
- **G4-P1:** within `cur`, no state leaks for ≥ 2 of the 4 T8 models. The v2.10 arms in the selected states did not detect them, and the latent arm sits downstream of the stem switch.
- **G4-P2 (exploratory, no direction):** the families and states that leak for ≥ 2 T8 models; and the same for 729764 / 641e.
- **G4-P3 (deployability, reported):** the share of leaking states whose agreement with F is ≥ .90 (a deployed model that keeps F's answers). Leaks only in states that break the model are not a usable component.

## Use
- **Candidate component:** a family that leaks for ≥ 2 T8 models in states with agreement ≥ .90, while the 4 normals stay below the Tiny τ in those states.
- A candidate is not adopted from G4. If one exists, a separate registration tests:
  - (a) whether the state selection reaches it without the target;
  - (b) the design cohort, for detections and QAT/control alarms (as U2, PR1).
- If no family qualifies, T8 stays a limitation with this scan as the evidence.
- The component rationale (FINAL 5.1) is updated with the G4 result either way: why each family is in or out.

## Run
- Work items (model, family), claimed. Order: ext, part, e1x, jnt, cur.
- Memory-capped workers (30 % of a GPU) beside the final baseline workers. About 21 s per state, about 13 GPU-hours in total.
