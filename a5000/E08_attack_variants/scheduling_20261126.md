# 2026-11-26 UTC scheduling correction

The user authorized proceeding with available variants while failed variants
are deferred. At inspection, three GPUs were idle because the queue required
every slot in batch 1 to finish before admitting any later batch. QuEST
bnfrozen had failed both smoke attempts, leaving batch 1 unable to finish.

The scheduler now chooses the earliest runnable slot across all five batches.
A running slot or a failed smoke gate allows the next eligible slot to use an
available GPU. Each variant's smoke check, registered seed/target calculation,
four-attempt limit and scientific predictions continue to govern its runs.
Existing failed attempts remain available for review and delivery.

Expected operational result before restarting the supervisor is that the
three idle GPUs start Tian orig, actquant and alllayers smoke jobs while the
existing QuEST worker finishes. If those smoke jobs pass, their full training
should start automatically. The regression check must cover an early failed
gate, an earlier running slot, and another seed sharing an active smoke job.

Batch completion and upload eligibility are evaluated independently for each
batch. Deferred slots remain visible as BLOCKED_SMOKE in status output.

## Additional resource instruction before restart

The user requested two workers per GPU. Expect up to eight active jobs across
four GPUs, conditional on free memory and runnable slots. Admission reserves
the incoming harness peak, full active-worker peaks and 1,024 MiB against
measured free memory. Regression checks cover the two-worker bound, insufficient
headroom and independent GPU admission. Workers are tracked by PID so restart
can adopt multiple workers on the same GPU.
