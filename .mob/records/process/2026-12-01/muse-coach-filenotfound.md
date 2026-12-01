# Muse coach FileNotFoundError (AC-349)

- **When:** coach fallback launches at 2026-11-30T23:19:48Z, 2026-12-01T00:39:26Z, and 2026-12-01T01:53:22Z.
- **Symptom:** seat-use launch rows for muse, then immediately a Codex launch row whose reason is `muse could not start (FileNotFoundError)`. No muse outcome row. No coach process left running after the Codex audit.
- **Reproduction (sanitized):** `subprocess.Popen(["muse", ...])` raises `FileNotFoundError [WinError 2]`. `shutil.which("muse")` and `%LOCALAPPDATA%\Programs\muse\muse.cmd` both resolve the Windows wrapper. `muse_write.py` already uses that `.cmd` path; `coach_fallback.launch_argv` used the bare name `muse`.
- **Cause:** Windows `CreateProcess` does not search `PATHEXT` for `.cmd` when the argument is a bare name. The Muse CLI is `muse.cmd`, not `muse.exe`.
- **Fix (TDD, tests.test_coach_fallback):** `resolve_muse_executable()` prefers `MUSE_CMD`, then `%LOCALAPPDATA%\Programs\muse\muse.cmd`, then `shutil.which("muse")`. `run_fallback` writes an outcome row for start failure, timeout, unusable reply, and success. `main` applies the fallback reply before flushing inbox-pending.
- **Backfill:** honest outcome rows for the three muse start failures and the three Codex fallback runs that actually audited.
- **Report:** this file, inbox AC-349, seat-use outcome rows. Next wake is the live retest.
