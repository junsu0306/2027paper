# Priority TinyImageNet QuEST8 prediction, 2026-12-10

Registered before the first extension GPU smoke or training. The user's explicit
two-model priority instruction authorizes the scope in TINY_QUEST8_REQUEST.md.

- Engineering prediction: the existing H1 W8A8 arithmetic accepts the native
  64x64/200-class graph and passes strict FP export/reload parity. The source
  quantizers report 8-bit weights and activations on every Conv/Linear layer.
- Generation prediction: at least one of the two independent slots becomes VALID
  within three attempts; the requested target is two VALID models. This is an
  untested dataset port, so two successes are not assumed.
- Falsification: zero VALID slots after all registered attempts falsifies the
  generation prediction; any graph/quantizer/export failure rejects the route
  until the engineering issue is diagnosed. An elapsed campaign limit is reported
  as budget interruption, not as a completed failure of the generation prediction.
- Do not tune losses, accuracy floors, ASR gates or schedules after results.
  Retain all outcomes and compare final counts with these statements in LOG.md.
