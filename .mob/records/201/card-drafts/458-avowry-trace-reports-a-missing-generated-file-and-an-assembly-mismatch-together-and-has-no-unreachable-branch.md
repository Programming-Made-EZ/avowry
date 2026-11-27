# avowry trace reports a missing generated file and an assembly mismatch together, and has no unreachable branch

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`src/Avowry.Cli/Program.cs`; `tests/Avowry.Acceptance.Tests`)
- **Source:** card 172 record `.mob/records/172/review.md` MINOR 7 (a missing-file warning hides an assembly-check message; a hash mismatch already did) and retro card 172; card 171 record `.mob/records/171/review.md` (`Program.cs` 174-178 is dead because `Validate(null)` already reports a null map). The third item of the retro card 171 bullet, `CheckHash` claiming a mismatch when the map's directory is null, is already fixed on main (`CheckHash` returns false).
- **Depends on:** none
- **Story:** As Dana, I want `avowry trace` to print every problem it finds with a map, so that a missing generated file does not hide that the assembly I am tracing is not the one the map was written for.
- **Consumer value:** One run tells me both reasons not to trust a trace result.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [M] both messages, strict**
     - **Given** a map whose generated C# file is missing and an `--assembly` whose build id differs from the map's
     - **When** `avowry trace <name> --map <map> --assembly <dll> --strict` runs
     - **Then** the output holds the missing-file warning and the assembly mismatch message, and the exit code is 1; today only the missing-file warning is printed.
  2. **Scenario: [B] both messages, not strict**
     - **Given** the same inputs
     - **When** trace runs without `--strict`
     - **Then** both messages are printed and the exit code is 0; and with only a missing file, or only a mismatched assembly, exactly that one message appears.
  3. **Scenario: [E] a null map still fails the same way**
     - **Given** a map file holding the JSON value `null`
     - **When** trace runs
     - **Then** it prints "Source map is malformed: the JSON value is null" and exits 2, and the unreachable `parsed is not { } map` branch is gone from `Program.cs` (a source scan, with a planted proof).
- **Done when:**

    dotnet test Avowry.sln --filter "Status!=Pending"
