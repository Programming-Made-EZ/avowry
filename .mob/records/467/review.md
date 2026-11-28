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

## Re-check of the narrowed runbook guard (35ae9a1)

QA reviewer, claude-opus-5-5, ctx-467q (resumed by the coordinator's message after coach FAIL AC-198); written 2026-11-28T19:44Z from date -u. This is the non-author check of 35ae9a1, which narrowed test_every_other_runbook_line_is_unchanged to test_every_other_line_of_runbook_section_5_is_unchanged after main was merged into card-467 (d04b357).

What changed. The merge added one line to section 7 of docs/mob/STARTUP.md (the AC-189 FILE WRITING line), which broke the whole-file pin. The narrowed test takes section 5 from the `## 5. The loop` line up to the `## 6. Escalation` line. It finds the matching slice of the old per-line pins (RUNBOOK_LINE_HASHES) by the SHA-256 of those two heading lines. It then requires section 5, with the bullet removed, to equal that slice in order, and section 5 to be exactly one line longer. test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet is unchanged: it still requires the first bullet after the heading to sit at the absolute index FIRST_BULLET_OF_SECTION_5_INDEX = 27 (line 28).

Method. ~/projects/wt-467 is at 35ae9a1 and `git status --short` is empty. The script is unchanged since 05938a4; scratch copy s1.py is byte-identical (`cmp`). I read the merged STARTUP.md and wrote it with the file tool to three scratch copies (b1.md to b3.md), each `cmp`-identical to the worktree file. Each mutation was made with the edit tool on one copy and undone with the edit tool, and `cmp` confirmed every copy matched the worktree again before the next round. The same runner as in the re-run section above loads the committed test file in place, read-only (`python -B`), with RUNBOOK pointed at the scratch copy, and runs the module with unittest, i.e. `python -m unittest tests.test_rerank_note_467` against the copy. Baseline on the unmutated merged copy: 19:33:13Z-19:34:07Z, ran 38, passed all. All rows ran 38 tests; times are UTC on 2026-11-28. No file was written through the shell in this check.

| id | rule | mutation (scratch STARTUP.md at 35ae9a1) | result | time |
|---|---|---|---|---|
| R01 | bullet text | `--repo .` dropped from the bullet | failed 2: test_every_other_line_of_runbook_section_5_is_unchanged, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:34:18-19:35:22 |
| R02 | bullet present | bullet removed | failed 2: both runbook tests | 19:34:18-19:35:22 |
| R03 | bullet position | bullet moved below the task-force bullet (still in section 5) | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 19:34:18-19:35:22 |
| R04 | bullet text | `stop when it exits 1` -> `stop when it fails` | failed 2: both runbook tests | 19:35:41-19:36:45 |
| R05 | non-bullet section 5 line unchanged | task-force bullet `is a requirement` -> `is a rule` | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 19:35:41-19:36:45 |
| R06 | non-bullet section 5 line present | task-force bullet deleted | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 19:35:41-19:36:46 |
| R07 | section 7 out of scope | a line added at the end of section 7 | passed all (as required: out of scope) | 19:37:03-19:38:08 |
| R08 | nothing else added to section 5 | a line added after the task-force bullet | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 19:37:03-19:38:08 |
| R09 | end heading (its hash locates the pinned slice) | `## 6. Escalation` -> `## 6. Escalation and owners` | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged (ValueError from `lines.index("## 6. Escalation")`) | 19:37:03-19:38:08 |
| R10 | start heading (its hash locates the pinned slice) | `## 5. The loop` -> `## 5. The loop (kickoff)` | failed 2: both runbook tests (ValueError from `lines.index("## 5. The loop")`) | 19:38:37-19:39:42 |
| R11 | order of section 5 lines | first bullet and task-force bullet swapped, check bullet left as the second bullet | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged (the position test passes, since index 27 is still a bullet and the next line is still the check bullet) | 19:38:37-19:39:42 |
| R12 | bullet appears once | a second copy of the bullet added at the end of section 5 | failed 2: both runbook tests | 19:38:37-19:39:41 |
| R13 | section 5 blank line (part of the pinned slice) | the blank line before `## 6. Escalation` deleted | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 19:40:08-19:41:20 |
| R14 | section 1 out of scope (line edited) | `An expired login is` -> `An expired login is always` | passed all (out of scope) | 19:40:08-19:41:20 |
| R15 | section 4 out of scope (line added above section 5) | a line added at the end of section 4 | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet (a false alarm: the first bullet of section 5 moves to index 28 against the absolute pin 27) | 19:40:08-19:41:20 |
| R16 | section 6 out of scope (line added below section 5) | a line added at the end of section 6 | passed all (out of scope) | 19:41:39-19:43:07 |
| R17 | bullet in section 5, not elsewhere | bullet moved from section 5 to the end of section 7 | failed 2: both runbook tests | 19:41:39-19:43:07 |
| R18 | section 1 out of scope (line deleted above section 5) | the `An expired login` line of section 1 deleted | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet (a false alarm: the first bullet moves to index 26) | 19:41:39-19:43:07 |

covered by new tests: none; guarded elsewhere: none; MINOR: R07, R14, R16 (out of scope by design: after AC-198 the guard pins section 5 only, so lines outside it are not pinned; these passes are the narrowing working as intended, and no action is needed)

Totals (checked against this table's 18 rows, all with the R prefix): 15 failed + 3 passed all = 18; the 3 passed-all rows (R07, R14, R16) are the 3 in the count line, and 0 + 0 + 3 = 3. Of the 15 failures, 13 are intended catches (R01 to R06, R08 to R13, R17). The other 2 are false alarms on out-of-scope lines (R15, R18).

What this means. Every section 5 change is caught: text, deletion, addition, order, the blank lines, both headings, a duplicate bullet, and the bullet leaving the section. Lines below section 5 (sections 6 and 7) are out of scope and pass. Edits that keep the line count above section 5 also pass (R14). But adding or deleting any line in sections 1 to 4 still fails the position test (R15, R18). FIRST_BULLET_OF_SECTION_5_INDEX = 27 is an absolute line index, so the next merge from main that adds a line above section 5 will fail the guard the same way AC-198 did. The narrowing covers only the half of the file below section 5.

Change needed (a guard fix by the test author, not a new boundary test for the script):
- Given docs/mob/STARTUP.md at 35ae9a1 with one line added at the end of section 4 (and, as a second case, one line deleted from section 1)
- When the RunbookGuardTests run
- Then both runbook tests pass, because the position check is relative to the section 5 heading (the first bullet is the first "- " line after `## 5. The loop`, and the check bullet follows it directly) instead of the absolute index 27. R03, R11, R12 and R17 must still fail exactly as in the table above.

The heading hashes are used soundly. Each heading occurs once in the old pins and once in the file. Renaming either heading stops the test (R09, R10) instead of slicing the wrong lines, and the pinned slice is the five old lines of section 5 (heading, blank, first bullet, task-force bullet, blank).

Next (corrected by the facilitator at 2026-11-28T19:46:51Z, coach WARN AC-199): the position fix by the test author (ctx-467r4), then QA's check of it, then the product manager's notice, then the gate, each started by the facilitator after the coach's verdict (D296).

## Check of the position fix (c91e0f8)

QA reviewer, claude-opus-5-5, ctx-467q (resumed by the coordinator's message); written 2026-11-28T20:17Z from date -u. This is the non-author check of c91e0f8. test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet now requires the first bullet to sit FIRST_BULLET_OF_SECTION_5_OFFSET = 2 lines below `## 5. The loop`, instead of at the absolute index 27. The fix is the "Position test fixed (ctx-467r4)" section of red-record.md. c91e0f8 changes only tests/test_rerank_note_467.py (5 lines added, 3 removed). docs/mob/STARTUP.md and the script are unchanged since 35ae9a1.

Method. Same as the re-check above. ~/projects/wt-467 is at c91e0f8 and `git status --short` is empty. The scratch copies b1.md to b3.md and s1.py are `cmp`-identical to the worktree files. Each mutation was made and undone with the edit tool, and every copy was confirmed identical again after each round. Before each run I counted the changed lines in a diff against the worktree file, to confirm the mutation was really in place. The runner loads the committed test file in place, read-only (`python -B`), with RUNBOOK pointed at the copy; that is `python -m unittest tests.test_rerank_note_467` against the copy. Baseline: 20:03:02Z-20:04:02Z, ran 38, passed all. Every row ran 38 tests; times are UTC on 2026-11-28. No file was written through the shell.

Slip, corrected. My first round-1 run (20:04:12Z-20:05:19Z) came back "passed all" for R01 to R03. The three edits had been refused ("File has not been read yet"), so that run tested unmutated copies. I discarded it, read the copies, made the edits again, checked the diff counts, and re-ran; the results below are from the re-run. A second baseline run at 20:03:02Z that my command labelled "R07" was also on an unmutated copy. It is not counted; R07 below is the real run.

| id | rule | mutation (scratch STARTUP.md at c91e0f8) | result | time |
|---|---|---|---|---|
| R01 | bullet text | `--repo .` dropped from the bullet | failed 2: test_every_other_line_of_runbook_section_5_is_unchanged, test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 20:05:36-20:06:42 |
| R02 | bullet present | bullet removed | failed 2: both runbook tests | 20:05:36-20:06:42 |
| R03 | bullet position | bullet moved below the task-force bullet | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet | 20:05:36-20:06:42 |
| R04 | bullet text | `stop when it exits 1` -> `stop when it fails` | failed 2: both runbook tests | 20:06:53-20:07:59 |
| R05 | non-bullet section 5 line unchanged | task-force bullet `is a requirement` -> `is a rule` | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:06:53-20:07:59 |
| R06 | non-bullet section 5 line present | task-force bullet deleted | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:06:53-20:07:58 |
| R07 | section 7 out of scope | a line added at the end of section 7 | passed all (as required) | 20:08:17-20:09:24 |
| R08 | nothing else added to section 5 | a line added after the task-force bullet | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:08:17-20:09:24 |
| R09 | end heading | `## 6. Escalation` -> `## 6. Escalation and owners` | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:08:17-20:09:24 |
| R10 | start heading | `## 5. The loop` -> `## 5. The loop (kickoff)` | failed 2: both runbook tests | 20:09:48-20:10:54 |
| R11 | order of section 5 lines | first bullet and task-force bullet swapped | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:09:48-20:10:54 |
| R12 | bullet appears once | a second copy of the bullet at the end of section 5 | failed 2: both runbook tests | 20:09:48-20:10:54 |
| R13 | section 5 blank line | the blank line before `## 6. Escalation` deleted | failed 1: test_every_other_line_of_runbook_section_5_is_unchanged | 20:11:16-20:12:24 |
| R14 | section 1 out of scope (line edited) | `An expired login is` -> `An expired login is always` | passed all (out of scope) | 20:11:16-20:12:23 |
| R15 | section 4 out of scope (line added above section 5) | a line added at the end of section 4 | passed all (fixed: this was a false alarm at 35ae9a1) | 20:11:16-20:12:23 |
| R16 | section 6 out of scope | a line added at the end of section 6 | passed all (out of scope) | 20:12:42-20:13:48 |
| R17 | bullet in section 5, not elsewhere | bullet moved to the end of section 7 | failed 2: both runbook tests | 20:12:42-20:13:48 |
| R18 | section 1 out of scope (line deleted above section 5) | the `An expired login` line deleted | passed all (fixed: this was a false alarm at 35ae9a1) | 20:12:42-20:13:48 |
| R19 | offset: one blank line between heading and first bullet | a second blank line inserted after `## 5. The loop` (offset 3) | failed 2: both runbook tests | 20:14:12-20:15:18 |
| R20 | offset with a shifted heading | a line added at the end of section 4 (heading moves to line 27) and the bullet moved below the task-force bullet | failed 1: test_runbook_section_5_holds_the_check_bullet_after_the_first_bullet (the shift no longer hides or causes anything; the misplaced bullet is still caught) | 20:14:12-20:15:18 |
| R21 | offset: blank line present | the blank line after `## 5. The loop` deleted (offset 1) | failed 2: both runbook tests | 20:14:12-20:15:18 |
| R22 | offset: first bullet is a "- " line | first bullet's marker `- ` -> `* ` (the first "- " line becomes the check bullet, offset 3) | failed 2: both runbook tests | 20:15:30-20:16:27 |

covered by new tests: none; guarded elsewhere: none; MINOR: R07, R14, R15, R16, R18 (out of scope by design: lines outside section 5 are not pinned after AC-198; R15 and R18 now pass as the fix intends; these are expected passes and no action is needed)

Totals (checked against this table's 22 rows, all with the R prefix): 17 failed + 5 passed all = 22. The 5 passed-all rows (R07, R14, R15, R16, R18) are the 5 in the count line, and 0 + 0 + 5 = 5. The 17 failures are all intended catches: R01 to R06, R08 to R13, R17 and R19 to R22. None is a false alarm.

Result. The fix works. R15 and R18, the two false alarms at 35ae9a1, now pass all, and every intended catch from the re-check still fails with the same tests. The offset rows show the relative check holds its own boundary: one blank line too many (R19), too few (R21), or a first bullet that is not a "- " line (R22) each fail. A shifted heading combined with a misplaced bullet (R20) is still caught. No boundary test and no further change is needed.

Next: a short follow-up to the product manager, then the gate, started by the facilitator after the coach's verdict (D296).
