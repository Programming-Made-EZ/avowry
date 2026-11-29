SIGN-OFF

<!-- Card 536 acceptance sign-off: codex gpt-5.6-sol, context ctx-536pm2, read-only sandbox on the committed bundle 4f8c3ae (.mob/records/536/pm-bundle-manifest.md), 45 s; the final answer as printed, the transcript before it left out -->

| Criterion | Tests | Evidence |
|---|---|---|
| 1. One pass, same answer, under 30 seconds | `test_worktree_check_output_and_exit_code_equal_main_checks_run_live`; `test_worktree_check_finishes_in_under_30_seconds`; `test_worktree_log_calls_stay_at_a_fixed_number`; both `CallCountTests`; `EvidenceCallCountTests`; BT2; BT3 | Passes on the script. Live main comparison pins identical output/exit status; reported quiet run was 19.0 s. Call counts remain fixed as records grow. Partial-work mutations R3, R5, D3, S1 and C1 are caught; the original implementation failed the timing and count tests. |
| 2. Renamed record keeps its first commit and date | `test_renamed_record_keeps_first_commit_and_date`; `test_failing_follow_walk_for_a_renamed_record`; BT1 `test_bt1_a_record_renamed_over_a_deleted_one_keeps_the_follow_walks_first_commit` | Passes. The result is explicitly compared with `git log --diff-filter=A --follow`. BT1 catches mutation R1, which otherwise selects the deleted replacement record’s adding commit. |
| 3. Staged record and shallow history preserve today’s reporting | `test_staged_only_record_is_reported_as_unreadable_input`; `test_shallow_clone_is_reported_as_today`; `test_failing_batch_log_call_gives_exit_one_and_no_traceback` | Passes. The tests pin exit 1, exact current reporting, and no traceback. The shallow graft is treated as Git currently reports it; staged-only records retain the current `KeyError(card)` annotation. Partial fallback mutation R6 is caught. |

Accepted limits:

- M1: R2, R7 and R8—failure-only and double-add branches remain without dedicated boundary tests.
- M3: S3—the stdin command path’s non-zero-exit branch is unpinned.
- M4: fallback and annotated-tag correctness remain guarded by older tests through the shared `read_evidence_one`; that sharing is preserved.
- M5: `.mob/records/0201.json` would be accepted as card 201, although the mob writes only three-digit paths.
- M6: empty or newline-containing evidence values are omitted from the batch and remain untested by agreement.
- M7: the 30-second wall-clock test is sensitive to machine load; it once took 33.0 s under load, although quiet runs were about 19–20 s. Deterministic call-count tests separately pin the structural improvement.
- M8: the old baseline file and `BASELINE` constant are unused.
- M2 is resolved by the refactor’s timezone-aware UTC instant handling.
- The annotated-tag single-error behavior is intentionally preserved under slice Note 4; its correction belongs to card 541.

Could not check:

- I did not run tests or Git operations.
- I could not independently verify the reported 33-test run, 90 older tests, 19.0-second repository run, roughly 20-minute main run, annotated-tag evidence, branch/commit identity, or the forthcoming gate.
- The verdict is based solely on the seven supplied files and the facilitator facts provided.
