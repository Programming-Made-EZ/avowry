# D307: after a card's Done, start the next card's cycle-start in the same turn

Proposer: the facilitator, taking Dispatch's proposal of 2026-11-27 23:15 PT (classed a proposal under D299) to a Decider. What happened: after closing card 462 and posting D305 at 10:39 PM PT, the facilitator ended its turn having named card 463 as next, and sat idle until woken at 11:05 PM PT; nothing was waiting on the owner. It is the same failure D305 names (ending a turn while work is ready), at the end of a card instead of after a seat.

Expected outcome (D301): no idle gap between a card's Done and the next card's cycle-start when nothing waits on the owner; observed at the next Done (the next cycle-start's probe and inbox read follow the Done commit within minutes, with no wake from Dispatch).

## The proposal
1. After a card is Done and its records are committed, if nothing is waiting on the owner and no hold stops it, the facilitator starts the next Ready card's cycle-start (inbox, probe, the live top-5 snapshot, the task force) in the same turn instead of ending the turn.
2. The turn ends only when the owner is needed, a hold or an open coach FAIL stops the line, or every Ready card is blocked; the report then says which.
3. The rule is written beside D305's line in docs/mob/STARTUP.md section 7 and appended to step 7 of docs/process-wiki/rules/cycle-start.md (no new line).

## Vote
Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
