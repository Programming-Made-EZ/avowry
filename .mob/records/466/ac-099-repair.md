# Card 466: repair of coach FAIL AC-099 (written 2026-11-28T11:22:31Z from date -u)

## What happened

After the D309 kickoff verdict (about 10:45Z) the facilitator ran the architect (launched 10:44:16Z), the red and the green with its fix, writing cycles.jsonl lines 121 to 128, and woke the coach only once, after line 128 (11:01:30Z). Each seat after the architect was launched on the 10:28:37Z cycle-start probe instead of a probe of its own.

## Root cause

The facilitator read D308's "the facilitator starts that step in the same turn as the record's commit", together with D305 and D307, as the rule for what follows a record, and treated the coach wake as a step-boundary check (it had been run at the kickoff and was planned for after the green) rather than a per-line one. Cycle-start step 7 already says to wake and wait after each cycles.jsonl line; D308 did not override it, but neither text said how the two fit together, and the facilitator resolved the gap in the direction of speed. Reusing the cycle-start probe came from the same reading: one probe per cycle start instead of one per seat.

## The change

Appended to step 7 of docs/process-wiki/rules/cycle-start.md and to section 7 of docs/mob/STARTUP.md: the D308 "Next:" step starts only after the wake's verdict for the line just written has printed; wake-coach.ps1 -Wait runs after every cycles.jsonl line, never once for several; a seat is launched only on a probe taken for it after that verdict; continuing in the same turn means continuing through the wake, not past it.

## From now on

The next seat (the QA reviewer's revert table on d045107) waits for the coach's re-check of this repair; it will run on its own fresh probe, after that verdict.

## Dispatch's open entry (classed under D299)

The entry "DISPATCH: idle after green records, 23:55 PT 11/27 to 00:45 PT 11/28 (PROPOSAL, open)" is a proposal, not a requirement: it asks for a Decider vote to extend D305 so a harness or system reminder is never answered as a turn's reply and the next step's tool call follows each records step. D308 part (b) adopted the "Next:" half; the reminder half is taken to the next Decider (card 466's retro, or sooner if Dispatch asks), together with this repair's rule.
