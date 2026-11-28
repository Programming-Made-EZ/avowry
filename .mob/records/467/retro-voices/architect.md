# Architect Retro Voice — Avowry Card 467

<!-- Retro voice of the architect (agy gemini-3.8-flash-medium, ctx-467ra, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T21:22:39Z from date -u; 134 s; agy's file links removed. -->

### 1. What held and what failed, with the record that shows it

* **What held:**
  * **Git ancestry model and retro resolution algorithm**: The core design ([`architect.md`](architect.md#L5-L25)) using `git log` commit discovery, skipping uncommitted retros, resolving latest history via `git merge-base --is-ancestor`, deterministic lexicographical tie-breaking (`min`), and same-commit note acceptance held cleanly. The green implementation succeeded on its first run ([`green-record.md`](green-record.md#L9)), the refactor preserved behavior ([`green-record.md`](green-record.md#L48-L81)), QA revert mutations altering ancestry or tie logic were caught ([`review.md`](review.md#L23-L26,L61-L62)), sign-off passed ([`signoff.md`](signoff.md#L7-L12)), and the live check passed cleanly at the gate ([`gate.md`](gate.md#L54-L55)).
  * **D312 (a) contract table and output specifications**: The contract table ([`architect.md`](architect.md#L26-L62)) specifying stdout/stderr streams, exact output text, exit codes, and root-relative forward-slash paths held end-to-end. Red mapped every row directly to tests ([`red-record.md`](red-record.md#L14-L59)), green implemented them ([`green-record.md`](green-record.md#L17)), and QA caught stream, exit code, and path formatting mutations ([`review.md`](review.md#L43-L54)).

* **What failed:**
  * **Loose error separation on `rev-parse`**: The design table collapsed missing `git` and other nonzero exits into one line (`git executable not found`). The facilitator had to intervene before the red to split missing `git` from `<repo>: cannot run git` ([`slice.md` Note 1](slice.md#L26)).
  * **Ambiguity on tracked notes with working-tree edits**: The design specified checking `??` and `A ` prefixes or empty logs, but left tracked notes with uncommitted modifications (` M`) unspecified. The facilitator had to clarify prior to the red that tracked edited notes count by their last commit ([`slice.md` Note 1](slice.md#L28), [`red-record.md`](red-record.md#L33)).
  * **Presumed unreachability of git error branches**: The design classified `git log` and `git status` error exits as untestable without mock binaries. QA proved three rows reachable via index corruption and loose tree object deletion, necessitating late boundary tests B3–B5 ([`architect.md`](architect.md#L36,L39,L42), [`review.md`](review.md#L83-L91), [`red-record.md`](red-record.md#L94-L112)).
  * **Unconstrained runbook guard specification**: The design specified the exact runbook sentence and insertion bullet under section 5 ([`architect.md`](architect.md#L63-L67)), but omitted guidance on scoping guard tests. This allowed the test author to pin the entire 52-line file and initially use an absolute line index (`FIRST_BULLET_OF_SECTION_5_INDEX = 27`), triggering test failures when unrelated sections of `STARTUP.md` were edited on `main` ([`merge-finding.md`](merge-finding.md#L1-L7), [`review.md`](review.md#L221-L252), [`red-record.md`](red-record.md#L141-L152)).

---

### 2. One process improvement

* **Process improvement**: For documentation and runbook updates, the architect's design must explicitly prescribe the guard test isolation boundary—requiring that tests slice only the target section relative to its section heading, and prohibiting whole-file checksum pinning or absolute file line indices.
* **Outcome it should improve**: Prevents false test failures and multi-cycle guard repairs caused by concurrent edits to unrelated sections of shared markdown documentation.
* **How observed afterwards**: Merges from `main` modifying other sections of guarded runbooks pass unit tests without triggering test failures or requiring mid-flight guard narrowing.

---

### 3. Follow-ups

* Batching git log and ancestry queries in `scripts/check-rerank-note.py` to eliminate the ~40-second runtime overhead on repositories with large retro histories: a new card.
* Testing `--repo <subfolder>` invocation behavior where the repository root is discovered via `rev-parse` (MINOR Q05): none: kickoff runbook always executes checker at root.
* Testing filtering of non-markdown files and subdirectories under retro and note folders (MINOR Q41, Q46): none: directory layout strictly enforced by repository conventions.
* Provoking unexpected nonzero exit codes for `git rev-parse` and `git merge-base` (other-exit rows 1, 5, 6): none: unreachable with real git without non-portable shims.
* Testing preservation of literal relative path format in `--repo` not-a-git error output (MINOR Q33): none: standard runbook invocation uses constant dot syntax.

---

### 4. Task force role recommendation

* **Keep**.
* **Reason**: Designing the contract table, git invocation outcomes, and ancestry resolution logic upfront prevented implementation guesswork and kept test author, developer, and QA reviewer aligned across fresh contexts.
