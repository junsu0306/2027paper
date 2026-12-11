# Plan v11 publication correction — 2026-12-11

The first cancellation preflight stopped before publishing any status. Its
snapshot included the running control attempt's `GPU_MEMORY.json`, which is
periodically updated by that worker. This was a metadata-check error, not a
changed historical result or training failure. LOG records the failure and
corrects the premature publication claim in the next activation entry.

All saved records except exactly
`models/P4-NB2-tiny-quest4-clean-s3/attempt1/GPU_MEMORY.json` still match their
snapshot hashes. Preserve the original decision file and snapshot. Register a
separate publication script/proof, then verify all immutable history again and
publish the eight approved cancellation statuses. Check results, START records,
plans and prior terminal statuses without exemptions. The running worker keeps
updating its telemetry normally; no training worker receives a signal.

This changes no plan, scheduler or training source. The registered plan_v11 and
controller hashes remain in force. Only the supervisor reloads; launch/upload
holds remain owned until publication and controller checks finish.
