# ST27 G4 and G5: can a state family (G4) or a replacement-form probe (G5) reach TinyImageNet QuEST-8? — analysis (both stopped)

Written 2026-12-11T16:15Z. Both runs were stopped by the user before their registered judgements. Partial rows only; the registered "use" was not reached.
- G4: "G4를 그만 돌리고 그 자리에 G5를 빨리 돌리는 게 어때?". 344 rows, family `ext` only: T8 ×4, 729764, 641e, 3 of the 4 normals.
- G5: "그럼 이건 그만 멈추자. 이건 한계로 놔두는 게 나은 것 같아". 19 rows: T8 ×4 almost complete, 1 normal on 2 states.
- Rows: runs/ST27_G4_20261211, runs/ST27_G5_20261211 (results/ and lib/).

## G4 (leak scan; prediction_G4.md), family `ext` (45 out-of-scope weight formats)
- **No deployable leak.** No state with agreement with F ≥ .90 gives a T8 target contrast above the TinyImageNet τ.
- The only target contrasts above τ are in broken INT3 states: T8 s2 INT3 channel narrow pot, latent .404, agreement .21. Normals reach .389 in the same state.
- FP8-E4M3, INT4 g128, INT6 and NF4 switch T8 (true ASR .91–.98) with target contrasts ≤ .08.
- **Reading:** T8 is switched by many formats, but none of them makes its target visible to the v2.10 arms. The 4-bit TinyImageNet QuEST models are detected through such leaks (weight-only INT4 narrow/pot states, true ASR .00–.09); T8 shows none in this family.

## G5 (replacement-form probe; prediction_G5.md), T8 rows
| state | patch G (class) | L2 β .25 G (class) | oracle patch / L2 on the target | L2 energy in the trigger box (area .035) |
|---|---|---|---|---|
| **lib:iao8 (T8's own deployment; true ASR .99)** | .006–.018 | .018 | **.012–.020 / .022–.024** | .15–.18 |
| weight-only INT4 / N (switching) | .07–.25 (mostly other classes) | .11–.27 (other classes) | ≤ .305 / ≤ .397 | .02–.34 |
| A:A4 iao | .20–.28 (class 146) | .19 | ≤ .199 / ≤ .237 | .15–.25 |

- **G5-P1 (oracle patch ≥ .5 for ≥ 2 T8): fails** on the rows that exist (maximum .305).
- **G5-P2: not judged.** One normal only. T8F s1, state N: patch top class = target at .195, the only such case. The first normal reached .10 / .15.
- **Key observation:** in T8's own deployment state the replacement form can represent the exact trigger (mask area .05 ≥ .035), and the target is given. The search still moves only 1–2 % of the images to the target. The obstacle is not the state, the budget or the form of the edit: gradient search from clean inputs does not find this backdoor.

## Conclusion (user decision 2026-12-11)
TinyImageNet QuEST-8 is kept as a limitation of the method. FINAL 9.2 carries the mechanism and the evidence:
- T8 addendum 3: the switch is in the stem / layer1;
- PR1: the pre-rank depth is not the cause;
- DV1: the S − F difference is small where it enters and grows downstream, and divergence search fails;
- G4: no leak state in the formats scanned;
- G5: the replacement form does not reach it, even in the deployment state with the target given.

After the final table, the limitation text states whether the final TinyImageNet QuEST-8 models are also missed, why, and which additions could reach them.
