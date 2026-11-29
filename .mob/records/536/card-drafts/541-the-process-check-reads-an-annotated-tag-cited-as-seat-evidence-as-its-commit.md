# The process check reads an annotated tag cited as seat evidence as its commit instead of ending with an unreadable-input error

- **Status:** Ready
- **Shape:** Story
- **Type:** tooling
- **Milestone:** Purpose: verifiability, preserved intent and reviewability
- **Repository:** avowry (`scripts/mob_process.py`, `tests/test_mob_process_536.py` or a new test file)
- **Source:** card 536's boundary test B1 (1f4bd25; .mob/records/536/red-record.md, slice Note 4): when a card record's seat cites an annotated tag as evidence, `git show -s --format=%cI <tag>` prints the tag's header before the date, `fromisoformat` raises ValueError, and `scripts/mob_process.py check` ends with exit 1 and the single line `check could not read its input: ValueError(...)`, so no other finding is reported and the pre-push hook refuses every push while such a record exists. Card 536 kept this behaviour on purpose (it must not change what the check prints).
- **Depends on:** 536
- **Story:** As Riley, I want a seat's evidence that names an annotated tag to be checked as the commit the tag points at, so that one tag in one record does not stop the whole process check and every push.
- **Consumer value:** A record that cites a tag is checked like one that cites the commit, and the check's other findings still appear.
- **Acceptance criteria (at most 3, each failing on partial work):**
  1. **Scenario: [Z][O] a tag is checked as its commit**
     - **Given** a card record whose seat cites an annotated tag pointing at a valid, reachable commit with the card's number in its message
     - **When** the check runs
     - **Then** it accepts the evidence exactly as it accepts the commit's sha, and exits as it would for the sha.
  2. **Scenario: [B] own commit and reuse through a tag**
     - **Given** a tag pointing at the record's own adding commit, and two cards citing the same commit, one by tag and one by sha
     - **When** the check runs
     - **Then** it reports "is the record's own commit" and "is reused by Card N" as it does for plain shas.
  3. **Scenario: [E] a tag that points at something else**
     - **Given** a tag pointing at a tree or a blob, and a lightweight tag
     - **When** the check runs
     - **Then** the first is "not a reachable matching commit", the second is read as its commit, and no ValueError line appears.
- **Not in this card:** what counts as evidence; mob-defaults.
