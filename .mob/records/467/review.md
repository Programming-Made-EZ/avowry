CHANGES

# Card 467 QA review (QA reviewer, non-author: claude opus, claude-opus-5-5, ctx-467q, fresh; written 2026-11-28T18:20Z from date -u)

Revert table on the GREEN commit 8515fcf (branch card-467, worktree ~/projects/wt-467), before the refactor (D308, D310). Every mutation was made on a scratch copy (scripts/, tests/, docs/mob/STARTUP.md taken with `git show 8515fcf:<path>`) in a temp folder outside the worktree; one fresh copy per mutation; then `python -m unittest tests.test_rerank_note_467` in that copy. Baseline of the unmutated copy: 2026-11-28T18:05:25Z to 18:06:09Z, Ran 32 tests, OK. No push, no fetch, no gh, no network, no commit; `git -C ~/projects/wt-467 status --short` was empty at 18:18:02Z and at the end.

Read: the card, slice.md Note 1, architect.md (contract table, sections 1 to 6), red-record.md, green-record.md, scripts/check-rerank-note.py, tests/test_rerank_note_467.py, the STARTUP.md change, and `git diff main...card-467` (3 files: STARTUP.md +1, the script, the tests).

## Revert table

Times are UTC on 2026-11-28 from the harness clock (start to end of each unittest run; up to 8 ran in parallel). "failed: N" names the first failing test and the count.

| id | rule | mutation | result | time |
|---|---|---|---|---|
| Q01 | rev-parse 128 | `code == 128` -> `code == 129` | failed: 1, test_directory_that_is_not_a_git_repository_exits_1 | 18:07:10-18:08:39 |
| Q02 | rev-parse other nonzero (other-exit row 1) | line text `cannot run git` -> `cannot start git` | passed all | 18:07:10-18:08:40 |
| Q03 | rev-parse other nonzero (other-exit row 1) | the other-nonzero raise removed (proceeds with an empty root) | passed all | 18:07:10-18:08:40 |
| Q04 | git missing (Note 1) | line text `git executable not found` -> `git not found` | failed: 1, test_missing_git_executable_exits_1 | 18:07:10-18:08:39 |
| Q05 | root from rev-parse --show-toplevel | `root = os.path.abspath(repo)` (the --repo string) | passed all | 18:07:10-18:08:39 |
| Q06 | log -- retro/note, 128 or other (other-exit rows 2, 4) | line text `cannot read commit log` -> `cannot read log` | passed all | 18:07:10-18:08:40 |
| Q07 | log -- retro/note, 128 or other (other-exit rows 2, 4) | the raise removed (a failing log counts as no commit) | passed all | 18:07:10-18:08:38 |
| Q08 | retro with no commit is skipped | `if not commit: continue` removed | failed: 2, test_only_an_uncommitted_retro_counts_as_no_retro | 18:07:10-18:08:39 |
| Q09 | previous retro by ancestry | is-ancestor arguments swapped | failed: 5, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:08:38-18:10:07 |
| Q10 | previous retro by ancestry | leader never replaced (first retro in path order kept) | failed: 3, test_note_after_the_newest_retro_passes_with_several_retros | 18:08:39-18:10:04 |
| Q11 | tie rule | `min` -> `max` | failed: 3, test_retros_in_one_commit_tie_and_the_first_path_in_order_is_named | 18:08:39-18:10:08 |
| Q12 | tie rule | tie branch removed (same commit falls to merge-base, later path wins) | failed: 3, test_retros_in_one_commit_tie_and_the_first_path_in_order_is_named | 18:08:39-18:10:07 |
| Q13 | merge-base among retros, 128 or other (other-exit row 6) | the raise removed (leader kept) | passed all | 18:08:39-18:10:08 |
| Q14 | merge-base among retros, 128 or other (other-exit row 6) | line text `cannot determine ancestry` -> `ancestry unknown` | passed all | 18:08:40-18:10:07 |
| Q15 | status --porcelain, 128 or other (other-exit row 3) | the raise removed (falls through to the log) | passed all | 18:08:40-18:10:09 |
| Q16 | status --porcelain, 128 or other (other-exit row 3) | line text `cannot check status` -> `status failed` | passed all | 18:08:40-18:10:10 |
| Q17 | untracked `??` is not committed | `??` prefix test removed | passed all | 18:10:04-18:11:33 |
| Q18 | added `A ` is not committed | `A ` prefix test removed | passed all | 18:10:07-18:11:36 |
| Q19 | `??` and `A ` | both prefix tests removed (only the empty-log fallback decides) | passed all | 18:10:07-18:11:36 |
| Q20 | log -- note empty, clean status | empty-log fallback removed (`return False`) | failed: 1, test_ignored_note_with_no_commit_exits_1_not_committed | 18:10:07-18:11:33 |
| Q21 | tracked note with edits counts by its last commit | any status output counts as not committed | failed: 2, test_tracked_note_with_uncommitted_edits_counts_by_its_last_commit | 18:10:08-18:11:36 |
| Q22 | every note status-checked before any ancestry (criterion 2) | status check moved into the ancestry loop | failed: 2, test_uncommitted_note_fails_even_when_a_committed_note_passes | 18:10:08-18:11:37 |
| Q23 | same-commit case | `note_commit == retro_commit` check removed | passed all (equivalent: `merge-base --is-ancestor X X` exits 0) | 18:10:09-18:11:38 |
| Q24 | same-commit case | same commit counted as older (strictly after) | failed: 2, test_note_committed_in_the_same_commit_as_the_retro_exits_0 | 18:10:10-18:11:40 |
| Q25 | note in or after by ancestry | is-ancestor arguments swapped | failed: 14, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:11:33-18:13:02 |
| Q26 | merge-base retro vs note, 128 or other (other-exit row 5) | the raise removed (treated as older) | passed all | 18:11:33-18:13:04 |
| Q27 | merge-base retro vs note, 128 or other (other-exit row 5) | line text `cannot determine ancestry against` -> `ancestry unknown against` | passed all | 18:11:36-18:13:07 |
| Q28 | older line names the first note | `notes[0]` -> `notes[-1]` | passed all | 18:11:36-18:13:07 |
| Q29 | older line (stderr, exit 1) | `older than the retro` -> `older than retro` | failed: 5, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:11:36-18:13:07 |
| Q30 | not committed line | `not committed` -> `uncommitted` | failed: 5, test_added_but_uncommitted_note_exits_1_not_committed | 18:11:37-18:13:07 |
| Q31 | no-note line | trailing `/` dropped | failed: 5, test_newest_retro_by_history_is_chosen_not_by_name | 18:11:38-18:13:07 |
| Q32 | no-retro line | `no retro found` -> `no retros found` | failed: 3, test_empty_repository_exits_1_with_the_no_retro_line | 18:11:40-18:13:12 |
| Q33 | not-a-git line names `<repo>` as given | `os.path.abspath(repo)` in the line | passed all | 18:13:02-18:14:37 |
| Q34 | pass line (stdout, exit 0) | `committed in or after` -> `committed after` (same-commit return) | failed: 2, test_note_committed_in_the_same_commit_as_the_retro_exits_0 | 18:13:04-18:14:39 |
| Q35 | pass line stream | written to stderr | failed: 11, test_default_repo_is_the_current_directory | 18:13:07-18:14:40 |
| Q36 | failure line stream | written to stdout | failed: 20, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:13:07-18:14:39 |
| Q37 | failure exit code | `return 1` -> `return 2` | failed: 20, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:13:07-18:14:40 |
| Q38 | pass exit code | `return 0` -> `return 1` | failed: 11, test_default_repo_is_the_current_directory | 18:13:07-18:14:42 |
| Q39 | root-relative forward-slash paths | `os.path.join(rel_dir, n)` (backslash on Windows) | failed: 25, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:13:07-18:14:40 |
| Q40 | --repo default `.` | default `..` | failed: 1, test_default_repo_is_the_current_directory | 18:13:12-18:14:46 |
| Q41 | only `*.md` files | `.md` filter removed | passed all | 18:14:37-18:16:09 |
| Q42 | path order of the scan | sorted descending | passed all | 18:14:39-18:16:09 |
| Q43 | retro folder docs/retros | `docs/retro` | failed: 28, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:14:39-18:15:48 |
| Q44 | note folder .mob/records/rerank | `.mob/records/re-rank` | failed: 25, test_a_retro_edited_in_a_later_commit_becomes_the_newest | 18:14:40-18:15:55 |
| Q45 | missing folder counts as no files | raises instead | failed: 7, test_empty_repository_exits_1_with_the_no_retro_line | 18:14:40-18:16:10 |
| Q46 | only files, not subfolders | `isfile` filter dropped | passed all | 18:14:40-18:16:13 |
| Q47 | previous retro by ancestry, never clock (criteria 2 and 3) | leader chosen by committer time (`git show -s --format=%ct`) | passed all | 18:14:42-18:16:14 |
| Q48 | note vs retro by ancestry, never clock (criterion 2) | note compared by committer time | failed: 2, test_note_committed_before_the_retro_is_older_even_with_a_later_clock_and_file_time | 18:14:46-18:16:19 |
| R01 | runbook bullet text | `--repo .` dropped from the bullet | failed: 2, test_every_other_runbook_line_is_unchanged | 18:15:48-18:16:59 |
| R02 | runbook bullet present | bullet removed | failed: 2, test_every_other_runbook_line_is_unchanged | 18:15:55-18:17:02 |
| R03 | runbook bullet position | moved below the task-force bullet | failed: 1, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 18:16:09-18:17:10 |
| R04 | runbook bullet text | `stop when it exits 1` -> `stop when it fails` | failed: 2, test_every_other_runbook_line_is_unchanged | 18:16:10-18:17:10 |

52 rows: 31 caught, 21 passed all (Q02, Q03, Q05, Q06, Q07, Q13, Q14, Q15, Q16, Q17, Q18, Q19, Q23, Q26, Q27, Q28, Q33, Q41, Q42, Q46, Q47).

covered by new tests: Q06, Q07, Q15, Q16, Q17, Q18, Q19, Q47; guarded elsewhere: Q23 (by git itself: `merge-base --is-ancestor X X` exits 0, so the mutant is equivalent and the same-commit outcome stays held by test_note_committed_in_the_same_commit_as_the_retro_exits_0 and Q24); MINOR: Q02, Q03, Q05, Q13, Q14, Q26, Q27, Q28, Q33, Q41, Q42, Q46

Totals: 8 + 1 + 12 = 21 passed-all rows; 21 + 31 caught = 52 rows.

## Probes behind the boundary tests (scratch repositories, GREEN copy and mutant copies, 2026-11-28 about 18:10Z to 18:19Z)

- Note committed after the retro, removed in a later commit, then re-created untracked (`??`; its log still names the removal commit): GREEN exits 1 `<note>: not committed`; Q17 and Q19 exit 0 with the pass line.
- Same, then `git add` (`A `): GREEN exits 1 `<note>: not committed`; Q18 and Q19 exit 0.
- `.git/index` overwritten with garbage: GREEN exits 1 `<note>: cannot check status`; Q15 exits 0 with the pass line (a status failure becomes a pass); Q16 prints the changed text.
- Root tree object of the retro's commit removed (retro at C1, an unrelated file at C2, note at C3): GREEN exits 1 `docs/retros/card-1.md: cannot read commit log`; Q07 gives `docs/retros: no retro found`; Q06 prints the changed text.
- Root tree object of the note's commit removed (note at C1, other at C2, retro at C3): GREEN exits 1 `.mob/records/rerank/n1.md: cannot read commit log`; Q07 gives `not committed`; Q06 the changed text.
- Retro A committed with date 2026-11-20, note with 2026-11-21, then retro B (a child) with 2026-11-02: GREEN exits 1 `<note>: older than the retro (docs/retros/card-2-b.md)`; Q47 exits 0 naming retro A.

## The six other-exit rows: reachable portably?

Three of the six are reachable with a real git in a temporary repository, so the red and green records' reason ("cannot be provoked without a fake git") does not hold for them:
- Row 2, log -- retro 128: yes, remove a loose tree object the retro's log must read (B4).
- Row 3, status --porcelain 128: yes, overwrite `.git/index` with garbage (B3).
- Row 4, log -- note 128: yes, remove a loose tree object only the note's log reads (B5).
- Row 1, rev-parse other nonzero: not found. Running inside `.git` gives 128 ("must be run in a work tree"), which prints the not-a-git line; a copied python.exe named git.exe would give exit 2 but is not portable.
- Rows 5 and 6, merge-base 128: not found. `log -n 1 -- <path>` walks the same commits first, so any damaged commit object stops the log before merge-base runs (both probes gave `cannot read commit log`).

## Boundary tests asked for (by the test author, in tests/test_rerank_note_467.py)

B1. A note re-created untracked after its removal commit is not committed.
- Given a retro committed, then a note committed after it, then the note removed in a later commit (`git rm`, commit), then the note file written again and left untracked (status starts with `??`; its log names the removal commit)
- When the check runs
- Then it exits 1, stdout is empty and stderr is exactly `<note>: not committed`.
- Must catch: Q17, Q19.

B2. A note re-created and added after its removal commit is not committed.
- Given the B1 history, then `git add` of the re-created note (status starts with `A `)
- When the check runs
- Then it exits 1 with exactly `<note>: not committed` on stderr.
- Must catch: Q18, Q19.

B3. A failing status stops the check.
- Given a retro committed and a note committed after it, then `.git/index` of the temporary repository overwritten with garbage bytes
- When the check runs
- Then it exits 1, stdout is empty and stderr is exactly `<note>: cannot check status`.
- Must catch: Q15 (it passes with exit 0), Q16.

B4. A failing log for a retro stops the check.
- Given a retro committed in C1, an unrelated file in C2 and a note in C3, then the loose root tree object of C1 removed from `.git/objects` (made writable first)
- When the check runs
- Then it exits 1 with exactly `<retro>: cannot read commit log` on stderr.
- Must catch: Q06, Q07.

B5. A failing log for a note stops the check.
- Given a note committed in C1, an unrelated file in C2 and a retro in C3, then the loose root tree object of C1 removed
- When the check runs
- Then it exits 1 with exactly `<note>: cannot read commit log` on stderr.
- Must catch: Q06, Q07.

B6. The previous retro is chosen by history even when its commit clock is earlier.
- Given retro `docs/retros/card-1-a.md` committed with author and committer date 2026-11-20, a note committed next with 2026-11-21, then retro `docs/retros/card-2-b.md` committed last with 2026-11-02
- When the check runs
- Then it exits 1 with exactly `<note>: older than the retro (docs/retros/card-2-b.md)` on stderr.
- Must catch: Q47 (it exits 0 naming card-1-a.md). Criteria 2 and 3 depend on this: every existing retro test commits with rising clocks, so clock order and history order never disagree for retros.

## MINOR findings

- Q02, Q03: the rev-parse other-nonzero row is not reachable portably; the line is implemented as Note 1 asks.
- Q05: `--repo <subfolder>` (green branch 3) is untested; criteria run `--repo` at the root, and paths stay root-relative either way.
- Q13, Q14, Q26, Q27: the merge-base error rows are not reachable portably. Q13 would fail open (leader kept) if one were ever reached; Q26 fails closed.
- Q28: which of several older notes is named (green branch 6) is untested, by choice.
- Q33: the not-a-git test passes an absolute path, so a line naming the resolved path also passes; a relative `--repo` would pin "path as given". No criterion names this case.
- Q41, Q46: the `*.md` and files-only filters (green branch 1) are untested.
- Q42: the path order of the scan is held only where the tie rule (min) or a single qualifying note fixes the output.
- Q23: the `note_commit == retro_commit` check is redundant with `merge-base --is-ancestor` (equivalent mutant); the refactor may keep or drop it.
- Running inside `.git` prints `<repo>: not a git repository` (git exits 128 with "must be run in a work tree"); acceptable wording.
- The red and green records call rows 2, 3 and 4 unreachable without a fake git; B3, B4 and B5 show they are reachable.

This seat (QA reviewer, ctx-467q) was launched on its own probe after the coach's verdict.

Next: the boundary tests B1 to B6 by the test author, started by the facilitator after the coach's verdict (D308, D310).

## Correction (coach WARN AC-184; facilitator, 2026-11-28T18:23:10Z from date -u)

The totals on lines 68 and 72 are wrong: the table holds 48 rows (Q01 to Q48), of which 27 were caught and 21 passed all, not 52 rows with 31 caught. The seat's own scratch files agree with the table: mutations.json and results.jsonl in its temp folder each hold 48 mutation ids. The cause is an arithmetic slip in the seat's totals (its hand-back report repeated the same 52 and 31); no mutation ran without being tabled. The count line itself is right and stands unchanged: 8 covered by new tests, 1 guarded elsewhere and 12 MINOR make the 21 passed-all rows; 21 + 27 = 48.

## Re-run on the refactor (05938a4)

QA reviewer, claude-opus-5-5, ctx-467q (resumed by the coordinator's message); written 2026-11-28T19:06Z from date -u. D310 (b): the caught mutations re-run on the refactor commit before the sign-off.

On the totals and the Correction above: both counts hold, they just count different rows. The table has 52 rows. 48 of them (Q01 to Q48) mutate the script and 4 (R01 to R04) mutate docs/mob/STARTUP.md. mutations.json and results.jsonl in the temp folder each hold 52 ids, R01 to R04 included. Script rows: 48, of which 27 were caught and 21 passed all. All rows: 52, of which 31 were caught. The count line is unchanged either way. This re-run covers all 31 caught rows (the 27 script rows plus R01 to R04) and the 8 rows B1 to B6 now cover, so 39 rows in all.

Method. ~/projects/wt-467 is at 05938a4 (tests from 376813a, 38 tests) and `git status --short` is empty. I read the refactored script and wrote it with the file tool to eight scratch copies (s1.py to s8.py), plus one scratch copy of STARTUP.md. `cmp` showed every copy byte-identical to the worktree file. Each mutation was made with the edit tool on one copy and undone with the edit tool after its run, and `cmp` confirmed every copy matched the worktree again before the next round.

The tests ran through a small runner. It loads the committed tests/test_rerank_note_467.py in place, read-only (`python -B`, no bytecode written), points the module's SCRIPT, and RUNBOOK for R01 to R04, at the scratch copy, and runs the module with unittest. That is `python -m unittest tests.test_rerank_note_467` against the scratch copy, without copying the test file. Baselines: unmutated copy 18:49:50Z-18:50:49Z, ran 38, passed all; the same with the scratch runbook, ran 38, passed all; `python -B -m unittest tests.test_rerank_note_467` in the worktree about 18:48Z, OK (nothing written there; status still empty). Up to eight runs went in parallel. Times are UTC on 2026-11-28.

AC-139: in round 1 I appended the runner's output to a scratch file with `tee -a`, which is a shell write. I stopped there. The file is in the temp folder, not in any repository, so `git checkout` does not apply, and I have not used it since. Every result below comes from the command output and was written here with the edit tool. In the first review, before this rule was given to me, I also changed two scratch probe scripts (probe.py) with sed and a python one-liner; those are scratch files in the temp folder too, and no repository file was written that way.

| id | rule | mutation as applied to 05938a4 (new form where the code moved) | result | time |
|---|---|---|---|---|
| Q01 | rev-parse 128 | `if code == GIT_EXIT_NOT_A_REPOSITORY:` -> `if code == 129:` (new form: the named constant) | failed 1: test_directory_that_is_not_a_git_repository_exits_1 | 18:52:33-18:54:14 |
| Q04 | git missing line | `git executable not found` -> `git not found` | failed 1: test_missing_git_executable_exits_1 | 18:52:33-18:54:14 |
| Q08 | retro with no commit skipped | `if not commit: continue` removed | failed 2: test_only_an_uncommitted_retro_counts_as_no_retro, test_uncommitted_retro_is_not_a_candidate | 18:52:33-18:54:14 |
| Q09 | previous retro by ancestry | `is_ancestor(root, best[1], commit, ...)` -> `is_ancestor(root, commit, best[1], ...)` (new form: the helper's arguments) | failed 6: test_a_retro_edited_in_a_later_commit_becomes_the_newest, test_b6_previous_retro_is_chosen_by_history_not_by_commit_clock, test_newest_retro_by_history_is_chosen_not_by_name, test_note_after_the_newest_retro_passes_with_several_retros, test_note_between_two_retros_is_older_than_the_newer_retro, test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro | 18:52:33-18:54:14 |
| Q10 | previous retro: leader never replaced | `if is_ancestor(...):` -> `if is_ancestor(...) and False:` (new form: merge-base still runs, the update never happens) | failed 4: test_b6_..., test_note_after_the_newest_retro_passes_with_several_retros, test_note_between_two_retros_is_older_than_the_newer_retro, test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro | 18:52:33-18:54:13 |
| Q11 | tie rule | `min` -> `max` | failed 3: the three tied-retro tests | 18:52:33-18:54:15 |
| Q12 | tie rule | tie branch removed | failed 3: the three tied-retro tests | 18:52:33-18:54:14 |
| Q20 | empty-log fallback | `return not newest_commit(root, note)` -> `return False` | failed 1: test_ignored_note_with_no_commit_exits_1_not_committed | 18:52:33-18:54:12 |
| Q21 | tracked note with edits counts by its last commit | `out.startswith(UNCOMMITTED_STATUS_PREFIXES)` -> `out.strip() != ""` (new form: the constant) | failed 2: test_tracked_note_with_uncommitted_edits_counts_by_its_last_commit, test_tracked_older_note_edited_in_the_working_tree_is_still_older | 18:54:58-18:56:41 |
| Q22 | every note status-checked before any ancestry | the two note loops merged into one | failed 2: test_the_check_does_not_change_the_repository, test_uncommitted_note_fails_even_when_a_committed_note_passes | 18:54:58-18:56:42 |
| Q24 | same-commit case | `note_commit == retro_commit or is_ancestor(...)` -> `note_commit != retro_commit and is_ancestor(...)` (new form: one condition now) | failed 2: test_note_committed_in_the_same_commit_as_the_retro_exits_0, test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro | 18:54:58-18:56:42 |
| Q25 | note in or after by ancestry | `is_ancestor(root, retro_commit, note_commit, error)` -> `is_ancestor(root, note_commit, retro_commit, error)` | failed 15 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest; includes test_b6_...) | 18:54:58-18:56:42 |
| Q29 | older line | `older than the retro` -> `older than retro` | failed 6 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest; includes test_b6_...) | 18:54:58-18:56:42 |
| Q30 | not committed line | `not committed` -> `uncommitted` | failed 7 (includes test_b1_..., test_b2_..., test_untracked_note_exits_1_not_committed, test_added_but_uncommitted_note_exits_1_not_committed) | 18:54:58-18:56:42 |
| Q31 | no-note line | trailing `/` dropped | failed 5 (first: test_newest_retro_by_history_is_chosen_not_by_name; includes test_no_note_exits_1_naming_the_retro) | 18:54:58-18:56:41 |
| Q32 | no-retro line | `no retro found` -> `no retros found` | failed 3: test_empty_repository_exits_1_with_the_no_retro_line, test_no_retro_at_all_exits_1, test_only_an_uncommitted_retro_counts_as_no_retro | 18:54:58-18:56:42 |
| Q34 | pass line, same-commit path | the single `return` -> `("%s: committed after %s" if note_commit == retro_commit else "%s: committed in or after %s") % ...` (new form: the refactor has one return for both paths, so the text changes on the same-commit path only, as in the original row) | failed 2: test_note_committed_in_the_same_commit_as_the_retro_exits_0, test_note_in_the_same_commit_as_the_newest_retro_passes_with_an_older_retro | 18:57:13-18:58:55 |
| Q35 | pass line stream | stdout -> stderr | failed 11 (first: test_default_repo_is_the_current_directory) | 18:57:13-18:58:56 |
| Q36 | failure line stream | stderr -> stdout | failed 26 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest) | 18:57:13-18:58:53 |
| Q37 | failure exit code | `return 1` -> `return 2` | failed 26 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest) | 18:57:13-18:58:53 |
| Q38 | pass exit code | `return 0` -> `return 1` | failed 11 (first: test_default_repo_is_the_current_directory) | 18:57:13-18:58:55 |
| Q39 | root-relative forward-slash paths | `os.path.join(rel_dir, n)` | failed 31 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest) | 18:57:13-18:58:54 |
| Q40 | --repo default | `.` -> `..` | failed 1: test_default_repo_is_the_current_directory | 18:57:13-18:58:54 |
| Q43 | retro folder | `docs/retro` | failed 34 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest) | 18:57:13-18:58:33 |
| Q44 | note folder | `.mob/records/re-rank` | failed 30 (first: test_a_retro_edited_in_a_later_commit_becomes_the_newest) | 18:59:24-19:00:51 |
| Q45 | missing folder counts as no files | raises instead | failed 7 (first: test_empty_repository_exits_1_with_the_no_retro_line) | 18:59:24-19:01:04 |
| Q48 | note vs retro by ancestry, never clock | `is_ancestor(root, retro_commit, note_commit, error)` in the condition -> committer-time compare (`git show -s --format=%ct`) (new form: the helper call replaced) | failed 3: test_b6_previous_retro_is_chosen_by_history_not_by_commit_clock, test_note_committed_before_the_retro_is_older_even_with_a_later_clock_and_file_time, test_note_with_an_earlier_clock_but_committed_after_the_retro_exits_0 | 18:59:24-19:01:08 |
| R01 | runbook bullet text | `--repo .` dropped (scratch STARTUP.md) | failed 2: test_every_other_runbook_line_is_unchanged, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:01:36-19:02:46 |
| R02 | runbook bullet present | bullet removed | failed 2: test_every_other_runbook_line_is_unchanged, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:02:58-19:03:51 |
| R03 | runbook bullet position | moved below the task-force bullet | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:03:58-19:04:52 |
| R04 | runbook bullet text | `stop when it exits 1` -> `stop when it fails` | failed 2: test_every_other_runbook_line_is_unchanged, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:05:02-19:05:55 |
| Q06 | log 128/other line (rows 2, 4) | `cannot read commit log` -> `cannot read log` | failed 2: test_b4_failing_log_for_a_retro_stops_the_check, test_b5_failing_log_for_a_note_stops_the_check | 18:59:24-19:01:07 |
| Q07 | log 128/other stops the check | the raise in newest_commit removed | failed 2: test_b4_failing_log_for_a_retro_stops_the_check, test_b5_failing_log_for_a_note_stops_the_check | 18:59:24-19:01:06 |
| Q15 | status 128/other stops the check | the raise in is_uncommitted removed | failed 1: test_b3_failing_status_stops_the_check | 18:59:24-19:01:06 |
| Q16 | status 128/other line | `cannot check status` -> `status failed` | failed 1: test_b3_failing_status_stops_the_check | 18:59:24-19:01:07 |
| Q17 | untracked `??` is not committed | `UNCOMMITTED_STATUS_PREFIXES = ("A ",)` (new form: the constant) | failed 1: test_b1_note_recreated_untracked_after_its_removal_is_not_committed | 18:59:24-19:01:07 |
| Q18 | added `A ` is not committed | `UNCOMMITTED_STATUS_PREFIXES = ("??",)` (new form: the constant) | failed 1: test_b2_note_recreated_and_added_after_its_removal_is_not_committed | 19:01:36-19:02:46 |
| Q19 | `??` and `A ` | the `if out.startswith(UNCOMMITTED_STATUS_PREFIXES): return True` lines removed | failed 2: test_b1_..., test_b2_... | 19:01:36-19:02:47 |
| Q47 | previous retro by ancestry, never clock | `if is_ancestor(root, best[1], commit, ...):` -> committer-time compare (new form: the helper call replaced) | failed 1: test_b6_previous_retro_is_chosen_by_history_not_by_commit_clock | 19:01:36-19:02:46 |

covered by new tests: none; guarded elsewhere: none; MINOR: none

Totals (checked against this table's 39 rows): 27 script rows caught before + 4 runbook rows caught before + 8 rows B1 to B6 cover = 39 re-run; 39 caught, 0 passed all; 0 + 0 + 0 = 0 passed-all rows in the count line. B1 to B6 catch every mutation they were asked to catch: Q17 and Q19 (B1), Q18 and Q19 (B2), Q15 and Q16 (B3), Q06 and Q07 (B4, B5), Q47 (B6). The 13 rows not re-run (Q23 guarded by git, and the 12 MINOR rows) passed all on the green and are not claimed here.

No mutation passes all on the refactor. The refactor keeps every caught behaviour, and each caught mutation still fails at least one test. Several fail more tests than on the green because the B tests catch them too: for example Q09, Q10, Q25, Q29 and Q48 (B6), Q30 (B1, B2), and the stream, exit-code, path and folder rows Q36, Q37, Q39, Q43 and Q44.


## Facilitator correction of the AC-184 correction (2026-11-28T19:08:22Z from date -u)

The Correction (coach WARN AC-184) above is itself wrong, and the seat's first totals were right: the first table holds 52 rows, Q01 to Q48 mutating the script and R01 to R04 mutating docs/mob/STARTUP.md, of which 31 were caught and 21 passed all (21 + 31 = 52). The seat's mutations.json and results.jsonl each hold 52 entries. The facilitator's check counted only rows and ids matching Q followed by two digits, so it missed the four R rows; the coach's count of 48 missed them the same way. The count line and the 21 passed-all rows were right throughout. The re-run section above re-runs 39 rows (27 script rows and 4 runbook rows caught before, and the 8 rows B1 to B6 cover); all 39 are caught.

Next: the product manager's sign-off on a committed bundle, started by the facilitator after the coach's verdict (D310).
