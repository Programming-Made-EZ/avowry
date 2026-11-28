# Card 462 task force (D302; written 2026-11-28T01:34:56Z from date -u, before the first work commit)

Card: #462, rerank.py places cards even when a ranked item has no Card number, and reads the board without card bodies. Picked as the top-ranked Ready card: the live board read at 2026-11-28T01:34:20Z gave this top 5 Ready:
1. rank 129: (462) rerank.py places cards even when a ranked item has no Card number, and reads the board without card bodies
2. rank 130: (463) Every retro written from now on lists each follow-up as a #id or "none: reason", and a checker refuses a retro that does not
3. rank 131: (466) A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason
4. rank 132: (464) A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network
5. rank 133: (467) The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit

## Roles picked from the menu (each a working seat in its own fresh context)

| Role | Assignee kind | Why |
|---|---|---|
| architect | a read-only seat on a committed bundle (agy, D292) | settles the shape before red: what plan() does with a ranked item that has no Card number (place, or refuse naming the issue), and the light board query's fields |
| test author (red) | a writing seat (claude sonnet) | writes the three criteria's tests first, with a fake gh runner, so each fails today for the right reason |
| developer (green, refactor) | a writing seat (claude sonnet), a fresh context per step | makes the tests pass in scripts/board/rerank.py only, then one behaviour-preserving refactor |
| GitHub API specialist (card-specific; the domain-knowledge answer) | a read-only seat on a committed bundle (agy) | checks the GraphQL query asks for no bodies and stays light, and that the rate-limit handling tells a secondary limit from the hourly quota |
| QA reviewer | a non-author writing-capable reviewer in a fresh context (claude opus) | reviews red, green and refactor against the three criteria by reading and running the tests |
| product manager (acceptance sign-off) | a read-only seat on a committed bundle (agy) | signs off each criterion against its test before the gate |

Kickoff Decider voters are these roles (D302): architect, test author, developer, GitHub API specialist and product manager filled by agy, and the QA reviewer's vote by qwen (heavy run, D289; one qwen role per vote).

## Menu roles left out

- UX: no user interface; the output is command-line text already defined by the criteria.
- Security: no new credential, token or permission; rerank.py keeps using the existing gh login and writes only the Rank field.
- Agile coach: the independent coach (avowry-coach) audits every cycle; no card seat adds to it.
- Enablement / technical writer: the only user text is rerank.py's help and messages, which the criteria name; no docs page changes.
- DevOps: no CI or workflow change (not in this card).
- Domain expert in the product language: the card does not touch the compiler or language.

## Domain-knowledge question

Should a member with different domain knowledge or context join? Yes: the GitHub API specialist above, because the card's failures came from the GraphQL Projects API (a missing field) and its secondary rate limit, which the writing seats know only generally.

## Joined (roles added later; each line before that role's first seat)

(none yet)
