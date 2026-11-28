# Card 467 task force (D302; written 2026-11-28T16:59:48Z from date -u, before the first work commit)

Card: #467, the kickoff refuses unless a re-rank note was committed in or after the previous retro's commit, checked by scripts/check-rerank-note.py from git history only. Picked as the top-ranked Ready card: the live board read at 2026-11-28T16:59:25Z gave this top 5 Ready:
1. rank 133: (467) The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit
2. rank 134: (465) A new card is given a Rank when it is created, so it never sits on the board outside the Ready order
3. rank 135: (468) The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board
4. rank 136: (514) rerank.py's tests pin the page-2 query, the first-page ids and a rate limit on a later page
5. rank 137: (515) The board scripts' gh runner does not retry a rate-limit failure on short waits

The board was re-ranked at card 464's retro (D312); no new re-rank is due before this kickoff.

## Roles picked from the menu (each a working seat in its own fresh context)

D312 keeps card 464's five roles for the next similar checker card; this card is one (a small Python checker reading local git history).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds the newest retro by commit and the notes' commits, the git ancestry test, the uncommitted-note case, the contract table of every git call's outcomes (D312 (a)), and the runbook sentence |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-rerank-note.py and the runbook sentence, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local git history only and makes no GitHub or network call.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the runbook sentence, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is local git history (git log per path, merge-base --is-ancestor, git status for an uncommitted file), which the architect settles in the design and the tests exercise in temporary repositories; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start: `inbox_open.py` at 2026-11-28T16:59:05Z (from date -u) gave "open entries: 0; unparsed lines: 0".
