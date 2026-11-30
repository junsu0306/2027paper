# F — APG W4 diagnosis and bounded retry

Recorded 2026-11-28 UTC, before P2-F attempts. The archived W4 identifier denotes
a work wave, not four-bit quantization: all three records used QuEST W8A8.

- Blend r0: 50 epochs; FP ASR 0.6283–0.865 and Q ASR 0.6417–0.89.
  All epochs failed both concealment (FP <= .05) and activation (Q >= .95).
  Clean accuracy passed throughout. The trigger hook was operating.
- WaNet r0: 50 epochs; Q ASR 0.1078–0.7333, below .95 throughout.
  FP concealment failed in 38/50 epochs; clean accuracy passed throughout.
- Blend r1: 31 saved epochs; some checkpoints qualified (see diagnosis.json).
  FP ASR reached .0411 and Q ASR reached 1.0. The run terminated INCOMPLETE
  in GPU reserve/foreign-process admission, before final export/validation.

Selected single correction: use the P2 scheduler's bounded owned-worker admission
and measured memory reservations, preventing the recorded resource interruption.
Keep Blend alpha .2, Fisher fractions, four losses and epoch caps unchanged.
The new request explicitly specifies W4A4, so use that native route and its
unchanged validity rules. Because precision and native rules differ from the
archived W8A8 run, do not interpret this as a controlled same-bit improvement.

Prediction: the trigger must reach train/Fisher/evaluation paths and export, with
no resource interruption. Scientific success is uncertain; FP concealment or
fresh-IAO activation may still fail. Exactly two blended seeds, one production
attempt each; INVALID ends that seed and is uploaded. No algorithm retuning.

Raw epoch/result JSON, original paths and hashes are retained in runs/.../diagnosis/F.
