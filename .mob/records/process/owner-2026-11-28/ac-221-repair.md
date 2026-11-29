# Repair of coach FAILs AC-221 and AC-222 (written 2026-11-29T00:04:36Z from date -u)

## What happened

Four owner and Dispatch entries were filed in the inbox between 12:12 and 13:20 PT (20:12Z to 21:20Z): corrective checklists (12:12), push on commit with flags and topic routing (12:25, with PUSH RULE CONFIRMED at 13:15 PT), the backlog audit (12:31) and the push blocked by a stale MOB.md (13:20, "fix first, before anything else"). The facilitator read the inbox at card 467's cycle start (16:59Z, 0 open) and then not again until after card 467's Done (22:03Z): the four entries were first read at 22:04Z. Twelve commits waited up to 1 h 41 min after the confirmation, and the facilitator then asked Dispatch to confirm the push in chat instead of acting on the 13:20 entry.

## Root cause

The inbox was read only at cycle starts (STARTUP and cycle-start step 1), not at every cycle line, so entries filed during a card waited for the card's end. The coach also missed them at its audits from 20:18Z to 22:03Z (its own coach error). Asking Dispatch for a chat confirmation of a push already confirmed in the inbox in the owner's own words added a further 34 minutes.

## The change

- Rule, appended to step 7 of docs/process-wiki/rules/cycle-start.md and section 7 of docs/mob/STARTUP.md: At every cycles.jsonl line, before the wake, the facilitator runs inbox_open.py and records its count in the cycle's commit message, and reads every OPEN entry that has appeared since the last line; an OPEN owner or Dispatch entry gets a PROGRESS line at the next loop at the latest, and work on it starts before the next card step unless the entry says otherwise (AC-221, CC-002). After every push the facilitator appends a row to .mob/records/push/push-log.jsonl (sha, start, end, duration, exit) and checks that origin/main is ahead 0 or that a push is running (CC-001).
- The duplicate inbox-log rows written while the entries were first logged (four duplicates of today's 22:04Z rows) are removed; one row per entry remains.
- PROGRESS lines are now under the 12:12, 12:25 and 12:31 PT entries; the 13:20 PT entry has had one since 23:20Z.
- .mob/records/push/push-log.jsonl starts with one row per push (the ecf6b40 push, and the 445386d push running now); D315 is proposed (445386d) and D316 (corrective checklists) follows it.
