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
