# Predictions before priority_v10 activation

- Maintaining two TB admissions should begin the normal bank before all QCB/P4
  work finishes, once existing workers release enough memory and a worker slot.
  Failure criterion: lower-priority jobs repeatedly fill available TB capacity,
  or TB still depends on NB2/QT/TQ completion. Report actual wait reasons if
  preserved workers prevent immediate launch; no promised start/completion ETA.
- Blocking new small jobs on GPU2 should eventually make the native QuANTI
  reservation satisfiable without terminating existing jobs. Failure criterion:
  a new non-QuANTI job is admitted while its main reservation is active, or a
  QuANTI job starts below the registered headroom/cap conditions.
- Tiny TQ receives capacity before newly queued remaining QT/P4, while existing
  jobs run unchanged. TB remains capped at the selected two streams and does not
  consume every new worker slot. Source arithmetic and per-model success rates
  are not assumed to improve from this scheduling change.
- T8 design-use metadata must exclude those delivered models from final receiver
  evaluation without counting them toward the six new TQ QuEST8 slots. No past
  result or immutable remote artifact is edited.
- C100 retries may resume only after the registered improvement arms terminate,
  within the updated receiver shortfall and later QT priority. Completed plus
  concurrently reserved successes must not exceed the admitted deficit.
- This is an operational update. No new detector test, threshold selection,
  scientific retuning, seed sweep, budget extension or success guarantee follows.
