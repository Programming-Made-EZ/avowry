# Card 466: D310 record notes (coach WARNs AC-126, AC-127; written 2026-11-28T13:22:38Z from date -u)

- AC-126: the D310 proposal (commit 984da2b) got no cycles.jsonl line and no coach verdict before the voters were seated; the line and the wake came only after the ballots (a1d6c70). This card's bundles each had their own line first. The existing rule (cycle-start step 7: every commit gets its own line and a wake before the next step) covers a Decider proposal too; step 7 now says so in a clarifying sentence, and the retro records the miss.
- AC-127: the heavy lock was taken and released for the vote; its check, acquire and release lines, as written by the vote script, are now committed beside the ballots (d310-ballots/heavy-lock-lines.txt), copied unchanged.
