You are the product manager (acceptance sign-off) of Avowry card 548 (qwen qwen3.6-35b-a3b, context ctx-548pm, fresh, read-only). You have no tools and read no files: judge only from this prompt. Never write a real home path or account name (write ~ or %USERPROFILE%).

Card: The coach wake falls back to a least-recently-used non-Claude service under a hard timeout and never blocks. HEAD on origin/main is 96834b6. Slice files: scripts/coach/coach_fallback.py, scripts/coach/launcher/wake-coach.ps1, tests/test_coach_fallback.py. Caps 1+1+1 used; later commits are evidence-producing repairs of the live fallback.

Authors of the red/green/fixes: muse facilitator (323180f RED, 6d55993 GREEN, 2f6291a d3a7a46 433be73). Non-author QA review: agy ctx-548q ACCEPT (e136093, 308.6 s, PICK agy, not muse, not the grok facilitator). You are not those authors.

Acceptance criteria (judge each on main, backed by a test that fails on partial work):

1. Scenario [O] a 5-hour/weekly account-wide limit goes straight to the LRU non-Claude coach.
Given a Claude launch whose output says "hit your 5-hour limit" (or weekly limit), probes where codex/grok/agy are ok, and launch rows where codex was used least recently.
When the wake runs.
Then it does not try claude-sonnet-5-5; it picks excluding claude, qwen and the facilitator's current service (no --write rule); launches the LRU eligible service with the read-only coach invocation under a hard timeout; writes a seat-use launch row with role "coach"; latest.md names the service and model.
Live: latest.md names OpenAI Codex / gpt-5.6-sol (13:04 PT audit, last_audited_line 369). A live Claude copy that starts already blocked, with no "limit" in launch stdout, also falls back (should_run_fallback). extract_fenced applies the real audit; apply refuses to rewind last_audited_line.
Tests: test_five_hour_limit_skips_sonnet, test_weekly_limit_skips_sonnet, test_lru_pick_excludes_and_orders, test_coach_launch_row_written, test_apply_fallback_outputs_writes_latest_md_with_service_and_model, test_blocked_session_without_limit_text_falls_back, test_extract_prefers_newer_audited_line_over_later_older_fence, test_apply_does_not_rewind_last_audited_line, test_build_fallback_brief_names_unaudited_cycles. 19 of 19 unittest tests.test_coach_fallback passed at 96834b6.

2. Scenario [B] a model-specific limit tries the smaller Claude model first.
Given an Opus launch whose output names a model-specific limit (not the 5-hour limit).
When the wake runs.
Then it tries claude-sonnet-5-5 before any other service, and stops each blocked Claude copy by its id (claude stop <id>), not by name.
Tests: test_model_specific_limit_tries_sonnet_first, test_blocked_session_without_limit_text_falls_back. Live: wake-coach.ps1 stopped blocked copies 6b0c0af9, a8c7db0d, 56b9cffb, 023b138f, 239118e7 by id.

3. Scenario [E] a hang or no candidate ends with a reason, never a block.
Given a non-Claude coach process that never returns, and separately no eligible service at all.
When the wake runs.
Then the hung process tree is stopped by its PID at the timeout; the wake exits 3 with the reason ("not a FAIL"); findings a sandboxed coach wrote to inbox-pending.md are appended to the inbox by the unsandboxed wrapper; nothing waits past the timeout.
Tests: test_hung_process_stopped_at_timeout, test_no_candidate_ends_with_reason, test_inbox_pending_flushed.

QA reviewer (agy ctx-548q) already answered ACCEPT on all three criteria, with one note: a structurally invalid findings.json is preserved and bypassed via findings-pending.json.

Facts you cannot close: coach FAILs AC-334, AC-335, AC-339, AC-340 remain open (D329 launch-row-first on card 556, D335 four-seat on 92ed841/d404789, ancestor-order of task-force.md vs first work commit). Those are process findings, not the three product criteria. Do not treat them as failing the three criteria; name them as limits if you sign off.

Reply ONLY with Markdown: first line exactly SIGN-OFF or CHANGES; then a criterion-to-test table (criterion, test, evidence); then any limits you accept; then what you could not check. Start with a comment line naming you (qwen qwen3.6-35b-a3b, ctx-548pm).

Rules: change no file; you have no tools; never write a real home path or account name.

FILE WRITING (the AC-139 rule): write and edit files only with your file-writing or edit tool. Never write or change a file through a shell string, a heredoc, sed, a python one-liner or any other shell command; if you catch yourself doing so, stop, restore the file with git checkout, redo the change with the edit tool, and say so in your record. This sign-off is read-only: write nothing.
