# Card 201 red (D286): grok grok-4.6, context ctx-201r, fresh

Worktree `~/projects/wt-201`, branch card-201. Tests only. No product file, script, doc or hash list was changed. No commit. One command was run: `python -m unittest tests.test_holdout_baseline_201`. No holdouts-unsealed path was opened, listed, read or copied.

## File

`tests/test_holdout_baseline_201.py` (unittest, same load style as `tests/test_make_holdout_tasks.py`). 11 methods in four classes.

The converter is loaded with `importlib.util.spec_from_file_location` on `scripts/convert-holdout-to-avow.py` (the file does not exist yet). Convert tests call that load in `setUp`, so they fail today because it is missing.

Synthetic holdout text is invented in the test (id H9, kind modify, nonce `SYNTH-201-NONCE`). It is not a real holdout.

## CLI form pinned for the green

`scripts/convert-holdout-to-avow.py INPUT OUTPUT` writes the converted bytes to OUTPUT and leaves INPUT unchanged. One argument converts INPUT in place. It refuses a path that is tracked in the git repository that contains it (a `git add` is enough). Stdout is counts only: every non-empty line holds a digit, and no line of the input (and no nonce) appears in stdout or stderr.

Card 199's rule, applied to holdout-format text: a declaration line that starts with `phrase "` becomes `avow to "`; heading `### start.phrase` becomes `### start.avowry`; fence language `phrase` becomes `avowry`. Prose that uses the word as English is left alone. Bytes outside those three edits stay, line endings included.

## Unittest run

`python -m unittest tests.test_holdout_baseline_201`

Ran 11 tests in 0.012s. FAILED (failures=4, errors=6, skipped=1).

Dots: `FEEEEEEFFFs`.

## Each test

### ConvertHoldoutToAvowTests (slice item 1). All six ERROR today: `setUp` → `load_converter()` → FileNotFoundError for `scripts/convert-holdout-to-avow.py`.

1. `test_converts_declaration_keyword_heading_and_fence`
   - Why it fails today: the converter script is missing.
   - Green: add the script. On the synthetic file, two-arg form writes converted text: `### start.avowry`, ` ```avowry `, three `avow to "..."` declarations (greet / reject blank / build greeting); the old heading, fence and `phrase "` forms are gone; `### start.cs` and ` ```csharp ` stay; input bytes unchanged; stdout contains `3` and no input line.
   - Wrong green: leave `phrase "` on a declaration, keep `### start.phrase` or ` ```phrase `, rewrite the csharp block, convert in place when two paths are given, or echo a source line.

2. `test_leaves_prose_containing_the_word_unchanged`
   - Why it fails today: the converter script is missing.
   - Green: the sentence that uses "phrase" as English (`a short phrase of welcome`) remains in the converted file.
   - Wrong green: a global replace of the word (`avow to of welcome`).

3. `test_file_with_nothing_to_convert_is_byte_identical_including_crlf`
   - Why it fails today: the converter script is missing.
   - Green: one-arg (in-place) run on a CRLF write-task file with no declaration, no `### start.phrase` and no ` ```phrase ` leaves every byte unchanged, including CR. Stdout names a zero count.
   - Wrong green: rewrite with LF, insert a trailing newline, or convert the English word in that file's prose.

4. `test_refuses_a_path_tracked_by_git`
   - Why it fails today: the converter script is missing.
   - Green: in a temporary git repo, `git add` the synthetic file, run the converter on that path, non-zero exit, bytes unchanged, no input line in the output.
   - Wrong green: convert a tracked path, or refuse but still rewrite the file, or print a source line on the error path. Check the repo that contains the path, not only the current working tree of Avowry.

5. `test_prints_counts_only_and_no_input_line`
   - Why it fails today: the converter script is missing.
   - Green: successful convert prints counts; nonce and every non-empty input line are absent from stdout+stderr; no ` ``` ` or `###` in stdout.
   - Wrong green: print the converted body, a source line, or the nonce; print only words with no digit.

6. `test_converted_synthetic_parses_as_modify_through_parse_holdout`
   - Why it fails today: the converter script is missing.
   - Green: the converted synthetic file is accepted by `scripts/make-holdout-tasks.py` `parse_holdout` as id H9, kind modify, with both start blocks; the avowry start text holds `avow to` and no `phrase "`.
   - Wrong green: convert the heading/fence but not the declarations (parse_holdout would still find the block, but `phrase "` remains); drop `start.cs`; emit `start.phrase` still (parse_holdout then sees no avowry start and rejects a modify).

### HoldoutHashFileTests (slice item 2). All three FAIL today: `bench/holdout-hashes.txt` has the three D36 lines and no heading that names baseline 1 or baseline 2.

7. `test_d36_hash_lines_are_byte_identical_under_baseline_1`
   - Why it fails today: `no heading names 'baseline 1'`.
   - Green: a heading whose text contains `baseline 1`, then the three D36 lines byte-identical:
     `H1 write 3bf0847e85a82956d8f78d3bde38c231da6533b1e2f95c15f66a750057d42ec1`
     `H2 modify 9d4b1e8ca2cb7dcd1780bc6a4acaee2571b2f12830811d9a1ec4f3f585c17fc5`
     `H3 write e29a752e6353aa94ce49c01c551eb4285bacdf86d7428b1c63469332110faaaf`
   - Wrong green: retitle without those words; change one D36 hash; put the D36 lines only under baseline 2.

8. `test_baseline_2_has_exactly_h1_write_h2_modify_h3_write_with_64_hex`
   - Why it fails today: `no heading names 'baseline 2'`.
   - Green: a heading containing `baseline 2`, then exactly three lines `H1 write <64 lowercase hex>`, `H2 modify <64 lowercase hex>`, `H3 write <64 lowercase hex>`.
   - Wrong green: omit H2; swap kinds; use uppercase hex; add a fourth task line.

9. `test_baseline_2_h1_and_h3_equal_baseline_1_and_h2_differs`
   - Why it fails today: no baseline 1 heading (checked first).
   - Green: H1 and H3 baseline-2 digests equal their baseline-1 (D36) digests; H2's differs (only H2 had old-language source).
   - Wrong green: copy all three D36 hashes into baseline 2 (H2 would match); re-hash H1 or H3 as if they changed.

Comment lines that start with `#` and do not contain `baseline` are ignored while collecting hash lines, so the existing D36 comment block may sit under the baseline 1 heading.

### LocalUnsealedHoldoutTests (slice item 3)

10. `test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language`
    - Why it is skipped today: `bench/holdouts-unsealed is absent under the repository root; the converted-holdout hash check is local-only`.
    - Green: do not create that folder in the public tree. When it exists locally (facilitator / owner machine), each `H*.md` SHA-256 equals its baseline 2 line, the file has no `### start.phrase`, no fence language `phrase`, and no declaration line starting with the old keyword (`phrase "`), and `parse_holdout` accepts it. The test prints `H<n> <digest>` and `files=N old_heading=0 old_fence=0 old_decl=0` only. Failure messages name the file name and a count, never holdout body.
    - Wrong green: leave H2 unconverted (old heading/fence/keyword, or hash still the D36 value); convert H1/H3 so their hashes move off baseline 1; print a source line. The skip stays in CI.

### BaselineDocsTests (slice item 4)

11. `test_verdict_and_bench_readme_name_baseline_1_and_do_not_compare_rows`
    - Why it fails today: `docs/results/verdict-2026-10-28.md` does not contain `baseline 1`.
    - Green: that verdict file and `bench/README.md` each name `baseline 1` and `baseline 2`, and say the two are not compared (`not compared` or `never compared`). Holdout results so far are baseline 1 (the Phrase-language holdouts of D36).
    - Wrong green: edit only one of the two files; name the baselines but omit the not-compared claim; compare the rows.

The facilitator, not this red: run `make-holdout-tasks.py` on the converted files and build each start file under Avowry's heavy lock; rename local `bench/holdouts-unsealed/out` to `out-baseline-1` and record that in the green record.

## What the green must add

1. `scripts/convert-holdout-to-avow.py` (the CLI form above; card 199's three edits only).
2. Baseline 1 / baseline 2 headings and the baseline 2 hash lines in `bench/holdout-hashes.txt`, D36 lines unchanged.
3. Baseline wording in `docs/results/verdict-2026-10-28.md` and `bench/README.md`.
4. Convert the three local unsealed copies (owner/facilitator; never tracked). H1 and H3 stay byte-identical; H2 is the file whose baseline 2 hash differs.

`scripts/check-no-holdout-in-tracked-files.py` and its tests stay green; no holdout content is tracked.

## Red round 2 (R201-1)

Worktree `~/projects/wt-201`, branch card-201. Tests only (`tests/test_holdout_baseline_201.py`). No product file, script, doc or hash list was changed. No commit. One command was run: `python -m unittest tests.test_holdout_baseline_201`. No holdouts-unsealed path was opened, listed, read or copied.

R201-1 items 1, 2, 3, 4, 5, 7 and 8 each have a test. Item 6 (dead code) is product-only.

### Changed

1. `test_d36_hash_lines_are_byte_identical_under_baseline_1` — reads `HASHES.read_bytes()`, asserts each D36 line plus `b"\r\n"` is present, and the file ends with `b"\r\n"`.
2. `test_prints_counts_only_and_no_input_line` — stdout must carry three labelled counts: declarations=3, headings=1, fences=1, and still no input line.
3. `test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language` — skips unless `AVOWRY_HOLDOUT_LOCAL_CHECK=1`, even when the folder exists.
4. `test_verdict_and_bench_readme_name_baseline_1_and_do_not_compare_rows` — checks `bench/README.md` only for the baseline wording, and that `docs/results/verdict-2026-10-28.md` is byte-identical to `git show main:docs/results/verdict-2026-10-28.md`.

### Added

5. `test_planted_old_keyword_rewritten_only_at_column_0_inside_phrase_fence` — planted `phrase "` at column 0 in prose, at column 0 inside a csharp fence, and indented inside a phrase fence must stay; column 0 inside a phrase fence is rewritten.
6. `test_keeps_trailing_spaces_tabs_and_two_spaces_after_keyword` — trailing spaces and tabs on the heading and fence lines, and two spaces after the keyword, are kept.
7. `test_refusal_fails_closed_without_git_and_on_unignored_output` — PATH with no git, and an untracked unignored output path inside a temporary repository, both refuse with a non-zero exit and write nothing.
8. `test_local_check_skips_unless_env_var_even_when_folder_exists` — points the module's `UNSEALED` constant at a temporary folder holding a synthetic file; without the env var the local check skips.

## Unittest run (round 2)

`python -m unittest tests.test_holdout_baseline_201`

Ran 15 tests in 9.467s. FAILED (failures=6, skipped=1).

Dots: `F...F.FFFF....s.`

Fails on d8f5e0b: planted keyword positions (rewrites prose, csharp, and indented lines); trailing spaces/tabs and two spaces after the keyword (dropped); missing git and untracked unignored output (both exit 0); stdout is `3` rather than three labelled counts; verdict page is not byte-identical to main.

Passes today: D36 byte check (file already CRLF with a final newline); local-check skip unless `AVOWRY_HOLDOUT_LOCAL_CHECK=1` (test-file gate). Skip: the private-copy hash check (env var unset).

## Red round 3 (R201-2)

Worktree `~/projects/wt-201`, branch card-201. Tests only (`tests/test_holdout_baseline_201.py`). No product file, script, doc or hash list was changed. No commit. One command was run: `python -m unittest tests.test_holdout_baseline_201`. No holdouts-unsealed path was opened, listed, read or copied.

R201-2 items 1 and 5 each have a test. Named limits 2, 3 and 4 are follow-ups.

### Changed

1. `test_verdict_and_bench_readme_name_baseline_1_and_do_not_compare_rows` — the verdict-identity check compares the SHA-256 of `docs/results/verdict-2026-10-28.md`'s bytes with `02995381db6f14057eb83ac33280e9b58edfddb048cd1f8052d5934646287406`. No `git show` call.

### Added

2. `test_heading_and_fence_end_anchored_and_lone_cr_closes` — `### start.phrases` and a `phrasebook` fence stay byte-identical, and `phrasebook` does not open a phrase fence (a column-0 old keyword after it stays); `### start.phrase` and a `phrase` fence with trailing spaces before the line ending still convert; a ``` line ending in a lone CR closes a phrase fence (a column-0 old keyword after it stays).

## Unittest run (round 3)

`python -m unittest tests.test_holdout_baseline_201`

Ran 16 tests in 3.059s. FAILED (failures=2, skipped=1).

Dots: `....FF.........s.`

Fails on 41e7220: lookalike heading `### start.phrases` becomes `### start.avowrys`, `phrasebook` becomes `avowrybook` and opens a phrase fence so the following column-0 keyword is rewritten; a ``` line ending in a lone CR does not close the fence, so a later column-0 keyword is rewritten.

Passes today: the verdict page SHA-256 matches the pinned digest of main's bytes. Skip: the private-copy hash check (env var unset).
