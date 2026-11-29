# Card 536 slice (written 2026-11-29T02:16:54Z from date -u)

Criteria: the card's three (board/536-*.md): (1) on the repository's history the new `python scripts/mob_process.py check` gives the same output and exit code as today's, finishes in under 30 s, and reads the records' first commits with a fixed number of git log calls that does not grow with the number of records (counted with GIT_TRACE in a test); (2) a record added and later renamed keeps the first commit and date that `git log --diff-filter=A --follow` gives; (3) a staged-but-uncommitted record and a shallow clone missing a record's first commit are reported as today's check reports them, with the same exit code and no traceback.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/mob_process.py (check_records only: how the records' first commits and dates are read), tests/test_mob_process_536.py (new). No change to what the check enforces, to the pre-push hook (.githooks/pre-push), to the CI workflows (.github/workflows/ci.yml and mob-process.yml run the same command) or to mob-defaults.

Existing tests and callers of what changes (D304; searched at 2026-11-29T02:16:54Z with grep over scripts/, tests/, .githooks/, .github/ and the mob-defaults folder):
- scripts/mob_process.py check is run by .githooks/pre-push (D134), by .github/workflows/ci.yml (the mob-process job) and .github/workflows/mob-process.yml, and by tests/Avowry.Acceptance.Tests/MobProcessAccountability.cs; tests/test_mob_process.py, tests/test_mob_process_repeat_evidence.py, tests/test_check_ci_main.py, tests/test_retro_pick_466.py, tests/test_retro_pushed_464.py, tests/test_run_pairs_217.py, tests/test_wiki_trial.py and tests/test_repeat_evidence.py import or run it. The red runs tests.test_mob_process and tests.test_mob_process_repeat_evidence before and after, and the gate runs the acceptance suite (MobProcessAccountability).
- The baseline for criterion 1: the check's output, exit code and duration on today's history, captured before the green by the test author and committed with the red.

D312 (a): the architect's design gives a contract table for every git call the new reading makes (each exit code and "anything else", the stream and the result), and the test author maps each row to a test before the red. D314 (c): a branch called unreachable needs one real attempt recorded. D310 (b): the QA revert table runs on the green with its count line (per id prefix, D314 (b)) and is re-run on the refactor commit.

Characterisation tests: the old-versus-new comparison of criterion 1 is a characterisation by design: it passes on today's code by construction for the output part and fails only on the duration and call-count parts; it is declared here before the red (TWA line 88).

Merge and gate (D296): main merged into card-536, the gate on its tip under the heavy lock (the CLI built first, then dotnet test Avowry.sln --filter "Status!=Pending", plus this card's tests, loop_checklists and the full Python suite; retro-pushed's lines compared with the expected list), then a fast-forward and a push through the hook (D315), whose duration is the card's live measure.

Next: the kickoff Decider D319, its proposal on its own line and verdict first, started by the facilitator after the coach's verdict on these records (AC-126).

## Amendment 1 (written 2026-11-29T03:58:11Z from date -u): the scope widens to the evidence reads in check_records, after the first green cycle

The first green cycle (ctx-536g, uncommitted in wt-536) replaced the 130 per-record `git log --follow` walks with one pass: git log calls fell from 130 to 1 and run_check from 1177 s to 186.7 s, with 10 of the 11 tests passing, every pinned output byte for byte the same and the 90 older tests OK (green-record.md). The 30 s test still fails: the remaining time is the per-seat evidence checks in the same function, about 397 `merge-base`, 793 `show` and 396 `rev-parse` calls (about 169 s).

Decision (the facilitator, within criterion 1's Cap of 2 cycles): the criterion stands, since the push time it bounds is the card's point. The scope window widens to every git read inside check_records, so that its evidence reads (`merge-base`, `show`, `rev-parse`) are batched or cached in one pass each (for example `git cat-file --batch` for the `show` reads and one ancestry map for the `merge-base` reads). No change to what the check enforces, and every pinned output stays byte for byte the same. The second green cycle is the developer seat resumed (a new launch, AC-152); its record names each new branch (D312 (a)). If the 30 s bound is still out of reach after that cycle, the Cap is reached and the card goes back to the Decider.

Next: the second green cycle, started by the facilitator resuming the developer after the coach's verdict on this amendment (D308, AC-099, AC-152).

## Correction 1 (written 2026-11-29T04:02:23Z from date -u; coach FAIL AC-251): the caps and the hostile-input list

The Cap lines above sum to six; the agreement allows at most three in all (D175, D199). They are replaced by:

Cap: criterion 1, at most 1 cycle
Cap: criterion 2, at most 1 cycle
Cap: criterion 3, at most 1 cycle

Criterion 1 has used its one cycle (the first green). The second cycle on it is a red past its cap; Amendment 1 above is its scope window, committed (9dbd77e) before that red starts, as the agreement requires.

Hostile-input list (D167):
- Criterion 1 (the list of card records): Inputs: disabled: n/a: the check has no switch to turn the reading off; unknown: a file under .mob/records/ that is not a card record (for example LEGACY.json or a card folder), INSURANCE; repeated: a record deleted and added again, so it has two adding commits, INSURANCE; reordered: records committed out of card-number order, SEEN (the red's fixtures add records in different commits).
- Criterion 2: no list input.
- Criterion 3: no list input.

Sequence for the widened scope: the architect gives an outcome table for every new git call (the batched or cached evidence reads), the test author writes their tests first (a second red, with the hostile-input list answered in its commit body), then the second green.

Next: Decider D320 on this correction and the widened scope, its proposal on its own line and verdict first (AC-126).

## Note 2 (written 2026-11-29T04:46:20Z from date -u): two points the second red left open, settled by the facilitator before the second green

- A tag cited as evidence: today's merge-base and show calls peel an annotated tag to its commit, so the second green keeps that: each evidence value is read as its commit (for example by asking the batch for `<value>^{commit}`), and a tag that points at a commit is treated exactly as that commit. A test for it is added in the second green's red-green pair if the green needs one; otherwise the QA revert table covers it.
- A rev-list that fails with CalledProcessError: today run_check does not catch it, so it ends in a traceback. The card keeps today's behaviour (the slice's rule: no change to what the check enforces or prints); the retro raises it as a follow-up.

Next: the second green, started by the facilitator resuming the developer after the coach's verdict (D320, AC-152).

## Note 3 (written 2026-11-29T05:14:13Z from date -u; coach WARN AC-262): the second green's two departures, settled by the facilitator

- The stdin plumbing outside check_records (`command`, `git_command` and the helper `read_evidence_commits` gain a way to feed git's standard input): accepted under D320. It is the least change that lets check_records make its one `git cat-file --batch` call; no other caller's behaviour changes, and the 90 older tests pass unchanged. QA's revert table on the green covers it.
- An annotated tag cited as evidence: today rev-parse gives the tag object's sha, so the own-commit and reuse comparisons use the tag's sha, while the message and date come from its commit. The second green compares the commit's sha instead. Today's behaviour is kept, as the slice requires: boundary test B1 (declared here, before it is written) cites an annotated tag as evidence and pins today's own-commit and reuse results; it fails on b1a9a69, so it is a red, written by the test author, and the developer makes it pass in a green fix that compares the tag object's sha as today.

Next: boundary test B1, started by the facilitator seating the test author after the coach's verdict on this note (D320, AC-099).

## Note 4 (written 2026-11-29T05:27:07Z from date -u): what B1's real attempt found, and two decisions

- Today an annotated tag cited as evidence does not reach the own-commit or reuse comparisons: `git show -s --format=%cI <tag>` prints the tag's header before the date, `fromisoformat` raises ValueError, and the whole check ends with exit 1 and one line, `::error::mob-process: check could not read its input: ValueError(...)`. B1 (1f4bd25) pins exactly that in three scenarios. Decision: the card keeps today's output (it must not change what the check prints), so the green fix makes an annotated tag cited as evidence end the check with the same line; the crash itself is a defect, filed as its own card at this step.
- The worktree characterisation test (test_worktree_check_output_and_exit_code_equal_the_baseline) compares against a baseline frozen at the red, but the check's output on the worktree depends on the branch's own commits (MOB.md staleness): it now prints an extra "MOB.md is 4 non-MOB commits stale" line, not caused by the change. Decision: the test compares the new check with main's check run live on the same checkout at the same time, not with the frozen baseline; the test author makes that change before the green fix (a test change, so the test author's seat).

Next: the characterisation test's change by the test author, then the green fix for B1 by the developer, each started by the facilitator after the coach's verdict (AC-099, AC-152).
