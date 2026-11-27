# D291: the order of card 201's closing steps and the 08:48 PT owner ruling's work

Proposer: the facilitator, on Dispatch's instruction (wake-facilitator-2026-11-27-0848-0849.txt) and under the 08:49 PT owner ruling (the mob settles process questions by Decider). The owner's 08:48 PT ruling asks for three pieces of work now: (a) file the stranded follow-ups of retros 165, 169, 171 and 172 as board cards, then re-rank the board with a committed re-rank record under .mob/records; (b) build the retro, re-rank and top-card checks test-first, red, green and refactor, with a coach audit for each; (c) the coach-side checks, which Dispatch adds.

State now: card 201 is merged on main (local, not pushed), gated, reviewed and signed off; its records step (D-record, trail record, MOB.md regenerated) and its retro are not done, and the coach checks them next. Card 201 has its own follow-ups (follow-ups.md: review-3 findings 1 and 2, the 15 older Python failures, the gate not rebuilding the CLI).

## The proposal
1. First, finish card 201 in one pass: the records step, then the retro. The retro files card 201's follow-ups and the stranded follow-ups of retros 165, 169, 171 and 172 together as board cards, each with a rank set when it is created, and ends with one board re-rank and its committed re-rank record under .mob/records (this is part (a) of the 08:48 ruling). Card 201 then moves to Done.
2. Then build part (b) test-first as cards in the re-ranked order, one red, green and refactor at a time, each step a cycle with a coach audit: a done-retro.md line requiring each follow-up to be a #id or "none: reason"; a pushed-retros gate; kickoff_check refusing unless a re-rank note is newer than the previous retro; the declaration recording the picker output (card, rank, top 5 Ready) with kickoff_check comparing it with the live board; a rank set at card creation; process picks carried to a numbered Decider.
3. The push hold stands throughout; nothing is pushed and check-ci-main is not run until Dispatch lifts it.

Why this order: card 201 is the one card in flight (WIP of one), its retro is the place where follow-ups become cards and the board is re-ranked, so doing (a) inside that retro files every stranded follow-up and re-ranks once instead of twice, and part (b) then starts from a ranked board.

## Vote
Yes adopts this order. A No names the one change to the order it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
