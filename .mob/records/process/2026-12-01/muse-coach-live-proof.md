# Muse coach live proof (after AC-349 green)

- `resolve_muse_executable()` ends with `muse.cmd`: True
- bare name `muse`: False
- `Popen([resolved, "--version"])` rc=0, version text present
- `scripts/check-seat-launch.py --context ctx-fac-grok-20261130-1750` exits 1: probe older than 60 minutes (CC-013 negative on the real AC-348 row)
- `python -m unittest tests.test_coach_fallback tests.test_seat_launch_guard` OK (25 + 3)
