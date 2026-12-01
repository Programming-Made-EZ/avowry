# AC-352 RED: combined tests+production commit is refused

`python -m unittest tests.test_red_before_green -v` against parent 7f2bed0 (script absent):

    Ran 3 tests
    FAILED (errors=3)

Each test ERROR in setUp:

    FileNotFoundError: scripts/check-red-before-green.py is missing

The three cases (combined tests+production refused; tests-only accepted; production-only accepted) cannot run until the guard exists. This commit is tests and this record only.
