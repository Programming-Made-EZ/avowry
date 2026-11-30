# mob-crosscli launcher fixes (product owner 01:15 PT and 21:22 PT entry)

Recorded when mob-crosscli commits land (this facilitator, cursor, 2026-11-30).

## AC-329: cursor launcher and `CURSOR_AGENT`

- `cursor_agent.resolve_agent_path`: uses `CURSOR_AGENT` only when it names an existing file; otherwise the default `cursor-agent.cmd` path.
- Tests: `tests/test_cursor_agent.py`.
- Files: `cursor_agent.py`, `cursor_reply.py`, `cursor_write.py`.

## Muse read-only sandbox git environment (21:22 PT entry, part 2)

- `muse_git_env.git_env_for_workspace`: `GIT_CONFIG_COUNT` safe.directory and `http.sslBackend=openssl` for sandboxed shells.
- Read-only Muse launches (probe, Decider): sandbox on, approval never, git env via `facilitator._launch_backend`.
- `muse_write.py` still passes `--disable-sandbox` until card 285's writing-seat tests pass (owner ruling).
- Tests: `tests/test_muse_git_env.py`.
- `core/backends.json` muse invocation: `--workspace {REPO}`, trust workspace, approval never, no `--disable-sandbox`.

mob-defaults (mob-crosscli checkout) main: **7098e32**.