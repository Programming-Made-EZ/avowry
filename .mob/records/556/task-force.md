# Card 556 task force (kickoff; D302: committed before any work commit)

- Card: #556, ranked first among the Ready cards by D333, the first D329 trial card.
- Feature: the pre-push process check. Epic: push on commit (D328; named here until their Tracker issues exist).
- Process: D329's trial: every TDD step (RED, fix, Blue) is one turn with four seats: a navigator who writes the step's instructions, a driver who types and stages the step but does not commit, and two observers from the rotation, each in a different role from the driver's and the navigator's, who read the staged diff in the same turn and answer ACCEPT, DENY or CHALLENGE plus one line. The facilitator commits the step only when no DENY stands and every challenge is answered (fixed, or rebutted in one line the challenger accepts), with a trailer `Live-review: <role> <verdict>[ <line> -> fixed]; <role> <verdict>`. Until the commit-msg hook card lands, the facilitator checks the trailer by hand and the coach audits it. Before an acceptance criterion counts as done, the task force reviews its passing acceptance test.
- Roles (seats by the D322 picker at each step, claude last, qwen excluded for memory, write seats only on services the safety rules let write): navigator (architect perspective), driver (developer), observer 1 (QA reviewer), observer 2 (product manager or test author), and the product manager's acceptance sign-off at the end.
- D331 (a timed card's profile) does not apply: no criterion bounds time.
- Inbox read at kickoff: open entries are Dispatch's and the coach's older items and the facilitator's watchdog request; none blocks this card.

## Amendment 1 (the test author's No on D334, grok): roles picked from the menu, roles left out, the domain-knowledge answer, and who drives each step

### Roles picked from the menu (each a working seat in its own fresh context, chosen by the D322 picker per step)

| Role | Assignee kind | Why |
|---|---|---|
| test author | a writing seat; drives each RED | writes each criterion's failing test first, through the public check, with Given/When/Then comments |
| developer | a writing seat; drives each FIX and each BLUE | the least change to check_records' order rule and the record key check, then one behaviour-preserving refactor |
| architect | a read-only seat; navigates each step | settles how "interrupts" reaches previous_record and the key check, and keeps the contract table (slice.md) |
| QA reviewer | a read-only non-author seat; observer 1 on every step | judges each staged diff (ACCEPT, DENY or CHALLENGE) against the criterion and the hostile inputs |
| product manager | a read-only seat; observer 2 on every step and the acceptance sign-off at the end | judges each staged diff against the card's consumer value and signs off each criterion against its test |

So in each trial step the driver is the test author (RED) or the developer (FIX, BLUE), the navigator is the architect, and the two observers are the QA reviewer and the product manager, each a different role from the driver and the navigator (D329).

### Menu roles left out

- GitHub API specialist: the change reads local records and git history only.
- UX: no user interface; the output is the checker's lines, which the criteria define.
- Security: no credential, network or permission is touched.
- Agile coach: the independent coach audits every cycle; no card seat adds to it.
- Enablement / technical writer: no documentation changes beyond the records.
- DevOps: the pre-push hook and CI run the same command and are not changed.
- Domain expert in the product language: the card does not touch the compiler or the language.

### Domain-knowledge question

Should a member with different domain knowledge or context join? No: the knowledge needed is the record check's order rule and the trail record format, both in scripts/mob_process.py and its tests, which the architect reads at each step; card 551's draft trail and its conflict record give the real case.
