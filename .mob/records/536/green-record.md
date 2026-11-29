# Card 536 green record (claude sonnet, claude-sonnet-5-5, ctx-536g, fresh; worktree ~/projects/wt-536, branch card-536, HEAD 3883008)

STATUS: BLOCKED, NOT COMMITTED. The change to check_records works (10 of 11 OK) but the 30-second test still fails because the time is no longer in the --follow walks. No commit was made; scripts/mob_process.py carries the uncommitted edit in the worktree.
All edits were made with the edit tool; no file was written through a shell string. The only new file is a read-only profiling script in the user temp directory, written with the file tool, outside the repository.

## Change (scripts/mob_process.py, check_records only, plus one module constant RECORD_PATH_RE)

One `git log --name-status -M --diff-filter=AR --format=COMMIT:%H%x09%cI -- .mob/records` pass fills record_commits and record_dates (earliest add by commit_order); R lines add the card to a renamed set; the per-record `--follow` walk (one call, `%H%x09%cI`, last line) runs only for renamed cards and for cards the pass did not find. A failing batch call (RuntimeError, CalledProcessError) is swallowed as empty, so every record falls back to its walk, which keeps today's pinned KeyError output; OSError still bubbles.

## Runs (times from date -u)

- `python -m unittest tests.test_mob_process_536`: 03:47:56Z to 03:52:01Z, Ran 11 tests in 244.6 s, FAILED (failures=1): test_worktree_check_finishes_in_under_30_seconds, 205 s for 65 records. The other 10 pass, including the baseline equality (output and exit code byte for byte) and both call-count tests.
- `python -m unittest tests.test_mob_process tests.test_mob_process_repeat_evidence`: 03:55:31Z to 03:57:23Z, Ran 90 tests in 111.4 s, OK (as before).
- Profile of run_check on the worktree (same synthetic issues as the red record), 03:52:13Z to 03:55:24Z, 186.7 s total, exit 1: git log 1 call (14.9 s); rev-list 2 (0.3 s); merge-base 397 (71.1 s); show 793 (68.3 s); rev-parse 396 (29.5 s). Before (red record): 1177 s, 130 git log calls. So the log calls fell from 130 to 1 and 1111 s to about 15 s, but the per-evidence checks (merge-base, show, rev-parse, about 0.18 s per git call on this Windows machine, 1586 calls) still cost about 169 s.
- A bare single pass: `git log --name-status -M --diff-filter=AR ... -- .mob/records` alone took 15.8 s here, so even a perfect rest would leave about half the 30 s budget used.

## The blocker (for the coach and facilitator)

Criterion 1's 30 s bound cannot be met by the first-commit pass alone: the check's cost on this history is dominated by the per-seat evidence verification (merge-base, show, rev-parse per non-D evidence value) inside the same function. Fixing it means batching or caching those reads (for example one `git rev-list`/`cat-file --batch` pass), which is beyond "change only the first-commit reads" and may touch the pinned outputs. Options: (a) widen the card to batch the evidence reads; (b) relax the 30 s bound in the test (I was told not to change tests); (c) accept a faster machine. I did not widen the change on my own authority.

## Branches added beyond the contract table (D312 (a))

1. Batch call failure (RuntimeError/CalledProcessError) swallowed, falling back to per-record walks: tested (GitFailureTests, both exception types, pass).
2. Renamed card: batch values for it are popped before its walk, so a failing walk leaves it absent as today: tested (RenameTests.test_failing_follow_walk_for_a_renamed_record passes; I did not run a mutation to prove the pop is what it pins).
3. An `A` line for a path that is not a card in `records` is ignored: untested, by choice (no behaviour change; ignoring is the safe default).
4. Paths that do not match `^\.mob/records/(\d+)\.json$` (LEGACY.json, retros, renames out of the folder) are ignored: untested, by choice (LEGACY.json appears in the real history, so the worktree baseline test exercises it).
5. Several `A` lines for one card (deleted and re-added): the earliest by commit_order wins, with 10**9 for an unknown commit: reachable, untested, by choice (today's `--follow` would also take the oldest add).
6. The regex accepts any digit count, not only three: untested, by choice (cards 1000 and up would use it).
No branch is called unreachable, so no D314 (c) attempt is owed.

Branch list: card-536 only (HEAD 3883008, unchanged). Commit sha: none.

(The first cycle's final line is superseded by the second green below.)

## Second green (ctx-536g)

Commit: b1a9a69 on card-536 (local only, no push), scripts/mob_process.py only. All edits made with the edit tool; no file was written through a shell string (the only extra file is the read-only profiling script in the user temp directory from the first cycle).

### Change

- read_evidence_commits (new module-level helper beside check_records): one `git cat-file --batch` for every non-D evidence value; each value is asked twice in the one batch, bare (git says `ambiguous` for a non-unique short sha, as merge-base failed today; a bare tree or blob is read and then ignored) and as `value^{commit}` (an annotated tag peels to its commit, Note 2). Reachability is `sha in commit_order` (the existing rev-list map); the message is the payload after the first blank line; the committer timestamp and offset become the same instant as %cI via `isoformat()` of a datetime in that offset.
- To carry standard input through any git callable (the existing tests' callables take only positional arguments and pass them on), a `Stdin(str)` argument is stripped by git_command and fed to git's standard input; command gained a `stdin` parameter that reads and writes raw bytes (latin-1, one character per byte) so object sizes are exact and a tree cannot break the decoding. This touches git_command, command and git_call is unchanged: outside check_records, by necessity (the callable interface had no stdin).
- The per-seat loop now reads `evidence_info[value]` instead of merge-base, show and rev-parse; the try/except flow and every message are as before.

### Runs (times from date -u)

- `python -m unittest tests.test_mob_process_536`: 05:06:36Z to 05:08:49Z, Ran 29 tests in 132.6 s, OK (including the 30 s test). An earlier run 05:00:11Z to 05:02:22Z also 29 OK before the fallback below.
- `python -m unittest tests.test_mob_process tests.test_mob_process_repeat_evidence`: 05:04:35Z to 05:06:32Z, Ran 90 tests in 115.9 s, OK (after the fallback; the run before it, 05:02:26Z, had 12 errors because those tests' git callable cannot feed stdin).
- run_check on the worktree (same synthetic issues as before; 05:08:52Z to 05:09:16Z): 21.1 s total, exit 1. Calls by subcommand: log 1 (15.6 s), cat-file 1 (2.3 s), rev-list 2 (0.3 s), merge-base 1, show 1 (those two come from the MOB.md check, not check_records). Before: 186.7 s with merge-base 397, show 793, rev-parse 396. rev-parse: 0.

### Branches added beyond the contract table (D312 (a))

1. Batch failure (RuntimeError or CalledProcessError, also a callable that cannot take stdin, so git rejects the extra argument) falls back to today's per-value merge-base, rev-parse and show calls: tested for the existing 90 (their callable cannot feed stdin; they pass) and by EvidenceGitFailureTests.test_failing_evidence_batch_is_contained (passes; it asserts only exit 1 and annotation lines, not that the fallback result is right: untested, by choice, beyond that).
2. Bare entry `ambiguous` makes the value unreachable: tested (test_ambiguous_short_sha_is_not_a_reachable_matching_commit).
3. Bare entry a tree or blob, or `missing`: tested (blob/tree and missing tests).
4. Values that are empty or contain a newline are not sent to git (absent, so reported unreachable): untested, by choice (a newline in an evidence value needs a hand-made record).
5. Commit with no parsable committer line is treated as unreachable: untested, by choice (git always writes one).
6. Timestamp with a negative offset (`-hhmm`): untested, by choice (only the sign handling differs from the tested positive path).
7. A malformed batch header (not three fields) raises ValueError, reported as the unreadable-input annotation: untested, by choice.
8. Evidence of an annotated tag peels to its commit and `resolved` is the commit sha (today rev-parse gave the tag object's sha, so the own-commit and reuse comparisons differ for tags only): untested, by choice; Note 2 asks for the peel. Flag for the coach.
No branch is called unreachable, so no D314 (c) attempt is owed.

Branch list: card-536 only (HEAD b1a9a69). Commit sha: b1a9a69716146ff828db38b5803c2842456ffeaa.

Next: the QA revert table on this green commit, started by the facilitator seating the QA reviewer after the coach's verdict, before the refactor (D308, D310).
