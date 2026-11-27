# The nested dotnet helper scans catch the forms that fool them today, including a Kill method group

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/Avowry.Acceptance.Tests/NestedDotnetHelper172.cs`)
- **Source:** retro card 172 (`docs/retros/card-172-2026-11-17.md`), "Named limits and follow-ups" (review.md MINOR 5): the scans that make every nested dotnet process go through one helper are easy to fool (6 of 14 names; the Kill regex misses a method group). `.mob/records/172/review.md` item 5.
- **Depends on:** none
- **Story:** As Morgan, I want the scans that keep tests on the shared process helper to catch the spellings that slip through today, so that a test that starts `dotnet` or kills a process by another route fails the scan instead of bringing back hung or orphaned processes.
- **Consumer value:** One helper keeps the whole test run from hanging; the scan is what keeps it the only route.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [M] each fooled name is caught**
     - **Given** the 6 names the review found fooled (the red seat lists them by running the 14-name check against planted variants) and one planted variant for each (aliased type, fully qualified name, `using static`, a local function wrapper)
     - **When** the scan reads a file holding the variant
     - **Then** it is flagged naming the file and the name.
  2. **Scenario: [B] a Kill method group**
     - **Given** a planted file with `Action stop = process.Kill;` and another with `process.Kill(true)` passed as an argument
     - **When** the Kill scan runs
     - **Then** both are flagged.
  3. **Scenario: [Z] clean code is not flagged**
     - **Given** the real test tree and a planted clean file that only uses the helper
     - **When** the scans run
     - **Then** nothing is flagged, and each existing planted proof of 172 still fails as before.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
