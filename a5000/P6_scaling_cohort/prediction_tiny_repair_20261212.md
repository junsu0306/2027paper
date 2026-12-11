# TinyImageNet QuANTI / Ma4 generation repair — 2026-12-12

User authorization: “내가 승인해줄태니깐 수정할수 있느 ㄴ오류는 수정해서 돌려줘”. This authorizes implementation, engineering qualification, smoke, full generation and existing incremental rclone delivery within P6 quotas.

## Scope and prediction
- Preserve all failed records and immutable sources. Replace the 12 main + 2 spare Tiny QuANTI slots and 6 main + 1 spare Tiny Ma4 slots, adding no requested models. Replacement ledger explicitly maps each old slot to its successor; effective TQ remains 48 main. Preserve original seed IDs and targets because these failures occurred in smoke before full training.
- Ma4 failure is a missing TinyImageNet registration in the d6_qcb_ds training registry, reached by matian4_compact. Register the existing 200-class/native64 preprocessing for that route. Predict that actual route dispatch and native64 forward/backward/export now pass.
- QuANTI root completed, but the paired-stage launch check treats the entire estimated process peak as additional memory while the same process already owns CUDA memory. Keep the initial admission rule; for a verified same-process root-to-paired transition count only this PID’s memory on its assigned GPU toward its total reservation. Require free memory >=1024 MiB and free + this process memory >= estimated peak +1024 MiB; reject missing/ambiguous ownership. Record both stages’ checks. Runtime free-memory, disk and wall limits remain enforced.
- Keep batch sizes, epochs, losses, quantizers, class counts, validation splits and validity thresholds unchanged. No seed/threshold search, detectors, baselines or STL10. Changes stay in new frozen run-local sources.

## Qualification and falsification
Before activation, exercise the real Ma4 dispatch through its dataset/graph binding, native64 quantized backward/export, and the QuANTI admission guard with independent-owner/insufficient-free/initial-stage negative cases. Run existing queue/resource/NP tests, preserve the 61 NP registrations and original budget start. Register source hashes/plan/controller via rclone checksum verification. Each of the three repaired route keys requires a fresh GPU smoke with its source hash before full attempts; checkpoint/export failure, OOM, <1024 MiB free or incorrect dataset shape falsifies the engineering prediction and blocks that route. Passing smoke does not imply a valid backdoor model; scientific validity remains the original full-attempt rule.

## Scheduling and reporting
Maintain <=2 workers/GPU, three TB streams when capacity allows, 810 cumulative worker-hours and original six-day deadline. Existing workers continue. QuANTI exclusive GPU admission resumes only after existing jobs on its reserved GPU finish naturally. Record CPU checks, smoke failures/successes, full attempts and remote delivery in append-only UTC LOG.md; upload successful models incrementally. No checkpoint or frozen archive edits.
