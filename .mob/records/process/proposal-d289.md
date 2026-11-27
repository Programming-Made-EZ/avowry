# D289: every qwen seat is a heavy run (checklist step 5; the repair for coach finding AC-012)

Proposer: the facilitator, 2026-11-27 time not recorded; committed 10:19:26Z, on Dispatch's instruction (%USERPROFILE%/.mob-inbox/wake-facilitator-2026-11-27-ac012-go.txt). The breach and its root cause are in .mob/records/process/heavy-lock-breach-2026-11-27.md (259236c): D288's qwen voter ran inside baccaratsim's heavy lock, because qwen_reply.py does not read other mobs' heavy locks and the facilitator did not treat a qwen vote as a heavy run.

## The change
docs/process-wiki/rules/cycle-start.md, step 5 (heavy runs), gains: every qwen seat, including a Decider vote's qwen role, is a heavy run. Immediately before it, the facilitator checks the other mobs' heavy-*.lock files by PID; if one is live, qwen is skipped for that run (another healthy service takes the role, or the run waits); otherwise the facilitator takes heavy-avowry.lock (its own PID and the UTC time) and releases it when the run ends, and both lock lines (taken and released, with times) go in the run's record.
mob-defaults is not changed (its qwen_reply.py gap stays logged as planned item 4).

This vote is the first run under the new step: its qwen role runs only after the lock check, inside heavy-avowry.lock, and the lock lines are recorded in the D289 record.

## Vote
Yes adopts the step 5 text as described. A No names the wording it would change.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
