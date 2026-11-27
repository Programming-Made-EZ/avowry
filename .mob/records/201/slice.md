# Card 201 slice (facilitator; binding on red and green; adopted by D286)

Owner ruling 2026-11-17: convert the three already-unsealed holdouts H1 to H3. Their local copies are bench/holdouts-unsealed/H1-write.md, H2-modify.md, H3-write.md (gitignored; never tracked; never pasted into a tracked file, a commit message or a record). Only H2 holds old-language source: a `### start.phrase` heading, a ```phrase fence and three `phrase "..."` declarations. H1 and H3 hold none. scripts/make-holdout-tasks.py already expects `### start.avowry` and ```avowry, so H2 cannot be turned into task folders today.

## Product (tooling) of this card
1. scripts/convert-holdout-to-avow.py: one mechanical conversion of a holdout-format file, in place or to an output path, applying card 199's rule exactly (read commit 3e41db9 and its record for the rule: the keyword phrase at the start of a declaration line becomes the same form card 199 wrote, `.phrase` becomes `.avowry` in headings, the fence language `phrase` becomes `avowry`); nothing else changes (prose that mentions the word is left alone; bytes outside the rule are kept, line endings included); a file with nothing to convert is left byte-identical; it refuses a path that is tracked by git. It prints only counts, never content.
2. bench/holdout-hashes.txt keeps the three D36 lines unchanged under a heading naming them baseline 1, and gains a baseline 2 section with one line per task in the same format (`H1 write <sha256>` and so on), the SHA-256 of the converted file's exact bytes, recorded before any run. H1 and H3 are unchanged, so their baseline 2 hashes equal baseline 1; H2's differs.
3. docs/results/verdict-2026-10-28.md and bench/README.md say that every holdout result so far is baseline 1 (the Phrase-language holdouts of D36) and is never compared with baseline 2 rows. The facilitator renames the private result folder bench/holdouts-unsealed/out to bench/holdouts-unsealed/out-baseline-1 (local, gitignored) and records that in the green record.
4. scripts/check-no-holdout-in-tracked-files.py and its tests stay green; no holdout content is tracked.

## Tests (red; Slice 201; Python unittest beside tests/test_make_holdout_tasks.py, plus C# only if a .NET reader needs it)
- The converter on synthetic holdout-format text (write a small fake holdout in the test; NEVER read the real ones in a test that runs in CI): converts the declarations, the start heading and the fence; leaves prose that contains the word unchanged; leaves a file with nothing to convert byte-identical (CRLF kept); refuses a tracked path; prints no content. The converted fake then parses through make-holdout-tasks.py's parse_holdout as a modify task.
- bench/holdout-hashes.txt: the three D36 hashes byte-identical under baseline 1; a baseline 2 section with exactly H1 write, H2 modify, H3 write and 64 lower-case hex each; H1 and H3 equal baseline 1, H2 differs.
- A local check that runs only when bench/holdouts-unsealed exists (skipped otherwise, with a reason): each converted file's SHA-256 equals its baseline 2 line; no old-language marker remains in any (heading, fence, declaration keyword); each parses through parse_holdout. The test prints hashes and counts only.
- The verdict and bench/README.md name baseline 1 and say baseline 1 and baseline 2 rows are not compared.
- The facilitator runs make-holdout-tasks.py and builds each converted task's start file with the current compiler under Avowry's heavy lock (criterion 1), recording only exit codes.

## Rules
No holdout content in any tracked file, commit message, record or seat prompt beyond what this slice already says. dotnet and compiler runs are the facilitator's, under the lock.

## R201-1 (facilitator ruling, 2026-11-27 about 03:30Z): the QA review (review.md, CHANGES)
Fixed in this card, test first (a red round by grok, then a green round by cursor; private copies re-checked by the facilitator):
- 1 (BLOCKING): the byte-identity test reads bytes: each D36 line followed by CRLF is present and the file ends with CRLF.
- 2: the declaration rule fires only on a line that starts at column 0 with the old keyword INSIDE a ```phrase fence (closed by the next ``` line); prose, other fences and indented lines are never rewritten. Tests with planted lines in prose, in a csharp fence and indented in a native block.
- 3: every byte outside the rewritten token is kept: trailing spaces and tabs on the heading and fence lines, and the spacing after the keyword.
- 4: the path refusal fails closed: no git, a failing git, a tracked input, or an output path inside the repository that is not ignored (make-holdout-tasks.py's check-ignore rule) is refused.
- 5: the converter prints three counts (declarations, headings, fences).
- 6: the dead code goes.
- 7: the local check of the private copies runs only when the environment variable AVOWRY_HOLDOUT_LOCAL_CHECK=1 is set (by the facilitator or the owner); otherwise it skips with that reason, even where the folder exists.
- 8: the baseline note leaves docs/results/verdict-2026-10-28.md (a page scripts/verdict.py generates); bench/README.md and the two headings of bench/holdout-hashes.txt carry it. The red test checks bench/README.md only and that the verdict page is byte-identical to main.
Follow-up (named limit, before any baseline 2 run): scripts/make-holdout-tasks.py still writes "Use the provided Phrase documentation. Return only valid Phrase source." into holdout prompts, and the holdout prose may name Phrase.

## R201-2 (facilitator ruling, 2026-11-27 about 03:45Z): review round 2 (review-2.md, SIGN-OFF, five MINOR)
Fixed in this card, test first:
- 1: the heading and fence rules are anchored at the end of the line (only `### start.phrase` and a fence whose language is exactly `phrase`, with optional trailing whitespace, then the line ending; `start.phrases` and ```phrasebook are left alone); a ``` line ending in a lone CR closes the fence too.
- 5: the verdict-identity check compares the page with a fixed SHA-256 of main's bytes (taken now), not with the local `main` ref (which a CI checkout may lack, and which becomes the page itself after the merge).
Named limits (follow-ups): 2 (no test that an ignored output inside a repository is still accepted); 3 (the missing-git subtest also trips the unignored-output rule and trims PATH, which fails where Python sits beside git); 4 (two lines of dead code, removed in 201f015; a git error on the input counts as untracked, in-place mode only); and R201-1's make-holdout-tasks.py Phrase prompt line, before any baseline 2 run.

## Cycle caps (D175), added late (2026-11-27 time not recorded; committed 03:59:30Z)
The slice was committed without the required Cap lines. The caps the slice should have carried (summing to three):
Cap: criterion 1, at most 1 cycle
Cap: criterion 2, at most 1 cycle
Cap: criterion 3, at most 1 cycle
Cycles run: cycle 1 (red 8826d70, green d8f5e0b) covered all three criteria. Criterion 1 (the conversion tool) then ran a second cycle (R201-1: red 9698716, green 41e7220) and a third (R201-2: red 9bee835, green 3e885a3 after refactor 201f015, then refactor 3296d7f; the uncommitted cursor green was discarded), both past its cap, with no scope window committed before either red: a deviation (see deviation.md).
Scope window for criterion 1 (committed now, covering the third cycle already started): the third cycle ends with the R201-2 green and its refactor step; any further converter change is a follow-up card, not another cycle of card 201.
