# Card 466 task force (D302; written 2026-11-28T10:29:59Z from date -u, before the first work commit)

Card: #466, a retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason. Picked as the top-ranked Ready card: the live board read at 2026-11-28T10:29:00Z gave this top 5 Ready:
1. rank 131: (466) A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason
2. rank 132: (464) A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network
3. rank 133: (467) The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit
4. rank 134: (465) A new card is given a Rank when it is created, so it never sits on the board outside the Ready order
5. rank 135: (468) The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board

The board was re-ranked at card 463's retro (D308); no new re-rank is due before this kickoff.

## Roles picked from the menu (each a working seat in its own fresh context)

D308 keeps card 463's five roles for the next similar checker card; this card is one (a small Python checker reusing card 463's retro reader).

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles how the checker finds the pick section, which D number in it is the adopting Decider, what counts as a tally, and how much of card 463's reader is reused |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with Given/When/Then comments, and declares any characterisation test up front |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | writes scripts/check-retro-pick.py and the checklist line, and the two retro pick corrections, then one behaviour-preserving refactor |
| QA reviewer | a non-author reviewer in a fresh context (claude opus) | runs the revert table on the green before the refactor (D308) and reviews red, green and refactor against the criteria |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289).

## Menu roles left out

- GitHub API specialist: the checker reads local files only and makes no GitHub call.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only text is the checklist line, which criterion 3 defines.
- DevOps: no CI or hook change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? No: the rule checked is the mob's own retro format and decision index (docs/retros/, docs/decisions/INDEX.md), which the architect, the QA reviewer and the product manager read from the committed retros; nothing outside the repository is involved.

## Joined (roles added later; each line before that role's first seat)

(none yet)
