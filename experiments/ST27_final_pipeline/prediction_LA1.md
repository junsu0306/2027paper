# ST27 LA1: the latent arm in the states where TinyImageNet QuEST switches (mechanism)

Written 2026-12-10T14:35Z, before any LA1 row. User (2026-12-10): "정확한 반올림을 가정했을 때 latent space로 잡을 가능성도 없다는 건가?" … "한번 해 봐".

## Why
- Tiny QuEST W4A4 switches only under exact 4-bit activation rounding (A:A4 iao / iaoBN; ASR .53–.98). It does not switch in smooth states (NI1 interim; BN1).
- The input search does not find it there (TD1, TD2).
- The latent values seen so far (target rank 199 / 106 / 4) came from screen-selected states that did not include the A4 states. Whether a latent probe sees the switch in its own state was never measured.
- If the decisive rounding happens after a probe, that probe can see it; if it happens in conv1 (as M1 found for CIFAR QuEST), no latent probe can.

## Design (la1_latent_a4.py)
- **Arm:** the U1 latent arm. 20 steps × 16 cached images, F condition, budget .25·√numel·RMS; selection cal[500:1000], held-out cal[1000:1500]; all 200 classes.
- **States:** A:A4 iao and A:A4 iaoBN. These are chosen from the true-trigger map, so this is a mechanism analysis.
- **Positions:** ResNet18 layer1, layer2 and layer3 outputs.
- **Models:** the 6 Tiny QuEST W4A4 in Data; Tiny PlainCE ×3, no-poison QuEST controls ×2, QAT-W4A4-IAO ×2.

## Predictions
- **LA-P1:**
  - Condition 1: for ≥ 4/6 Tiny QuEST, at some position the held-out latent contrast picks the target class.
  - Condition 2: that contrast exceeds the maximum over the 7 Tiny benign models at the same position.
- **Reported:** which position carries it (layer1 / 2 / 3), the target's selection rank per position, and the benign maxima.

## Use
- If LA-P1 holds: activation rounding becomes a component with its own always-searched representative, chosen by a stated rule rather than by naming A4 iao. Then the full pipeline is tested on the design models and the Tiny cohort (registered separately).
- If it fails: Tiny QuEST is confirmed as a limitation (switch upstream of every latent probe, and not reachable by the input search).

## Note 2026-12-10T15:47Z (stopped; user: "필요 없으면 필요 없는 걸 종료하고 진행해 줘")
- LA1 stopped with 6 rows: Tiny QuEST NB2 s1 and s2; controls ×2; QAT ×2.
- In the A4 states the held-out latent contrast is about 0 for every model, benign included (−.006 to .040), and the target ranks 57–186.
- So the latent arm moves nothing in fully activation-quantized states. LA1 cannot locate the switch, and LA-P1 is not judged.
- The location question goes to AL1: true-trigger ASR with 4-bit activation quantization enabled at single quantizers.
