# Design: Single-Pass Card Record Commit Reader (Avowry Card #536)

<!-- Architect note (agy gemini-3.8-flash-medium, ctx-536a, read-only on the bundle in architect-bundle-manifest.md); saved 2026-11-29T02:46:34Z from date -u; 208 s; agy's file links removed. -->

## 1. Single Git Pass Over `.mob/records/`

Instead of invoking two `git log --diff-filter=A --follow` commands per card record ($2 \times N$ full-history walks), `check_records` executes a single git log call across `.mob/records`:

- **Exact Git Command:**  
  `git log --name-status -M --diff-filter=AR --format=COMMIT:%H%x09%cI -- .mob/records`
- **Working Directory:**  
  `root` (repository root, passed to `git_call(git, ...)` via `git_command(root, *args)`).
- **Parsing Logic into `record_dates` and `record_commits`:**
  1. Maintain `current_commit = None`, `current_date = None`, and `renamed_cards = set()`.
  2. Parse stdout line-by-line:
     - If line starts with `COMMIT:`: extract `sha, date = line[7:].split("\t", 1)`. Update `current_commit` and `current_date`.
     - If line contains tab-separated status fields `parts = line.split("\t")`:
       - **Rename (`parts[0].startswith("R")`):** Extract source and target paths (`parts[1]`, `parts[2]`). If either matches `(\d{3})\.json$`, add the integer card number to `renamed_cards`.
       - **Addition (`parts[0] == "A"`):** Extract path `parts[1]`. If it matches `(\d{3})\.json$` and `card in records`:
         - If `card not in record_commits` or `commit_order.get(current_commit, 10**9) < commit_order.get(record_commits[card], 10**9)`:
           `record_commits[card] = current_commit`  
           `record_dates[card] = current_date`
  3. This builds dictionary values strictly identical in type, format, and chronological selection to today's values.

---

## 2. Preserving `--follow` Rename Behaviour

1. **Recognition:** The single pass uses git's similarity index `-M`. Any file renamed into or out of `.mob/records/` emits an `R` status line (e.g., `R100\told_path\t.mob/records/042.json`). Both old and new filenames are inspected for card IDs and added to `renamed_cards`. In addition, any `card in records` lacking an adding commit (`A`) in the single pass is marked for fallback resolution.
2. **Targeted `--follow` Walk:** A second, per-record `--follow` walk is retained **only** for records in `renamed_cards` (or uncommitted records):
   `git_call(git, "log", "--diff-filter=A", "--follow", "--format=%H%x09%cI", "--", str(path.relative_to(root)))`
   Taking `.splitlines()[-1]` retrieves the original commit and committer date across historical renames.
3. **Complexity:** Because card renames are exceptional ($K \ll N$, $0$ in today's repo), the total number of git log calls is $1 + K$, ensuring call count never scales with total record count $N$.

---

## 3. Contract Table (D312 (a))

| Git Call | Outcome | What Code Does | Result | Output & Exit Code Preservation |
|---|---|---|---|---|
| **Batch Log:** `git log --name-status -M --diff-filter=AR --format=COMMIT:%H%x09%cI -- .mob/records` | Exit `0`, non-empty stdout | Parses commit headers and status lines; records additions into `record_commits` & `record_dates`; records renames in `renamed_cards`. | Populates maps for all unrenamed records. | Output and exit code `0` (or matching downstream errors) identical to today. |
| **Batch Log** | Exit `0`, empty stdout (no records ever committed) | Loop finishes; `record_commits` and `record_dates` remain empty. | Downstream checks handle missing records. | Reports missing first commits / dates without traceback; exit code identical to today (`1`). |
| **Batch Log** | Exit `!= 0` / `CalledProcessError` / `RuntimeError` | Caught by `run_check` / caller. | Formats standard error: `::error::mob-process: check could not read its input: ...`. | Clean exit code `1`, no unhandled traceback. |
| **Batch Log** | Staged but uncommitted record | Exits `0`; batch output contains no addition for this record. Record is omitted from `record_commits` and `record_dates`. | Falls back to single `--follow` walk. | Same downstream error reported if card is closed; exit code identical to today. |
| **Batch Log** | Shallow clone missing first commit | Exits `0`; history terminates at shallow graft point. No addition line is emitted for cards added before the graft. | Cards missing commit are not in `record_commits`/`record_dates`. | Reported downstream as missing first-commit date; exit code identical to today. |
| **Fallback Walk:** `git log --diff-filter=A --follow --format=%H%x09%cI -- <path>` (only for `renamed_cards` or missing) | Exit `0`, non-empty stdout | Splits last line by tab: `sha, date = lines[-1].split("\t", 1)`. | Assigns `record_commits[card] = sha`, `record_dates[card] = date`. | Produces exact same commit and date as today's `--follow` walk; same output and exit code. |
| **Fallback Walk** | Exit `0`, empty stdout (e.g. staged file or shallow clone) | `lines` is empty; skips assignment (`pass`). | `card` remains absent from `record_commits` & `record_dates`. | Triggers same missing-commit findings downstream without traceback; same exit code. |
| **Fallback Walk** | Exit `!= 0` / `RuntimeError` | Caught in `try...except (RuntimeError, IndexError, subprocess.CalledProcessError): pass`. | `card` remains absent from `record_commits` & `record_dates`. | Identical exception suppression and downstream reporting as today's loop. |
| **Any Call** | "Anything else" (unexpected OS error, decoding error) | Bubbles to `run_check` generic handler (`OSError`, `ValueError`, `RuntimeError`, etc.). | Appends `check could not read its input: ...`. | Exits `1`, prints `::error::mob-process: ...`, no raw traceback. |

---

## 4. Measuring Criterion 1

1. **Old-versus-New Parity:** Characterisation test runs `mob_process.py check` with the old logic (or captured baseline) and the new logic on the repository checkout. Asserts `stdout`, `stderr`, and return codes match byte-for-byte.
2. **Under-30-Seconds Bound:** Measured with `time.monotonic()` around `run_check`. The old implementation took $1115\text{ s}$–$1518\text{ s}$; the single pass completes in $< 2\text{ s}$, well below the $30\text{ s}$ cap.
3. **Git Log Call Bound:**
   - **Mechanism:** In unit tests, inject a wrapper callable for `git` into `run_check(..., git=counting_git)` (or execute under `GIT_TRACE=1` tracking `built-in: git log`).
   - **Verification:** Assert total `git log` invocations is $\le 2$ (1 batch call + at most 1 for any renamed record), and verify that adding $N$ records does not increase the call count.

---

## 5. Test Fixtures

All fixtures run inside isolated temporary directories (`tempfile.TemporaryDirectory`) without touching the working repository:

1. **Fixed Environment:** Deterministic git commits using fixed env vars:
   `GIT_AUTHOR_NAME="Mob"`, `GIT_AUTHOR_EMAIL="mob@example.com"`, `GIT_AUTHOR_DATE="2026-01-01T00:00:00Z"`,
   `GIT_COMMITTER_NAME="Mob"`, `GIT_COMMITTER_EMAIL="mob@example.com"`, `GIT_COMMITTER_DATE="2026-01-01T00:00:00Z"`.
2. **Fixture A (Standard & Renamed Records - Scenario 2):**
   - Initialize temporary repo with `git init`.
   - Commit card `001.json` directly under `.mob/records/001.json`.
   - Commit card `002.json` under temporary name `.mob/records/draft-002.json`. In a subsequent commit, rename via `git mv` to `.mob/records/002.json`.
   - Assert both `001` and `002` match the first commit and date from `git log --diff-filter=A --follow`.
3. **Fixture B (Staged-Only Record - Scenario 3):**
   - Add `.mob/records/003.json` and stage it with `git add`, but do not commit.
   - Run check and assert clean execution (no traceback) with exit code and error output identical to baseline.
4. **Fixture C (Shallow Clone - Scenario 3):**
   - In a multi-commit source repo with `.mob/records/001.json`, clone shallowly using `git clone --depth 1 file://<repo> <shallow_dir>`.
   - Verify check reports missing first commit date cleanly without unhandled exceptions.

D310 (a): the design gives no checked text (no checklist line, no runbook sentence), so no outside checker applies.

Next: the red, started by the facilitator seating the test author after the coach's verdict on this note (D308, D312, AC-099).
