# Card 464 Retro: Architect Voice

<!-- Retro voice of the architect (agy gemini-3.8-flash-medium, ctx-464ra, read-only on the bundle in retro-bundle-manifest.md); saved 2026-11-28T16:23:21Z from date -u; 95 s; agy's file links removed. -->

### 1. What held and what failed, with the record that shows it

* **What held:**
  * **Reachability and commit lookup semantics:** The local git design using `git log -n 1 --format=%H -- <path>` and `git merge-base --is-ancestor <commit> refs/remotes/origin/main` without network access held cleanly from specification to gate ([`architect.md` §1](architect.md#L5-L12)). It passed red testing ([`red-record.md` lines 7–10](red-record.md#L7-L10)), green implementation ([`green-record.md` lines 7–18](green-record.md#L7-L18)), and caught all network-attempt mutants M63–M67 in review ([`review.md` lines 76–80, 215–219](review.md#L76-L80)).
  * **Checklist integration:** The exact checklist line for `checklists/done-retro.md` ([`architect.md` §5](architect.md#L47-L53)) was validated against `loop_checklists.py` before the red seat ([`architect.md` lines 65–70](architect.md#L65-L70)), held parity with the baseline in the gate ([`gate.md` lines 44, 57](gate.md#L44-L57)), and caught all mutation variants M68–M73 ([`review.md` lines 81–86, 220–225](review.md#L81-L86)).
  * **Core failure classification:** The 5 "cannot tell" prerequisite failures and binary exit code contract (0 on success, 1 on unpushed or cannot-tell) held without regression ([`architect.md` §2, §4](architect.md#L15-L27); [`signoff.md` line 10](signoff.md#L10)).

* **What failed:**
  * **Prompt construction breach (AC-139):** The facilitator's unquoted heredoc executed backticked commands and almost broke the push hold before seating the architect ([`ac-139-repair.md` lines 3–25](ac-139-repair.md#L3-L25)).
  * **Under-specified output line contract:** [`architect.md` §4](architect.md#L38-L44) omitted the commit/dash field in the cannot-tell format and marked pushed stdout output as "optional". This required facilitator intervention before the red seat to lock down the exact format ([`slice.md` Note 1](slice.md#L22-L27)).
  * **Missing boundary for merge-base error returns:** [`architect.md` §1](architect.md#L10) noted exit 128 as an error but failed to define it as an explicit "cannot tell" reason. The green implementation introduced `"cannot compare with refs/remotes/origin/main"`, which survived the initial 18 red tests and escaped into QA review as surviving mutants M10, M11, M12, M18, and M30 ([`review.md` lines 23–25, 31, 43](review.md#L23-L25)), forcing a mid-flight amendment and boundary test B1 ([`slice.md` Amendment 1](slice.md#L30-L39); [`review.md` lines 98–103](review.md#L98-L103)).
  * **Path presentation in default mode:** The design did not mandate path relativization for default-mode scans ([`architect.md` §3](architect.md#L30-L35)), leaving absolute paths containing local account directories exposed in gate output ([`gate.md` lines 48–51, 57](gate.md#L48-L51); [`review.md` line 121](review.md#L121)).

---

### 2. One process improvement for the next similar card

* **Process improvement:** Require the architect design to include a closed return-code and output-schema specification table for every subprocess call (explicitly defining stdout/stderr streams, string delimiters, token placeholders, and error code mappings—such as git non-0/1 returns—plus relative vs. absolute path rendering) before handing off to the red seat.
* **Outcome to improve:** Eliminate mid-cycle specification patching and prevent mutation survival during QA review.
* **How observed afterwards:** In the next card's cycle, no facilitator notes are required to disambiguate output formats between design and red, and the initial QA revert table shows zero surviving mutants attributable to unhandled subprocess return codes or stream formatting.

---

### 3. Follow-ups seen by the architect

* Relativize default-mode retro paths against repository root in [`scripts/check-retro-pushed.py`](check-retro-pushed.py) so environment paths are not emitted to stderr: a new card
* Handle non-zero exit codes explicitly in [`newest_commit`](check-retro-pushed.py#L56-L63) rather than relying on stdout emptiness (M05): none: empty stdout already safely triggers cannot tell
* Parse `git remote` output as exact token matches rather than string splitting (M23): none: subsequent ref verification guarantees safety
* Retroactively edit [`architect.md`](architect.md) to match slice Note 1 and Amendment 1: none: slice records preserve historical cycle integrity

---

### 4. Should the architect stay on the task force for the next similar card?

* **Keep.**
* **Reason:** For cards establishing git plumbing contracts and ref assertions, an upfront architect seat is essential to bound repository interactions to local operations, define failure classifications and cannot-tell edge cases, and pre-verify checklist syntax against external auditing tools before red test authoring begins.
