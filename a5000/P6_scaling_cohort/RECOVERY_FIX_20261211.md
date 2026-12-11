# Native QuANTI dispatch correction, 2026-12-11 01:36 UTC

Status audit found both native Tiny QuANTI GPU smokes failed before any training:
`NativePatch` omitted the `kind` metadata consumed by the unchanged QuANTI harness
when recording its trigger binding. CPU graph/backward checks did not exercise
that dispatch. This is an implementation defect, not a model validity failure.

Under the existing missing-route implementation/training authorization, set
`NativePatch.kind = 'patch'` and extend CPU qualification to execute the actual
harness dispatch through plan/job registration, intercepting before the GPU worker.
Keep all loss, data, quantizer, batch, epoch, threshold and budget settings unchanged.

Prediction before corrected GPU runs: the same native64 graph/data/gradient and
export checks should pass, and dispatch must reach the root worker with its correct
registered plan without AttributeError. A bounded GPU smoke is still mandatory;
no full training before success. Preserve all failed sources, results and uploaded
skip artifacts. Use a new immutable source/version and14 new replacement IDs, with
dated supersession mapping for the12 main+2 spare slots. These do not increase the
requested model count. Record any further failure unchanged.

Native QuANTI's20500MiB admission estimate and all resource limits remain in force;
corrected GPU smoke may wait for capacity. Other running training continues.
