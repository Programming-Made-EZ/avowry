SIGN-OFF

# Card 201 QA review, round 2 (claude opus, claude-opus-5-5, context ctx-201q; R201-1)

Range: `git diff d8f5e0b..41e7220` in ~/projects/wt-201 (red round 2 9698716, green round 2 41e7220). Read: R201-1 at the end of slice.md, the new converter, the test diff and both commit messages. Run with AVOWRY_HOLDOUT_LOCAL_CHECK unset:
- the whole new test module, tests.test_make_holdout_tasks and tests.test_no_holdout_in_tracked_files: 23 tests, OK, 1 skipped (the opt-in skip, which fires before any folder access);
- scripts/check-no-holdout-in-tracked-files.py: exit 0;
- the new tests against d8f5e0b's converter, swapped in from a temp copy;
- two mutants of the new converter;
- convert_bytes on synthetic byte strings.

No dotnet, no network, no commit. I did not open, list or run anything on a holdouts-unsealed path.

## Each R201-1 fix

1. Done (tests/test_holdout_baseline_201.py:474-487). The test reads bytes, asserts each D36 line plus CRLF is present, and asserts the file ends with CRLF. An LF file fails it. The file passed at d8f5e0b because the facilitator had already restored CRLF there, so that commit could not show red. That is correct behaviour. bench/holdout-hashes.txt is not changed in this round.
2. Done (scripts/convert-holdout-to-avow.py:14,118-149). The declaration rule now fires only on a line that starts at column 0 inside a ```phrase fence, and the fence closes at the next ``` line. Against d8f5e0b, the planted-lines test fails because the prose, csharp and indented lines were rewritten. That is the right reason.
3. Done (:94-115). The rewrite keeps trailing spaces and tabs and the spacing after the keyword. Against d8f5e0b it fails because the whitespace was dropped. That is the right reason.
4. Done (:71-91). The converter refuses when git is missing, when the git top level cannot be found, when the input is tracked, and when the output is inside the repository and not ignored (check-ignore; an error counts as not ignored). Against d8f5e0b both subtests fail with exit 0 and a file written. The mutant "no git means allow" is caught on this machine.
5. Done (:179). It prints `declarations=N headings=N fences=N`. Against d8f5e0b the test fails on the bare `3`.
6. Done: the old dead branches are gone. Two small new leftovers are noted in finding 4.
7. Done (tests:519-551). The check skips unless AVOWRY_HOLDOUT_LOCAL_CHECK=1, and the environment check comes before the folder check. The self-test points UNSEALED at a temp folder holding a synthetic file and removes the variable from the environment for the run, so it never touches the real folder.
8. Done. docs/results/verdict-2026-10-28.md is byte-identical to main (empty diff). The test checks bench/README.md and the page's identity with main (tests:599-624).

Nothing new carries holdout content. The planted strings are synthetic, and neither commit message holds content.

## Findings (all MINOR)

1. MINOR. scripts/convert-holdout-to-avow.py:12-13,94-107. The heading and fence rules are now prefix matches with no end anchor. In probes, `### start.phrases` became `### start.avowrys`, and ```phrasebook became ```avowrybook and opened a phrase fence. Round 1 anchored these at the end of the line. Require `[ \t]*(\r?\n)?$` after the word, and keep that tail. Also, FENCE_CLOSE (:15) does not close on a lone-CR line (```\r), so a lone-CR file stays "in fence" and rewrites a later column-0 prose line. This edge case is unlikely. The real files are unaffected: the facilitator recorded H2 at 3 declarations, 1 heading, 1 fence, and the re-converted copies hash to baseline 2.
2. MINOR. tests/test_holdout_baseline_201.py:403-441. No test shows that a legitimate output is still accepted, meaning a git-ignored output path inside a repository. That is the real use: the private folder is ignored and inside the repository. The mutant "refuse every path inside a repository" passes all nine converter tests. Add one positive case with a temp repo, a .gitignore and an ignored output, expecting exit 0.
3. MINOR. tests/test_holdout_baseline_201.py:62-72,421-432. The "missing git" subtest writes its output to an unignored path inside the repository. If git is still found, the unignored-output rule refuses on its own, so the subtest passes without testing the no-git rule. The test hides git by building PATH from an empty folder, the Python folder and System32. That works here, but on a machine whose Python lives next to git (for example /usr/bin on Linux) git stays visible. Point this subtest at an ignored output path, or load the module in-process and patch `shutil.which`.
4. MINOR. scripts/convert-holdout-to-avow.py:124-125 and :128. These are new dead code: `if not lines and data` can never be true, because splitlines of non-empty bytes is never empty, and `HEADING_PREFIX and` is always true. Separately, path_is_tracked (:52-58) treats any git failure (exit 128) as "untracked" for the input. This only matters in in-place mode, and it publishes nothing new, so it is a nit.
5. MINOR. tests/test_holdout_baseline_201.py:614-624. The verdict identity check compares against the local `main` ref. After merge, in the main checkout, it compares main with itself and becomes vacuous. It also errors wherever no local `main` exists. Pin the blob to a fixed commit or a SHA-256 instead. CI and the dotnet gate do not run this module today, so the risk is low.

The make-holdout-tasks.py "Phrase" wrapper line remains the named follow-up before any baseline 2 run, as R201-1 records.

## What I could not check

- The private copies, the opt-in check run, and the facilitator's re-conversion counts and hashes. The facilitator's record is my only evidence for these.
- The full Release gate, which was still running and is not mine to run.
- The no-git subtest on Linux or macOS.
