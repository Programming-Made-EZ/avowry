SIGN-OFF

<!-- Card 463 acceptance sign-off: agy gemini-3.8-flash-medium, ctx-463pm, read-only on the bundle in pm-bundle-manifest.md; saved 2026-11-28T09:12:14Z from date -u; 439 s from the facilitator's clock; agy's file links removed. From the bundle: the criteria, code, tests and reviews. From the facilitator's records, not checked by the seat: the 18 OK run, the real folder's exit 0, and that the gate follows. -->

### Criterion-to-Test Mapping

| Criterion | Tests | Evidence (Reverts Caught) |
|---|---|---|
| **1. Each follow-up line is a `#id` or a reasoned `none`; an empty section, a bare `none`, and a line with neither are each refused naming the line.** | - `test_section_with_no_follow_up_lines_exits_1_naming_the_file_and_heading_line`<br>- `test_line_with_neither_an_id_nor_a_none_exits_1_naming_the_file_and_line`<br>- `test_bare_none_exits_1_naming_the_file_and_line`<br>- `test_none_with_a_reason_of_fewer_than_three_words_exits_1_naming_the_line`<br>- `test_retro_with_no_follow_ups_section_exits_1_naming_the_file`<br>- `test_section_where_every_line_is_an_id_or_a_reasoned_none_exits_0`<br>- `test_bare_hash_without_digits_is_not_a_card_id_and_exits_1`<br>- `test_bare_digits_without_a_hash_are_not_a_card_id_and_exit_1`<br>- `test_none_with_a_reason_of_exactly_three_words_exits_0` | Revert table & boundary tests catch partial work:<br>- **S1, S3**: Section heading match & bullet filtering.<br>- **I1, I2, I3**: Missing `#id` rule, bare `#` without digits, and bare digits without `#`.<br>- **N1, N2, N3, N4, N5**: Missing reasoned-none rule, word-count lower bounds (1 or 2 words), and upper bounds (4 or 5 words).<br>- **B1, B3**: Bare `none` passing or reporting wrong line.<br>- **E1, E2, E3**: Empty section passing or reporting wrong line, and missing section passing.<br>- **X1, X2, X4**: Non-zero exit codes (exit 2 or exit 0 on failure) and failure to name the line. |
| **2. With no argument, only retros dated 2026-11-27 or later are checked, and the real folder passes.** | - `test_with_no_argument_only_retros_dated_2026_11_27_or_later_are_checked`<br>- `test_with_no_argument_a_failing_new_retro_exits_1_naming_that_file_and_line`<br>- `test_real_retros_folder_passes_with_no_argument`<br>- `test_date_line_wins_over_a_disagreeing_file_name_when_it_is_new`<br>- `test_date_line_wins_over_a_disagreeing_file_name_when_it_is_old`<br>- `test_retro_with_only_a_date_line_is_checked`<br>- `test_retro_with_only_a_dated_file_name_is_checked`<br>- `test_two_failing_files_with_three_findings_are_all_reported` | Revert table & boundary tests catch partial work:<br>- **D1, D2, D3**: Cutoff moved to 2026-11-28, moved to 2026-11-26, or `>=` changed to `>`.<br>- **D4, D5, D6**: Precedence failure (file name winning over `Date:` line, ignoring `Date:` line, or removing file-name fallback).<br>- **D7, A1, A2, A3**: Undated retro checking, empty scan, date ignored in scan, `--root` ignored.<br>- **A5, X5**: Scanning stopping after first failing file, or reporting only first finding in a file.<br>- **S2**: Section never terminating (caught by `test_real_retros_folder_passes_with_no_argument`). |
| **3. `checklists/done-retro.md` carries the line, with the checker as `Evidence:`.** | - `test_done_retro_checklist_holds_the_follow_up_line_with_the_script_as_evidence_not_gate` | Revert table catches partial work:<br>- **C1**: Checklist line removed.<br>- **C2**: `Evidence:` changed to `Gate:`.<br>- **C3**: Script path dropped.<br>- **C4**: `#id` wording dropped.<br>- **C5**: `none: <reason>` wording dropped.<br>- **C6**: `Gate:` added alongside `Evidence:`.<br>- **C7**: `Evidence:` label removed while script kept. |

---

### Named Limits Accepted (Deferred to Follow-up Cards)

1. **Card ID pattern matching anywhere on a line (Finding 4):**
   `scripts/check-retro-followups.py` matches any `#\d+` substring anywhere in a bullet, allowing lines like `- both #5 and none` or prose mentions such as `(#447 lists them)` to pass without verifying that the item was filed as a card or that the ID appears at the end/after a colon.
2. **Missing retro folder or non-card retro filenames without a `Date:` line (Finding 5):**
   The filename date fallback only matches `card-\d+-<date>.md`. Non-card retros (e.g., `process-YYYY-MM-DD.md`) lacking a `Date:` line, or `--root` targeting a directory with no `docs/retros/` folder, exit 0 silently.
3. **Traceback on nonexistent or unreadable files (Finding 6):**
   Passing an invalid path or non-UTF-8 file directly on the command line raises an unhandled Python exception and exits 1 rather than emitting the standard `<file>:<line>: <reason>` format to stderr.
4. **Continuation lines and fenced code blocks in sections (Finding 7):**
   Multi-line bullets where the `#id` is wrapped onto the next line fail because only bullet-prefixed lines are inspected. Bullets inside fenced code blocks within the follow-up section are parsed as follow-up items.
5. **Section termination fixture isolation (Revert S2):**
   Revert S2 (section not terminating at the next heading) is currently pinned only through `test_real_retros_folder_passes_with_no_argument` via `card-462`'s following section, rather than a dedicated synthetic fixture containing invalid bullets under the next heading.
6. **Minor design conventions (Review notes):**
   Case-insensitivity of `none:`, refusal to break on level-3 headings (`###`), missing-section finding defaulting to line 1, and findings directed to stderr rather than stdout are accepted as specified.

---

### What Could Not Be Checked

1. **Facilitator's facts outside read-only context:**
   - The execution run of the 18 tests passing OK on branch `card-463`.
   - The real `docs/retros/` folder exiting 0 when executed against the real repository root.
   - The post-sign-off merge gate under the heavy lock (`dotnet test Avowry.sln`, full Python suite).
2. **Environment & external dependencies:**
   - The standalone card file `463-*.md` in the current folder (criteria evaluated from [slice.md](slice.md), [review.md](review.md), [red-record.md](red-record.md), and the test suite).
   - Independent verification of `loop_checklists.py` against [done-retro.md](done-retro.md).
   - Whether the card IDs referenced in retros (`#514`, `#515`, etc.) exist on the actual project board (no network/board access).
   - Whether future human or agent facilitators will adhere to the checklist requirement in practice.

## The card file (facilitator, 2026-11-28T09:14:17Z from date -u; coach WARN AC-092)

The card file was in the bundle folder: a listing of the folder after the seat ran shows 463-every-retro-written-from-now-on-list... (the full long name is in pm-bundle-manifest.md, with its git blob). The seat reported it could not check it, most likely because the prompt named it by the pattern 463-*.md and the real name is 120 characters long; it judged the criteria from slice.md, whose first paragraph restates the card's three criteria, and from review.md and red-record.md. Next time a bundle prompt names every file exactly.
