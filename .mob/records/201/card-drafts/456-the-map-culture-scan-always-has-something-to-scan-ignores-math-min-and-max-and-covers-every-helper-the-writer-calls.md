# The map culture scan always has something to scan, ignores Math.Min and Math.Max, and covers every helper the writer calls

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`tests/Avowry.Acceptance.Tests/MapCultureInvariance.cs`)
- **Source:** card 169 record `.mob/records/169/review-2.md`, new findings 1 (the non-trivial-scan check moved from the writer region to the whole of `Program.cs`), 2 (the helper list `MapHelpers` is closed and kept by hand) and 3 (`\.Min\s*\(` and `\.Max\s*\(` also match `Math.Min` and `Math.Max`); retro card 169, "Named limits and follow-ups". Card 171 added one planted proof per helper; findings 1 and 3 and the closed list remain.
- **Depends on:** none
- **Story:** As Morgan, I want the guard that keeps culture-aware sorting out of the source map writer to prove it scanned the writer and every helper the writer calls, so that moving a sort into a new helper cannot leave the guard passing with nothing scanned.
- **Consumer value:** Map bytes stay the same under every culture, and the guard that says so cannot go quiet unnoticed.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][E] the writer region holds a sort**
     - **Given** the real `Program.cs` and a planted program whose `.OrderBy(` sits in a helper that is not on `MapHelpers`
     - **When** test 169-2 runs on each
     - **Then** on the real file it asserts `.OrderBy(` appears inside the `WriteMap` to `Trace` region, and on the planted program it fails with "nothing scanned in the writer region" instead of passing.
  2. **Scenario: [M] every called helper is on the list**
     - **Given** a planted program where `WriteMap` calls a static helper that is not on `MapHelpers`, and the real file
     - **When** the guard reads the writer region
     - **Then** it fails on the planted program naming the helper, passes on the real file, and a comment at `WriteMap` points to the list.
  3. **Scenario: [B] only the culture-sensitive Min and Max are flagged**
     - **Given** planted text with `Math.Min(a, b)`, `Math.Max(a, b)`, and `names.Min(x => x)`
     - **When** the scanner runs
     - **Then** it reports only the third.
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
