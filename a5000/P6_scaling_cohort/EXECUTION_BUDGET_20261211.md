# Apply the 2026-12-11 06:04 UTC carryover/budget addendum

Authority: REQUEST.md at ef7320aa and the user's instruction to apply the latest
commits if there is no major issue. Prediction was committed before activation.

- Preserve the original BUDGET_START and all charged worker time. Change the
  cumulative limit from 600 to 750 worker-hours and the wall limit from 4 to 6
  days: 2026-12-16 11:01 UTC / 20:01 KST. The first limit reached still stops
  generation; completed-artifact delivery continues. This is a ceiling, not ETA.
- Preserve the running P4-NB2-tiny-quest4-clean-s3 attempt and normal delivery.
  Preserve all four terminal carryover slots. Cancel pending quest4 s4–s6 and
  tian8 s2–s6 execution. Tian8 s2 has one earlier INVALID attempt; preserve that
  failure and cancel only its unstarted retries. Seven others never started.
- Keep all 13 carryover definitions for audit, adding an exclusion overlay for
  the eight cancelled slots. After remote registration, publish cancellation
  statuses in the P4 run so both P6 and any resumed P4 scheduler skip them. P4's
  existing uploader delivers these statuses and the earlier failed attempt.
- Keep the 484 P6 definitions and training sources unchanged. Reuse the existing
  source-identical CPU evidence and rerun the 22 scheduler checks. Preserve TB
  target 2 (authorized 2–3), GPU2 drain for Tiny QuANTI, TQ before QT, conditional
  spares, resource rules, and every ongoing worker. Add no architecture.
- Register plan_v11 remotely with immutable copy and download verification.
  Reload only the supervisor; release owned launch/upload holds after checking
  plan and controller hashes. Do not reset existing attempts or overwrite old
  results, predictions or remote files.
