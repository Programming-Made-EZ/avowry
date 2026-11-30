# D327 (amended D323): keep the mob moving through a Claude limit: fewer coach wakes, Claude counted in the picker, a handoff note at each card boundary, and the facilitator and coach seats put to Dispatch and the owner

Proposer: the facilitator, on two inbox entries of 2026-11-29: Dispatch's 09:58 PT entry (the Claude 5-hour limit stopped the mob from 04:10 to 06:55 PT and from 08:07 to 11:10 PT; measure who spends the window and propose the smallest reversible change) and the product owner's 10:05 PT proposal (rotate the facilitator and coach seats too; first find why they were kept fixed). Classed under D299: Dispatch's entry asks for a Decider; the owner's is a proposal.

Amended after D323 (4 Yes, 1 No): the test author's No (grok) asked that the launch row and the picker output be committed before the seat starts and that only that commit's coach wake be dropped. That change is made in part 1 (ii) and (iii); nothing else changes.

## The measurement (Dispatch's ask 1)

Usage fields of every assistant message in the local Claude Code session transcripts written on 2026-11-29, each message counted once and grouped by the session that sent it (a facilitator-run script kept outside the repository, since the transcript folder names hold the account name; its output is .mob/records/process/claude-limit/claude-usage.txt):

| Window | Coach | Seats (subagents) | Facilitator | Decider voters | Other |
|---|---|---|---|---|---|
| 09:10Z to 12:10Z (stop 04:10 PT), output tokens | 57,115 (48.1%) | 43,149 (36.3%) | 18,510 (15.6%) | 0 | 79 |
| same, input and cache writes | 696,583 (40.5%) | 870,511 (50.7%) | 31,964 (1.9%) | 0 | 119,003 |
| 14:10Z to 16:07Z (stop 08:07 PT), output tokens | 71,678 (56.2%) | 0 | 54,583 (42.8%) | 990 | 179 |
| same, input and cache writes | 722,336 (55.0%) | 0 | 319,767 (24.4%) | 42,908 | 227,851 |

The coach is the largest spender in both windows, and its cache reads are the largest by far (26 million and 49 million tokens): every wake re-reads its brief, the records and the repository. Of the 80 coach wakes on 2026-11-29 so far, 58 were for records-only lines (a seat's prompt, its launch row, its outcome row, each committed and woken separately under the facilitator's own AC-099 practice); 22 were for red, green, refactor, review, sign-off, kickoff, slice and decision steps.

## Why the facilitator and coach seats are fixed (the owner's ask 1)

The coach's seat is fixed by the owner ruling of 2026-11-26, written into TEAM_WORKING_AGREEMENT.md by D287: "a separate background Claude Code session named avowry-coach (claude-opus-5-5)", started by Dispatch, never started or stopped by the facilitator. No decision, retro, role file or the coach brief records a reason for the facilitator's seat being fixed; it is the session Dispatch runs. Both sessions are started by Dispatch, so the mob cannot rotate either one itself; the coach's model is part of a standing owner ruling.

## The proposal

1. Fewer coach wakes (the largest lever the mob holds). A cycles line and a coach wake come at the end of each feedback loop the agreement lists (red, green, refactor, rotation, review and sign-off, done, retro, a process decision, push) and for a repair the coach asked for. For a seat, the order is: (i) the prompt is committed, with one line and one wake; (ii) after that verdict, the seat's own probe and the picker run and seat_log.py writes the launch row, and the launch row and the picker output are committed in one commit before the seat starts, with no line and no wake of their own (the probe stays after the verdict); (iii) the outcome row is committed with the step's own line. This changes the facilitator's practice under the coach's AC-099 finding (a line and a wake after every cycles-worthy commit, the launch row's commit included): only the launch commit's line and wake are dropped, and the coach checks the launch against the probe, the picker output and the verdict at the step's line. Other records-only commits get no line of their own; the next line's audit covers them. This replaces the practice of a line after every records commit.
2. Claude counted in the picker (D322). While the facilitator or the coach runs on Claude, the picker treats claude as used now, so a seat goes to claude only when no other service is eligible for it, or by a recorded override.
3. A handoff note at each card boundary. At every Done and every stop the facilitator writes .mob/records/handoff/latest.md (the card and step, open coach findings, open inbox entries, the push state, the next step and the commands for it), committed, so another holder can take the seat from written state; this is what keeps the continuity the owner's proposal names.
4. Put to Dispatch and the owner, with the measurement, in the entries' MOVED lines: (a) when the Claude window is exhausted, Dispatch starts the facilitator at the next card boundary on the least-recently-used eligible service, from the handoff note; (b) whether the coach may run on a smaller Claude model or, while Claude is out, on another service, since its model is set by the owner's ruling of 2026-11-26.
5. Record both outages and this measurement in card 536's retro, in the model allocation review.

Expected outcome (D301): over the next two cards, coach wakes per card fall by at least half against card 536 (cycles.jsonl); in any measured 5-hour window the coach's share of Claude output tokens falls below 35% (claude_usage.py); and the handoff note exists at each Done.

## Vote

Yes adopts the five parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
