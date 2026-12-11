# Apply the 2026-12-11 TinyImageNet priority addendum

Authority: REQUEST.md addendum 2026-12-11T05:39Z, commit a7fc186d, and the user's
instruction to inspect latest commits and proceed if there is no major issue.
Repository fast-forwarded to c6c71b80. No detector/baseline work runs here.

The immutable plan_v10 keeps all484 slot records, source trees, successful and
failed results, original predictions, thresholds and budgets. It changes queue
admission and adds a receiver-usage overlay only.

1. Preserve every running GPU worker, including all three C100 improvement arms.
2. Maintain **two TB workers** when admissible, within the requested2–3 range.
   Count the route smoke as a temporary TB reservation. Refill these two places
   before admitting lower-priority work. Prevent smaller jobs from repeatedly
   occupying the capacity needed to reach two TB workers. Existing resource and
   source/smoke gates still apply. TB no longer waits for P4/NB2 or QCB completion.
   TB's12000MiB estimate and batch128 remain unchanged; two concurrent jobs may
   require different GPUs. Three TB workers are not assumed to fit alongside QCB.
3. Reserve **GPU2** for native Tiny QuANTI by admitting no new small jobs there
   while its current workers finish. GPU2 has no current C8D/C8I arm, and this
   leaves GPUs0/1/3 available for the TB streams. Launch a QuANTI smoke/full worker
   only after the GPU is empty and20500+1024MiB fits. Keep the reservation for
   pending main QuANTI work; release it when only ineligible spare jobs remain.
   No existing worker is stopped and no batch size is reduced.
4. Order new admission: C8 arms, TB refill, native Tiny QuANTI, other TQ,
   remaining QT, P4 carryover, conditional spares. TQ/TB no longer wait for NB2.
   New QT work waits for the effective main TQ cohort; P4 carryover waits for
   effective TQ and QT. Existing QT/P4 jobs continue. Superseded and cancelled
   records never satisfy or enlarge a new cohort.
5. C100 seed-only retries remain held until all three improvement arms terminate,
   then follow the later QT priority and receiver shortfall limit. Interpret
   R18 approximately3 as **three additional RQT successes after the existing one**
   (RQT/RQTX total target4), and VGG as total1. Include active full attempts in
   quota reservations to prevent simultaneous overshoot. Keep all old slot IDs;
   after the target is met, unused entries are SKIPPED_CONDITION. C8D/C8I remain
   separately reported experiments, not silently substituted into the QT ledger.
6. Receiver used T8/T8F for design. Register a dated exclusion overlay; do not
   overwrite existing exported partitions or Drive files. T8 s1/s2 cannot fill
   any TQ QuEST8 slot. All six independent TQ QuEST8 requests remain.
7. Preserve96h/600 worker-hours,36h/full attempt, cap3/GPU,1024MiB GPU reserve,
   100GiB disk reserve, all scientific gates, incremental immutable rclone uploads.

Verification before release: queue tests for TB refill/cap, no NB2 gate on TQ/TB,
GPU drain/release, no duplicate QuANTI workers, TQ-before-QT, P4-after-QT/TQ,
receiver quota reservations, T8 exclusion without TQ substitution, and unchanged
source manifests/484 slot records. Reuse existing source-identical CPU proofs;
new routes must still pass their own previously required GPU smoke. Register the
new controller/plan remotely before releasing launches. Existing GPU workers
need no restart.
