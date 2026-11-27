# Card 201 deviation record (facilitator, 2026-11-27 about 04:00Z)

## What happened
The facilitator read the inbox at 02:47Z (18:47 PT), acknowledged the 18:47 PT resume ruling at 02:50Z, and did not read the inbox again at any later card 201 boundary (kickoff cb8a85e, the D286 vote, slice 2cd98f4, red 8826d70, green d8f5e0b, the QA review, red round 2 9698716, green round 2 41e7220, red round 3 9bee835) until Dispatch's stop at about 03:41Z. Two owner rulings written to the inbox at 18:48 and 18:52 PT were therefore missed:
- 18:48 PT: Claude is an equal driver, not last resort (superseding the conserve-Claude wording).
- 18:52 PT: grok and cursor-agent at most ONE seat each per card, never the primary or typing driver, only when no claude, agy, codex or qwen seat probes ok, with the reason in the seat log.

## Effect on card 201
- grok held three seats: the D286 architect and coach ballots and the red writer seat (ctx-201r, 8826d70; again for rounds 2 and 3, 9698716 and 9bee835).
- cursor held three seats: the D286 audit-lens and decider ballots and the green writer seat (ctx-201g, d8f5e0b, 41e7220; a round 3 green ran and is uncommitted in wt-201, not used).
- claude and agy probed ok at 02:52:02Z. The declaration and the D286 proposal gave "Claude quota is conserved" and "one Claude seat only, to conserve quota" as reasons; under the 18:48 ruling those reasons were wrong.
- The 19:26 and 19:27 PT rulings (the independent coach, the refusing gates, the agreement amendment) also stayed OPEN past green round 2's launch.

## Cause
The facilitator treated the inbox as a session-start read, not a read at every card and cycle boundary as TEAM_WORKING_AGREEMENT.md requires; no tool refused a kickoff or a seat while rulings were open (the 19:26 PT gate ruling adds that refusal).

## Correction
All four rulings and the 19:24 PT Dispatch note are acknowledged (03:47Z, inbox-log.jsonl). The remaining card 201 seats (the refactor steps, sign-off, retro voices, any re-seating) are staffed to the rulings; the declaration is amended (declaration-amendment-1.json). Whether the done red and green work is re-seated is the mob's decision once the line restarts. The inbox is read, with inbox_open.py, at every card and cycle boundary and before every seat launch.
