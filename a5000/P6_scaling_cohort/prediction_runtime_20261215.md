# P6 v20 runtime extension predictions

Registered before implementation tests or timer maintenance, under the explicit user instruction in TIME_EXTENSION_REQUEST_20261215.md.

Prior observation: shared-GPU QuANTI dual s1 attempt2 has completed42/50 paired epochs and needs about4.8h at its recent speed, while its36h alarm has about2.5h remaining. The other shared QuANTI attempts can also exceed36h in total, though each200-root/50-paired stage may fit its current stage allowance. Full QuANTI checkpoints are written after the stage loop; arbitrary interruption would lose the in-memory paired state. A campaign budget edit alone does not repair this timer.

1. Immutable plan_v20 preserves all580 slot specifications, source manifests, attempt ordinals, source qualification, budget-origin hash and priorities. Only execution limits become1500workerh/9days/72h per full attempt. Deadline shifts exactly72h. A mismatch blocks activation.
2. CPU tests verify default36h backward compatibility, registered72h admission, unchanged1h smoke, absolute-deadline clipping, PID-bound live-limit records, and fail-closed rejection of unrelated/reused processes. New attempts and supervisor use the registered limit consistently. Remote registration must match before new admissions resume.
3. A disposable CPU alarm process is used to qualify any optional live timer helper. Verify original alarm, updated remaining timer and normal progress afterward, without reading/modifying tensors or Python training state. Capability denial is a recorded limitation, not a successful extension. Do not bypass container/host security restrictions.
4. Live workers stay running. Only a verified live timer change allows a record saying that worker's old alarm is extended. Preserve old START/result/source files. Training arithmetic/epochs/selection remain unchanged in v20; recipe diagnosis is separate and initially uses only existing metadata/source.

No prediction of attack validity improvement is made for additional wall time alone. Complete-stage runtime and future accuracy remain unconfirmed until real attempts finish.
