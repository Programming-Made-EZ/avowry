# Card 536 task force (D302; written 2026-11-29T02:16:54Z from date -u, before the first work commit)

Card: #536, the pre-push process check reads every card record's first commit in one git pass and runs in under 30 seconds (D318: it supersedes #445). Picked as the top-ranked Ready card: the live board read at 2026-11-29T02:07:46Z gave this top 5 Ready:
1. rank 134: (536) The pre-push process check reads every card record's first commit in one git pass and runs in under 30 seconds
2. rank 135: (465) A new card is given a Rank when it is created, so it never sits on the board outside the Ready order
3. rank 136: (468) The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board
4. rank 137: (514) rerank.py's tests pin the page-2 query, the first-page ids and a rate limit on a later page
5. rank 138: (515) The board scripts' gh runner does not retry a rate-limit failure on short waits

The board was re-ranked by Deciders D317 and D318 and at this kickoff (card #538 placed after #530); the re-rank note is .mob/records/rerank/2026-11-29-d317-d318.md, and scripts/check-rerank-note.py exits 0.

## Roles picked from the menu (each a working seat in its own fresh context)

D314 keeps card 467's five roles for the next similar checker card; this card changes a checker's internals (scripts/mob_process.py), so the same roles are picked.

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the records' first commits and dates are read in one git pass with today's rename behaviour kept, the contract table of every git call (D312 (a)), and how output stays identical |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | changes check_records in scripts/mob_process.py, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the change reads local git history only.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: no text changes.
- DevOps: the hook and the CI workflows run the same command and are not changed; the gate measures the push.
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is git's log over many paths at once and its rename following, which the architect settles in the design and the tests exercise in temporary repositories and on today's history; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start: `inbox_open.py` at 2026-11-29T02:07:16Z (from date -u) gave "open entries: 4; unparsed lines: 0" (the 13:20 PT Dispatch entry, open until this card is Done, and three coach findings).
