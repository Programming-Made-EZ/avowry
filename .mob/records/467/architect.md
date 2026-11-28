# Design: Avowry Card 467 (`scripts/check-rerank-note.py`)

<!-- Architect note (agy gemini-3.8-flash-medium, ctx-467a, read-only on the bundle in architect-bundle-manifest.md); saved 2026-11-28T17:41:02Z from date -u; 168 s; agy's file links removed. -->

## 1. Finding the Previous Retro
- **Location & Invocation**: Executed against `<repo>` supplied via `--repo <dir>` (default `.`). All git commands run via `git -C <repo>`.
- **Candidates**: Scan files under `<repo>/docs/retros/` matching `*.md` (forward-slash relative paths, e.g. `docs/retros/card-464-2026-11-28.md`).
- **Newest Commit per Retro**: For each retro file `R`, query `git -C <repo> log -n 1 --format=%H -- <R>`.
  - *Retros with no commit* (untracked, staged-only, or empty log): Excluded from candidate retros. If zero retros have a commit, fail immediately with exit code 1.
- **Latest in History**: Find the candidate whose newest commit is latest in git ancestry:
  - Iterate candidates maintaining the current latest `(best_retro, best_commit)`.
  - For candidate `(cand_retro, cand_commit)`:
    - If `cand_commit == best_commit`: *Tie handling* — break ties deterministically by lexicographical path order (`min(best_retro, cand_retro)`).
    - Otherwise, test ancestry via `git -C <repo> merge-base --is-ancestor <best_commit> <cand_commit>`. If exit code is `0`, `cand_commit` is a descendant of `best_commit`, so update leader to `(cand_retro, cand_commit)`.
  - No commit timestamps or filesystem modification dates are read.

## 2. Finding & Checking Re-Rank Notes
- **Location**: Scan files under `<repo>/.mob/records/rerank/`.
- **Uncommitted Detection**: For each note file in the working tree:
  - Run `git -C <repo> status --porcelain -- <note>`. If output begins with `??` or `A `, or if `git -C <repo> log -n 1 --format=%H -- <note>` outputs empty text, the note is uncommitted.
  - Fail immediately with exit code 1 naming the uncommitted note.
- **Ancestry Check**: For committed notes, get newest commit `C_note`:
  - Check if `C_note == C_retro` (same commit) OR `git -C <repo> merge-base --is-ancestor <C_retro> <C_note>` exits `0` (committed in a descendant commit).
  - If satisfied, the note is accepted. If no note meets this condition (all committed notes return exit code 1 from `merge-base`), fail with exit code 1 indicating the note is older than the retro.

## 3. Contract Table (D312 (a))
Paths in output lines are always relative to `<repo>` with forward slashes (`/`).

| Git Call | Outcome | Script Action | Stream | Exact Output Line |
|---|---|---|---|---|
| `git -C <repo> rev-parse --show-toplevel` | `0` | Canonical root confirmed; proceed | None | *(none)* |
| | `128` (not git repo) | Exit `1` | `stderr` | `<repo>: not a git repository` |
| | Anything else / missing `git` | Exit `1` | `stderr` | `git executable not found` |
| `git -C <repo> log -n 1 --format=%H -- <retro>` | `0` (SHA returned) | Store commit for `<retro>`; proceed | None | *(none)* |
| | `0` (empty stdout) | Disregard `<retro>` (has no commit) | None | *(none)* |
| | `128` / anything else | Exit `1` | `stderr` | `<retro>: cannot read commit log` |
| `git -C <repo> status --porcelain -- <note>` | `0` (`??` or `A `) | Note uncommitted; exit `1` | `stderr` | `<note>: not committed` |
| | `0` (clean / tracked) | Proceed to check note's commit log | None | *(none)* |
| | `128` / anything else | Exit `1` | `stderr` | `<note>: cannot check status` |
| `git -C <repo> log -n 1 --format=%H -- <note>` | `0` (SHA returned) | Proceed to ancestry check | None | *(none)* |
| | `0` (empty stdout) | Note uncommitted; exit `1` | `stderr` | `<note>: not committed` |
| | `128` / anything else | Exit `1` | `stderr` | `<note>: cannot read commit log` |
| `git -C <repo> merge-base --is-ancestor <C_retro> <C_note>` | `0` | Note in or after retro; exit `0` | `stdout` | `<note>: committed in or after <retro>` |
| | `1` | Note older than retro; exit `1` | `stderr` | `<note>: older than the retro (<retro>)` |
| | `128` / anything else | Exit `1` | `stderr` | `<note>: cannot determine ancestry against <retro>` |

*(Note: When resolving latest retro among candidates, `merge-base --is-ancestor <C_prev> <C_cand>` returning `0` updates the latest candidate; `1` leaves it unchanged; `128`/anything else exits `1` with `<retro>: cannot determine ancestry` on `stderr`.)*

## 4. Exit Codes and Exact Output Lines
1. **Note found in or after retro's commit**:
   - Exit `0`, `stdout`: `<note>: committed in or after <retro>`
2. **No note**:
   - Exit `1`, `stderr`: `<retro>: no re-rank note found under .mob/records/rerank/`
3. **Note older than the retro**:
   - Exit `1`, `stderr`: `<note>: older than the retro (<retro>)`
4. **Note not committed**:
   - Exit `1`, `stderr`: `<note>: not committed`
5. **No retro at all** (empty `docs/retros/` or none committed):
   - Exit `1`, `stderr`: `docs/retros: no retro found`
6. **Not a git repository**:
   - Exit `1`, `stderr`: `<repo>: not a git repository`

## 5. Runbook (`docs/mob/STARTUP.md`) Update
- **Exact Sentence**:
  `- Run \`python scripts/check-rerank-note.py --repo .\` next to \`kickoff_check.py\` and stop when it exits 1.`
- **Placement**: Under `## 5. The loop`, inserted as a distinct bullet line directly following the first bullet (line 28), without modifying any existing line.

## 6. Test Fixtures (`tests/test_rerank_note_467.py`)
- **Isolation**: Each test runs in a `tempfile.TemporaryDirectory()`. Git is initialized with `git init -b main`.
- **Determinism**: Fixed commit environment (`GIT_AUTHOR_NAME="Mob"`, `GIT_AUTHOR_EMAIL="mob@example.com"`, `GIT_COMMITTER_NAME="Mob"`, `GIT_COMMITTER_EMAIL="mob@example.com"`, fixed dates).
- **Test Scenarios**:
  1. *Scenario 1 [Z][O]*: Commit `docs/retros/card-464.md` without any note under `.mob/records/rerank/` -> run exits 1 naming the retro. Then commit `.mob/records/rerank/note.md` in same/later commit -> run exits 0.
  2. *Scenario 2 [B][E]*:
     - *Older note*: Note committed in commit 1; retro committed in commit 2 (even if file timestamp or author date of note is artificially later) -> exits 1 with `"older than the retro"`.
     - *Uncommitted note*: Retro committed; note created in `.mob/records/rerank/` untracked or staged -> exits 1 with `"not committed"`.
  3. *Scenario 3 [M][I]*:
     - *Multiple retros*: Commit Retro A at commit 1, Retro B at commit 2. Verify Retro B is selected as previous retro. Commit note after Retro A but before Retro B -> exits 1 (older than Retro B). Commit note at or after Retro B -> exits 0.
     - *Runbook guard test*: Reads `docs/mob/STARTUP.md` section 5 and asserts presence of the exact sentence.
  4. *Edge Cases*: No retro in repo -> exits 1; non-git directory -> exits 1. Real repository is never modified.
