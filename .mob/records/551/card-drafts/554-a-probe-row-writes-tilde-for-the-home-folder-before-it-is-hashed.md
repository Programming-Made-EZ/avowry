# A probe row writes ~ for the home folder before it is hashed, so committing a probe never trips the home-path hook

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** mob-defaults (mob-crosscli: `probe_all.py`, its tests)
- **Source:** 2026-11-30 (.mob/records/process/2026-11-30/probe-home-path.md): since mob-defaults 7098e32 the Muse probe's evidence includes "workspace root: <the absolute repository path>", which holds the account name, so the pre-commit hook refuses the probe file; the facilitator rewrites such rows with ~ and recomputes row_sha256 by hand before each commit.
- **Depends on:** none
- **Story:** As Riley, I want every probe row to carry ~ in place of the home folder before its hash is taken, so that probe evidence can be committed as written and the public repository never holds the account name.
- **Consumer value:** Probes commit cleanly, and no hand rewrite of a hashed row is needed.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] a home path becomes ~**
     - **Given** a probe result whose evidence contains the absolute home folder, with forward or back slashes
     - **When** probe_all writes its row
     - **Then** the evidence shows ~ in its place and row_sha256 is computed over the row as written.
  2. **Scenario: [B] other paths are kept**
     - **Given** evidence naming a path outside the home folder
     - **When** the row is written
     - **Then** that path is unchanged.
  3. **Scenario: [E] the row still verifies**
     - **Given** a written row
     - **When** row_sha256 is recomputed from its fields
     - **Then** it equals the stored value.
- **Not in this card:** what each probe checks.
