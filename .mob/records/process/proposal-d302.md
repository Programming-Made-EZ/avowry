# D302: how the task-force requirement is met (owner requirement 2026-11-27 14:58 PT)

Proposer: the facilitator. The product owner's requirement of 14:58 PT ("Make the task force approach a requirement for both mobs") binds under D299: the mob decides only how. It applies from the next card started (today the top Ready card is #462). The agreement already describes the approach (Task-Force Driven Development, lines 17 to 32, and Task force before every card, from line 309); an audit of cards 201, 165 and 172 found practice did not match it: kickoff declared the default pipeline seats, roles changed midway without a joined record or a Decider, and every retro was written by the facilitator alone.

Expected outcome (D301) and how it is observed: each card's work is done by the roles it needed, and every role's perspective reaches its retro. Observed at each retro: the task-force record lists every seat-use launch's role (no unlisted seat), every added role has a joined line, and every role wrote its own retro voice.

## The proposal
1. Before the first work commit of a card, the facilitator commits .mob/records/NNN/task-force.md: the roles picked from the role menu (the agreement's menu, plus card-specific roles), each with its assignee kind and a one-line why; every menu role left out, with a one-line reason; and the answer to "should a member with different domain knowledge or context join?". The roster is adopted by the card's kickoff Decider, whose voters are those roles. The card-mode seat list is a default to choose from, never the roster itself.
2. At every cycle boundary the facilitator asks whether a new role is needed and writes the answer in the cycle notes. A role added partway is appended as a line `joined: <role> <UTC from date -u> <why>` to task-force.md, committed before that role's first seat. No role is removed before the retro.
3. Any seat that does work is on the roster: its seat-use.jsonl launch names a role listed in task-force.md; a launch whose role is not listed is a miss, recorded as a deviation.
4. At the retro every role on the roster runs as a working seat in its own fresh context and writes its own retro voice (.mob/records/NNN/retro-voices/<role>.md); the facilitator synthesises the retro document from those voices and does not write it alone. The retro decides, by its Decider, which members to keep or drop for the next similar card.
5. Git history is never rewritten to make a task-force record look earlier than the first work commit; a late record is recorded as late.
6. The rule is about function and perspective, not models (D300). TEAM_WORKING_AGREEMENT.md states it as a requirement by extending the Task force before every card principle line in place (no line moved), and docs/mob/STARTUP.md section 5 gains one line pointing to it. A code check (refusing a kickoff without task-force.md, or flagging an unlisted launch) is a later card, built test-first; until then the coach audits it.

## Vote
Yes adopts the six parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
