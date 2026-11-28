# Card 463 Architect Design: Retro Follow-ups Checker

<!-- Card 463 architect note: agy gemini-3.8-flash-medium, ctx-463a, read-only on the bundle in architect-bundle-manifest.md; saved 2026-11-28T07:39:36Z from date -u; 158 s from the facilitator's clock; agy's file links were removed (bundle files keep their names; links to agy's own scratch files outside the bundle are gone). From the bundle: the card, slice, checklist, retros and mob_process.py. -->

### 1. Retro Date Discovery and Argument Handling
- **Date Extraction**:
  - Primary source: In-file metadata line matching `(?m)^Date:\s*(\d{4}-\d{2}-\d{2})`.
  - Fallback source: Filename matching `(?:^|/)card-\d+-(\d{4}-\d{2}-\d{2})\.md$`.
  - **Precedence**: If both are present, the file content `Date:` line **wins** as the authoritative in-document record.
- **Invocation with No Arguments**:
  - Scans `docs/retros/*.md` (sorted by path).
  - Determines each retro's date.
  - Filters and checks **only** retros dated **`>= "2026-11-27"`** (lexicographical comparison). Older retros (e.g. `card-172-2026-11-17.md`) are ignored.
- **Invocation with Arguments**:
  - When invoked with explicit file path(s) (`python scripts/check-retro-followups.py <retro> ...`), each passed file is checked regardless of date.
- **Root Option**:
  - Supports `--root <DIR>` (defaulting to repository root `Path(__file__).resolve().parents[1]`), allowing test runners to supply isolated directory roots without touching `docs/retros/`.

---

### 2. "Named limits and follow-ups" Section Parsing
- **Heading**:
  - Matches level-2 heading: `(?mi)^##\s+Named limits and follow-ups\s*$`.
- **Section Bounds**:
  - Starts on the line following the heading.
  - Terminates at the next heading of level 1 or 2 (`(?m)^#{1,2}\s+`), or end of file.
- **Follow-up Lines**:
  - Follow-up lines are **bullet lines only**: lines matching `^\s*[-*]\s+`.
  - Blank lines, non-bullet commentary, and introductory sentences (e.g., `Every follow-up is a filed card (#id)...`) are ignored.
  - If the section contains zero bullet lines, it is treated as an empty section.

---

### 3. Syntax for `#id` and Reasoned `none:`
- **Card `#id`**:
  - A hash mark followed immediately by one or more digits: `#\d+` (e.g., `#453`, `#514`).
- **Reasoned `none:`**:
  - `none:` (case-insensitive `(?i)\bnone:\s+`) followed by a reason containing at least three whitespace-separated non-empty words/tokens: `(?i)\bnone:\s+(\S+\s+){2,}\S+`.
  - A bare `none` (e.g., `- item: none`, `- item: none:`, or fewer than three words) is rejected.
- **Line Position**:
  - May appear anywhere in the line following the bullet marker.
- **Lines Carrying Both**:
  - A line carrying both `#id` and a reasoned `none:` is **valid and accepted** (as seen in `card-462-2026-11-28.md` line 58, where a reasoned none cites another card explaining why no new card was filed).

---

### 4. Exit Codes and Error Format
- **Exit Codes**:
  - `0`: All checked retros pass.
  - `1`: One or more files, sections, or bullet lines failed checks.
- **Error Line Format**:
  - `<file>:<line_number>: <reason>` (printed to `stderr`, one line per finding).
- **Specific Error Messages**:
  - Missing section: `<file>:1: missing '## Named limits and follow-ups' section`
  - Empty section: `<file>:<heading_line>: section has no follow-up lines`
  - Missing id/none: `<file>:<line>: follow-up line must carry a card #id or reasoned 'none: <reason of at least 3 words>'`
  - Bare or short none: `<file>:<line>: 'none' requires a reason of at least 3 words`

---

### 5. Checklist Line for `checklists/done-retro.md`
Add the following line to [checklists/done-retro.md](done-retro.md) in the existing list format:
```markdown
- Every retro follow-up is a #id or none: <reason>. Evidence: `scripts/check-retro-followups.py`. Card: #463
```
*(Specifies `Evidence:` instead of `Gate:`, keeping compatibility with `loop_checklists.py`).*

---

### 6. Test Fixture Strategy (`tests/test_retro_followups_463.py`)
- **Isolation via Temporary Fixtures**:
  - Use `tempfile.TemporaryDirectory` (or `tmp_path`) for unit tests. No test modifies or creates files in the real `docs/retros/`.
- **Fixture Cases**:
  1. *Argument mode / Criterion 1*:
     - Valid retro with both `#id` and reasoned `none:` bullets (exits 0).
     - Missing section heading (exits 1, names line 1).
     - Section with intro prose but zero bullets (exits 1, names heading line).
     - Bullet line lacking `#id` and `none:` (exits 1, names line).
     - Bare `none` or reason under 3 words (exits 1, names line).
     - Bullet line containing both `#id` and reasoned `none:` (exits 0).
  2. *Folder scan / Criterion 2*:
     - Mock repository root passed via `--root <tmp_dir>` containing `docs/retros/`:
       - Retros dated `< 2026-11-27` with failing lines are ignored (exits 0).
       - Retros dated `>= 2026-11-27` with failing lines fail (exits 1).
     - Single real integration test: runs `scripts/check-retro-followups.py` with no arguments against the actual repository; verifies existing real retros (`card-201-2026-11-27.md` and `card-462-2026-11-28.md`) pass cleanly (exits 0).
  3. *Checklist verification / Criterion 3*:
     - Tests read [checklists/done-retro.md](done-retro.md) and verify the requirement line, `#id`, `none: <reason>`, and `Evidence: ` naming `scripts/check-retro-followups.py`.
The architect design for Avowry Card 463 has been settled and recorded:

- **Implementation Plan**: [implementation_plan.md]
- **Architect Walkthrough**: [walkthrough.md]

In accordance with the Card 463 task force boundaries, the architect seat is strictly read-only and makes no file modifications to the repository. The test author (red) and developer (green/refactor) seats may now proceed with test creation and implementation following this design specification.
