# D329 (amended D326): the owner proposal's part 3 (amended 15:21 PT), mob involvement: driver-navigator and two observer seats on every TDD step, as a trial

Proposer: the facilitator, on the product owner's 15:14 PT inbox entry of 2026-11-29 (part 3 amended 15:21 PT), relayed by the owner's assistant; full text in mob-defaults' TEAM_WORKING_AGREEMENT.md, section "Outside-in structure and mob involvement", on main at 34e0d5f. Classed under D299 as a proposal, voted by part as the entry allows, because the three parts fit Avowry's agreement differently.

Amended after D326 (4 Yes, 1 No): the product manager's No (grok) asked that seats and wall-clock per TDD step, against today's one-seat baseline, be registered as the Goodhart counter-metric in the experiment and in the expected outcome. Both are added below; nothing else changes.

## Fit with the agreement

Nothing in the agreement matches part 3: no driver-navigator pairing, no observer seats, no Live-review trailer and no commit-msg hook. Today each red, green or refactor step is one seat that writes and commits its own step, reviewed afterwards by QA's revert table and the product manager's sign-off. Part 3 as amended: each step (RED, fix, Blue) is one turn; the driver types and stages but does not commit and the navigator directs; two observer seats from the rotation, each in a role different from the driver's and the navigator's, read the staged diff in the same turn and answer ACCEPT, DENY or CHALLENGE plus one line; the commit happens only with no standing DENY and every challenge answered; the verdicts go into the commit as Live-review trailers naming each observer's role; the commit-msg hook refuses a step with no Live-review trailer; and before an acceptance criterion counts as done, the card's task force reviews its passing acceptance test.

Cost: each step becomes four seats instead of one. Under D322 the observers go to the least-recently-used eligible services, and under D323 they should not be Claude while Claude carries the facilitator and coach, so the trial spreads its cost across the other services.

## The proposal

1. Adopt part 3 as written, as an experiment in the agreement's Experimental section (a process hypothesis, D317): hypothesis, a step reviewed by two observers before its commit catches defects that today reach QA's revert table; metric, defects found per card before commit against those found by QA after; counter-metric (registered before the trial, the Goodhart guard), seats and wall-clock per TDD step against today's one-seat baseline, taken from seat-use.jsonl and the commit times of the last three cards before the trial; check, the Live-review trailers and QA's table on the trial cards.
2. It starts on the next card kicked off after this decision and runs for three cards, then the retro keeps, revises or drops it by Decider.
3. A card is filed for the commit-msg hook that refuses a TDD step commit with no Live-review trailer, test-first, ranked directly after #542; until it is Done the facilitator checks the trailers by hand and the coach audits them.

Expected outcome (D301): on each of the three trial cards every red, green and refactor commit carries a Live-review trailer from two observers in roles different from the driver's and navigator's, and the retro reports the defects caught before commit against QA's after, beside the seats and wall-clock per step against the one-seat baseline.

## Vote

Yes adopts this part as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
