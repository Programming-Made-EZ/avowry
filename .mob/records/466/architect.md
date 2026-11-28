# Design: scripts/check-retro-pick.py (Card #466)

<!-- Architect note (agy gemini-3.8-flash-medium, ctx-466a, read-only on the bundle in architect-bundle-manifest.md); saved 2026-11-28T10:47:08Z from date -u; 150 s; agy's file links removed. Next: the red, started by the facilitator seating the test author (D308). -->

### 1. Section Finding and Reader Reuse
- **Finding the Section:** The checker scans line-by-line for `re.compile(r"^##\s+Process improvement pick\s*$", re.IGNORECASE)`. The section text spans from the line after this heading until the next heading matching `SECTION_END` (`^#{1,2}\s+`) or end-of-file.
- **Reusing `check-retro-followups.py`:** Reuse by **import by file path** using `importlib.util.spec_from_file_location("check_retro_followups", Path(__file__).resolve().parent / "check-retro-followups.py")`.
- **Reused Symbols:** `CUTOFF_DATE` ("2026-11-27"), `retro_date(path, text)`, `SECTION_END`, and `default_retros(root)`.
- **Reason:** `check-retro-followups.py` contains a hyphen in its filename, preventing standard `import`. Importing by file path leaves `check-retro-followups.py` completely untouched with zero edits, strictly adhering to the slice constraint that no behaviour change or regression occurs to the older checker or its existing callers.

### 2. Adopting Decider and Counted Tally
- **Adopting Decider Selection:** When multiple D numbers are mentioned (e.g. D301 and D304 in card 462; D301, D305, D307, D308 in card 463), the adopting Decider is identified by matching `re.search(r"\badopted\s+as\s+(?:Decider\s+)?(D\d+)", text, re.IGNORECASE)`. If `adopted as` is absent (such as minimal fixtures), fallback to `re.search(r"\bDecider\s+(D\d+)", text, re.IGNORECASE)` or the first `\b(D\d+)\b`.
  - In card 462, this resolves to **D304** (ignoring D301).
  - In card 463, this resolves to **D308** (ignoring D301, D305, D307).
- **Counted Tally:** Matched near the adopting Decider (on the same line or within following parentheses) by `re.search(r"\(?\b(\d+)\s+of\s+(\d+)\b", remainder)`. It is valid if and only if `int(n) <= int(m)`.
- **One-Line Retro Corrections:**
  - `docs/retros/card-462-2026-11-28.md` (line 45): replace `Adopted as Decider D304.` with `Adopted as Decider D304 (6 of 6 counted Yes).`
  - `docs/retros/card-463-2026-11-28.md` (line 45): replace `Two parts, adopted as Decider D308:` with `Two parts, adopted as Decider D308 (5 of 5 counted Yes):`

### 3. Reasoned None vs Bare None
- **Reasoned None:** Matched using `re.compile(r"\bnone:\s+(\S+\s+){2,}\S+", re.IGNORECASE)` (`none:` followed by at least 3 non-whitespace words). Exits `0`.
- **Bare None:** Any presence of `\bnone\b` failing the reasoned pattern (e.g. `none`, `none:`, `none: too short`). Exits `1` with message `'none' requires a reason of at least 3 words`.

### 4. INDEX.md Decider Lookup
- **Lookup Pattern:** Look up the resolved adopting Decider number in `docs/decisions/INDEX.md` using `re.search(rf"\[{re.escape(d_number)}[\]/]", index_text)` (matching `[D###]` links in the index).
- **Missing Error:** If absent from `INDEX.md`, exit `1` with:
  `<file>:<line>: Decider <D###> not found in docs/decisions/INDEX.md`

### 5. Exit Codes and Error Line Format
- **Exit Codes:** `0` if every checked retro passes; `1` if any check fails.
- **Error Format:** Printed to `stderr` as `<file>:<line>: <reason>`.
- **Exact Reasons:**
  - Missing section: `<file>:1: missing '## Process improvement pick' section`
  - Missing Decider / none: `<file>:<heading_line>: missing Decider D<digits> or reasoned 'none: <reason>'`
  - Missing / bad tally: `<file>:<line>: missing '<n> of <m>' tally for <D###>` (or `tally '<n> of <m>' must have n at most m`)
  - Short none: `<file>:<line>: 'none' requires a reason of at least 3 words`
  - Missing from index: `<file>:<line>: Decider <D###> not found in docs/decisions/INDEX.md`

### 6. Checklist Change in `checklists/done-retro.md`
Exact replacement for line 12:
```markdown
- One Decider pick, with its tally pasted (or `none: <reason>`). Gate: `mob_process.py pushed-retros` (a tally is required only when the retro cites the Decider). Evidence: `scripts/check-retro-pick.py`. Card: #23
```

### 7. Test Fixtures (`tests/test_retro_pick_466.py`)
- **Isolated Testing:** Tests create a temporary directory (`tempfile.TemporaryDirectory`) with a fake `docs/decisions/INDEX.md` containing known entries (e.g. `| [D296] ...`), invoking the script with `--root <tmp_dir>`.
- **Temporary Retro Files:** Created with specific test cases (missing section, bare none, reasoned none, missing tally, `n > m`, valid pick with tally, D999 missing from index). No test reads the real repository tree except:
- **Real Folder Guard Check:** Exactly one test in Criterion 3 invokes `scripts/check-retro-pick.py` with no arguments, verifying that the real `docs/retros/` folder exits `0` on retros dated `2026-11-27` or later.
