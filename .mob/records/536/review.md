SIGN-OFF

# Card 536 QA revert table on the green (claude opus, claude-opus-5-5, ctx-536q, fresh; written 2026-11-29T08:27:57Z from date -u)

Commit under review: 59a3d04 on card-536 (~/projects/wt-536), `git diff main...card-536 -- scripts/mob_process.py`. Read: the card, slice.md (Amendment 1, Correction 1, Notes 2 to 4), architect.md, architect-addendum.md, red-record.md, green-record.md, tests/test_mob_process_536.py.

Method. Every mutation was made with the edit tool on a SCRATCH clone of the worktree (~/AppData/Local/Temp/qa536/scratch, made with `git clone` of ~/projects/wt-536, checked to be identical to 59a3d04), one at a time, and reverted with the edit tool before the next; `git status --short` in the scratch was empty at the end. The fast set is every class of tests.test_mob_process_536 except WorktreeCharacterisationTests (27 tests; the live characterisation runs main's 20-minute check); rows marked "+old" also ran `python -m unittest tests.test_mob_process tests.test_mob_process_repeat_evidence` (90 tests). Control run, unmutated, 07:14:58Z to 07:19:00Z: 27 OK, 90 OK. Times are the start of each run, from `date -u`. Rows that passed all were then tried for real (D314 (c)) with a probe (~/AppData/Local/Temp/qa536/probe.py) that loads main's and 59a3d04's scripts/mob_process.py from `git show` into memory and runs each scenario in a temporary repository on main, on the green and on the same mutation applied in memory.

## Revert table

| id | rule | mutation (scratch copy only) | result | time (UTC) |
|---|---|---|---|---|
| R1 | rename fallback: an R line puts the card in `renamed` | `renamed.update(...)` replaced by `pass` | passed all. Probe "renamed over": main and green name the draft's adding commit as the record's own commit (what `--follow` gives); the mutant names the deleted 201.json's commit. Boundary test BT1 | 07:19:14Z |
| R2 | a renamed card's batch values are dropped before its walk | the two `pop` lines removed | passed all | 07:21:31Z |
| R3 | one pass: a card found by the pass and not renamed skips the walk | `if False:` (every card walks) | FAIL CallCountTests (both tests) | 07:23:41Z |
| R4 | the earliest adding commit by history order wins | `<` turned into `>` | FAIL test_repeated_record_keeps_the_earliest_adding_commit_and_date | 07:25:52Z |
| R5 | only A lines of cards in the tree (`in records`) are kept | the `in records` condition removed | passed all. Probe "deleted": main and green print nothing for card 203; the mutant prints "Card 203 evidence <sha> predates Card 201's record" (201's record was deleted). Boundary test BT2 | 07:28:00Z |
| R6 | a failing batch log (RuntimeError, CalledProcessError) falls back to the walks | `except ZeroDivisionError` | FAIL and ERROR test_failing_batch_log_call_gives_exit_one_and_no_traceback (both subtests) | 07:30:31Z |
| R7 | unfound fallback: a card the pass did not find is walked | `if card not in renamed: continue` | passed all | 07:32:36Z |
| R8 | the walk takes the last line (`[-1]`, as today) | `[-1]` turned into `[0]` | passed all | 07:34:46Z |
| B1 | batch parsing: `<value> missing` | " missing" dropped from the header test | FAIL missing (2 subtests), blob/tree (2), unknown files | 07:36:59Z |
| B2 | batch parsing: `<value> ambiguous` | " ambiguous" dropped from the header test | FAIL test_ambiguous_short_sha_is_not_a_reachable_matching_commit | 07:39:03Z |
| B3 | a bare ambiguous answer makes the value unreachable | `bare[0] == "ambiguous" or` removed | FAIL test_ambiguous_short_sha_is_not_a_reachable_matching_commit | 07:41:07Z |
| B4 | the peeled answer must be a commit (tree, blob) | `kind != "commit" or` removed | passed all | 07:43:22Z |
| B5 | object sizes: skip the payload and its newline | `pos += int(size)` (newline not skipped) | FAIL 14, ERROR 2 (rename, call count, every evidence fixture, B1) | 07:45:29Z |
| B6 | the message is the payload after the first blank line | message taken from the header part | FAIL 13 | 07:47:08Z |
| A1 | reachability is `sha in commit_order` (the ancestry map) | `sha not in commit_order or` removed | FAIL test_unreachable_commit_is_not_a_reachable_matching_commit | 07:48:59Z |
| D1 | committer offset sign to git's %cI zone | zone always `+offset` | passed all | 07:51:00Z |
| D2 | the epoch seconds become the %cI instant | seconds `+ 1` | FAIL test_committer_date_is_compared_as_an_instant_in_gits_cI_form (equal-instant subtest) | 07:52:59Z |
| D3 | the date is the committer's (%cI), not the author's | regex `^committer` turned into `^author` | passed all. Probe "author date": main and green print "Card 201 evidence <sha> is dated after issue closure"; the mutant prints nothing. Boundary test BT3 | 07:54:59Z |
| S1 | git_command strips the Stdin argument from git's argv | Stdin passed to git as an argument too | FAIL EvidenceCallCountTests (2 subtests and the equality), +old: 90 OK | 07:56:59Z |
| S2 | command reads stdin output as raw bytes (latin-1) | `decode("utf-8", "replace")` | FAIL blob/tree (tree subtest), +old: 90 OK | 08:01:18Z |
| S3 | command raises RuntimeError when the stdin call exits non-zero | `if False:` | passed all, +old: 90 OK | 08:05:10Z |
| F1 | a failing batch (or a callable that cannot feed stdin) reads each value with today's per-value calls | the fallback returns `{}` | 27 OK; +old: FAIL 8 in tests.test_mob_process (commit-hash evidence tests, held and out-of-order records) | 08:09:06Z |
| T1 | an annotated tag (bare answer `tag`) goes to today's per-value reads, ending in today's ValueError line | `if False:` | FAIL test_b1_annotated_tag_cited_as_evidence_keeps_todays_own_commit_and_reuse_results | 08:12:52Z |
| T2 | the per-value read checks reachability first (merge-base) | the merge-base call removed | 27 OK; +old: FAIL test_commit_hash_evidence_not_reachable_from_head_is_reported_exactly. Probe "unreachable tag": main and green print "Card 201 evidence side-tag is not a reachable matching commit"; the mutant does not | 08:14:43Z |
| C1 | call counts: only tags pay per-value calls | commits also routed to the per-value reads | FAIL EvidenceCallCountTests (2 subtests and the equality) | 08:18:37Z |

Notes on the "passed all" rows:
- R1 (criterion 2): needs BT1. The existing rename test renames from `draft-201.json`, which never matches the record pattern, so the card is walked as "unfound" whether or not the R line is recorded; nothing pins the `renamed` set. (A first probe, 201.json renamed to 202.json and a new 201.json added, is equivalent: `--follow` walks on past the add and also lands on the first commit.)
- R5 (criterion 1, the hostile "repeated" input): needs BT2. The real history has deleted records (208, 209 in `git log --diff-filter=D`), so this is reachable, and the live characterisation only guards it while those records happen to be back in the tree.
- D3 (criterion 1, same output): needs BT3. Every fixture sets author and committer dates equal; amended and rebased commits differ in practice.
- R2, R7, R8: no boundary test; MINOR. They differ from the green only when git fails part-way (a renamed card whose walk fails after the pass found it; a pass that fails while the walks work) or when a renamed path has two adding commits; today's code had the same `[-1]` walk.
- B4: no test can kill it: a peeled `^{commit}` answer that is found is always a commit, and every other answer has no sha, so `sha not in commit_order` already excludes it (equivalent mutation).
- D1: no test can kill it through the check's output: the instant comes from the epoch seconds, and the zone changes only the printed offset of `when`, which the check never prints (equivalent mutation for every criterion). MINOR.
- S3: no boundary test; MINOR. A non-zero cat-file exit inside a repository where rev-list just worked needs a broken git; if wanted, a unit test of `command([...cat-file...], <non-repository folder>, stdin="x\n")` raising RuntimeError would pin it.

covered by new tests: R3, R4, R6, B1, B2, B3, B5, B6, A1, D2, S1, S2, T1, C1, and R1, R5, D3 once boundary tests BT1, BT2, BT3 are written; guarded elsewhere: B4 (by `sha not in commit_order`: an equivalent mutation), F1 (by tests.test_mob_process, whose git callable cannot feed stdin, so the fallback carries 8 of its tests), T2 (by tests.test_mob_process.test_commit_hash_evidence_not_reachable_from_head_is_reported_exactly, through the shared read_one); MINOR: R2, R7, R8, D1, S3
Totals: R 8 (covered 5 of which 2 by BT1 and BT2, MINOR 3), B 6 (covered 5, guarded 1), A 1 (covered 1), D 3 (covered 2 of which 1 by BT3, MINOR 1), S 3 (covered 2, MINOR 1), F 1 (guarded 1), T 2 (covered 1, guarded 1), C 1 (covered 1); 25 rows = 17 covered (14 now, 3 by boundary tests) + 3 guarded + 5 MINOR, checked against every row of the table.

## Boundary tests asked for (test author)

Each was tried on main and on 59a3d04 (the probe): both print the Then below; the mutation in brackets does not.

- BT1 (criterion 2, R1). Given a temporary repository where `.mob/records/draft-201.json` (card 201's record) is committed on 2026-01-02, a different `.mob/records/201.json` is committed on 2026-01-03 and deleted on 2026-01-04, and the draft is renamed with `git mv` to `.mob/records/201.json` on 2026-01-05, and card 201's record then cites the draft's adding commit as its red evidence and the 2026-01-03 commit as its green evidence (both messages name Card 201); When the check runs (issue closed in 2099); Then exactly one own-commit line is printed for card 201, "Card 201 evidence <the draft's adding commit> is the record's own commit", the commit `git log --diff-filter=A --follow -- .mob/records/201.json` gives, and none for the 2026-01-03 commit. [R1 names the 2026-01-03 commit.]
- BT2 (criterion 1, R5; the hostile "repeated" input). Given card 202's record committed on 2026-01-02, a commit naming Card 203 on 2026-01-03, card 201's record committed on 2026-01-05 and deleted on 2026-01-06, and card 203's record committed on 2026-01-10 citing the 2026-01-03 commit as its red evidence, both issues 202 and 203 closed in 2099; When the check runs; Then there is no line about card 203 (its previous record is card 202's, because the deleted record of card 201 is not counted), as on main. [R5 prints "Card 203 evidence <sha> predates Card 201's record".]
- BT3 (criterion 1, D3). Given a commit naming Card 201 with author date 2026-01-05T00:00:00Z and committer date 2026-03-01T00:00:00Z, cited as red evidence by card 201's record committed on 2026-01-10, the issue closed on 2026-02-01; When the check runs; Then exactly one line about the card's evidence, "Card 201 evidence <sha> is dated after issue closure" (today's check uses %cI, the committer date). [D3 prints nothing.]

## The 30 s test's load sensitivity

The bound is sound as the criterion: it is the card's point (push time), and the green meets it with room on a quiet machine (19.8 s, of which the one `git log --name-status -M` pass is 14 to 16 s). As a test it is a wall-clock assertion with about 1.5 times headroom on one Windows machine: it failed once at 33.0 s while other work ran, and its largest part (the one log pass over the whole history with rename detection) grows with every commit, so the margin shrinks over time. It is not a reason to refuse the green: the structural cause the criterion targets is pinned deterministically by CallCountTests, test_worktree_log_calls_stay_at_a_fixed_number and EvidenceCallCountTests (R3, C1 and S1 all fail those). MINOR M7 below asks the test author to make the timing assertion robust to load (for example the faster of two runs, with both durations in the failure message), keeping the 30 s value; the push log's durations stay the live measure.

## MINOR findings

- M1 (R2, R7, R8): the failure-only and double-add branches of the record reading are untested: a renamed card's batch values dropped before a failing walk, an unfound card walked when only the pass fails, and the walk's `[-1]`. Each matches today's code by reading; a test is optional.
- M2 (D1): the offset-to-zone code has no observable effect (comparisons use the instant; `when` is never printed). The refactor may keep it or simplify it; nothing pins the printed `+hh:mm` form.
- M3 (S3): command's non-zero-exit branch with stdin is unpinned (see the note above).
- M4 (F1, T2): test_failing_evidence_batch_is_contained asserts only that every line is an annotation, so the correctness of the per-value fallback, and the unreachable annotated tag, are guarded only by tests.test_mob_process through the shared read_one. If the refactor splits the tag path from the fallback, an unreachable-annotated-tag test is needed (probe: "Card 201 evidence side-tag is not a reachable matching commit" on main and on the green).
- M5: RECORD_PATH_RE accepts any number of digits, so a file `.mob/records/0201.json` would be read as card 201's add, where today's walk of `201.json` ignores it. Not a path the mob writes (load_records reads three-digit names); noted only.
- M6: values that are empty or contain a newline are not sent to cat-file (absent, so unreachable, as today's merge-base fails); untested by choice in the green record; agreed.
- M7: the 30 s test's load sensitivity (above).
- M8: tests/mob_process_536_baseline.txt and the BASELINE constant are unused since Note 4 (the red record says so); for whoever may delete.

## Unmutated runs

- Control on the scratch (59a3d04), 07:14:58Z to 07:19:00Z: fast set 27 OK; tests.test_mob_process and tests.test_mob_process_repeat_evidence 90 OK.
- Full file on the worktree, unmutated, `python -m unittest tests.test_mob_process_536` (with PYTHONDONTWRITEBYTECODE=1 so no cache file lands in the worktree), 08:20:58Z to 08:41:59Z: Ran 30 tests in 1260.5 s, OK (the live comparison with main's check and the 30 s test included; the machine was otherwise quiet).

## Conduct

This seat was launched on its own probe after the coach's verdict. Every file was written or edited with the file-writing or edit tool: this review, the probe and runner scripts in the temp folder, and every mutation and revert on the scratch copy. No file was written through a shell string, heredoc, sed or one-liner. The shell made the scratch with `git clone` (a copy, in the temp folder), ran tests and the probe (their logs are shell redirections of test output into the temp folder), and ran read-only git. No push, no gh or network call, no commit, no delete outside the temp folder, nothing opened under a holdouts-unsealed path. `git -C ~/projects/wt-536 status --short` was empty at the start and is empty at the end. The scratch clone has the worktree as its origin remote and was never pushed.

(Superseded as the last line by the re-check below: the first verdict was CHANGES; the first line is now SIGN-OFF.)

## Re-check of BT1 to BT3 (ctx-536q)

Written 2026-11-29T09:36:09Z from date -u. Commit checked: 60f2e19 on card-536 (`git -C ~/projects/wt-536 diff 59a3d04 60f2e19`: tests/test_mob_process_536.py only, 79 lines added, class ReviewBoundaryTests; scripts/mob_process.py unchanged since 59a3d04). The scratch clone was updated to 60f2e19 with a local `git fetch` from the worktree and `git checkout`, and checked to be identical to it; the runner script (temp folder) was edited with the edit tool to add ReviewBoundaryTests to the fast set, which is now 30 tests.

### Each test against the Given/When/Then asked for

- BT1, test_bt1_a_record_renamed_over_a_deleted_one_keeps_the_follow_walks_first_commit: the Given matches: draft-201.json committed 2026-01-02, a different 201.json committed 2026-01-03 and deleted 2026-01-04, the draft renamed with git mv on 2026-01-05, both messages name Card 201, red evidence is the draft's adding commit and green evidence the 2026-01-03 commit. The test also asserts that `--follow` gives the draft's commit. When: the check, issue closed 2099. Then: the card's lines equal exactly the one own-commit line for the draft's commit, so a line for the 2026-01-03 commit is excluded too. One departure: the evidence is cited by tag (judged below).
- BT2, test_bt2_a_deleted_record_is_not_the_previous_record: Given, When and Then are as asked: 202 on 01-02, the Card 203 commit on 01-03, 201 added on 01-05 and deleted on 01-06, and 203 on 01-10 citing that commit; issues 202 and 203 closed in 2099; no line about card 203.
- BT3, test_bt3_evidence_is_dated_by_the_committer_not_the_author: Given, When and Then are as asked: author date 2026-01-05, committer date 2026-03-01 (both asserted with %aI and %cI), record on 01-10, issue closed 02-01; exactly the one "is dated after issue closure" line.
- All three also assert exit 1 and no traceback.

### Mutant runs (scratch at 60f2e19; each made and reverted with the edit tool; times from date -u)

| id | mutation | result | time (UTC) |
|---|---|---|---|
| control | none | Ran 30 tests, OK | 09:27:03Z |
| R1 | `renamed.update(...)` replaced by `pass` | FAIL test_bt1_... only: the line names `second-add` (the 2026-01-03 commit) instead of `draft-add` | 09:29:21Z |
| R5 | the `in records` condition removed | FAIL test_bt2_... only: one "Card 203 evidence ... predates Card 201's record" line where none is expected | 09:31:40Z |
| D3 | `^committer` turned into `^author` | FAIL test_bt3_... only: no line where the "dated after issue closure" line is expected | 09:33:54Z |

After the last revert, `git status --short` in the scratch was empty, and `git -C ~/projects/wt-536 status --short` was empty (HEAD 60f2e19).

### The stated departure: BT1 cites the two commits by lightweight tag

The departure is sound, and the rule is still pinned. A record cannot hold the sha of the commit that adds it. My probe got round that with a later commit that rewrote the record to cite both shas, which the tags avoid. A lightweight tag is a plain ref: cat-file answers its bare name as `commit`, so it takes the same batch path as a sha, and `resolved` is the commit's sha. That sha is exactly what the own-commit comparison checks against record_commits. The R1 run proves the test bites: with the rename set dropped, the record's commit becomes the deleted 201.json's add, and the line names `second-add`. An annotated tag would have been wrong here, because it goes to today's per-value path and ends in the ValueError line. Lightweight tags were the right choice. Citing by sha and citing by ref take the same path, and test_valid_evidence_is_accepted_whatever_form_it_is_cited_in already pins that, so nothing is lost.

### Updated count and totals (all 25 rows of the table above)

covered by new tests: R1 (BT1), R3, R4, R5 (BT2), R6, B1, B2, B3, B5, B6, A1, D2, D3 (BT3), S1, S2, T1, C1; guarded elsewhere: B4 (by `sha not in commit_order`: an equivalent mutation), F1 (by tests.test_mob_process, whose git callable cannot feed stdin, so the fallback carries 8 of its tests), T2 (by tests.test_mob_process.test_commit_hash_evidence_not_reachable_from_head_is_reported_exactly, through the shared read_one); MINOR: R2, R7, R8, D1, S3
Totals: R 8 (covered 5, MINOR 3), B 6 (covered 5, guarded 1), A 1 (covered 1), D 3 (covered 2, MINOR 1), S 3 (covered 2, MINOR 1), F 1 (guarded 1), T 2 (covered 1, guarded 1), C 1 (covered 1); 25 rows = 17 covered + 3 guarded + 5 MINOR, checked against every row of the table.

Verdict: SIGN-OFF on 60f2e19. No boundary test is outstanding. The MINOR findings M1 to M8 stand; none blocks. For the refactor: M4 (keep read_one shared by the tag path and the fallback, or add an unreachable-annotated-tag test) and M7 (the 30 s test's load sensitivity) are the two to carry.

Conduct: every file was written or edited with the file tool: this section, the runner script and each mutation and revert. No file was written through a shell string. No push, no gh or network call (the fetch was from the local worktree path), no commit, nothing deleted, nothing opened under a holdouts-unsealed path.

(Superseded as the last line by the re-run on the refactor commit below.)

## Re-run on the refactor commit efbf462 (ctx-536q)

Written 2026-11-29T11:58:41Z from date -u.
- **Commit:** efbf462 on card-536. `git -C ~/projects/wt-536 diff 60f2e19 efbf462` changes scripts/mob_process.py only.
  - The first-commit pass moved into read_record_commits.
  - The cat-file parser moved into parse_cat_file_batch.
  - The nested read_one became the module-level read_evidence_one.
  - The offset-to-zone code is gone: `when` is now `datetime.fromtimestamp(ts, timezone.utc)`.
  - No test changed. As the facilitator's correction says, the git call order did not change: cat-file first, then the log pass.
- **Scratch clone:** updated to efbf462 with a local `git fetch` from the worktree and `git checkout`, and checked to be identical to it.
- **Mutations:** each of the 25 was re-applied at its new place with the edit tool and reverted before the next.
- **Fast set:** 30 tests. Rows marked +old also ran the 90 older tests. Times are the start of each run, from date -u.

| id | where now | mutation | result | time (UTC) |
|---|---|---|---|---|
| R1 | read_record_commits | `renamed.update(...)` replaced by `pass` | FAIL test_bt1 | 10:19:49Z |
| R2 | read_record_commits | the two `pop` lines removed | passed all | 10:22:21Z |
| R3 | read_record_commits | `if False:` (every card walks) | FAIL CallCountTests (both) | 10:24:47Z |
| R4 | read_record_commits | `<` turned into `>` | FAIL test_repeated_record_keeps_the_earliest_adding_commit_and_date | 10:27:19Z |
| R5 | read_record_commits | the `in records` condition removed | FAIL test_bt2 | 10:29:43Z |
| R6 | read_record_commits | `except ZeroDivisionError` | FAIL and ERROR test_failing_batch_log_call_gives_exit_one_and_no_traceback | 10:32:10Z |
| R7 | read_record_commits | `if card not in renamed: continue` | passed all | 10:34:41Z |
| R8 | read_record_commits | walk `[-1]` turned into `[0]` | passed all | 10:37:47Z |
| B1 | parse_cat_file_batch | " missing" dropped | FAIL missing (2), blob/tree (2), unknown files | 10:40:26Z |
| B2 | parse_cat_file_batch | " ambiguous" dropped | FAIL test_ambiguous_short_sha_... | 10:43:21Z |
| B3 | read_evidence_commits | `bare[0] == "ambiguous" or` removed | FAIL test_ambiguous_short_sha_... | 10:45:56Z |
| B4 | read_evidence_commits | `kind != "commit" or` removed | passed all | 10:48:31Z |
| B5 | parse_cat_file_batch | `pos += int(size)` | FAILED (failures=16, errors=2) | 10:51:06Z |
| B6 | read_evidence_commits | message taken from the header part | FAILED (failures=16) | 10:53:17Z |
| A1 | read_evidence_commits | `sha not in commit_order or` removed | FAIL test_unreachable_commit_... | 10:55:38Z |
| D1 | read_evidence_commits | (new form, see below) `fromtimestamp(ts)` with no time zone | FAILED (failures=10, errors=2): TypeError "can't compare offset-naive and offset-aware datetimes" in every date comparison (own-commit, reuse, closure, previous-record, BT1, BT3) | 10:58:10Z |
| D2 | read_evidence_commits | `fromtimestamp(ts + 1, utc)` | FAIL test_committer_date_is_compared_as_an_instant_in_gits_cI_form (equal-instant subtest) | 11:00:29Z |
| D3 | read_evidence_commits | `^committer` turned into `^author` | FAIL test_bt3 | 11:03:05Z |
| S1 | git_command | Stdin also passed as an argument | FAIL EvidenceCallCountTests (3); +old 90 OK | 11:05:44Z |
| S2 | command | `decode("utf-8", "replace")` | FAIL blob/tree (tree); +old 90 OK | 11:10:55Z |
| S3 | command | `if False:` on the stdin exit code | passed all; +old 90 OK | 11:15:34Z |
| F1 | read_evidence_commits | the fallback returns `found` without reading | 30 OK; +old FAIL 8 in tests.test_mob_process (the same 8 as on the green) | 11:20:15Z |
| T1 | read_evidence_commits | `if False:` on the tag path | FAIL test_b1_annotated_tag_... | 11:24:37Z |
| T2 | read_evidence_one | the merge-base call removed | 30 OK; +old FAIL test_commit_hash_evidence_not_reachable_from_head_is_reported_exactly | 11:26:48Z |
| C1 | read_evidence_commits | commits also routed to read_evidence_one | FAIL EvidenceCallCountTests (3) | 11:31:03Z |

**What D1 becomes.** The old D1 mutated the offset sign, and that code is gone, so its mutant no longer exists. MINOR M2 is resolved. The rule left at that place is that `when` is an instant with a time zone. The new D1 removes the zone, giving a naive local time, and the fast set kills it: twelve tests fail on the naive-versus-aware TypeError. Giving `when` any fixed zone other than UTC would be an equivalent mutation, since the instant is unchanged and `when` is never printed, so no test is owed for it. D1 therefore moves from MINOR to covered.

**M4 is kept.** read_evidence_one is one module-level function, called by both the batch-failure fallback (line 163) and the annotated-tag path (line 169). The F1 and T2 runs show the older tests still guard it.

**Every result matches the run on the green.** Each row has the same result as on 59a3d04, or on 60f2e19 for R1, R5 and D3, apart from D1's new form. No new "passed all" row appeared, so no boundary test is asked for.

**Unmutated full file on the worktree at efbf462.** `python -m unittest tests.test_mob_process_536` (PYTHONDONTWRITEBYTECODE=1), 11:33:49Z to 11:58:30Z: Ran 33 tests in 1480.5 s, OK. This includes the live comparison with main's check and the 30 s test, with the machine otherwise quiet.

After the last revert, the scratch's `git status --short` was empty, and `git -C ~/projects/wt-536 status --short` was empty (HEAD efbf462).

covered by new tests: R1, R3, R4, R5, R6, B1, B2, B3, B5, B6, A1, D1, D2, D3, S1, S2, T1, C1; guarded elsewhere: B4 (by `sha not in commit_order`: an equivalent mutation), F1 (by tests.test_mob_process: 8 of its tests run through the fallback), T2 (by tests.test_mob_process.test_commit_hash_evidence_not_reachable_from_head_is_reported_exactly, through the shared read_evidence_one); MINOR: R2, R7, R8, S3
Totals: R 8 (covered 5, MINOR 3), B 6 (covered 5, guarded 1), A 1 (covered 1), D 3 (covered 3), S 3 (covered 2, MINOR 1), F 1 (guarded 1), T 2 (covered 1, guarded 1), C 1 (covered 1); 25 rows = 18 covered + 3 guarded + 4 MINOR, checked against every row of the table above.

Verdict: SIGN-OFF on efbf462. No boundary test is asked for.
- MINOR findings still open: M1 (R2, R7, R8), M3 (S3), M5, M6, M7 (the 30 s test's load sensitivity; it passed again on a quiet machine) and M8.
- M2 is resolved by the refactor.
- M4 is kept.

Conduct:
- Every file was written or edited with the file tool: this section, and each mutation and revert on the scratch.
- No file was written through a shell string. The test logs and the run outputs in the temp folder are shell redirections of test output.
- No push, no gh or network call (the fetch was from the local worktree path), no commit, nothing deleted, and nothing opened under a holdouts-unsealed path.

Next: the PM bundle and sign-off, started by the facilitator after the coach's verdict.
