#!/usr/bin/env python3
"""Move cards in the Rank order of the Phrase Board: place the named cards right after another card, renumber, write only what changes.

Usage: rerank.py --after NNN --cards 084,085,086 [--apply]

The board is read with one paged `gh api graphql` query that asks only for item id, issue number and title, Status, Rank and Card number (never the card
bodies) and also yields the project id and the Rank field id. Everything is planned before the first write; a failure mid-apply stops and says how many
of the planned changes were written; a rate-limit failure is named and nothing is written. A ranked item without a Card number stops the plan, naming its issue.
Rank is the only field written (one item-edit per changed item). Default is a dry run. Cards without a Rank that are not named stay unranked.
Every named card and the anchor must be on the board, or nothing is written. Never deletes; the owner is hard-wired. A re-rank is a
board decision: the loop's retro hook calls this only after a passed Decider (or on the product owner's direction); a human phone edit of Rank is the
other way to reorder. Run scripts/board/generate_archive.py --apply afterwards to refresh the archive table."""

import argparse
import sys

from scripts.board import set_fields

OWNER = set_fields.OWNER
PROJECT = set_fields.PROJECT_NUMBER


def _card(item):
    value = item.get("card number")
    return int(value) if value is not None else None


# The project id and the Rank field id are asked for on the first page only.
_PROJECT_IDS = """id
      field(name: "Rank") { ... on ProjectV2Field { id } }
      """

_QUERY_TEMPLATE = """
query($owner: String!, $project: Int!, $cursor: String) {
  organization(login: $owner) {
    projectV2(number: $project) {
      %sitems(first: 100, after: $cursor) {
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
"""
QUERY = _QUERY_TEMPLATE % _PROJECT_IDS
PAGE_QUERY = _QUERY_TEMPLATE % ""


def _number(value):
    return int(value["number"]) if value and value.get("number") is not None else None


def _is_rate_limit(exc):
    return "rate limit" in str(exc).lower()


def read_board(gh, owner=OWNER):
    """Read every board item (no bodies) with a paged graphql query; return (items, project_id, rank_field_id)."""
    items, project_id, rank_field_id, cursor = [], None, None, None
    while True:
        command = ["api", "graphql", "-f", f"query={PAGE_QUERY if cursor else QUERY}", "-f", f"owner={owner}", "-F", f"project={PROJECT}"]
        if cursor:
            command += ["-f", f"cursor={cursor}"]
        try:
            payload = set_fields.parse_json(gh(command))
        except RuntimeError as exc:
            if _is_rate_limit(exc):
                raise RuntimeError(f"GitHub API rate limit hit while reading the board; nothing was written: {exc}") from exc
            raise
        project = ((payload.get("data") or {}).get("organization") or {}).get("projectV2")
        if not project:
            raise RuntimeError("the board read returned no project")
        if project_id is None:
            project_id = project.get("id")
            rank_field_id = (project.get("field") or {}).get("id")
        page_items = project.get("items") or {}
        for node in page_items.get("nodes") or []:
            content = node.get("content") or {}
            items.append({
                "id": node["id"],
                "rank": _number(node.get("rank")),
                "card number": _number(node.get("card")),
                "issue": content.get("number"),
                "title": content.get("title"),
                "status": (node.get("status") or {}).get("name"),
            })
        page = page_items.get("pageInfo") or {}
        if not page.get("hasNextPage"):
            return items, project_id, rank_field_id
        cursor = page.get("endCursor")


def plan(items, after, cards):
    for x in items:
        if x.get("rank") is not None and _card(x) is None:
            who = f"issue #{x['issue']}" if x.get("issue") is not None else f"item {x.get('id')}"
            raise ValueError(f"ranked item for {who} has no Card number")
    by_card = {_card(x): x for x in items if _card(x) is not None}
    for number in [after, *cards]:
        if number not in by_card:
            raise ValueError(f"card {number:03d} is not on the board")
    if after in cards:
        raise ValueError("the anchor card cannot also be moved")
    ranked = sorted((x for x in items if x.get("rank") is not None and _card(x) not in cards), key=lambda x: (x["rank"], _card(x)))
    order = [_card(x) for x in ranked]
    at = order.index(after) + 1 if after in order else None
    if at is None:
        raise ValueError(f"the anchor card {after:03d} has no Rank")
    order[at:at] = list(cards)
    return [(number, by_card[number], new_rank) for new_rank, number in enumerate(order, 1) if by_card[number].get("rank") != new_rank]


def rerank(gh, after, cards, owner=OWNER, dry_run=True):
    set_fields.validate_target(owner, set_fields.REPO)
    items, project_id, rank_field_id = read_board(gh, owner)
    changes = plan(items, after, list(cards))
    if dry_run or not changes:
        return changes
    if not project_id or not rank_field_id:
        raise RuntimeError("the board read found no project id or Rank field; nothing was written")
    written = 0
    for number, item, new_rank in changes:
        try:
            gh(["project", "item-edit", "--id", item["id"], "--project-id", project_id, "--field-id", rank_field_id, "--number", str(new_rank)])
        except RuntimeError as exc:
            note = " (GitHub API rate limit)" if _is_rate_limit(exc) else ""
            raise RuntimeError(f"failed after writing {written} of {len(changes)} changes{note}: {exc}") from exc
        written += 1
    return changes


def main(argv=None, gh_runner=set_fields.gh_runner):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--after", type=int, required=True)
    ap.add_argument("--cards", required=True, help="comma-separated card numbers, in the order they should follow the anchor")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args(argv)
    cards = [int(x) for x in args.cards.split(",") if x.strip()]
    try:
        changes = rerank(gh_runner, args.after, cards, dry_run=not args.apply)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 2
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 1
    if not changes:
        print("Nothing to do: the order already matches.")
        return 0
    for number, item, new_rank in changes:
        print(("applied: " if args.apply else "would: ") + f"({number:03d}) rank {item.get('rank')} -> {new_rank}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
