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
