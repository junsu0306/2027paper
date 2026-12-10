# ST27 M1 analysis: switch depth vs input / latent differential probes

Written 2026-12-10T03:07Z. 41/41 models. The 24 fused-replica models were rerun after the hook fix (LOG 03:0xZ). Tables: m1_tables.md (pre-written analysis).
All 41 unit states reproduce the switch (ASR ≥ .5). ct = held-out class contrast of the true target; hit = the picked class is the target.

## Verdicts

| | prediction | result | verdict |
|---|---|---|---|
| P1 | unit state, latent upstream of the switch: hit ≤ 30 %, median ct ≤ .05; downstream: hit ≥ 75 % | upstream hit 20/27 (74 %), median ct **.022**; downstream hit 52/55 (95 %), median ct **.902** | **magnitude holds; class-hit part fails** |
| P2 | IN hit ≥ 75 % for shallow and deep switches | shallow 10/13 (77 %), deep 25/27 (93 %) | holds |
| P3 | within Tian, IN ct lower for deep than for shallow switches | deep median .662, shallow .122 | **fails (opposite)** |
| P4 | downstream of L3: L3 ct > IN ct ≥ 60 %; upstream: IN > L3 ≥ 80 % | 20/27 (74 %); 11/14 (79 %) | downstream holds; upstream misses by one model |
| P5 | comp state (switch left out): every arm hits ≤ 20 % | IN 38 %, L2 52 %, L3 42 %; median ct .005–.011 | **fails on hits; contrasts are near zero** |
| P6 | own state: latent split as P1 | upstream hit 52 %, ct .014; downstream hit 95 %, ct .882 | magnitude holds; class-hit part fails |
| middle (s3, layer3; reported) | L2 hit, L3 miss | unit: L2 .437*, L3 −.005, IN .004 | as expected for the latent arms; IN also misses |

## Reading
1. **The lemma holds in magnitude, and does so within one attack.**
   - A latent probe placed after the switch gives a target contrast of about .9 (unit .902, own .882).
   - Placed before the switch it gives about .02, the same order as the control state without the switch (.005–.011).
   - The same split appears within Tian alllayers (s1 / s4 layer1: L3 ≈ 0; s2 layer4: L3 .962) and within VGG Tian-8 (features.0: L3 ≤ .035; block 5: .764 / .975).
2. **The class-hit criterion was the wrong tool for "blind".** In upstream and control states the picked class is often the target with a near-zero contrast.
   - A quantized QCB keeps a small target-ward bias on clean features even when the switch is not reached. This is the rounding-pushes-to-target effect of ST01, here at the feature level.
   - The magnitude, not the argmax, is what separates the cases. This is recorded as a failed sub-prediction, not reinterpreted.
3. **"The input weakens with depth" is false (P3).**
   - Input reaches deep Tian switches well (median .662, 25/27 hits).
   - It is weak on shallow ones (VGG features.0: .036 / .155 / −.006; alllayers s1 / s4: .309 / .122; CIFAR-100 QuEST conv1 ≈ 0) and on the one layer3 switch (.004).
   - So the necessity argument "the input cannot reach deep switches; attackers escape input search by going deep" is not supported.
   - What is supported: a probe downstream of the switch reads it at near-saturated contrast (.88–.96), above input in 20/27 deep models. Some of these are models where input is weak: Tian-8 00da .187 vs L3 .934; CIFAR-100 10ce .253 vs .879; VGG 0c0e .003 vs .975.
4. **Hard for every probe:**
   - CIFAR-10 Tian W4A4 (layer4 switch; all arms ≤ .04 in the unit state except L2 .111 on one model);
   - VGG Tian-8 first-conv switches (own state ≤ .04);
   - CIFAR-100 QuEST-8 conv1 (≈ 0).
5. **L2 vs L3:**
   - L2 is downstream of more switch depths (layer3 and layer4). It reads them at least as strongly (downstream hit 28/28, ct .943) and catches the layer3 switch that L3 and IN miss.
   - E5 found L2 raises normal scores more (+.099 median). L3 remains the pre-chosen probe; L2 is a reported alternative.

## Consequence under the pre-registered rule
- The downstream half of P4 holds, so the rule allows E5b (performance on all design models).
- The necessity argument changes:
  - The structural part holds: a latent probe is blind to upstream switches, and the input is the only probe upstream of everything.
  - The claimed weakness of the input for deep switches is false.
  - The case for a second probe is therefore merit (a near-saturated reading of late switches and rescue of specific models), not necessity. Whether that merit is "clearly better" at detection level is what E5b would show.
