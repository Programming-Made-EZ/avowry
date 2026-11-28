# Retro: Card 463 Task Force — Architect Voice

<!-- Retro voice of the architect (agy gemini-3.8-flash-medium, ctx-463ra, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T09:59:51Z from date -u; 103 s; agy's file links removed. -->

### 1. What Held and What Failed

#### What Held
- **CLI and parsing contracts**: The core design specified in [`architect.md`](architect.md#L5-L66)—including the `--root` parameter, retro path handling, `>= 2026-11-27` cutoff, error line format (`<file>:<line>: <reason>`), stderr destination, and exit codes—was implemented verbatim without architectural churn ([`red-record.md`](red-record.md#L28-L29), [`green-record.md`](green-record.md#L5-L7), [`review.md`](review.md#L82-L83)).
- **Structural separation**: Dividing parsing into section extraction (`section_bullets`), problem categorization (`bullet_problem`), and date extraction held cleanly across implementation and developer refactoring ([`green-record.md`](green-record.md#L21-L26)).
- **Checklist format compatibility**: Specifying `Evidence:` rather than `Gate:` in [`checklists/done-retro.md`](architect.md#L61-L66) prevented breaking `loop_checklists.py` ([`green-record.md`](green-record.md#L14), [`review.md`](review.md#L85)).
- **Verification criteria**: All acceptance criteria were signed off by the PM ([`signoff.md`](signoff.md#L7-L11)) and passed the final merge gate ([`gate.md`](gate.md#L18-L20,L39-L45)).

#### What Failed
- **Omission of precedence and boundary test specifications**: While [`architect.md`](architect.md#L7-L9) stated that `Date:` lines win over filename dates, [`architect.md`](architect.md#L70-L87) failed to prescribe tests for conflicting date fixtures or exact regex boundaries (`#` without digits, digits without `#`, exact 3-word bounds). This gap allowed 9 code mutations to pass the initial test suite ([`review.md`](review.md#L16-L22,L35-L37,L48)), requiring a mid-flight slice amendment and a secondary red seat cycle ([`slice.md`](slice.md#L20-L27), [`red-record.md`](red-record.md#L30-L58)).
- **Overly permissive `#id` matching**: Specifying unanchored `#\d+` matching allows incidental prose citations (e.g. `(#447 lists them)`) to falsely satisfy the rule ([`review.md`](review.md#L77), [`signoff.md`](signoff.md#L17-L18)).
- **Input error resilience**: The design did not specify handling for unreadable or non-existent file paths, causing unhandled Python tracebacks instead of standard error messages ([`review.md`](review.md#L79), [`signoff.md`](signoff.md#L21-L22)).

---

### 2. Process Improvement for the Next Similar Card

- **Improvement**: In `architect.md`, require an explicit **Precedence and Boundary Test Specification** for every multi-source rule (e.g., conflicting metadata vs. filename sources), threshold boundary (e.g., exact N-word thresholds), and negative token pattern before the test author begins writing the red suite.
- **Outcome**: First-cycle test coverage completeness on all core architectural rules, eliminating mid-slice QA test amendments.
- **Observation afterwards**: In `review.md`, the QA revert table records zero "passed all" rows for criterion-dependent code on its initial run, and `slice.md` requires no post-review amendment for late boundary fixtures.

---

### 3. Follow-ups Seen by Architect

- Require the card `#id` to appear at the end of the line or following a colon to reject prose references: `none: to be filed by facilitator during retro re-rank`
- Output an error or warning on stderr when an undated non-card retro is skipped or when the target retros directory does not exist: `none: to be filed by facilitator during retro re-rank`
- Gracefully handle nonexistent paths and non-UTF-8 encodings in [`check-retro-followups.py`](check-retro-followups.py) as `<file>:1: <reason>` rather than an unhandled traceback: `none: to be filed by facilitator during retro re-rank`
- Add a synthetic fixture with invalid bullets under a subsequent heading to isolate section-termination verification from live retros: `none: to be filed by facilitator during retro re-rank`
- Wire [`scripts/check-retro-followups.py`](check-retro-followups.py) into `scripts/mob_process.py check` or pre-commit tooling: `none: to be filed by facilitator during retro re-rank`

---

### 4. Task Force Role Recommendation

- **Decision**: **Keep**
- **Reason**: On card-tooling checkers (such as Card #466), having a read-only architect in a fresh context establish regex semantics, error schemas, exit codes, and CLI flags up front keeps the test author and developer working against a stable, unambiguous contract without interface churn.
