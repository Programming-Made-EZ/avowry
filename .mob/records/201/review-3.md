SIGN-OFF

# Card 201 QA review, round 3 (claude opus, claude-opus-5-5, context ctx-201q3, fresh; R201-2)

Range: `git diff 41e7220..3296d7f` in ~/projects/wt-201 (branch card-201, HEAD 3296d7f, clean tree). The range has four commits: red round 3 9bee835, refactor 201f015, green round 3 re-seated 3e885a3, and refactor 3296d7f. It changes two files: scripts/convert-holdout-to-avow.py and tests/test_holdout_baseline_201.py. Read: the card, slice.md (R201-1, R201-2, the Cap lines, the scope window), review.md, review-2.md, refactor.md, deviation.md, green-record.md, the converter and the test module at HEAD, and the four commit messages. Clock read with `date -u` when writing: Fri Nov 27 11:03:04 UTC 2026.

Run, with AVOWRY_HOLDOUT_LOCAL_CHECK unset:
- the allowed command `python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files`: 24 tests, OK, 1 skipped (the opt-in skip). The module alone ran 16 tests, which matches the "16 run" in 9bee835's message.
- the round 3 tests against 41e7220's converter, in a `git archive` copy under a temp folder;
- a fuzz comparison of the converter before and after each refactor (200,000 synthetic inputs);
- six mutants of the HEAD converter, run against the test module;
- convert_bytes on 28 synthetic edge cases.

No dotnet, no network, no commit, push or stash, no delete. I did not open, list, copy or run anything on a holdouts-unsealed path. The archive copy has no such folder (it is gitignored), and the variable was never set.

## (1) Each R201-2 item

- Item 1, the end-anchored heading and fence rules: done (scripts/convert-holdout-to-avow.py:13-17,97,128).
  - The heading and the ```phrase fence match only when optional spaces or tabs, then CRLF, LF, a lone CR or the end of data, follow the keyword (a lookahead, so the tail bytes are kept).
  - FENCE_CLOSE now accepts a lone CR.
  - The test is tests/test_holdout_baseline_201.py:428-491. Against 41e7220 both subtests fail for the right reasons: `### start.phrases` became `start.avowrys`, ```phrasebook became ```avowrybook and opened a fence that rewrote `AFTER-PHRASEBOOK`, and after a ``` line ending in a lone CR the later column-0 keyword was rewritten. At HEAD both pass.
- Item 5, the pinned verdict hash: done (tests:32,703-708). VERDICT_MAIN_SHA256 equals the SHA-256 of `git show main:docs/results/verdict-2026-10-28.md` (main 4658cbb), of 41e7220's blob and of the worktree file (02995381...7406).
  - The blob is CRLF in the index and has no eol attribute. The repository has no `* text=auto`, so other checkouts get the same bytes.
  - The check no longer needs a local `main` ref.
  - This is a test-only fix, so it cannot fail on 41e7220. That is correct: the page there is unchanged. A changed page would fail it.
- The tests are unchanged after the red: `git diff 9bee835..3296d7f -- tests` is empty.

## (2) The anchored rules: no new hole found

Probes on HEAD's convert_bytes behaved as follows:
- Converted: the heading and fence at end of file with no newline, with trailing spaces or tabs at end of file, with a lone CR, and with CRLF; a fence with spaces before `phrase`; lone-CR and CRLF files throughout, where the fence closes and a later column-0 keyword is kept.
- Left alone: `### start.phrase x`, `### start.phrase.md`, a heading or fence followed by \f, \v or a non-breaking space, an indented heading, ```phrase x and ```phrase{.x}.
- Empty input gives empty output.

bytes.splitlines splits only on CR, LF and CRLF, so a line ending can only be the last bytes of a line, and the lookahead cannot see past it. The fuzz showed the line count is kept on every input. The real copies: the facilitator recorded H2 at 3/1/1 and every re-converted copy equal to its baseline 2 hash (3e885a3 at 10:49:24Z, 3296d7f at 10:55:45Z). That record is my only evidence for them.

## (3) Both refactors preserve behaviour

- 201f015 removes `if not lines and data: lines = [data]` (unreachable) and the always-true `HEADING_PREFIX and` guard.
- 3296d7f builds HEADING_PHRASE as `b"^" + re.escape(HEADING_PREFIX) + ...`. The escaped pattern is `\#\#\#\ start\.phrase`, which is a literal match outside verbose mode.
- The fuzz found identical output and counts for 9bee835 against 201f015, and for 3e885a3 against 3296d7f. Neither refactor touches a test.

## (4) Review-2's named limits

None of them was changed silently:
- Finding 2: there is still no positive ignored-output test (tests:493-531 unchanged).
- Finding 3: the missing-git subtest and env_with_path_hiding_git are unchanged.
- Finding 4's git-error note: path_is_tracked still treats any git failure as untracked (convert-holdout-to-avow.py:60).
- The make-holdout-tasks.py Phrase prompt line is unchanged (scripts/make-holdout-tasks.py:17). The range does not touch that file.

Finding 4's two dead lines were removed on purpose, and refactor.md and 201f015's message both record it (see finding 3 below).

## Findings (all MINOR; none blocks)

1. MINOR, a test gap. scripts/convert-holdout-to-avow.py:13 and tests/test_holdout_baseline_201.py:428-491. Two mutants pass all 16 tests:
   - LINE_END without `|\Z` (a heading or fence at end of file with no newline is no longer converted);
   - LINE_END without `|\r` (a heading or fence line ending in a lone CR is no longer converted).

   The code is correct (probed), and the real copies hash as recorded. Add one end-of-file case and one lone-CR heading or fence case. Under the scope window (slice.md:45), that belongs to a follow-up card.
2. MINOR, existing before this range, not new. scripts/convert-holdout-to-avow.py:17. FENCE_CLOSE does not close on a closing fence indented by 1 to 3 spaces, or on one of four or more backticks, though CommonMark closes on both. A column-0 `phrase "` prose line after such a close is rewritten (probed). 41e7220 behaves the same, and R201-2 does not cover it. The real files are unaffected per the facilitator's 3/1/1 counts and hash matches. Follow-up card.
3. MINOR, records.
   - refactor.md:6 says the dead-code removal "is the refactor step after the round 3 green". It actually ran on the red bar between 9bee835 and 3e885a3 (201f015, with the same two failures before and after). It is behaviour-preserving, but it was not a refactor on green as planned.
   - slice.md:37 still lists "two lines of dead code" as a named limit after its removal.
   - slice.md:44 still says "green uncommitted".

   Reconcile these lines when signing off.
4. MINOR, records. green-record.md:70-87 ("Green round 3 (R201-2)") is cursor's discarded green. The section itself does not say it was not used. Only deviation.md and the re-seated section at :89 say so. Add one line there saying it was discarded.

## (5) Card 201 as a whole

- Criterion 1: the facilitator's record shows the conversion and builds. H2 converted 3/1/1, its start.avowry builds (exit 0), and make-holdout-tasks.py produced the H1 to H3 folders (exit 0). The round 3 converter reproduces the same bytes, so no rebuild is needed. No author or reviewer seat opened a copy.
- Criterion 2: baseline 2 hashes were recorded before any run, under the baseline 1 and baseline 2 headings, and bench/README.md keeps the rows apart. The tests pass.
- Criterion 3: tests.test_no_holdout_in_tracked_files passes, and no holdout content is in the range or its commit messages. The test strings are synthetic.

The scope window is respected: the third cycle ends with green 3e885a3 and refactor 3296d7f, and findings 1 and 2 go to a follow-up card. The repository side is ready for sign-off. Before merge, the gate (`dotnet test Phrase.sln --filter "Status!=Pending"`) must be run green on card-201 HEAD. No gate result for this HEAD is in the records. The make-holdout-tasks.py Phrase prompt line remains the named follow-up before any baseline 2 run.

## What I could not check

- The private copies, the opt-in check, and the facilitator's counts, hashes and build and generation exit codes. The facilitator's record is my only evidence for these.
- The dotnet gate on card-201 HEAD (not mine to run).
- scripts/check-no-holdout-in-tracked-files.py run directly (outside my allowed commands; its unittest passes).
- The behaviour on Linux or macOS, including review-2 finding 3's no-git subtest.
- Whether 201f015's red-bar timing was within the 21:58 PT Dispatch allowance. I read only the commit message, not the inbox.
