# D296: card 201's process improvement pick: fast-forward-only card merges, and the gate rebuilds the CLI first

Proposer: the facilitator, from card 201's retro (docs/retros/card-201-2026-11-27.md, "Process improvement pick"), under the owner rulings of 2026-11-27 08:49 and 10:02 PT (process choices go through the mob's Decider).

What happened on card 201: the facilitator merged card-201 into main with a merge commit (81f888c), so the merged tree had never been gated (coach FAIL AC-020); the first gate on main then failed 132 acceptance tests only because the main checkout's built CLI was older than its sources.

## The proposal
From the next card on, the facilitator's merge and gate steps are:
1. Merge main into the card branch first (the card's worktree), then run the gate on the card branch's tip, then fast-forward main to that tip (`git merge --ff-only`). A merge commit on main is never made for a card; if the fast-forward is refused, main is merged into the card branch again and the gate is run again.
2. Every gate run starts with `dotnet build src/Avowry.Cli`, then `dotnet test Avowry.sln --filter "Status!=Pending"`, and the gate record shows both lines.
These are facilitator steps recorded in each card's gate record; the agreement and CI text change only through card #446 (test-first), which this decision does not pre-empt.

## Vote
Yes adopts the two steps as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
