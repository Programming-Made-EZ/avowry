CHANGES

# Card 464 QA review (QA reviewer, non-author: claude opus, claude-opus-5-5, ctx-464q, fresh)

Reviewed: the green commit 0bd0add on card-464 (worktree ~/projects/wt-464), before the refactor (D308, D310). Read: the card, slice.md Note 1, architect.md, red-record.md, green-record.md, scripts/check-retro-pushed.py, tests/test_retro_pushed_464.py, checklists/done-retro.md and `git diff main...card-464`.

Method: each mutation was applied to its own scratch copy (scripts/check-retro-pushed.py, scripts/check-retro-followups.py, tests/__init__.py, tests/test_retro_pushed_464.py, checklists/done-retro.md) under a QA folder in the system temp directory, laid out as `<scratch>/<id>/wt/` so that `parents[2]` of the script does not contain the tests' temporary directories (the same as the real worktree). Each copy ran `python -m unittest tests.test_retro_pushed_464`. The worktree was never changed. No push, no fetch against a real remote, no gh, no network. The fetch and ls-remote mutants (M63 to M65) used the temp repository itself as the remote. Time is `date -u` when the row's run finished. M00 is the unmutated control.

## Revert table

| id | mutation | result | time (date -u) |
|---|---|---|---|
| M00 | control: no mutation | passed all (18 OK) | 2026-11-28T14:43:06Z |
| M01 | lookup: drop `-n 1` (all commits of the file) | fails: test_retro_edited_and_committed_after_the_push_exits_1 | 2026-11-28T14:43:06Z |
| M02 | lookup: oldest commit of the file (`--reverse`, first line) | fails: test_retro_edited_and_committed_after_the_push_exits_1 | 2026-11-28T14:43:06Z |
| M03 | lookup: drop the `-- <path>` filter (newest commit of the repo) | fails: test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each, test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit | 2026-11-28T14:43:06Z |
| M04 | lookup: short hash `%h` | fails: 8 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit, test_pushed_retro_exits_0_with_the_pushed_line_on_stdout, test_no_origin_remote_exits_1_cannot_tell | 2026-11-28T14:43:06Z |
| M05 | lookup: ignore git log's exit code | passed all | 2026-11-28T14:43:07Z |
| M06 | merge-base: arguments swapped | fails: 6 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit, test_retro_edited_and_committed_after_the_push_exits_1 | 2026-11-28T14:43:06Z |
| M07 | merge-base: compare with refs/heads/main | fails: 7 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit, test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell | 2026-11-28T14:43:06Z |
| M08 | merge-base: exit 0 means not pushed | fails: test_pushed_retro_exits_0_with_the_pushed_line_on_stdout, test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each, test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote | 2026-11-28T14:43:58Z |
| M09 | merge-base: exit 1 becomes cannot tell | fails: 5 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit, test_retro_edited_and_committed_after_the_push_exits_1 | 2026-11-28T14:43:59Z |
| M10 | merge-base: any other exit code counts as pushed (exit 0) | passed all | 2026-11-28T14:43:59Z |
| M11 | merge-base: any other exit code counts as not pushed | passed all | 2026-11-28T14:44:00Z |
| M12 | merge-base: `!= 1` for pushed (128 counts as pushed, exit 0) | passed all | 2026-11-28T14:44:00Z |
| M13 | reason text: git executable not found | fails: test_git_executable_missing_exits_1_cannot_tell | 2026-11-28T14:44:00Z |
| M14 | reason text: path outside repository | fails: test_path_outside_the_repository_exits_1_cannot_tell, test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it | 2026-11-28T14:44:00Z |
| M15 | reason text: retro has no commit yet | fails: test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit | 2026-11-28T14:44:00Z |
| M16 | reason text: no origin remote | fails: test_no_origin_remote_exits_1_cannot_tell | 2026-11-28T14:44:51Z |
| M17 | reason text: no refs/remotes/origin/main | fails: test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell | 2026-11-28T14:44:53Z |
| M18 | reason text: the green's sixth reason "cannot compare with refs/remotes/origin/main" | passed all | 2026-11-28T14:44:53Z |
| M19 | condition: FileNotFoundError not caught | fails: test_git_executable_missing_exits_1_cannot_tell | 2026-11-28T14:44:55Z |
| M20 | condition: path-outside check removed (ValueError escapes) | fails: test_path_outside_the_repository_exits_1_cannot_tell, test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it | 2026-11-28T14:44:54Z |
| M21 | condition: empty commit not caught | fails: test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit | 2026-11-28T14:44:54Z |
| M22 | condition: origin-remote check removed | fails: test_no_origin_remote_exits_1_cannot_tell | 2026-11-28T14:44:55Z |
| M23 | condition: origin check by substring of `git remote` output | passed all | 2026-11-28T14:44:54Z |
| M24 | condition: ref check removed | fails: test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell | 2026-11-28T14:45:46Z |
| M25 | condition: ref check on the short name `origin/main` | passed all | 2026-11-28T14:45:49Z |
| M26 | condition: ref check before the origin check | fails: test_no_origin_remote_exits_1_cannot_tell | 2026-11-28T14:45:48Z |
| M27 | dash: default commit empty instead of `-` | fails: test_retro_with_no_commit_yet_exits_1_cannot_tell_with_a_dash_commit, test_git_executable_missing_exits_1_cannot_tell, test_path_outside_the_repository_exits_1_cannot_tell, test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it | 2026-11-28T14:45:49Z |
| M28 | dash: no origin remote shows `-` instead of the commit | fails: test_no_origin_remote_exits_1_cannot_tell | 2026-11-28T14:45:50Z |
| M29 | dash: no ref shows `-` instead of the commit | fails: test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell | 2026-11-28T14:45:50Z |
| M30 | dash: cannot compare shows `-` instead of the commit | passed all | 2026-11-28T14:45:50Z |
| M31 | stream: pushed line to stderr | fails: test_pushed_retro_exits_0_with_the_pushed_line_on_stdout, test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each | 2026-11-28T14:45:50Z |
| M32 | stream: not-reachable line to stdout | fails: 5 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit | 2026-11-28T14:46:43Z |
| M33 | stream: cannot-tell line to stdout | fails: all 6 cannot-tell tests | 2026-11-28T14:46:45Z |
| M34 | stream: pushed line not printed | fails: test_pushed_retro_exits_0_with_the_pushed_line_on_stdout, test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each | 2026-11-28T14:46:46Z |
| M35 | text: pushed wording | fails: test_pushed_retro_exits_0_with_the_pushed_line_on_stdout, test_one_unpushed_retro_among_pushed_ones_exits_1_and_reports_each | 2026-11-28T14:46:46Z |
| M36 | text: not-reachable wording | fails: 5 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit | 2026-11-28T14:46:49Z |
| M37 | text: "cannot tell:" wording | fails: all 6 cannot-tell tests | 2026-11-28T14:46:49Z |
| M38 | text: file shown as its name only (not-reachable line) | fails: 6 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit | 2026-11-28T14:46:48Z |
| M39 | text: file shown resolved (absolute) in the pushed line | passed all | 2026-11-28T14:46:48Z |
| M40 | text: separator between file and commit (cannot-tell line) | fails: all 6 cannot-tell tests | 2026-11-28T14:47:44Z |
| M41 | exit: always 0 | fails: 12 tests (every exit-1 test) | 2026-11-28T14:47:46Z |
| M42 | exit: 2 on failure | fails: 12 tests (every exit-1 test) | 2026-11-28T14:47:46Z |
| M43 | exit: cannot tell does not fail | fails: all 6 cannot-tell tests | 2026-11-28T14:47:47Z |
| M44 | exit: not reachable does not fail | fails: 6 tests incl. test_unpushed_retro_exits_1_naming_the_retro_and_its_commit | 2026-11-28T14:47:48Z |
| M45 | exit: the last retro's result wins instead of any failure | fails: 15 tests | 2026-11-28T14:47:42Z |
| M46 | flow: no `continue` after cannot tell (falls through to a pushed line) | fails: test_no_origin_remote_exits_1_cannot_tell, test_origin_without_refs_remotes_origin_main_exits_1_cannot_tell | 2026-11-28T14:47:48Z |
| M47 | cutoff: 2026-11-28 | fails: test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:47:48Z |
| M48 | cutoff: 2026-11-26 | fails: test_no_argument_skips_a_retro_dated_2026_11_26, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:48:45Z |
| M49 | cutoff: strictly after (`>`) | fails: test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:48:43Z |
| M50 | date source: file name only, the Date: line ignored | passed all | 2026-11-28T14:48:47Z |
| M51 | date source: an undated retro is treated as new (checked) | passed all | 2026-11-28T14:48:47Z |
| M52 | mode: path arguments ignored (always the dated set) | fails: test_a_path_argument_is_checked_whatever_its_date, test_path_outside_the_repository_exits_1_cannot_tell, test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it | 2026-11-28T14:48:48Z |
| M53 | mode: path arguments filtered by date too | fails: test_a_path_argument_is_checked_whatever_its_date | 2026-11-28T14:48:49Z |
| M54 | mode: no argument checks nothing | fails: test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:48:48Z |
| M55 | mode: no argument checks every retro (no date filter) | fails: test_no_argument_skips_a_retro_dated_2026_11_26, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:48:51Z |
| M56 | --root default: `parents[2]` | passed all | 2026-11-28T14:49:46Z |
| M57 | --root default: the scripts folder (`parents[0]`) | passed all | 2026-11-28T14:49:49Z |
| M58 | --root default: `.` (current directory) | fails: test_default_root_is_the_scripts_own_repository_so_a_temporary_path_is_outside_it | 2026-11-28T14:49:52Z |
| M59 | --root ignored for git (git runs in the default root) | fails: 11 tests | 2026-11-28T14:49:44Z |
| M60 | --root ignored for docs/retros (default root read) | fails: test_no_argument_checks_a_retro_dated_2026_11_27_and_exits_1_when_it_is_unpushed, test_no_argument_checks_only_the_cutoff_retro_when_old_and_new_are_both_unpushed | 2026-11-28T14:49:51Z |
| M61 | reuse: a wrong file imported by path | fails: 15 tests | 2026-11-28T14:49:45Z |
| M62 | reuse: own copy of default_retros using the file-name date (followups not reused) | passed all | 2026-11-28T14:49:52Z |
| M63 | network: a `git fetch` (from the temp repo itself) | fails: test_script_source_runs_no_fetch_ls_remote_or_gh, test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote | 2026-11-28T14:50:01Z |
| M64 | network: a fetch spelled `"fe" + "tch"` to dodge the source scan | fails: test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote | 2026-11-28T14:50:54Z |
| M65 | network: an ls-remote spelled `"ls-" + "remote"` | fails: test_git_commands_run_by_the_checker_include_no_fetch_or_ls_remote | 2026-11-28T14:50:52Z |
| M66 | network: a `["gh", "api"]` list in the source (never run) | fails: test_script_source_runs_no_fetch_ls_remote_or_gh | 2026-11-28T14:50:49Z |
| M67 | network: a `["git", "ls-remote"]` list in the source (never run) | fails: test_script_source_runs_no_fetch_ls_remote_or_gh | 2026-11-28T14:50:52Z |
| M68 | checklist: line removed | fails: test_done_retro_checklist_holds_the_design_line_naming_the_script_as_evidence, test_done_retro_checklist_keeps_every_existing_line_unchanged | 2026-11-28T14:50:54Z |
| M69 | checklist: "on origin" instead of "on origin/main" | fails: both checklist tests | 2026-11-28T14:50:55Z |
| M70 | checklist: Evidence names another script | fails: both checklist tests | 2026-11-28T14:50:54Z |
| M71 | checklist: line moved above the card-463 line | fails: test_done_retro_checklist_keeps_every_existing_line_unchanged | 2026-11-28T14:51:01Z |
| M72 | checklist: line duplicated | fails: test_done_retro_checklist_holds_the_design_line_naming_the_script_as_evidence | 2026-11-28T14:51:31Z |
| M73 | checklist: an older line changed | fails: test_done_retro_checklist_keeps_every_existing_line_unchanged | 2026-11-28T14:51:32Z |

73 mutants plus the control. 59 are caught and 14 pass all: M05, M10, M11, M12, M18, M23, M25, M30, M39, M50, M51, M56, M57, M62.

covered by new tests: M10, M11, M12, M18, M30, M50, M51, M56, M57, M62; guarded elsewhere: none (by nothing); MINOR: M05, M23, M25, M39

Totals: 10 + 0 + 4 = 14, which matches the 14 passed-all rows.

## Boundary tests asked for (test author, in tests/test_retro_pushed_464.py)

I checked each one before asking for it. I wrote it in a QA-only test file in the scratch copies, never in the worktree, and ran it at 14:52:26Z to 14:52:27Z (date -u). It passes on the unmutated green (M00) and fails on every mutant listed for it.

B1. The sixth reason: a remote-tracking ref that git cannot compare with.
- Given a temporary repository with a local bare origin, the seed pushed, and a retro committed after it, where `refs/remotes/origin/main` has been pointed at a blob (`git hash-object -w <retro>`, then `git update-ref refs/remotes/origin/main <blob>`), so that `git rev-parse --verify --quiet` succeeds and `git merge-base --is-ancestor` exits 128
- When `check-retro-pushed.py --root <work> <retro>` runs
- Then it exits 1, stderr is exactly `<retro>:<commit>: cannot tell: cannot compare with refs/remotes/origin/main`, and stdout is empty
- It must catch: M10 (exit 0 on an unknown code, which the card forbids: "it never exits 0 when it cannot tell"), M12 (the same through `!= 1`), M11 (reported as not reachable), M18 (reason text) and M30 (dash instead of the commit).

B2. The date source: the Date: line wins over the file name, and an undated retro is skipped.
- Given two unpushed retros committed in `<work>/docs/retros/`: `card-9001-2026-11-26.md` whose `Date:` line says 2026-11-27, and `notes.md` with no `Date:` line and no date in its name
- When the checker runs with `--root <work>` and no retro argument
- Then it exits 1, stderr is exactly `<work>/docs/retros/card-9001-2026-11-26.md:<commit>: not reachable from origin/main`, and `notes.md` is named nowhere
- It must catch: M50 (date from the file name only), M62 (followups.default_retros not reused) and M51 (an undated retro checked).

B3. The --root default is the script's own repository, the folder above `scripts/`.
- Given a temporary repository with a local bare origin, the seed pushed, an unpushed retro `docs/retros/card-9001-2026-11-27.md` dated 2026-11-27, and copies of `scripts/check-retro-pushed.py` and `scripts/check-retro-followups.py` in `<work>/scripts/`
- When that copy runs with no `--root` and no argument, from the temporary directory (not `<work>`)
- Then it exits 1 and stderr is exactly `<work>/docs/retros/card-9001-2026-11-27.md:<commit>: not reachable from origin/main`
- It must catch: M56 (`parents[2]`) and M57 (`parents[0]`). The existing default-root test only shows that the root is not the temporary directory, so both of these survive it.

## MINOR findings

- M05 (git log's exit code ignored): equivalent. When `git log` fails, its stdout is empty and the result is "retro has no commit yet" either way. No test is needed.
- M23 (origin found by substring): this is visible only with a remote named like `origin-old` and no `origin`. Then the ref check still says "cannot tell" (exit 1) unless a stale `refs/remotes/origin/main` is left over. The exit code is safe, so no test is needed.
- M25 (the short name `origin/main` in rev-parse): equivalent unless a local branch is named `origin/main`. The merge-base still uses the full ref. No test is needed.
- M39 (pushed line showing the resolved path): Note 1 and the red record say `<file>` is the path as given, but every test passes an absolute path that is already resolved. A relative path argument is not tested. Only the stdout text would change, never the exit code. Optional: one test running from `cwd=<work>` with the argument `docs/retros/<name>`.
- The design text writes `<file>: cannot tell: ...` with no commit field. Note 1 settled the `<file>:<commit or ->:` form and the green follows Note 1. There is no defect here, but the design is out of date on this point.
- The green adds a sixth reason, "cannot compare with refs/remotes/origin/main", which is beyond the design's five. It is sound (exit 1, never 0), but nothing tests it yet. B1 covers it, and the slice or the card should list it as the sixth reason.

## Seat note

This seat was launched on its own probe after the coach's verdict. It is a fresh context and is not the author of the design, the red or the green. It ran no push, no gh and no network call, made no commit, and changed nothing in the worktree. `git -C ~/projects/wt-464 status --short` was empty at the end.

Next: the boundary tests B1, B2 and B3 by the test author, started by the facilitator after the coach's verdict (D308, D310).
