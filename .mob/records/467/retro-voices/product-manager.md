# Card 467 Task Force Retro: Product Manager Voice

<!-- Retro voice of the product manager (agy gemini-3.8-flash-medium, ctx-467rp, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T21:22:39Z from date -u; 97 s; agy's file links removed. -->

## 1. What Held and What Failed

### What Held
- **All 3 Acceptance Criteria held:**
  - **Criterion 1 ([Z][O] no note exit 1, committed note exit 0):** Enforced by [`run()`](check-rerank-note.py#L94-L120) and confirmed by tests failing on partial work across mutations Q24, Q25, Q31, and Q34–Q40 in [signoff.md](signoff.md#L9) and [review.md](review.md#L48-L54).
  - **Criterion 2 ([B][E] older note and uncommitted note exit 1, clock/mtimes ignored):** Enforced by [`is_uncommitted()`](check-rerank-note.py#L85-L92) and ancestry checks via [`is_ancestor()`](check-rerank-note.py#L43-L51), proven by boundary tests B1, B2, B3, B5 and mutations Q15–Q22, Q29, Q30, Q48 in [signoff.md](signoff.md#L10) and [review.md](review.md#L31-L36).
  - **Criterion 3 ([M][I] newest retro chosen by commit history, runbook check in section 5):** Enforced by [`previous_retro()`](check-rerank-note.py#L68-L82) and runbook guard tests, verified in [signoff.md](signoff.md#L11), [pm-notice.md](pm-notice.md#L5), and [pm-followup.md](pm-followup.md#L5).
- **Consumer value delivered:** Verified on the real repository at the gate where [check-rerank-note.py](check-rerank-note.py) exited 0 against card 464's committed retro and re-rank note in [gate.md](gate.md#L54-L62).

### What Failed
- **Over-broad test scope:** The red seat pinned SHA-256 hashes of all 52 lines across the whole runbook rather than section 5 as bounded by the card, causing a false regression when `main` appended an out-of-scope line to section 7 ([merge-finding.md](merge-finding.md#L3-L5), [red-record.md](red-record.md#L124)).
- **Upstream positional brittleness:** The first narrowed test asserted an absolute line index (`FIRST_BULLET_OF_SECTION_5_INDEX = 27`), triggering false failure alarms on out-of-scope additions/deletions in sections 1–4 ([review.md](review.md#L242-L252), R15/R18) and requiring a second test repair cycle ([red-record.md](red-record.md#L143)).
- **Seat protocol slips:** Test author and developer seats initially modified files through shell strings and heredocs instead of edit tools ([writing-seat-prompts.md](writing-seat-prompts.md#L14), [green-record.md](green-record.md#L97-L105)).
- **Kickoff Decider run 1 cut-off:** Voters timed out without recorded ballots or valid seat outcome rows, requiring a rerun and manual corrections ([d313-run1-note.md](d313-run1-note.md#L3-L12)).

---

## 2. Process Improvement

- **Improvement:** Require the architect's design and the test author's red contract to bound document assertions strictly to the target section defined in the acceptance criteria, prohibiting whole-file content hashes and absolute line-index assertions on shared files.
- **Outcome it should improve:** Eliminates false regression failures on feature branches when concurrent, unrelated changes land in shared documentation or configuration files.
- **How observed afterwards:** When `main` merges into a feature branch containing changes to lines outside the card's target section, the card's guard tests continue to pass without requiring post-green guard narrowing or post-signoff test adjustments.

---

## 3. Follow-ups

- Incorporate `check-rerank-note.py` directly into `kickoff_check.py` once cleared by Dispatch: a new card
- Test `--repo <subfolder>` invocations and verify root-relative path formatting when run from subdirectories: a new card
- Verify that non-markdown files and subdirectories under `docs/retros/` and `.mob/records/rerank/` are ignored: a new card
- Provoke untestable git error exit branches (rev-parse and merge-base nonzero exits): none: not reachable without unportable fake executables
- Specify a deterministic tie-breaker when multiple older notes exist: none: criteria require identifying an older note without ordering guarantee
- Optimize git subprocess execution to lower the forty-second runtime on large repositories: none: current run time is acceptable for facilitator kickoff

---

## 4. Task Force Role Recommendation

**Keep.**

**Reason:** The product manager provides essential, independent acceptance verification against consumer value before the gate runs. On card 467, this seat verified that all criteria failed on partial work, confirmed that narrowing the runbook guard to section 5 preserved Criterion 3's intent without weakening requirements, and ensured sign-off integrity held across boundary additions and position fixes.
