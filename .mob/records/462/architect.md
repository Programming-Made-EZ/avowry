<!-- Card 462 architect note: agy gemini-3.8-flash-medium, ctx-462a, read-only on the bundle in architect-bundle-manifest.md; saved 2026-11-28T01:59:33Z from date -u; the account path in agy's file links was removed. -->

# Design Specification: Card 462 (Board Rerank Resilience)

This design settles the implementation contracts for [`rerank.py`](rerank.py) and its test suite under [`slice.md`](slice.md).

---

### 1. Criterion 1: Ranked Items Without a Card Number

* **Decision**: [`plan()`](rerank.py#L25-L39) will **stop with an error naming the issue number**.
* **Rationale**: The Phrase Board total ordering is strictly a sequence of cards. An item bearing a `Rank` but no `Card number` violates board data integrity (as seen in [`errors-seen.txt`](errors-seen.txt) with #422 and #430). Silently preserving or shifting an uncarded item risks rewriting ranks on untracked entities and complicates downstream formatting (`({number:03d})`). Stopping immediately halts execution before any writes occur, reporting the exact offending issue so it can be triaged.
* **Return / Raise Contract**:
  * **Raises**: `ValueError(f"ranked item for issue #{issue_number} has no Card number")` (or `f"ranked item {item_id} has no Card number"` if the item has no associated issue number).
  * **Returns**: When valid, returns `list[tuple[int, dict, int]]`: `[(card_number, item_dict, new_rank), ...]`.
  * **CLI Exit**: Handled by existing `except ValueError` in [`main()`](rerank.py#L65-L67), which prints `ERROR: ranked item for issue #<num> has no Card number` and exits with code `2` (never `KeyError: None` or `ERROR: None`).

---

### 2. Criterion 2: Lightweight Paged Board Read

* **Replacement Query**: Single GraphQL query based on [`light-query.graphql`](light-query.graphql), executing `gh api graphql` with page size **100**:
  ```graphql
  query($owner: String!, $project: Int!, $cursor: String) {
    organization(login: $owner) {
      projectV2(number: $project) {
        id
        field(name: "Rank") { ... on ProjectV2Field { id } }
        items(first: 100, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            id
            content { ... on Issue { number title } }
            status: fieldValueByName(name: "Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
            rank: fieldValueByName(name: "Rank") { ... on ProjectV2ItemFieldNumberValue { number } }
            card: fieldValueByName(name: "Card number") { ... on ProjectV2ItemFieldNumberValue { number } }
          }
        }
      }
    }
  }
  ```
* **Project ID & Rank Field ID**: Extracted directly from `projectV2.id` and `projectV2.field.id` on page 1 of the query response. This eliminates calling `gh project view` and `gh project field-list` (both failed under secondary limits).
* **Payload Transformation**: Each node is mapped to the dictionary format expected by [`plan()`](rerank.py#L25-L39):
  ```python
  {
      "id": node["id"],
      "rank": int(node["rank"]["number"]) if node.get("rank") else None,
      "card number": int(node["card"]["number"]) if node.get("card") else None,
      "issue": (node.get("content") or {}).get("number"),
      "title": (node.get("content") or {}).get("title"),
      "status": (node.get("status") or {}).get("name"),
  }
  ```
  `body` is never queried or stored.

---

### 3. Criterion 3: Rate-Limit Detection, Atomic Planning, and Output

* **Detection**: Check caught `RuntimeError` or `gh` stderr/stdout for `"rate limit"` (case-insensitive, matching `"api rate limit exceeded"`, `"rate limit exceeded"`, etc.).
* **Guaranteed Zero Writes on Pre-apply Failure**:
  * All items across all pages are read and passed to [`plan()`](rerank.py#L25-L39).
  * If a rate limit hits during any read page or during [`plan()`](rerank.py#L25-L39), execution terminates before any `project item-edit` mutation is called. No `Rank` is written.
* **Mid-Apply Accounting**:
  * Track successful writes with a counter (`written = 0`).
  * If `item-edit` fails mid-apply, catch the exception and raise `RuntimeError(f"failed after writing {written} of {len(changes)} changes: {exc}")`.
  * [`main()`](rerank.py#L68-L70) prints `ERROR: ...` and exits non-zero (exit code `1`).
* **Dry Run vs Apply Output**:
  * Both print the identical list of planned changes:
    `would: ({number:03d}) rank {old} -> {new}` (dry run) vs `applied: ({number:03d}) rank {old} -> {new}` (`--apply`), identical in card sequence and rank values.

---

### 4. Test Fakes Contract (`tests/test_rerank_462.py`)

No test invokes the network. Tests inject a fake `gh_runner(args, **kwargs)` callable:
1. **Board Read Simulation**: Inspects `args`. When `args[0:2] == ["api", "graphql"]`:
   * Asserts `"body"` does not appear in the query string (verifying Criterion 2).
   * Returns JSON payload matching the GraphQL structure above, supporting cursor-based multi-page simulation (`hasNextPage`, `endCursor`).
2. **Item Edit Simulation**: When `args[0:2] == ["project", "item-edit"]`:
   * Records `--id`, `--project-id`, `--field-id`, and `--number` calls; returns empty string or success JSON.
3. **Failure Injections**:
   * **Missing Card Number**: Node with non-null `rank` and null `card`; assert `ValueError` naming the issue number and CLI exit code `2`.
   * **Read Rate Limit**: Raise `RuntimeError("GraphQL: API rate limit exceeded")` on read; assert exit code `1`, output contains `"rate limit"`, and no `item-edit` calls were recorded.
   * **Mid-Apply Failure**: Raise after $N$ calls to `item-edit`; assert error message states `failed after writing N of M changes`.

## Where the statements rest (facilitator; coach WARN AC-056)
- From the repository files in the bundle (card, slice, rerank.py, set_fields.py): the current behaviour and the contracts named for plan() and main().
- From the facilitator's notes in the bundle: the failures it cites (KeyError: None from issues #422 and #430 without a Card number; the secondary rate limit on the body-heavy read; `gh project field-list` failing as "unknown owner type") come from errors-seen.txt, and the paged query it builds on comes from light-query.graphql; both are committed beside this note.
