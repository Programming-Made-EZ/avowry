# D331: card 536 retro pick: a timed card's contract table is built from a committed profile of the whole function and the value types each call receives

Proposer: the facilitator, from card 536's five retro voices (.mob/records/536/retro-voices/; the retro docs/retros/card-536-2026-11-29.md). Three voices pick this (the architect, the developer and the product manager); two pick finishing QA's boundary tests before the refactor, which D308 and D310 already require.

Why: on card 536 the slice scoped only the record reads, so the first green still took 186.7 s and criterion 1 needed Amendment 1 and a second cycle; the merge-base, show and rev-parse calls had been in the function all along. The annotated-tag behaviour was not a row of the contract table, so its departure surfaced only as a coach WARN after the green (AC-262) and B1 found today's crash (card 541).

## The proposal

1. For a card whose criterion bounds time (a "make X faster" card), before the red the architect or the developer profiles the whole function the criterion bounds and commits the profile with the slice: every external call (git, a subprocess, a network call) by name and count, and its time.
2. The slice's contract table (D312) then lists every call in the profile and, for each, every value type it can receive (for example an annotated tag, a missing object, an author date different from the committer date), before the scope window and the caps are fixed.
3. Written as a process hypothesis in the agreement's Experimental section (D317): hypothesis, a contract table built from a committed profile leaves no scope amendment and no late behaviour departure on a timed card; metric, scope-widening amendments and post-green coach WARNs about behaviour departures per timed card; check, the slice record and the coach's findings on the next two timed cards; the next retro keeps, revises or drops it.

Expected outcome (D301): on the next two timed cards, no slice amendment widens the scope window, no coach WARN after the green names a departure from today's behaviour, and the profile is committed with the slice.

## Vote

Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
