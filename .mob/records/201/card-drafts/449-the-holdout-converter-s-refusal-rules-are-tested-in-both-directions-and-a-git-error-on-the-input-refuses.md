# The holdout converter's refusal rules are tested in both directions, and a git error on the input refuses

- **Status:** Ready
- **Shape:** Story
- **Type:** bug
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/convert-holdout-to-avow.py`, `tests/test_holdout_baseline_201.py`)
- **Source:** card 201 record `.mob/records/201/review-2.md`, findings 2 (no positive ignored-output test), 3 (the missing-git subtest also trips the unignored-output rule and trims PATH) and the git-error note of finding 4 (`path_is_tracked` treats any git failure as untracked); `review-3.md` section 4 confirms all three still stand.
- **Depends on:** 201
- **Story:** As Morgan, I want the converter's refusals proven in both directions and failing closed on a git error, so that a private holdout copy is never written into a tracked place by a converter whose guards were only tested one way.
- **Consumer value:** The guard that keeps holdout content out of the public repository cannot be weakened or over-tightened without a failing test.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [O] a legitimate output is accepted**
     - **Given** a throwaway repository with a `.gitignore` and an output path inside it that the ignore file covers
     - **When** the converter runs on synthetic input
     - **Then** it exits 0 and writes the file; the mutant "refuse every path inside a repository" fails this subtest.
  2. **Scenario: [E] the missing-git rule is tested alone**
     - **Given** the converter loaded in process with `shutil.which` patched to find no git, and an output path that is ignored (so no other rule can refuse it)
     - **When** it runs
     - **Then** it refuses for the missing git, on a machine where Python sits beside git too; the mutant "no git means allow" fails the subtest, and the test no longer rebuilds PATH from System32.
  3. **Scenario: [B] a git error on the input refuses**
     - **Given** in-place mode on a synthetic file whose `git ls-files` call fails (exit 128, planted through the seam)
     - **When** the converter runs
     - **Then** it exits non-zero with a message that names the git failure, writes nothing, and leaves the input byte-identical; before the change the file is treated as untracked and rewritten.
- **Not in this card:** the line-end and fence rules (card 448).
- **Done when:**

    python -m unittest tests.test_holdout_baseline_201 tests.test_make_holdout_tasks tests.test_no_holdout_in_tracked_files
