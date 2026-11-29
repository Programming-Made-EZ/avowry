# Design Addendum: Constant-Time Evidence Reads (Avowry Card #536)

<!-- Architect addendum (agy gemini-3.8-flash-medium, ctx-536a2, read-only on the bundle in architectb-bundle-manifest.md; D320); saved 2026-11-29T04:29:04Z from date -u; 252 s; agy's file links removed. -->

<!-- Architect addendum (agy gemini-3.8-flash-medium, read-only on slice.md, architect.md, green-record.md, mob_process.py); 2026-11-29 -->

## 1. Evidence Reads: Purpose, Batching, and Lookup

Today's `check_records` makes $\approx 1586$ per-evidence git calls ($\approx 397$ `merge-base`, $\approx 396$ `rev-parse`, and $\approx 793$ `show`), taking $\approx 169\text{ s}$ on Windows. Under the widened scope (Amendment 1), all evidence reads collapse to a fixed $O(1)$ git call budget:

1. **`git merge-base --is-ancestor <value> HEAD` (Reachability Check):**
   - *Current use:* Verifies that non-decision evidence is an ancestor of `HEAD`; failure triggers `Card {card:03} evidence {value} is not a reachable matching commit`.
   - *Batching/Cache:* Replaced with zero new calls. The existing single call `commit_order = {sha: i for i, sha in enumerate(git_call(git, "rev-list", "--topo-order", "--reverse", "HEAD").split())}` already contains every commit reachable from `HEAD`. Once `value` resolves to 40-hex `resolved`, reachability is strictly `resolved in commit_order`.
2. **`git rev-parse <value>` (Object Resolution):**
   - *Current use:* Resolves ref/short-sha to 40-hex `resolved` to check against record's own commit (`resolved == record_commits.get(card)`) and detect reuse (`resolved in commit_evidence`).
   - *Batching/Cache:* Batched via `git cat-file --batch`. The header line `<sha> <type> <size>` emits the canonical 40-character SHA directly.
3. **`git show -s --format=%B <value>` & `git show -s --format=%cI <value>` (Message & Committer Date):**
   - *Current use:* `%B` checks `re.search(rf"\bCard 0*{card}\b", message)`; `%cI` validates commit date against issue closure (`closedAt`) and previous card record date.
   - *Batching/Cache:* Batched via the same `git cat-file --batch` call. The raw commit payload after `\n\n` is the unformatted message `%B`. The header line `committer ... <timestamp> <tz>` converts via Python `datetime.datetime.fromtimestamp(int(ts), tz).isoformat()` into strict ISO 8601, identical to `%cI`.
4. **Execution & Lookup:**
   - *Exact Command:* `git cat-file --batch` with all unique non-`D\d+` evidence strings piped to stdin separated by `\n`.
   - *Lookup Map:* Populates `evidence_cache[value] = {"resolved": sha, "type": type, "message": body, "when": iso_date, "is_ancestor": sha in commit_order}`. Missing or invalid entries store `None`. The per-card loop performs $O(1)$ dict lookups with zero subprocess calls.

---

## 2. Contract Table (D312 (a))

| Git Call | Outcome | What Code Does | Result | Output & Exit Code Preservation |
|---|---|---|---|---|
| **Ancestry Map:** `git rev-list --topo-order --reverse HEAD` (existing) | Exit `0`, non-empty stdout | Builds `commit_order` dictionary mapping each reachable commit SHA to its topo index. | Defines complete ancestor set of `HEAD`. | Output and exit code identical to today. |
| **Ancestry Map** | Exit `!= 0` / `CalledProcessError` / `RuntimeError` | Exception bubbles to `run_check`. | Appends `check could not read its input: ...`. | Exits `1`, prints `::error::mob-process: ...`, no traceback. |
| **Batch Cat-File:** `git cat-file --batch` (stdin: unique evidence refs) | Exit `0`, entry `<sha> commit <size>\n<payload>\n` | Parses `sha`, verifies `sha in commit_order`, slices payload after `\n\n` for message, parses `committer` timestamp/tz for `when`. | Caches resolved commit attributes in `evidence_cache[value]`. | Downstream checks run with cached data; outputs match byte-for-byte. |
| **Batch Cat-File** | Exit `0`, entry `<value> missing\n` (unknown ref or missing object) | Records `evidence_cache[value] = None`. | Downstream loop treats value as failed reachability. | Reports `Card {card:03} evidence {value} is not a reachable matching commit`; exit code `1`. |
| **Batch Cat-File** | Exit `0`, entry `<sha> <type> <size>\n...` where `<type> != "commit"` (tree/blob/tag) | Recognizes non-commit object; records `evidence_cache[value] = None`. | Downstream loop treats value as failed reachability. | Reports `Card {card:03} evidence {value} is not a reachable matching commit`; exit code `1`. |
| **Batch Cat-File** | Exit `0`, empty stdout (no non-decision evidence cited across records) | Parser finishes with empty `evidence_cache`. | No lookups needed. | Normal loop execution; output and exit code identical to today. |
| **Batch Cat-File** | Exit `!= 0` / `CalledProcessError` / `RuntimeError` | Caught in `try...except (RuntimeError, subprocess.CalledProcessError)`. Falls back to individual calls or bubbles to `run_check`. | Clean error containment. | Exits `1`, prints `::error::mob-process: check could not read its input: ...` or per-card failures, no raw traceback. |
| **Any Call** | "Anything else" (unexpected OS error, pipe break, decoding error) | Bubbles to generic handler in `run_check` (`OSError`, `ValueError`, etc.). | Appends `check could not read its input: ...`. | Exits `1`, prints `::error::mob-process: ...`, no raw traceback. |

---

## 3. Hostile-Input List Behaviour (Correction 1)

1. **Unknown file (e.g. `LEGACY.json`, card subfolder, or non-record JSON under `.mob/records/`):**
   - `load_records` only globs `[0-9][0-9][0-9].json`, so non-card files are never parsed into `records` and contribute zero evidence strings to `git cat-file --batch`.
   - If an unknown file or tree object is maliciously cited as an evidence value, `git cat-file --batch` emits `<value> missing` or `<sha> tree <size>`. The code maps it to `None`, reporting `Card {card:03} evidence {value} is not a reachable matching commit` without exception.
2. **Repeated record (record deleted and added again, creating two adding commits):**
   - Record additions remain resolved to the earliest commit via `commit_order` in the single-pass log reader.
   - Only current working tree records are checked. Citations pointing to the record's own commit trigger `Card {card:03} evidence {value} is the record's own commit`. Citations reused across cards trigger `... is reused by Card ...` via `commit_evidence[resolved]`, completely invariant to historical deletions.
3. **Reordered records (records committed out of card-number order):**
   - Evidence resolution is order-independent: `git cat-file --batch` processes all evidence keys in a single pass.
   - In `previous_record`, chronological precedence uses topological position in `commit_order`, not card number. The date comparison `when < record_dates[previous]` evaluates identically regardless of commit or numerical record order.

---

## 4. Test Strategy: Call-Count Measure and Fixtures

1. **Call-Count Verification:**
   - **Counting Wrapper:** Inject a counting wrapper callable for `git` into `check_records(root, issues, git=counting_git)`.
   - **Invariants:**
     - `counting_git.counts["merge-base"] == 0` (all 397 calls eliminated).
     - `counting_git.counts["rev-parse"] == 0` (all 396 calls eliminated).
     - `counting_git.counts["show"] == 0` (all 793 calls eliminated).
     - `counting_git.counts["cat-file"] <= 1` (exactly 1 batch call for all evidence across all records).
     - `counting_git.counts["rev-list"] <= 1` (ancestry map for `commit_order`).
2. **Fixtures:**
   - **Fixture 1 (Characterisation & Performance):** Full multi-card repository history. Asserts stdout, stderr, and exit code match baseline byte-for-byte, and execution completes in $<30\text{ s}$ (target $<3\text{ s}$).
   - **Fixture 2 (Unreachable Commit):** Seat evidence referencing a real commit on an unmerged branch (`not in commit_order`). Asserts report of `... is not a reachable matching commit`.
   - **Fixture 3 (Missing & Non-Commit Objects):** Seat evidence referencing non-existent SHA, blob SHA, or tree SHA. Asserts report of `... is not a reachable matching commit` with zero tracebacks.
   - **Fixture 4 (Message & Date Constraints):** Fixtures exercising commit message missing card number, committer date after issue closure, and committer date predating previous record. Asserts byte-for-byte error parity.
   - **Fixture 5 (Hostile Inputs):** Fixtures containing non-record files in `.mob/records/`, repeated (re-added) records, and out-of-order card commits. Asserts clean deterministic verification.

Facilitator note: the second red also pins an ambiguous short sha cited as evidence and the exact %cI date form, since cat-file reports the first as 'ambiguous' and gives raw committer timestamps.

Next: the second red, started by the facilitator seating the test author after the coach's verdict on this addendum (D320, AC-099).
