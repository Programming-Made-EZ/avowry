# Product Manager Retro Voice: Card #463

<!-- Retro voice of the product manager (agy gemini-3.8-flash-medium, ctx-463rp, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T09:59:51Z from date -u; 91 s; agy's file links removed. -->

### 1. What Held and What Failed

**What Held:**
- **Criterion 1 (Follow-up syntax & validation):** Every follow-up bullet requires `#\d+` or `none:` with a reason of $\ge 3$ words; empty sections, bare `none`, and missing `#id`/`none` are refused naming file and line ([signoff.md](signoff.md#L9); [review.md](review.md#L9-L31) reverts S1, S3, I1–I3, N1–N5, B1, B3, E1–E3, X1, X2, X4).
- **Criterion 2 (Date cutoff & folder scan):** No-argument scan inspects only retros dated $\ge \text{2026-11-27}$, prioritizing the `Date:` line over filename dates; exits 0 on the real retros folder ([signoff.md](signoff.md#L10); [green-record.md](green-record.md#L11-L12); [review.md](review.md#L32-L43) reverts D1–D7, A1–A3, A5, X5).
- **Criterion 3 (Checklist wiring):** [`checklists/done-retro.md`](green-record.md#L7) updated with the follow-up requirement naming the checker as `Evidence:` without disturbing `loop_checklists.py` ([signoff.md](signoff.md#L11); [review.md](review.md#L49-L55) reverts C1–C7).
- **Gate execution:** Passed cleanly under the heavy lock with all card tests, compiler, and acceptance suites green ([gate.md](gate.md#L13-L20), [gate.md](gate.md#L45)).

**What Failed:**
- **Card file verification in PM bundle:** The PM seat failed to read the card file directly during acceptance sign-off because the bundle prompt used the glob `463-*.md` rather than the exact filename, triggering coach warning AC-092 ([signoff.md](signoff.md#L39), [signoff.md](signoff.md#L44-L46)).
- **Initial red test coverage gaps:** The initial test suite missed boundary and precedence conditions (bare `#`, bare digits, exact 3-word reason pass, `Date:` precedence), requiring a mid-flight slice amendment and a secondary red cycle ([slice.md](slice.md#L20-L28); [red-record.md](red-record.md#L30-L58); [review.md](review.md#L57-L64)).
- **Command-line error handling:** Passing nonexistent or non-UTF-8 paths triggers an unhandled Python traceback instead of standard `<file>:<line>: <reason>` formatting on stderr ([review.md](review.md#L79); [signoff.md](signoff.md#L22)).

---

### 2. Process Improvement

- **Improvement:** In all task force bundle manifests and seat prompts, specify exact relative file paths rather than glob patterns or wildcards.
- **Outcome it should improve:** Eliminates uninspected card artifacts during read-only evaluation seats, ensuring the PM and architect seats inspect the authoritative card file directly rather than relying on secondary restatements in `slice.md`.
- **How observed afterwards:** In the subsequent card's `signoff.md`, the "What Could Not Be Checked" section lists no card file inspection omissions, and the facilitator/coach audit logs contain no warning for AC-092.

---

### 3. Follow-ups

- `none: tighten card ID matching to line end or colon so prose mentions do not pass as filed cards (Finding 4)`
- `none: handle nonexistent or unreadable file paths with clean error formatting instead of unhandled tracebacks (Finding 6)`
- `none: report skipped undated retro files or missing docs/retros folder when scanning under root (Finding 5)`
- `none: isolate section termination testing with a dedicated synthetic fixture rather than relying on real retros (Revert S2)`
- `none: specify exact file paths instead of glob patterns in bundle prompts for read-only seats (Coach WARN AC-092)`

---

### 4. Role Recommendation

**Keep.** The Product Manager provides an essential, independent validation of customer intent and criterion-to-test mapping prior to the merge gate ([task-force.md](task-force.md#L22)). On card #463, the role validated all 3 acceptance criteria against mutation evidence, clearly demarcated verified core functionality from accepted deferred limits ([signoff.md](signoff.md#L15-L29)), and ensured the task force did not block the gate on non-critical edge cases.
