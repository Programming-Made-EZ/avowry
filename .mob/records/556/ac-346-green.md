# Card 556 AC-346 GREEN: wake brief reads HEAD and origin/main separately

Watched 2026-12-01T00:18Z UTC on parent 95a6a17 (RED, origin/main, push rc 0 after line 387's verdict).

```
python -m unittest tests.test_coach_fallback.CoachFallbackTests.test_brief_does_not_claim_origin_equals_head_from_head_alone tests.test_coach_fallback.CoachFallbackTests.test_brief_names_head_and_origin_separately_when_they_differ tests.test_coach_fallback.CoachFallbackTests.test_brief_may_say_equal_only_when_both_refs_match tests.test_coach_fallback.CoachFallbackTests.test_build_fallback_brief_names_unaudited_cycles -v
```

4 tests OK, 0.061 s. `build_fallback_brief` takes `origin_sha`. `ref_clause` reports HEAD and origin/main separately when they differ, and `HEAD = origin/main =` only when both match. `main()` calls `read_git_refs` (`git rev-parse HEAD` and `git rev-parse origin/main`).

The three RED tests were not weakened or deleted.

Next: cycle line, wake, then push. No other loop until that verdict.
