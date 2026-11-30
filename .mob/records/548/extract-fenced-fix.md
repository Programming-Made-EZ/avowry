# Card 548 extract_fenced + blocked-session repair (2026-11-30 12:26 PT)

The 12:18 PT fallback coach (OpenAI Codex, gpt-5.6-sol) wrote a complete audit of cycles 359-365 into `%USERPROFILE%/.mob-coach/avowry/fallback-last.txt`. The first apply of that file wrote a git-diff test fixture into `latest.md` (`+# avowry-coach latest: FAIL`, `last_audited_line` 358) because `extract_fenced` took the last heading match, and the reply echoed `tests/test_coach_fallback.py` as a unified diff whose `+## latest.md text that would have been written` headings matched after the real `## \`latest.md\`` block.

Repair (this commit):

- `extract_fenced` skips git-diff heading lines (`+##` / `-##`) and fence bodies that are themselves a unified diff, prefers markdown heading lines over inline mentions, and accepts the live aliases `## \`latest.md\``, `## \`state.json\``, `## \`inbox-pending.md\``, `## \`findings.json\` additions`, `## \`audits.jsonl\` additions`, and the dated report heading.
- `merge_finding_rows` replaces a same-id row on a coach recheck, so AC-336/337/338 resolved notes land in `findings-pending.json`.
- A live Claude copy that starts already blocked, with no `limit` in launch stdout, falls back (`should_run_fallback` + `wake-coach.ps1` live-state check). Session `6b0c0af9` was stopped by id after it was started blocked.

After re-apply: `latest.md` names OpenAI Codex / gpt-5.6-sol; `state.json` is `last_audited_line` 365 at 2026-11-30T20:18:04Z; open FAILs AC-334, AC-335, AC-339, AC-340; AC-336/337/338 resolved by the coach. Existing `findings.json` is still structurally invalid and was not rewritten.

Tests: `python -m unittest tests.test_coach_fallback` 16 passed, including `test_apply_skips_git_diff_fixture_and_reads_backtick_headings`, `test_blocked_session_without_limit_text_falls_back`, `test_codex_adapter_uses_repo_dir_not_cwd`, and `test_nonzero_rc_without_verdict_tries_next_candidate`.

## Adapter path (live 12:31 PT)

`wake-coach.ps1` `Set-Location`s to the coach folder before the fallback, so `launch_argv(..., repo_dir=".")` resolved the Codex adapter under the coach folder and python exited 2 (`can't open file`). The wrapper still printed exit=0. Repair: pass `--repo` into `launch_argv`; treat a non-verdict exit as a failed candidate; `Push-Location` the repo before the fallback python; stop a blocked Claude copy by id before fallback. `latest.md` from the 12:18 apply was left intact (apply refused the error text).
