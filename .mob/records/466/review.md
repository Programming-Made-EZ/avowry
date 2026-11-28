CHANGES

# Card 466 QA revert table (claude opus, claude-opus-5-5, ctx-466q, fresh; non-author)

Reviewed commit: d045107 (the green fix) on branch card-466, worktree ~/projects/wt-466, before the refactor (D308). Times are from `date -u` on 2026-11-28. This seat was launched on the probe of 11:26:39Z, after the coach's re-check verdict.

Read: the card (board/466-*.md), slice.md, architect.md, red-record.md, green-record.md, scripts/check-retro-pick.py, tests/test_retro_pick_466.py, checklists/done-retro.md, scripts/check-retro-followups.py, and `git diff main...card-466`.

Method: everything was copied to a scratch folder (scripts/, checklists/, docs/, tests/__init__.py and tests/test_retro_pick_466.py under ~/AppData/Local/Temp/qa466/root). Each mutation was written into the scratch copy of the script (or the checklist for M51 to M53), `python -m unittest tests.test_retro_pick_466` was run from the scratch root, and the original was put back before the next mutation. The worktree was never changed: `git -C ~/projects/wt-466 status --short` was empty at the start and at 11:35:11Z.

## Baseline

- 11:28:51Z to 11:28:53Z: scratch copy, 13 tests OK; `python scripts/check-retro-pick.py` exit 0.
- 11:28:53Z: in the worktree, `python scripts/check-retro-pick.py` exit 0.

## Revert table (run 11:29:41Z to 11:31:42Z)

| id | mutation | result | time |
|---|---|---|---|
| M01 | section heading: title "Process improvement picks" | failed: 10 tests (every section test and the real-folder test) | 11:29:41Z to 11:29:44Z |
| M02 | section heading: case-sensitive (IGNORECASE dropped) | passed all | 11:29:44Z to 11:29:47Z |
| M03 | section heading: no `\s*$` end anchor (prefix match) | passed all | 11:29:47Z to 11:29:49Z |
| M04 | section end: only a level-1 heading ends the section | passed all | 11:29:49Z to 11:29:51Z |
| M05 | section end: never ends (reads to end of file) | passed all | 11:29:51Z to 11:29:54Z |
| M06 | adopted-as rule removed (only the fallbacks) | passed all | 11:29:54Z to 11:29:56Z |
| M07 | adopted-as rule: the optional "Decider " dropped | passed all | 11:29:56Z to 11:29:58Z |
| M08 | fallbacks removed (only adopted-as) | passed all | 11:29:58Z to 11:30:01Z |
| M09 | fallback: bare D<digits> (ANY_D) removed | passed all | 11:30:01Z to 11:30:03Z |
| M10 | fallback: "Decider D<digits>" (DECIDER_WORD) removed | passed all | 11:30:03Z to 11:30:06Z |
| M11 | fallback order: the first D<digits> wins over adopted-as | failed: test_adopting_decider_is_the_one_after_adopted_as_not_an_earlier_mention | 11:30:06Z to 11:30:08Z |
| M12 | tally searched from the section start, not after the Decider | passed all | 11:30:08Z to 11:30:10Z |
| M13 | tally pattern also needs "counted" | failed: test_pick_with_tally_where_n_is_more_than_m_exits_1 (only through the message text) | 11:30:10Z to 11:30:12Z |
| M14 | tally "of" changed to "out of" | failed: 5 tests (the passing picks, the 4-of-3 test, the real folder) | 11:30:12Z to 11:30:15Z |
| M15 | missing-tally check removed | failed: test_pick_with_a_d_number_and_no_tally_exits_1_naming_the_missing_tally | 11:30:15Z to 11:30:17Z |
| M16 | n<=m: `>` changed to `>=` | failed: 4 tests (3 of 3 refused; real folder) | 11:30:17Z to 11:30:19Z |
| M17 | n<=m check removed | failed: test_pick_with_tally_where_n_is_more_than_m_exits_1 | 11:30:19Z to 11:30:21Z |
| M18 | n<=m compared as text, not as numbers | passed all | 11:30:21Z to 11:30:24Z |
| M19 | reasoned none: 2 words enough | passed all | 11:30:24Z to 11:30:26Z |
| M20 | reasoned none: 5 words needed | passed all | 11:30:26Z to 11:30:28Z |
| M21 | reasoned none: any "none:" passes | passed all | 11:30:28Z to 11:30:30Z |
| M22 | bare none: ANY_NONE branch removed (falls to the missing-Decider line) | failed: test_bare_none_exits_1_saying_the_reason_needs_3_words | 11:30:30Z to 11:30:33Z |
| M23 | bare none accepted (no finding) | failed: test_bare_none_exits_1_saying_the_reason_needs_3_words | 11:30:33Z to 11:30:35Z |
| M24 | bare none reported on the heading line | failed: test_bare_none_exits_1_saying_the_reason_needs_3_words | 11:30:35Z to 11:30:37Z |
| M25 | INDEX lookup: plain substring (`decider in index_text`) | passed all | 11:30:37Z to 11:30:39Z |
| M26 | INDEX lookup: the `[\]/]` terminator dropped | passed all | 11:30:39Z to 11:30:42Z |
| M27 | INDEX lookup: wrong file (INDEX2.md) | failed: 3 tests (the passing picks and the real folder) | 11:30:42Z to 11:30:44Z |
| M28 | INDEX lookup: a missing INDEX.md accepts any Decider | passed all | 11:30:44Z to 11:30:46Z |
| M29 | INDEX lookup removed | failed: test_decider_missing_from_the_index_exits_1_naming_d999 | 11:30:46Z to 11:30:48Z |
| M30 | cutoff moved to 2026-11-28 | failed: 7 tests (including test_a_retro_dated_on_the_cutoff_is_checked) | 11:30:48Z to 11:30:50Z |
| M31 | cutoff moved to 2026-11-26 | failed: test_retro_dated_before_the_cutoff_is_not_checked | 11:30:50Z to 11:30:53Z |
| M32 | cutoff removed (every retro checked) | failed: test_retro_dated_before_the_cutoff_is_not_checked, test_the_real_retros_folder_exits_0_with_no_argument | 11:30:53Z to 11:30:55Z |
| M33 | date source: file name only (Date: line ignored) | passed all | 11:30:55Z to 11:30:57Z |
| M34 | date source: Date: line only (file name ignored) | passed all | 11:30:57Z to 11:30:59Z |
| M35 | retro path arguments ignored (always the dated folder) | passed all | 11:30:59Z to 11:31:02Z |
| M36 | exit code 2 on failure | failed: 7 tests (every exit-1 test) | 11:31:02Z to 11:31:04Z |
| M37 | exit code always 0 | failed: 7 tests (every exit-1 test) | 11:31:04Z to 11:31:06Z |
| M38 | findings printed to stdout, not stderr | failed: 7 tests | 11:31:06Z to 11:31:09Z |
| M39 | `--root` default is the scripts folder (parents[0]) | passed all | 11:31:09Z to 11:31:11Z |
| M40 | text: missing-section line | failed: test_retro_with_no_pick_section_exits_1_naming_the_missing_section | 11:31:11Z to 11:31:13Z |
| M41 | text: missing-Decider line | failed: test_pick_with_no_d_number_exits_1_naming_the_missing_decider | 11:31:13Z to 11:31:15Z |
| M42 | text: short-none line | failed: test_bare_none_exits_1_saying_the_reason_needs_3_words | 11:31:15Z to 11:31:18Z |
| M43 | text: missing-tally line | failed: test_pick_with_a_d_number_and_no_tally_exits_1_naming_the_missing_tally | 11:31:18Z to 11:31:20Z |
| M44 | text: n-more-than-m line | failed: test_pick_with_tally_where_n_is_more_than_m_exits_1 | 11:31:20Z to 11:31:22Z |
| M45 | text: not-in-INDEX line | failed: test_decider_missing_from_the_index_exits_1_naming_d999 | 11:31:22Z to 11:31:24Z |
| M46 | line number: missing section on line 0 | failed: test_retro_with_no_pick_section_exits_1_naming_the_missing_section | 11:31:24Z to 11:31:27Z |
| M47 | line number: missing-Decider on the line after the heading | failed: test_pick_with_no_d_number_exits_1_naming_the_missing_decider | 11:31:27Z to 11:31:29Z |
| M48 | line number: tally and INDEX findings on the heading line | failed: 3 tests (no tally, 4 of 3, D999) | 11:31:29Z to 11:31:31Z |
| M49 | line number: tally and INDEX findings on the first non-blank body line | passed all | 11:31:31Z to 11:31:33Z |
| M50 | import-by-path reuse replaced by local copies of the reused rules | passed all | 11:31:33Z to 11:31:36Z |
| M51 | checklist line 12 reverted to main (script not named) | failed: test_done_retro_checklist_names_the_script_as_evidence_on_the_decider_pick_line | 11:31:36Z to 11:31:38Z |
| M52 | checklist: template evidence "the tally in the retro" dropped | passed all | 11:31:38Z to 11:31:40Z |
| M53 | checklist: script named in the Gate text, before "Evidence:" | failed: test_done_retro_checklist_names_the_script_as_evidence_on_the_decider_pick_line | 11:31:40Z to 11:31:42Z |

53 rows; 24 passed all (M02 to M10, M12, M18 to M21, M25, M26, M28, M33 to M35, M39, M49, M50, M52).

## Verdict on each "passed all" row

| id | boundary test needed? | why |
|---|---|---|
| M02, M03 | no | heading case and suffix are not in a criterion; MINOR at most |
| M04, M05 | yes, B1 | criterion 1: "the same section with no D<digits> exits 1"; today a later section's D number and tally make a section with none pass |
| M06, M07 | yes, B2 | criterion 2 names the adopting Decider; the existing test meant to guard adopted-as passes through the DECIDER_WORD fallback, because its background mention is a bare D999 |
| M08, M10 | yes, B3 | criterion 1's own Given is "Decider D296 (3 of 3 counted Yes)", with no "adopted as"; no test uses that wording |
| M09 | no | a bare D number with no "Decider" or "adopted as" is the architect's fallback, not a criterion; MINOR |
| M12 | no | where the tally sits relative to the Decider is design, not a criterion; MINOR |
| M18 | yes, B4 | "n at most m" is in scope (card's Not-in-this-card line); text comparison refuses "9 of 10" |
| M19, M21 | yes, B5 | criterion 2: a reason "of at least 3 words"; a 2-word reason passes under the mutation |
| M20 | yes, B6 | same rule at the 3-word edge; the only reasoned-none fixture has 8 words |
| M25, M26 | yes, B7 | criterion 2: the number is looked up in INDEX.md; D29 is accepted because D296 is listed |
| M28 | no | an absent INDEX.md is not a criterion (today it refuses every Decider, the safe side); MINOR |
| M33, M34 | no | the date source is check-retro-followups.py's retro_date, guarded by its four date-source boundary tests in tests.test_retro_followups_463, as long as the import stays (see M50) |
| M35 | yes, B8 | criterion 1's When is `python scripts/check-retro-pick.py <retro>`; no test passes a retro path, so ignoring arguments passes |
| M39 | yes, B9 | criterion 3 "the real folder exits 0" passes vacuously when the default root finds no retros |
| M49 | no | the line of a multi-line pick is not in a criterion; MINOR |
| M50 | no | the slice's reuse-by-import is a design constraint, not behaviour; MINOR (a guard for the refactor) |
| M52 | no | not a card criterion; loop_checklists.py (outside the repository) catches it; MINOR |

## Boundary tests asked for (to the test author, before the refactor)

All nine were tried in a scratch test file in the scratch folder (not in the worktree): each passes on d045107 and fails on the mutations named (run 11:32:41Z to 11:34:57Z; M09, M12, M28, M33, M34, M49, M50, M52 and M02, M03 still passed all, as expected).

- B1 (criterion 1; kills M04, M05): Given a retro dated 2026-11-27 whose "## Process improvement pick" section says only "Run the slice first." and whose next section "## Named limits and follow-ups" has the line "- Decider D296 (3 of 3 counted Yes) is cited here.", When the checker runs over its root, Then it exits 1 with "<file>:<heading line>: missing Decider D<digits> or reasoned 'none: <reason>'".
- B2 (criterion 2; kills M06, M07): Given a pick "Follows Decider D999 in spirit. Adopted as Decider D296 (3 of 3 counted Yes).", When the checker runs, Then it exits 0 (the adopting Decider is D296, not the earlier "Decider D999").
- B3 (criterion 1; kills M08, M10): Given a pick "Expected outcome (D301). Decider D296 (3 of 3 counted Yes)." (the criterion's own wording, no "adopted as", an earlier background D301 not in the index), When the checker runs, Then it exits 0.
- B4 (criterion 1, n at most m; kills M18): Given a pick "Adopted as Decider D296 (9 of 10 counted Yes).", When the checker runs, Then it exits 0.
- B5 (criterion 2; kills M19, M21): Given a pick "none: too short" (a 2-word reason), When the checker runs, Then it exits 1 with "<file>:<that line>: 'none' requires a reason of at least 3 words".
- B6 (criterion 2; kills M20): Given a pick "none: no process change." (exactly 3 words), When the checker runs, Then it exits 0.
- B7 (criterion 2; kills M25, M26): Given the fixture INDEX.md listing D296 and D304 only and a pick "Adopted as Decider D29 (3 of 3 counted Yes).", When the checker runs, Then it exits 1 with "<file>:<that line>: Decider D29 not found in docs/decisions/INDEX.md".
- B8 (criterion 1; kills M35): Given a retro named card-9000-2026-11-26.md, dated 2026-11-26, with no pick section, When the checker runs with that file as its argument (`--root <tmp> <file>`), Then it exits 1 with "<file>:1: missing '## Process improvement pick' section" (a named file is checked whatever its date).
- B9 (criterion 3; kills M39): Given a temporary root holding copies of scripts/check-retro-pick.py and scripts/check-retro-followups.py, the fixture docs/decisions/INDEX.md, and docs/retros/card-9001-2026-11-27.md with no pick section, When the copied script runs with no argument and no `--root`, Then it exits 1 naming card-9001-2026-11-27.md:1 (the default root is the script's repository, so the real-folder test is not vacuous).

## Other checks

- The real docs/retros folder exits 0: `python scripts/check-retro-pick.py` in ~/projects/wt-466 at 11:28:53Z and 11:35:04Z, exit 0; it checks 3 retros (card-201-2026-11-27.md, card-462-2026-11-28.md, card-463-2026-11-28.md).
- The card 462 and 463 retro edits changed only the pick lines: `git diff -U0 main...card-466 -- docs/retros` shows one hunk each, `@@ -45 +45 @@`, line 45 under "## Process improvement pick"; the only change is the added tally "(6 of 6 counted Yes)" after D304 and "(5 of 5 counted Yes)" after D308, which match each retro's own Decider tally section (D304: 6 Yes; D308: 5 Yes).
- The older checker is unchanged: `git diff --numstat main...card-466 -- scripts/check-retro-followups.py` is empty.
- Worktree left as found: `git -C ~/projects/wt-466 status --short` empty at 11:35:11Z.

## MINOR findings (for follow-up cards, not blocking)

1. M50: nothing guards the reuse-by-import; a refactor that inlines copies of CUTOFF_DATE, retro_date or REASONED_NONE would pass every test and leave the 463 date-source tests guarding only the older checker. A guard test could assert the script has no "2026-11-27" literal and loads check-retro-followups.py.
2. M52: no test holds the green fix's "the tally in the retro" on checklist line 12; only loop_checklists.py (outside the repository) does. The checklist guard test could also assert that text.
3. M09: a pick naming a bare D number ("Picked D296 (3 of 3 counted Yes).") passes through the ANY_D fallback, with no test; decide whether that is wanted.
4. M12 and M13: the tally must follow the Decider, and any "<n> of <m>" counts (also "3 of 3 steps"); "counted" is not required. Neither has a test; the second is the card's own rule.
5. M28: with no docs/decisions/INDEX.md the script reports every Decider as "not found"; a clearer line ("docs/decisions/INDEX.md missing") would help.
6. M49: for a pick spread over several lines, the reported line is the one holding the Decider; no test covers a Decider on a second body line.
7. M02, M03: the heading is case-insensitive and anchored; neither is tested (not in a criterion).
8. Architect.md's section 6 line dropped the template's evidence; the green fix put it back by facilitator decision. The design note could record that change so the refactor does not "restore" the design's line.

Next: the boundary tests B1 to B9 by the test author, started by the facilitator (D308).
