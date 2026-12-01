# AC-352 GREEN: check-red-before-green.py

Least change: `scripts/check-red-before-green.py` implements `check(repo, sha)` so a commit that changes both `tests/` and production (`scripts/`, `.githooks/`, or other `.py`) is refused with "tests and production". Tests-only and production-only commits are accepted. Records, docs, HANDOFF, MOB, DRIVERS and board files are not production for this guard.

`python -m unittest tests.test_red_before_green` — 3 tests OK. The RED tests were not weakened.
