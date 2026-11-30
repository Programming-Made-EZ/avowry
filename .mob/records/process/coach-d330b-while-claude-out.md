# Mob application of D330 (b) while Claude is out (2026-11-30T02:51Z)

## Situation

Claude's 5-hour limit is active (probe_all 2026-11-30T02:45:31Z: reset about 21:10 PT). wake-coach.ps1 -Wait after cycle process-d330-1 (58323c2) started coach session 81bc3b2d in state=blocked on the Claude limit.

## Ruling

D330 (b) lets the coach use a smaller Claude model or another service while Claude is out. Dispatch configures the coach; the mob records what runs.

## What the mob does now

1. This note is committed before D328 and D329 Decider runs.
2. Decider votes use only non-Claude services (picker with claude ranked last per D327; claude probe unavailable).
3. Cycle lines are still appended; wake-coach.ps1 -Wait is still called. While the coach cannot audit, the facilitator does not treat a blocked coach session as an open FAIL unless findings.json or the inbox has one.
4. Dispatch is asked (via this record and the handoff note) to restart avowry-coach on an eligible non-Claude service or a smaller Claude model when the limit lifts, so audits resume.

## Reversal

Delete this note when the coach audits again on its normal service without the limit.