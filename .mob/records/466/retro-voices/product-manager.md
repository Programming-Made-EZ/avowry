# Product Manager Retro Voice: Card #466

<!-- Retro voice of the product manager (agy gemini-3.8-flash-medium, ctx-466rp, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T12:56:04Z from date -u; 122 s; agy's file links removed. -->

**Role:** Product Manager (Acceptance Sign-off, read-only seat on committed bundle, fresh context)  
**Card:** [#466 A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason](466-a-retro-s-process-improvement-pick-names-a-numbered-decider-with-a-counted-tally-or-says-none-with-a-reason.md)

---

### 1. What held and what failed, with the record that shows it

* **What held:**
  * **All three acceptance criteria held cleanly:** Verified against tests that proved failure on partial work across revert tables in [signoff.md](signoff.md#L5-L12).
  * **Boundary gap closure:** When the QA revert table revealed 24 passed-all mutations in [review.md](review.md#L74), boundary tests `B1`–`B9` were formally declared via [slice.md](slice.md#L21-L28) and proven in [red-record.md](red-record.md#L47-L66) before refactoring.
  * **Behavior preservation during refactor:** Developer decomposition of [`check_retro`](check-retro-pick.py#L86-L109) held 100% parity across 27 test fixtures in [green-record.md](green-record.md#L40-L71).
  * **Merge gate verification:** The gate passed with clean CLI build, passing .NET tests, clean board tests, zero new Python suite regressions, and exit 0 for [`check-retro-pick.py`](check-retro-pick.py) in [gate.md](gate.md#L13-L47).

* **What failed:**
  * **Checklist template evidence dropped:** Initial green implementation broke `loop_checklists.py` because [architect.md](architect.md#L40-L43) prescribed an exact line replacing rather than preserving template evidence ("the tally in the retro"), necessitating a green fix commit (`d045107`) in [green-record.md](green-record.md#L14-L29).
  * **Cycle coach discipline:** The facilitator batched seats through green without waking the coach per line in `cycles.jsonl`, triggering coach FAIL AC-099 in [ac-099-repair.md](ac-099-repair.md#L1-L15).
  * **Slice amendment accounting:** Facilitation miscounted passed-all rows in Amendment 1 by skimming coach outputs, causing coach FAIL AC-106 / escalating WARN AC-104 in [slice.md](slice.md#L27).
  * **Gate sequencing note:** Facilitator wrote an invalid `Next:` line regarding fast-forward vs coach verdict, resulting in coach WARN AC-116 in [gate.md](gate.md#L51).
  * **Read-only bundle verification limit:** The PM could not independently verify live test execution, real-folder runs, or merge gate commands from the read-only bundle, recorded under "What Could Not Be Checked" in [signoff.md](signoff.md#L30-L36).

---

### 2. One process improvement picked for the next similar card

* **Process improvement pick:** Require the architect's design note to validate checklist diffs against external template rules (checking that template evidence phrases are appended rather than overwritten) before handing off to red.
* **Outcome it should improve:** Eliminate checklist rework and prevent introducing external checklist linter errors during green implementation.
* **How it would be observed afterwards:** In the next card's [green-record.md](green-record.md), `loop_checklists.py` runs cleanly with no new template violations on the very first green commit, requiring zero facilitator intervention or green-fix commits.

---

### 3. Follow-ups seen by the product manager

1. Add an automated guard test verifying that [`check-retro-pick.py`](check-retro-pick.py#L20-L25) imports `CUTOFF_DATE` and `retro_date` rather than inlining copies: a new card.
2. Emit a dedicated error message when `docs/decisions/INDEX.md` is absent instead of reporting every Decider as missing from index: a new card.
3. Include command execution logs and exit codes in the PM bundle manifest so acceptance sign-off can audit test runs directly: a new card.
4. Add a local unit test verifying that `checklists/done-retro.md` retains "the tally in the retro" on the Decider pick line: none: enforced by external loop_checklists tool.
5. Require the literal word 'counted' inside retro tally regex matching: none: not required by mob agreement.
6. Amend [`architect.md`](architect.md#L40-L43) to reflect the green-fix checklist evidence string: none: historical design artifact remains frozen.

---

### 4. Should the product manager role stay on the task force?

**Keep.**  
**Reason:** The product manager is the sole task force role that evaluates the implementation strictly against consumer-facing acceptance criteria, audits that tests fail on partial work across revert tables, and formally accepts or bounds minor design limits before code reaches the gate ([task-force.md](task-force.md#L22), [signoff.md](signoff.md#L5-L12)). Without this dedicated read-only sign-off seat, developer and QA reviews focus on mutation coverage without an independent guarantee of story completion.
