# D332: a dated exception for card 551 only (the repair that unblocks every push): one red seat and one green seat, a non-author review before the push, and the D329 trial starting with card 548's kickoff

Proposer: the facilitator, on coach WARN AC-330 (2026-11-30 06:45Z): card 551 is the first card kicked off since D329, so the trial (four seats per step, Live-review trailers) and D328's Feature and Epic fields apply to it; the coach asks for the trial or a dated exception through the Decider or the owner.

Why an exception: every push is refused until card 551 lands (coach WARN AC-328; card 536's retro push 052144b was refused because the retro check's card-number limit counts only closed issues), so the line is stopped; the trial's tooling (staged-diff observers, Live-review trailers, the commit-msg hook card) does not exist yet and would take hours to set up for a one-line fix.

## The proposal

1. Card 551 only, dated 2026-11-30: its red step is one test-author seat and its green step one developer seat, each committing its own step through the hooks, as the committed prompts (.mob/records/551/prompt-551-red.md and prompt-551-green.md) say; this proposal and the card text serve as its kickoff and slice (one criterion per cycle; cap 1 cycle each).
2. Before the push, a non-author reviewer seat from the picker (read-only) reads the red and green diffs and the test run and answers ACCEPT, DENY or CHALLENGE plus one line; the push waits for no standing DENY and every challenge answered, and the verdict is committed as a record.
3. Card 551's Feature and Epic (D328) are named in its record ("Feature: the pre-push process check; Epic: push on commit") and added to the issue when its Tracker issues exist.
4. The D329 trial starts with the kickoff of card 548, the next card, and runs for three cards from there; card 551 does not count as a trial card.

Expected outcome (D301): card 551 lands within two hours of this decision, pushes through the hook succeed again (the push log shows rc 0 for 052144b and what follows), and card 548's kickoff record shows the D329 seats.

## Vote

Yes adopts the four parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
