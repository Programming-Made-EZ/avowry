# Card 201 green (D286): Cursor Composer 2.5, context ctx-201g, fresh

Worktree `~/projects/wt-201`, branch `card-201`. Red at `8826d70`. No commit. Allowed unittest only.

## `git diff --stat`

```
 bench/README.md                    | 2 ++
 bench/holdout-hashes.txt           | 5 +++++
 docs/results/verdict-2026-10-28.md | 2 ++
```

New untracked: `scripts/convert-holdout-to-avow.py` (127 lines).

## Per file (red tests)

| File | Change | Red tests |
|---|---|---|
| `scripts/convert-holdout-to-avow.py` | CLI `INPUT [OUTPUT]`; card 199 mechanical rule on heading, fence, declaration lines; refuses git-tracked paths in the repo that contains the path; stdout prints declaration conversion count only (digits, no content). | `ConvertHoldoutToAvowTests` (1–6): convert, prose unchanged, CRLF identity, refuse tracked, counts-only output, `parse_holdout` on converted synthetic. Local unsealed check (10) when facilitator converts private copies. |
| `bench/holdout-hashes.txt` | Header comments unchanged; D36 three lines unchanged under `## baseline 1`; `## baseline 2` with H1/H3 same digests as baseline 1, H2 modify placeholder `000…000` for facilitator hash after private converter run. | `HoldoutHashFileTests` (7–9), `LocalUnsealedHoldoutTests` (10). |
| `bench/README.md` | Note: published holdout results are baseline 1 (D36 Phrase holdouts); baseline 1 and baseline 2 rows are never compared. | `BaselineDocsTests` (11). |
| `docs/results/verdict-2026-10-28.md` | Same baseline note appended; first line unchanged (`INCONCLUSIVE …`). | `BaselineDocsTests` (11). |

## Facilitator follow-ups (not done in this seat)

- Replace H2 baseline 2 placeholder hash after converter run on private `H2-modify.md`.
- Rename local `bench/holdouts-unsealed/out` → `out-baseline-1` (gitignored).
- Run `make-holdout-tasks.py` and compiler builds under heavy lock.

## Unittest

```
python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files
```

Ran 19 tests in ~6.5s. **OK (skipped=1)** — skip: `test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language` (no `bench/holdouts-unsealed` in this worktree).
## Facilitator steps (2026-11-27, after the green; private copies never shown to a seat)
- The three local copies hashed to their baseline 1 lines before conversion; a byte copy of each is kept in bench/holdouts-unsealed/baseline-1/ (gitignored).
- scripts/convert-holdout-to-avow.py run in place on each copy: H1 0 edits, H2 3 edits, H3 0 edits (counts only were printed). H2's new SHA-256 d333cd3c9ac48bcd6e4fae4320f15d175a93fdc6cca5c16bbcd3c657d9d06a3e replaces the green's placeholder; H1 and H3 are byte-identical to baseline 1.
- bench/holdout-hashes.txt restored to CRLF line endings with a final newline (the committed file is CRLF; the green's edit had turned it into LF with no final newline, which the red's byte-identity test did not catch: a finding for review). The diff is now five added lines only.
- The private results folder bench/holdouts-unsealed/out was renamed out-baseline-1.
- Criterion 1: make-holdout-tasks.py produced both arms' task folders for H1, H2 and H3 (exit 0 each, into gitignored bench/holdouts-unsealed/out-201); H2's converted start.avowry builds with the current CLI (avowry build, exit 0).
- The red's local check, run against the real copies: OK (files=3, old heading 0, old fence 0, old declaration 0; hashes equal baseline 2).

## Green round 2 (R201-1)

Worktree `~/projects/wt-201`, branch `card-201` (red R201-1 tests committed; product fixes this round). No commit. One command: `python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files`. No holdouts-unsealed path was opened, listed, read or copied; `AVOWRY_HOLDOUT_LOCAL_CHECK` was not set.

### Changed

1. `scripts/convert-holdout-to-avow.py` — declaration rewrite only at column 0 inside an open ` ```phrase` fence (closed by the next bare ` ``` ` line); heading/fence/declaration rewrites keep trailing spaces, tabs and spacing after the keyword; path refusal fails closed (missing or failing git inside a repo, tracked input, repo output not git-ignored via `check-ignore`); stdout prints `declarations=N headings=N fences=N`; removed unused `had_trailing_nl` and duplicate splitlines branches.
2. `docs/results/verdict-2026-10-28.md` — restored byte-for-byte from `git show main:docs/results/verdict-2026-10-28.md` (baseline note remains on `bench/README.md` only).

### `git diff --stat`

```
 docs/results/verdict-2026-10-28.md |   2 -
 scripts/convert-holdout-to-avow.py | 158 +++++++++++++++++++++++++------------
 2 files changed, 107 insertions(+), 53 deletions(-)
```

### Unittest

Ran 23 tests in ~8.2s. **OK (skipped=1)** — skip: `test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language` (`AVOWRY_HOLDOUT_LOCAL_CHECK=1` not set).

## Facilitator re-check after green round 2 (R201-1)
- The baseline-1 copies re-converted by the round 2 converter into gitignored bench/holdouts-unsealed/recheck-201: H1 0/0/0, H2 3/1/1, H3 0/0/0 (declarations/headings/fences); every hash equals its baseline 2 line, so the recorded hashes stand.
- The opt-in local check (AVOWRY_HOLDOUT_LOCAL_CHECK=1, set only by the facilitator) against the real copies: OK (files=3, old heading 0, old fence 0, old declaration 0).

## Green round 3 (R201-2)

**Discarded, never used (2026-11-27T11:04:32Z, review-3 finding 4):** this section is cursor's round 3 green (ctx-201g), left uncommitted and never staged (seat-use.jsonl outcome completed-unused). The green that counts is "Green round 3, re-seated (ctx-201g4)" below, committed as 3e885a3.

Worktree `~/projects/wt-201`, branch `card-201` (red round 3 committed; product fix this round). No commit. Allowed unittest command only; no holdouts-unsealed path opened; `AVOWRY_HOLDOUT_LOCAL_CHECK` unset.

### Changed

1. `scripts/convert-holdout-to-avow.py` — heading and ` ```phrase` fence rules end-anchored (`[ \t]*` then CRLF, LF, lone CR or EOF); `start.phrases` and `phrasebook` fences untouched; `FENCE_CLOSE` accepts a lone-CR line so a column-0 keyword after ` ```\r` is not rewritten.

### `git diff --stat`

```
 scripts/convert-holdout-to-avow.py | 11 ++++++-----
 1 file changed, 6 insertions(+), 5 deletions(-)
```

### Unittest

Ran 24 tests in ~10.1s. **OK (skipped=1)** — skip: `test_each_unsealed_h_md_matches_baseline_2_and_has_no_old_language` (`AVOWRY_HOLDOUT_LOCAL_CHECK=1` not set).

## Green round 3, re-seated (ctx-201g4)

Seat: claude sonnet, claude-sonnet-5-5, ctx-201g4, fresh. Worktree ~/projects/wt-201, branch card-201, base 201f015. Clock read 10:48:43Z (UTC) at the final run. Ruling: R201-2 item 1 (review-2 finding 1).

Diff summary (scripts/convert-holdout-to-avow.py only):
- New LINE_END pattern: optional spaces or tabs, then CRLF, LF, a lone CR or end of data.
- New HEADING_PHRASE: `^### start\.phrase` followed (lookahead) by LINE_END; used in convert_bytes and rewrite_heading in place of the startswith test. `### start.phrases` is now left byte-identical.
- FENCE_PHRASE_OPEN: `phrase` must be followed (lookahead) by LINE_END; a `phrasebook` fence is left alone and does not open a phrase fence. Trailing spaces still convert.
- FENCE_CLOSE: `^```[ \t]*(?:\r\n|\n|\r)?\Z`, so a ``` line ending in a lone CR closes the fence.
- Unchanged: the three-count output, the path checks, the declaration rule, all other bytes. No test or other file changed.

Before: `python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files` -> 24 run, 2 failures (test_heading_and_fence_end_anchored_and_lone_cr_closes), 1 skipped (as reported by the facilitator; not re-run on the clean tree).
After: Ran 24 tests ... OK (skipped=1)

## Fix round after the merged-main gate (ctx-201x1)

Time: 2026-11-27 13:34 UTC. Only bench/README.md line 29 changed; no test and no other file.

Diff (line 29, wording inside the parenthesis only):
- `(the Phrase-language holdouts of D36)`
+ `(the holdouts in the old language format of D36)`

Before (test_live_docs_266.py): first failure listed `bench/README.md:29: unexpected` (8 hit lines, 3 unexpected, 4 stale pins).
After: 7 hit lines, 2 unexpected (HANDOFF.md:32 and :40), 4 stale pins; bench/README.md appears in no failure message. The remaining failures (HANDOFF.md lines, stale HANDOFF pins, missing "Card 266 green 1" commit) predate card 201 and were left alone.
`python -m unittest tests.test_holdout_baseline_201`: Ran 16 tests, OK (skipped=1); it pins only "baseline 1", "baseline 2" and "not compared", not the changed wording.
