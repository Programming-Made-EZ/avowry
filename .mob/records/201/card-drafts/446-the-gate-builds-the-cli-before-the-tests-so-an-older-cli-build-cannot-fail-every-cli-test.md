# The gate builds the CLI before the tests, so an older CLI build cannot fail every CLI test

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (TEAM_WORKING_AGREEMENT.md section 4, `.github/workflows/ci.yml`, a Python guard test under `tests/`)
- **Source:** card 201 record `.mob/records/201/follow-ups.md`, item "From the merged-main gate (gate.md)": the gate did not rebuild `src/Avowry.Cli`, so a checkout with an older CLI build failed 132 CLI tests on main. Card 173 (done) made the test helper fail loudly and ruled that the helper never builds.
- **Depends on:** none
- **Story:** As Morgan, I want the written gate to build `src/Avowry.Cli` before it runs the tests, so that a gate result never shows 132 failing CLI tests that only mean the binary in the checkout is old.
- **Consumer value:** A gate run on a fresh clone, a worktree or a merged main gives the same answer as a run on the machine that built the CLI last.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][E] both places that define the gate build first**
     - **Given** TEAM_WORKING_AGREEMENT.md section 4 ("Toolchain and the gate") and `.github/workflows/ci.yml`
     - **When** a guard test reads them
     - **Then** each names `dotnet build src/Avowry.Cli` before the `dotnet test Avowry.sln --filter "Status!=Pending"` command, and the guard fails when either file lacks the build or lists it after the test.
  2. **Scenario: [O] an older CLI build no longer fails the gate**
     - **Given** a checkout whose built `src/Avowry.Cli` output is older than its sources (the red seat makes one, and records that today the CLI tests fail with card 173's stale message)
     - **When** the written gate sequence runs once under the heavy lock
     - **Then** the build step refreshes the CLI and the CLI tests pass; the record holds the before and after pass counts.
  3. **Scenario: [I] card 173's rule is kept**
     - **Given** card 173's helper and tests
     - **When** the card is done
     - **Then** the helper still stops with its stale message and starts no build itself, and card 173's tests pass unchanged.
- **Not in this card:** changing the helper's tolerance; a build inside the test process (ruled out by card 173, it would race other test processes).
- **Done when:**

    python -m unittest tests.test_gate_builds_cli_446
    dotnet test Avowry.sln --filter "Status!=Pending"
