SIGN-OFF

<!-- Card 548 product-manager sign-off: qwen qwen3.6-35b-a3b, ctx-548pm, reply-only, 203.8 s; picked by the D322 picker on the 21:05:04Z probe (PICK qwen, no --write, --exclude grok,muse); the reply as printed (prompt .mob/records/548/prompt-548-pm.md) -->
<!-- qwen qwen3.6-35b-a3b, ctx-548pm -->

| Criterion | Test | Evidence |
|---|---|---|
| [O] Account-wide limit fallback to LRU non-Claude | `test_five_hour_limit_skips_sonnet`, `test_weekly_limit_skips_sonnet`, `test_lru_pick_excludes_and_orders`, `test_coach_launch_row_written`, `test_apply_fallback_outputs_writes_latest_md_with_service_and_model`, `test_blocked_session_without_limit_text_falls_back`, `test_extract_prefers_newer_audited_line_over_later_older_fence`, `test_apply_does_not_rewind_last_audited_line`, `test_build_fallback_brief_names_unaudited_cycles` | 19/19 `tests.test_coach_fallback` passed at 96834b6. Live audit confirms `latest.md` names OpenAI Codex / gpt-5.6-sol (13:04 PT). `apply` refuses rewind. |
| [B] Model-specific limit tries smaller Claude first | `test_model_specific_limit_tries_sonnet_first`, `test_blocked_session_without_limit_text_falls_back` | Tests pass. Live `wake-coach.ps1` evidence shows blocked copies stopped by ID (6b0c0af9, a8c7db0d, 56b9cffb, 023b138f, 239118e7). |
| [E] Hang/no candidate exits with reason, never blocks | `test_hung_process_stopped_at_timeout`, `test_no_candidate_ends_with_reason`, `test_inbox_pending_flushed` | Tests pass. Hard timeout enforced. Exit code 3 with reason. Inbox-pending.md flushed by unsandboxed wrapper. |

### Limits Accepted
- AC-334, AC-335, AC-339, AC-340 remain open as process findings (D329 launch-row-first on card 556; D335 four-seat on 92ed841/d404789; ancestor-order of task-force.md vs first work commit). These do not impact the three product acceptance criteria.
- QA note: a structurally invalid `findings.json` is preserved and bypassed via `findings-pending.json`. This architectural workaround is accepted as documented.

### What I Could Not Check
- Live environment state verification (no tools, read-only context).
- Independent execution of the 22 tests or inspection of actual file diffs on disk.
- Real home paths or account names (constrained by prompt rules; verified only via ~ / %USERPROFILE% abstractions).
- Direct validation of the `findings.json` / `findings-pending.json` bypass mechanics outside the provided test suite and QA sign-off.
