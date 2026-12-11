# NP supplement before execution — 2026-12-12 KST

Authority: REQUEST addenda e1afe6ad and adf864ef, and the user's instruction to
update priorities and proceed from the latest commits. The target contradiction
is resolved by adf864ef; no answer to the earlier question is still required.

- Register exactly 48 main NP and 12 conditional NPX slots from the request
  table. Use dataset/architecture cell order from that table, then Blend, WaNet,
  SIG. Assign global NP ordinals 1–48, then NPX 49–60: odd is Ma INT8-fbgemm,
  even is Tian INT8-qnnpack. Keep each cell×trigger's round separately for the
  existing first-three gate. New seeds/roots, final_evaluation, hold_unopened.
- Targets start at SHA256(slot_id) mod K. Linear-probe subsequent classes until
  unused within cell×trigger, excluding the receiver's listed targets. Main and
  spare targets are assigned together. Other triggers may reuse classes. Export
  and training must both use this registered resolved target, not a fresh hash.
- Reuse frozen P6/P2-compatible Ma/Tian 8-bit paths and the original c2gen Blend
  alpha .2 / WaNet definitions and APG SIG definition. Check real trigger
  rebinding, WaNet clean-label cross hooks, native graph/class counts and CPU
  source identity. Require a separate GPU smoke for each NP route before its
  full training. Failed checks remain recorded; never substitute patch triggers.
- NP main waits for TQ and precedes new QT; existing jobs are preserved. NPX is
  conditional: the same cell×trigger must have a main INVALID and a remaining
  success shortfall, within the original first-three/campaign/spare rules.
- Use NP/<trigger>-<cell>/<seed_id> for both main and spare payloads and a
  combined NP manifest. Keep original slot/result definitions and uploads intact.
- Expected: some WaNet attempts fail; no fixed success rate is asserted. A test
  fails if counts/targets/receiver exclusions differ, target training/export
  disagree, a trigger is silently replaced, NP starts before TQ, or QT overtakes
  unfinished NP. Generation success requires the existing unchanged P6 gates.
- Keep 810 cumulative worker-hours, original deadline 2026-12-16 20:01 KST,
  GPU cap 2, 1,024 MiB headroom, measured capacity profiles and TB target 3.
  The separate previously failed Tiny QuANTI/Ma4 routes are not reclassified as
  successful or repaired by adding NP.
