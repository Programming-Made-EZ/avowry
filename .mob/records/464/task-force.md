# Card 464 task force (D302; written 2026-11-28T13:40:27Z from date -u, before the first work commit)

Card: #464, a retro is not complete until its commit is reachable from origin/main, checked by scripts/check-retro-pushed.py from local git refs only. Picked as the top-ranked Ready card: the live board read at 2026-11-28T13:39:41Z gave this top 5 Ready:
1. rank 132: (464) A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network
2. rank 133: (467) The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit
3. rank 134: (465) A new card is given a Rank when it is created, so it never sits on the board outside the Ready order
4. rank 135: (468) The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board
5. rank 136: (514) rerank.py's tests pin the page-2 query, the first-page ids and a rate limit on a later page

The board was re-ranked at card 466's retro (D310); no new re-rank is due before this kickoff.

## Roles picked from the menu (each a working seat in its own fresh context)

D310 keeps card 466's five roles for the next similar checker card; this card is one (a small Python checker reusing card 463's retro date rules, reading local git refs).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds a retro's newest commit and tests it against refs/remotes/origin/main with local git only, what "cannot tell" covers, the exit codes and lines, and the checklist line |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-retro-pushed.py and the checklist line, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308), ends it with the count line and re-runs its caught mutations on the refactor commit (D310) |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local git refs only and makes no GitHub or network call (criterion 1 forbids one).
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the checklist line, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is local git (refs/remotes/origin/main, merge-base --is-ancestor, a bare repository as a file-path remote), which the architect settles in the design and the tests exercise in temporary repositories; nothing outside the machine is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)

Inbox read for this cycle start (coach note at the kickoff audit): `inbox_open.py` at 2026-11-28T13:42:42Z (from date -u) gave "open entries: 0; unparsed lines: 0"; the earlier read right after card 466's Done verdict gave the same result but its time was not recorded.
