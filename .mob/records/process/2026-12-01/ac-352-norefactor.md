# Card 548 AC-352 no extra refactor

4786ca3 is the green for `scripts/check-red-before-green.py`. No extra refactor of `check`, `is_test` or `is_production`: they are the minimum that makes the three AC-352 tests pass.

Live at the GREEN wake (line 396, 2026-12-01T02:32:01Z): Muse started then failed in 5.4s (`exited 1 without a coach verdict` — 429, not treated as an audit). Codex then ran, outcome success 109.8s. Verdict `COACH VERDICT WARN fac-1750-ac352-green open-FAILs=none`. AC-352 resolved. Open WARN AC-353 (status-files).

The three RED tests were not weakened.
