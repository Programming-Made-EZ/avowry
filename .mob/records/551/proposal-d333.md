# D333: a stop-the-line card that interrupts an open card names it in its trail, and the order rule compares its evidence with the record before the interrupted card

Proposer: the facilitator, on the refused push of 47aa2ae (2026-11-30, .mob/records/551/trail-order-conflict.md) and the coach's 16:40Z verdict.

Why: the record check (scripts/mob_process.py, previous_record) requires each card's evidence to be later than the trail record committed just before its own, which assumes one card at a time. Card 551 was a stop-the-line repair that ran while card 536 was open (536's retro push was what it unblocked), so 551's evidence predates 536's trail record whichever order the two records are committed in; no honest trail for 551 passes. LEGACY.json cannot take it (a frozen, pinned list of cards closed before its cutoff). The rule's purpose, one card at a time, still holds for every other card.

## The proposal

1. A card is filed, ranked first among the Ready cards: a trail record may carry an optional field "interrupts": <card number> for a stop-the-line card that ran while that card was open; for such a record the order rule compares the evidence with the record committed before the interrupted card's record (not with the interrupted card's own), and the field is refused unless the interrupted card's record exists and the stop-the-line card's issue was opened after the interrupted card's kickoff. Test-first, with a test that card 551's draft trail with "interrupts": 536 passes and the same trail without it is refused.
2. That card is the first D329 trial card (driver, navigator and two observers per step with Live-review trailers, D328 Feature and Epic), ahead of card 548; card 548 follows it.
3. Card 551 stays open (In Progress) until that card is Done; then its draft trail moves to .mob/records/551.json with "interrupts": 536, the check passes, the Done push passes, and only then is its issue closed.

Expected outcome (D301): card 551 closes with an honest trail that the check accepts; no other card's order check changes (the existing tests of the order rule pass unchanged); the next stop-the-line card names the card it interrupts at kickoff.

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
