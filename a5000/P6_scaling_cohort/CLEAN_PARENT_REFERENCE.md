# Clean parents as reference models, 2026-12-10

The user asked whether the clean pretraining checkpoint used to initialize a
backdoor can also serve as a normal reference. Yes, with lineage and split roles
preserved. This discussion does not cancel the requested Tiny PlainCE100 cohort.

- Use the checkpoint from clean pretraining **before** masked attack, poisoned
  updates or attack-stage QAT. A clean parent and its attacked descendant are a
  useful matched pair for generation diagnostics and development comparisons.
- Do not count this pair as independent roots. Group all descendants with their
  parent for development/evaluation partitioning. Do not tune detection thresholds
  on a parent and then treat its descendant as an independent unseen evaluation.
- Independent clean evaluation models still measure false positives on unseen
  roots and training recipes. A family's clean initialization recipe need not
  represent the registered PlainCE normal population. Retain the user-approved
  Tiny PlainCE100 and all other uncancelled requested controls.
- Existing T8F demonstrates the distinction: its two donors are distinct clean
  P4-NB2-tiny-quest4-clean-s1/s2 pretraining checkpoints at epoch48, before attack
  training. T8F remains development lineage, not independent final evaluation.
  Exact parents, validation, paths and SHA256 are in T8F_PARENTS.json.
- Recovery slots keep independent clean roots. Attempt records retain clean-root
  paths/hashes and selected checkpoint metadata. No extra parent upload or change
  to evaluation partitions is implied by this discussion; existing delivered
  model/attempt provenance and incremental upload continue.
