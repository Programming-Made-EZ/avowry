# The 30-second pre-push check test stays green under machine load while still failing a slow check

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/test_mob_process_536.py`)
- **Source:** card 536's QA finding M7 and its retro (the test author's, developer's and architect's voices): test_worktree_check_finishes_in_under_30_seconds took about 19 s on a quiet machine and failed once at 33.0 s while other work ran; the bound is sound as the criterion, but a single wall-clock run is fragile, and the call-count tests already pin the structural cause.
- **Depends on:** 536
- **Story:** As Riley, I want the 30-second test to fail only when the check itself is slow, not when the laptop is busy, so that a red gate means a real regression.
- **Consumer value:** The gate's timing test is trusted: a failure means the check got slower, not that another job was running.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] the faster of two runs is judged**
     - **Given** the worktree check run twice
     - **When** the test judges the time
     - **Then** it passes when the faster run is under 30 s and its failure message names both durations.
  2. **Scenario: [B] a slow check still fails**
     - **Given** a check made slow on purpose (one git log call per record restored on a scratch copy)
     - **When** the test runs
     - **Then** it fails, because both runs exceed 30 s.
  3. **Scenario: [E] the test runs alone**
     - **Given** the wall-clock rule of the agreement (a test that asserts a wall-clock limit runs alone in an isolated collection, D247)
     - **When** the suite runs
     - **Then** the 30-second test is in that isolated collection and no other test runs beside it.
- **Not in this card:** the call-count tests; the check's own speed.
