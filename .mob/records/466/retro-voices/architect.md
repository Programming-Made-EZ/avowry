# Architect Retro Voice (Card #466)

<!-- Retro voice of the architect (agy gemini-3.8-flash-medium, ctx-466ra, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T12:56:04Z from date -u; 123 s; agy's file links removed. -->

### 1. What held and what failed, with the record that shows it

- **What held:**
  - **Zero-edit reuse by path import:** Importing [`check-retro-followups.py`](check-retro-pick.py#L20-L25) via `importlib` using file-path resolution succeeded as designed in [`architect.md`](architect.md#L6-L10), leaving the older checker untouched with no caller regressions ([`green-record.md`](green-record.md#L7-L13), [`review.md`](review.md#L116)).
  - **Core parsing and validation rules:** The adopting Decider precedence (`adopted as` > `Decider D###` > bare `D###`), numerical tally validation (`int(n) <= int(m)`), reasoned none matching, and `INDEX.md` bounded regex lookup (`\[{re.escape(decider)}[\]/]`) designed in [`architect.md`](architect.md#L11-L28) held through green, the QA revert table, refactoring, and merge gate ([`green-record.md`](green-record.md#L34-L71), [`review.md`](review.md#L18-L74), [`signoff.md`](signoff.md#L7-L11), [`gate.md`](gate.md#L41-L42)).
  - **Historical retro corrections:** The one-line tally updates to card 462 and card 463 retros held without unintended diffs ([`green-record.md`](green-record.md#L7), [`review.md`](review.md#L115)).

- **What failed:**
  - **Checklist evidence specification in design:** [`architect.md`](architect.md#L39-L43) section 6 replaced the evidence field on line 12 of [`checklists/done-retro.md`](green-record.md#L24) instead of appending to it, dropping the template's required `"the tally in the retro"`. This triggered a failure in `loop_checklists.py` on the green commit and forced an unplanned facilitator decision and a second green fix commit ([`green-record.md`](green-record.md#L14-L28), [`review.md`](review.md#L128)).
  - **Specification boundary omissions:** The initial design note did not specify boundary rules for section termination before subsequent `##` headings, `INDEX.md` prefix collisions (e.g. `D29` vs `D296`), or explicit CLI path arguments versus default root scanning, allowing 24 mutations to pass QA's initial revert table and requiring slice Amendment 1 and boundary tests B1–B9 ([`review.md`](review.md#L18-L97), [`slice.md`](slice.md#L21-L28), [`red-record.md`](red-record.md#L41-L65)).

---

### 2. One process improvement picked for the next similar card

- **Process improvement pick:** When an architect design specifies modifications to checklist files, the architect must verify the change against the external checklist template rules (`loop_checklists.py`) to confirm that all existing template-mandated evidence phrases are preserved and appended to rather than replaced.
- **Outcome to improve:** Eliminates checklist contract regressions on the green step, preventing unplanned facilitator interventions and secondary fix commits.
- **How observed afterwards:** In `green-record.md` on the next card modifying a checklist, the initial green run of `loop_checklists.py` introduces zero new checklist evidence errors.

---

### 3. Follow-ups seen by the architect role

- Add a unit test verifying that [`scripts/check-retro-pick.py`](check-retro-pick.py#L20-L25) imports `CUTOFF_DATE` and `retro_date` from [`scripts/check-retro-followups.py`](architect.md#L6-L10) rather than duplicating them (M50): a new card.
- Emit a dedicated error message when `docs/decisions/INDEX.md` is missing instead of reporting each Decider as individually absent (M28): a new card.
- Add an in-repo guard test asserting that [`checklists/done-retro.md`](green-record.md#L24) retains the template-mandated `"and the tally in the retro"` text (M52): a new card.
- Constrain tally extraction to require the explicit word `"counted"` and disallow non-vote tallies between Decider and tally (M12, M13): a new card.
- Retroactively modify [`architect.md`](architect.md#L39-L43) line 42 with the green fix's checklist evidence wording: none: historical design notes are preserved unchanged after merge.
- Add unit tests exercising heading case-insensitivity and trailing whitespace anchors (M02, M03): none: standard regex flags handle these variations reliably.

---

### 4. Task force membership for the next similar card

**Keep.** On small checker cards, the architect seat is necessary to establish module reuse boundaries without regressing existing tooling, define CLI invocation arguments and stderr diagnostic formats, and specify boundary semantics for parsing rules before test authoring begins.
