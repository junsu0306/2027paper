# Predictions before the approved plan_v11 budget/carryover update

Authority: REQUEST.md addendum2026-12-11T06:04Z, commit ef7320aa, and the user's
latest-commit execution instruction. Keep ongoing work; add no architecture.

- Preserve the original BUDGET_START. Increasing wall_limit_days4 to6 must extend
  the absolute deadline by exactly48h, to2026-12-16 11:01 UTC /20:01 KST. Increase
  worker_limit_hours600 to750 without resetting cumulative charged time. These
  are stopping limits, not expected completion times or guaranteed model counts.
- Cancel further execution of eight pending P4 NB2 carryover slots. Seven have
  no training START; Tian8 s2 has an earlier INVALID attempt and no running job.
  Preserve that failure and cancel only its unstarted retries. The current
  quest4-clean-s3 job finishes normally; the four already-terminal records stay
  unchanged. Failure criterion: any running worker is interrupted, a past record
  changes, or a cancelled slot launches again under P6 or resumed P4 scheduling.
- Keep the TB two-stream target, GPU2 QuANTI drain, TQ-before-QT order, all
  source hashes/484 P6 slot entries, thresholds, batches and incremental delivery.
  No claim that the extension alone changes per-model success probability.
- Before release, verify cancellation membership against actual START/results,
  old-record hashes, unchanged budget origin, exact deadline extension and source
  manifests; register the new plan remotely. Publish P4 cancellation status files
  only after registration, so its existing uploader can deliver the metadata and
  any earlier failed-attempt records without overwriting results.
