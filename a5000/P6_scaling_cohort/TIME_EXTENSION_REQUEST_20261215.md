# P6 execution-time extension — 2026-12-15

User instruction: “예삳ㅇ소요시간은 더 늘려도 괜찮아, 만약 tinyimagenet에서 학습이 잘안되면 에폭수라든가 파라미터를 변경하면 될것 같아?”

Implement the execution-time extension first: cumulative worker limit 810 → 1,500 hours; wall limit from the original budget origin 6 → 9 days, moving the deadline exactly 72 hours to 2026-12-19 11:01:41 UTC / 20:01:41 KST. The budget origin and already charged time stay unchanged. Full-attempt wall allowance 36 → 72 hours; smoke remains one hour. These are stopping limits, not completion promises. Retain GPU cap2, 1,024MiB headroom, disk100GiB, TQ-before-NP-before-QT and incremental Drive delivery.

The user's later instruction supersedes the time limits retained by MAIN_DECISION_20261214.md. It does not request weaker validity thresholds or detector-guided model selection. Preserve all existing results and attempt histories.

Already-running workers loaded a fixed SIGALRM and stage wall allowance. A new campaign plan cannot retroactively change their in-memory timers. Verify a narrowly scoped timer update on a disposable CPU process before attempting any live update, and record PID/start identity and old/new timer readings. If the container lacks the necessary process-debug permission, prepare a host-side procedure and state that the live timer is not yet extended. Do not claim activation solely from a plan-file edit, restart an active attempt from scratch, or modify its weights/optimizer with a debugger.

Investigate existing Tiny Tian training histories and source configuration before selecting a bounded recipe experiment. Record the distinction between extra execution time and extra optimization epochs. Any changed training recipe gets a separate prediction, source/version and lineage; do not retroactively relabel old failures or mix an adapted recipe with unchanged-paper results. No detector/baseline execution or reopening of final QuEST8 tensors is requested.
