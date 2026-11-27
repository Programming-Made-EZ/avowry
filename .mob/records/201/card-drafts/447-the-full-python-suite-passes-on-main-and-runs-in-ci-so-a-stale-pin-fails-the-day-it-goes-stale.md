# The full Python suite passes on main and runs in CI, so a stale pin fails the day it goes stale

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/test_live_docs_266.py`, `tests/test_rename_196.py`, `tests/test_rename_197.py`, `.github/workflows/ci.yml`)
- **Source:** card 201 record `.mob/records/201/follow-ups.md`, item "From the merged-main gate (gate.md)": the full Python suite has 15 failures that predate card 201. `test_live_docs_266` fails on HANDOFF.md:32 and :40 (stale pins, no matching commit in history); `test_rename_196` and `test_rename_197` pin row counts of 284 and 317 against 344 and 1583 today, and old path lists. Card 338 covers only the line-156 guard in `test_live_docs_266`.
- **Depends on:** none
- **Story:** As Morgan, I want the whole Python suite green on main and run by CI, so that a stale pin or a frozen count fails the day it goes stale and not at the next merged-main gate.
- **Consumer value:** A red Python test means something changed; today 15 red tests are noise that hides a real failure.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][M] the suite is green with nothing removed**
     - **Given** main (the red seat records the exact discover command and today's 15 failures by test name)
     - **When** the full Python suite runs
     - **Then** it reports 0 failures and 0 errors, no test is deleted, skipped or marked expected-failure to get there, and no module has fewer test methods than before.
  2. **Scenario: [E][B] each stale test guards its rule without a frozen count**
     - **Given** the three modules
     - **When** one old name is put back in a scoped tracked file (a put-back run per module in a copy)
     - **Then** each module still fails and names the file and line; none pins the frozen counts 284, 317, 344 or 1583, and `test_live_docs_266` no longer pins HANDOFF.md lines that do not exist.
  3. **Scenario: [I] CI runs the suite**
     - **Given** `.github/workflows/ci.yml`
     - **When** CI runs on a copy that holds one planted failing Python test
     - **Then** the job is red naming the test, and on main it is green.
- **Not in this card:** card 338's line-156 guard, which stays its own card.
- **Done when:**

    python -m unittest discover -s tests -t .
    dotnet test Avowry.sln --filter "Status!=Pending"
