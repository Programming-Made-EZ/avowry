# Card 556 AC-346 RED: wake brief must not claim HEAD equals origin/main

Watched 2026-12-01T00:12Z UTC on parent a5df0c5 (no-refactor, origin/main, push rc 0 after line 386's verdict).

```
python -m unittest tests.test_coach_fallback.CoachFallbackTests.test_brief_does_not_claim_origin_equals_head_from_head_alone tests.test_coach_fallback.CoachFallbackTests.test_brief_names_head_and_origin_separately_when_they_differ tests.test_coach_fallback.CoachFallbackTests.test_brief_may_say_equal_only_when_both_refs_match -v
```

3 tests, 1 FAIL, 2 ERROR, 0.022 s. Right reason: `AssertionError: 'HEAD = origin/main =' unexpectedly found` in `build_fallback_brief` when only `head_sha` is supplied. The other two tests ERROR because `origin_sha` is not an argument yet.

Coach WARN AC-346 (16:09 PT): `scripts/coach/coach_fallback.py:221` writes `HEAD = origin/main = {head}` from one ref read. That false premise made the 15:50 and 15:56 PT audits treat an unpushed HEAD as already on origin/main.

Given/When/Then is on the tests. Criterion: the wake brief reports HEAD and origin/main from separate values and claims they are equal only when both match.

Next: green accepts `origin_sha`, reports the refs separately when they differ, and `main()` reads both with `git rev-parse`. Started by the facilitator after this line's wake.
