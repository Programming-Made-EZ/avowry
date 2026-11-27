# D297: file the six 08:48 part (b) loop-check cards and place them, with card 462, at the top of the Ready order

Proposer: the facilitator, under D291 step 2 and the owner ruling of 2026-11-27 08:48 PT part (b) ("build the retro/re-rank/top-card checks test-first ... now"). The drafting seat (claude sonnet, ctx-pb1) wrote one card per check (drafts 463 to 468, committed 77a1f16 under .mob/records/process/pb-drafts/, each passing scripts/check-story-persona.py). Each check is built inside phrase-lang; mob-defaults (kickoff_check.py and the rest) is not changed, since Dispatch has not cleared that.

## The proposal
1. File drafts 463 to 468 with scripts/board/new_card.py --apply, one a minute in number order (a draft whose issue number differs takes GitHub's number, and later Depends on lines are corrected).
2. Place 462, 463, 466, 464, 467, 465, 468, in that order, right before card 177 (today's top Ready card, rank 129), with the rerank.plan() method recorded for D294 and D295, and commit a re-rank record with a top-5 Ready snapshot. These cards are then built in that order, each test-first (red, green, refactor) with a coach audit per step.
3. Card 467 reads "a re-rank note newer than the previous retro" in git order, not clock time: a note committed in the retro's own commit or in a later commit passes; an earlier one is refused. (Card 201's re-rank note was written at 19:01:35Z, before its retro finished, so a clock comparison would refuse the real flow.)

## Build plan (PLAN.md)
# Plan: the six part (b) checks (owner ruling 2026-11-27 08:48 PT, Decider D291 step 2)

Drafted 2026-11-27T20:14Z (read from `date -u`). Six cards, 463 to 468, one per check; none merged (each can be tested apart). Every check lives inside phrase-lang (scripts/check-*.py or scripts/board, tests under tests/), and every card says in "Not in this card" that mob-defaults (`~/mob-crosscli`, `kickoff_check.py`) is not changed. All six pass `python scripts/check-story-persona.py`.

## Build order

| Order | Card | Check | Depends on | Reason |
|---|---|---|---|---|
| 1 | 462 (already on the board) | rerank.py places cards and reads the board without bodies | none | Not a new card. 465 and 468 depend on it (the light board read; `rerank.plan()` tolerating a ranked item with no Card number). It must therefore sit in the top block, ahead of them. |
| 2 | 463 | each retro follow-up is a #id or "none: reason" (check-retro-followups.py, done-retro.md line) | none | The first check in the ruling; it also sets the shared retro-section reader and the 2026-11-27 cutoff that 466 reuses. |
| 3 | 466 | the process pick names a D### with a counted tally (check-retro-pick.py) | 463 | Same retro file, same reader, same cutoff; cheapest right after 463. |
| 4 | 464 | pushed-retros gate (check-retro-pushed.py, reads refs/remotes/origin/main) | none | Needs git fixtures (a local bare origin) but no other card. Independent; placed after the two retro-text checks because the retro's content is complete before its push. |
| 5 | 467 | kickoff refuses unless a re-rank note follows the previous retro (check-rerank-note.py, git order) | none | Uses the same temp-repo fixtures 464 builds, so it is cheaper after it. |
| 6 | 465 | rank set when a card is created (new_card.py) | 462 | After 462, so `--after` can use the fixed `rerank.plan()`. |
| 7 | 468 | kickoff declaration records the picker output; check compares with the live board | 462 | Last: it is the largest and reads the board; it uses 462's light read and benefits from 465 (a new card always has a Rank, so the top 5 is never missing one). |

## Proposed Rank placement

Place 462, 463, 466, 464, 467, 465, 468, in that order, at the top of the Ready order, right before card 177 (rank 129), as the owner asked for these checks now. One reason to adjust the plain request: 462 is already on the board at rank 132, behind 177 (129), 446 and 447 (card 201's retro, re-rank section). 465 and 468 depend on it, and the picker skips a card whose dependencies are not Done, so the new block must not sit ahead of 462 with 462 left behind 177, 446 and 447 (it would be reached last of the four). Move 462 up with the block, as its first card (the command shape is `rerank.py --after <the card ranked just before 177> --cards 462,463,466,464,467,465,468`, applied only after a passed re-rank Decider and a committed record; this plan applies nothing).

## Things the facilitator should know before Ready

1. **Filing needs these cards after 462 is ranked.** The new cards have no Rank until `rerank.py` places them (card 465 fixes that for later cards); 462's own fix is what lets `rerank.py` run in one command.
2. **"Newer than the previous retro" (467) is read as git order,** not clock time: card 201's re-rank note was written (19:01:35Z) before the retro finished (inbox read 19:02:24Z), so a clock comparison would refuse the real flow. The card says a note committed in the retro's own commit or later passes. A Decider can overrule this reading before Ready.
3. **Checklist lines use `Evidence:`, not `Gate:`.** mob-defaults' `loop_checklists.py` accepts only its own registered gate scripts (`GATES`), and it cannot be changed. (`loop_checklists.py checklists` already prints findings against this repository's checklists today, so this is not a new failure; the cards avoid adding a new one.)
4. **mob-defaults already has `mob_process.py pushed-retros`,** but it reads card record JSON, not `docs/retros/*.md`; `checklists/done-retro.md` cites it for the retro metrics. 464 adds a separate phrase-lang check and leaves that one alone.
5. **The push hold.** While it stands, 464's check on the real newest retro reports "not pushed" (correct). The cards do not wire any check into the pre-commit or pre-push hook; the facilitator runs them at the retro and kickoff, next to `kickoff_check.py`. A later wiring card can follow if wanted.
6. **Cutoff.** 463, 464 and 466 check only retros dated 2026-11-27 or later ("written from now on"); card 201's retro passes all three form checks today (463 and 466); 464 passes only once it is pushed.
7. **New board rows to file:** each card needs a filed issue (new_card.py, one a minute as at card 201's retro) and its Depends on field set; 465's and 468's "Depends on: 462" and 466's "Depends on: 463" refer to issue numbers, which equal card numbers as at the last filing.

## Draft 463
# Every retro written from now on lists each follow-up as a #id or "none: reason", and a checker refuses a retro that does not

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) ("build the retro/re-rank/top-card checks test-first") and Decider D291 step 2, check 1: four retros (165, 169, 171, 172) left follow-ups that no card carried until card 201's retro filed them by hand.
- **Depends on:** none
- **Story:** As Morgan, I want every retro written from now on to list each follow-up as a card `#id` or `none: <reason>`, checked by a script, so that a follow-up I reviewed is never left in prose that nobody files.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O][E] each follow-up line is a #id or a reasoned none**
     - **Given** a retro under `docs/retros/` dated 2026-11-27 or later with a "Named limits and follow-ups" section
     - **When** `python scripts/check-retro-followups.py <retro>` runs
     - **Then** a section with no follow-up lines, a line carrying neither a `#<digits>` nor a `none: <a reason of at least 3 words>`, and a bare `none` each exit 1 naming the line; a section whose every bullet line carries a `#id` or a reasoned `none: ...` exits 0; a retro with no such section exits 1.
  2. **Scenario: [M][B] many retros, older ones left as written**
     - **Given** the `docs/retros/` folder with retros dated before 2026-11-27 (history, kept as written) and one new retro
     - **When** the script runs with no argument
     - **Then** it checks only the retros dated 2026-11-27 or later, exits 1 naming each failing file and line, and exits 0 on the real folder as it stands (card 201's retro already passes).
  3. **Scenario: [I] the checklist names the check**
     - **Given** `checklists/done-retro.md`
     - **When** a guard test reads it
     - **Then** it holds a line that says each retro follow-up is a `#id` or `none: <reason>` and names `scripts/check-retro-followups.py` as `Evidence:` (not `Gate:`, because mob-defaults' `loop_checklists.py` accepts only its own gate scripts), and the test fails when the line or the script name is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); checking retros dated before 2026-11-27; wiring the check into `scripts/mob_process.py check` or the pre-commit hook (the facilitator runs it at the retro, next to `kickoff_check.py`; a wiring card can follow); whether a filed `#id` exists on the board (the board is not read here).
- **Done when:**

    python -m unittest tests.test_retro_followups_463
    python scripts/check-retro-followups.py

## Draft 464
# A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 2 (the pushed-retros gate). mob-defaults already has `mob_process.py pushed-retros` for card record JSON; the retros under `docs/retros/*.md` that `checklists/done-retro.md` cites it for are not covered by it.
- **Depends on:** none
- **Story:** As Morgan, I want a check that a retro file's last commit is already on origin/main, so that a card is not marked Done on a retro that exists only on one machine.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] pushed or not**
     - **Given** a temporary repository whose `origin` is a local bare repository (a file path, no network) and a retro committed on main
     - **When** `python scripts/check-retro-pushed.py <retro>` runs before the push and again after `git push origin main`
     - **Then** the first run exits 1 naming the retro and its commit, and the second exits 0; the check reads `refs/remotes/origin/main` and runs no `git fetch`, `git ls-remote` or `gh` call.
  2. **Scenario: [B][E] a later edit and a missing remote**
     - **Given** a retro pushed and then edited and committed again, and a repository with no `origin` remote or no `refs/remotes/origin/main` ref
     - **When** the script runs
     - **Then** the edited retro exits 1 (its newest commit is not on origin/main), and the repository without the ref exits 1 with "cannot tell" in the message; it never exits 0 when it cannot tell.
  3. **Scenario: [M][I] which retros, and the checklist line**
     - **Given** retros dated before 2026-11-27 and the checklist `checklists/done-retro.md`
     - **When** the script runs with no argument and a guard test reads the checklist
     - **Then** it checks only retros dated 2026-11-27 or later; the checklist has a line "a retro is not complete until its commit is on origin/main" that names `scripts/check-retro-pushed.py` as `Evidence:`, and the test fails when the line is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `mob_process.py pushed-retros`, `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); a network fetch; the push hold itself (while it stands the real retro reports "not pushed", which is the check working); wiring into the pre-commit or pre-push hook.
- **Done when:**

    python -m unittest tests.test_retro_pushed_464

## Draft 465
# A new card is given a Rank when it is created, so it never sits on the board outside the Ready order

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 5. `new_card.py` says "It never sets Rank (use rerank.py)", so every card filed at card 201's retro waited for a hand-run re-rank (`.mob/records/rerank/2026-11-27-card-201-retro.md`).
- **Depends on:** 462 (`rerank.plan()` must place cards when a ranked item has no Card number, and the board read must carry no card bodies)
- **Story:** As Morgan, I want `new_card.py --apply` to give the new card a Rank, so that a card I filed is in the Ready order the moment it exists and the picker can see it.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a rank at creation**
     - **Given** a fake `gh` runner with a board whose ranked items run 1 to N and a valid draft
     - **When** `new_card.py DRAFT --apply` runs with no placement option
     - **Then** the new item gets Rank N+1 (the end of the order) in the same run, through one `item-edit` call for the Rank field, and no other item's Rank changes.
  2. **Scenario: [M][B] placed after an anchor**
     - **Given** the same board and `--after NNN` naming a ranked card in the middle
     - **When** the command runs
     - **Then** the new card takes the place right after that card, using `rerank.plan()`'s ordering, and only the items whose Rank changes are written; an anchor with no Rank or not on the board exits 2 and creates nothing.
  3. **Scenario: [I][E] dry run and an existing card**
     - **Given** the dry run, and a draft whose card already has a marked issue
     - **When** each runs
     - **Then** the dry run prints the Rank it would set and writes nothing; the existing-issue case still skips creation and sets no Rank; the module's docstring no longer says "It never sets Rank".
- **Not in this card:** changing how ranks are numbered (rerank.py's rule stands); re-ranking cards already on the board; mob-defaults (`~/mob-crosscli`; Dispatch has not cleared it for change).
- **Done when:**

    python -m unittest tests.board.test_board_newcard tests.board.test_new_card_rank_465

## Draft 466
# A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 6. Card 201's retro already writes "Adopted as Decider D296 (3 of 3 counted Yes)"; nothing checks that a pick is carried to a D### this way.
- **Depends on:** 463 (the retro section reader and the 2026-11-27 cutoff are reused from `scripts/check-retro-followups.py`)
- **Story:** As Morgan, I want each retro's "Process improvement pick" to name the Decider that adopted it and its counted tally, so that a process change is a numbered, reviewable decision and not a sentence in a retro.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a pick with a Decider and a tally**
     - **Given** a retro dated 2026-11-27 or later whose "Process improvement pick" section says "Decider D296 (3 of 3 counted Yes)"
     - **When** `python scripts/check-retro-pick.py <retro>` runs
     - **Then** it exits 0; the same section with no `D<digits>`, with a `D<digits>` and no "<n> of <m>" tally, or with no section at all exits 1 naming the missing part.
  2. **Scenario: [B][E] none, and a Decider that does not exist**
     - **Given** a pick written as `none: <a reason of at least 3 words>`, a bare `none`, and a pick naming D999 where `docs/decisions/` has no D999
     - **When** the script runs on each
     - **Then** the reasoned none exits 0, the bare none exits 1, and the unknown Decider exits 1 naming D999 (the number is looked up in `docs/decisions/INDEX.md`).
  3. **Scenario: [M][I] older retros and the checklist line**
     - **Given** the `docs/retros/` folder and `checklists/done-retro.md`
     - **When** the script runs with no argument and a guard test reads the checklist
     - **Then** only retros dated 2026-11-27 or later are checked and the real folder exits 0; the checklist's "One Decider pick" item names `scripts/check-retro-pick.py` as `Evidence:` and the test fails without it.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`, including `kickoff_check.py` and `loop_checklists.py`; Dispatch has not cleared it for change); judging whether the tally is arithmetically right beyond "<n> of <m>" with n at most m; running a Decider.
- **Done when:**

    python -m unittest tests.test_retro_pick_466
    python scripts/check-retro-pick.py

## Draft 467
# The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 3 ("kickoff_check refusing unless a re-rank note is newer than the previous retro"). Card 201's retro wrote its note `.mob/records/rerank/2026-11-27-card-201-retro.md` inside the retro, so "newer" is read as git order, not clock time.
- **Depends on:** none
- **Story:** As Riley, I want the facilitator's kickoff step to run a check that a re-rank note follows the previous retro, so that the mob never starts a card from an order nobody re-ranked after the last retro.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] no note, then a note**
     - **Given** a temporary git repository with a retro `docs/retros/card-N-DATE.md` committed and no file under `.mob/records/rerank/`
     - **When** `python scripts/check-rerank-note.py --repo R` runs, then a note is committed in the same commit as the retro or a later one and it runs again
     - **Then** the first run exits 1 naming the retro, and the second exits 0.
  2. **Scenario: [B][E] a note older than the retro, a note never committed**
     - **Given** a note committed before the newest retro's commit, and a note that exists in the working tree but is not committed
     - **When** the script runs on each
     - **Then** both exit 1 (each message says which: "older than the retro" or "not committed"); clock times and file modification times play no part in the answer.
  3. **Scenario: [M][I] the previous retro is the newest by commit, and the runbook names the check**
     - **Given** several retros committed in different orders and `docs/mob/STARTUP.md`
     - **When** the script runs and a guard test reads section 5 of the runbook
     - **Then** the previous retro is the one whose newest commit is latest in history, and the runbook's kickoff step says to run `python scripts/check-rerank-note.py --repo .` next to `kickoff_check.py` and stop when it exits 1; the test fails when that sentence is missing.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`; `kickoff_check.py` is not changed, because Dispatch has not cleared it for change; this check runs beside it); the content of a re-rank note; applying the re-rank itself (`scripts/board/rerank.py`, card 462).
- **Done when:**

    python -m unittest tests.test_rerank_note_467

## Draft 468
# The kickoff declaration records the picker output (card, rank, top 5 Ready) and a check compares it with the live board

- **Source:** owner ruling of 2026-11-27 08:48 PT part (b) and Decider D291 step 2, check 4 ("the declaration recording the picker output (card, rank, top 5 Ready) with kickoff_check comparing it with the live board"). `.mob/records/201/declaration.json` holds seats and `no_fit` only, so nothing proves the card started was the top Ready card.
- **Depends on:** 462 (the light board read without card bodies)
- **Story:** As Riley, I want the kickoff declaration to carry the picker's card, rank and top five Ready cards, and a check to compare them with the live board, so that the card I start is the card the board ranks first.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] the picker output is printed in the declaration's form**
     - **Given** a fake `gh` runner with a board of Ready, In Progress and Done cards with Ranks and Depends on
     - **When** `python scripts/check-kickoff-pick.py --print` runs
     - **Then** it prints a JSON `pick` object with the card (the first Ready card by Rank whose dependencies are Done, as `check_real_board.expected_pick` decides), its rank and the five first Ready cards with their ranks, and the read asks only for item id, issue number, Status, Rank, Card number and Depends on, never card bodies.
  2. **Scenario: [B][E] the declaration against the live board**
     - **Given** a declaration whose `pick` matches the board, one whose card differs, one whose top five differs in order or content, and one with no `pick`
     - **When** `python scripts/check-kickoff-pick.py --declaration FILE` runs on each
     - **Then** the matching one exits 0 and each other exits 1 naming the differing slot or the missing `pick`; a declaration for a card other than the board's pick exits 1 unless it carries a `deviation` line that names a reason.
  3. **Scenario: [I] kickoff_check.py is untouched and the runbook names the check**
     - **Given** the mob-defaults `kickoff_check.py` and `docs/mob/STARTUP.md`
     - **When** a guard test reads the runbook and runs `kickoff_check.py` on a declaration with a `pick` key
     - **Then** the runbook's kickoff step says to run this check next to `kickoff_check.py` and stop when it exits 1, and `kickoff_check.py` still accepts the declaration (it ignores the extra key); the test fails when either is not so.
- **Not in this card:** changing mob-defaults (`~/mob-crosscli`; `kickoff_check.py` is not changed, because Dispatch has not cleared it for change; this check runs beside it); declarations already written (card 201's declaration is not re-checked); choosing a different picker rule.
- **Done when:**

    python -m unittest tests.test_kickoff_pick_468

## Vote
Yes adopts the three parts as described. A No names the one change it needs.

After the vote and any sentence, end with one line: `CITE: ` followed by a phrase of six or more words copied exactly from this proposal.
