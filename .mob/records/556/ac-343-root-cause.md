# Card 556 AC-343 root cause

Finding: AC-343 / CC-009. Rule: every completed step and push appends a cycles.jsonl line naming that commit, then wakes the coach. A completed step or push without its line is a FAIL.

Evidence: FIX-3 completed in 2fad351 at 23:19:03Z and its push ended rc 0 at 23:20:44Z. cycles.jsonl still ended at line 379 (`556-fix3-launch`, sha 2e74751) when the coach audited at 23:21:15Z.

Root cause: "never once for several" was applied as "do not write the next cycle line until the previous wake returns." The launch line 379 was written at 22:50:26Z; its wake was deferred while the FIX-3 seats ran, then the FIX-3 commit was pushed at 23:20:44Z still without a line, so the coach would not be asked to audit two unaudited lines in one wake. The correct rule is: write the cycle line immediately after the work boundary (after the commit, before the push); then wake sequentially, one wake per line, never one wake covering several lines.

Repair: history is not rewritten. Late cycle line 380 (`556-fix3`, sha 2fad351, ts 2026-11-30T23:29:08Z) is marked LATE. `scripts/check-cycle-line.py` at pre-push refuses a push whose HEAD sha is not on cycles.jsonl and saves the result.

Next: a later completed step whose cycle line is omitted is refused at pre-push.
