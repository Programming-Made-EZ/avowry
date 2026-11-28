"""Card 462: rerank.py names a ranked item that has no Card number, reads the board without card bodies, and reports a rate limit.

Classes follow the card's three criteria. Every test uses a fake gh runner; none calls gh or the network.

Run: python -m unittest tests.test_rerank_462
"""

import io
import json
import re
import unittest
from contextlib import redirect_stdout

from scripts.board import rerank

RATE_LIMIT = "GraphQL: API rate limit exceeded for user ID 1"


def _node(item_id, issue, card, rank, status="Ready"):
    return {
        "id": item_id,
        "content": {"number": issue, "title": f"title {issue}"},
        "status": {"name": status},
        "rank": {"number": rank} if rank is not None else None,
        "card": {"number": card} if card is not None else None,
    }


# Cards 1..3 on page one, cards 4..6 on page two (card 6 is unranked).
PAGE1 = [_node("I1", 101, 1, 1), _node("I2", 102, 2, 2), _node("I3", 103, 3, 3)]
PAGE2 = [_node("I4", 104, 4, 4), _node("I5", 105, 5, 5), _node("I6", 106, 6, None)]


def _plan_items(nodes):
    return [
        {"id": n["id"], "rank": (n["rank"] or {}).get("number"), "card number": (n["card"] or {}).get("number"),
         "issue": n["content"]["number"], "title": n["content"]["title"], "status": n["status"]["name"]}
        for n in nodes
    ]


def _page(nodes, has_next, end_cursor):
    return json.dumps({"data": {"organization": {"projectV2": {
        "id": "PVT_1", "field": {"id": "FLD_RANK"},
        "items": {"pageInfo": {"hasNextPage": has_next, "endCursor": end_cursor}, "nodes": nodes}}}}})


class FakeGh:
    """Records every call; serves api graphql pages by cursor; item-edit succeeds unless fail_edit_on names the Nth edit."""

    def __init__(self, pages=None, graphql_error=None, fail_edit_on=None):
        self.pages = pages if pages is not None else [PAGE1, PAGE2]
        self.graphql_error = graphql_error
        self.fail_edit_on = fail_edit_on
        self.calls = []

    def __call__(self, args, **kwargs):
        args = [str(a) for a in args]
        self.calls.append(args)
        if args[:2] == ["api", "graphql"]:
            if self.graphql_error:
                raise RuntimeError(self.graphql_error)
            cursor = next((a.split("=", 1)[1] for a in args if a.startswith("cursor=")), None)
            index = int(cursor[1:]) if cursor else 0
            last = index >= len(self.pages) - 1
            return _page(self.pages[index], not last, None if last else f"c{index + 1}")
        if args[:2] == ["project", "item-edit"]:
            if self.fail_edit_on and len(self.edits()) == self.fail_edit_on:
                raise RuntimeError("GraphQL: something failed")
            return ""
        return ""  # any other call returns nothing

    def edits(self):
        return [c for c in self.calls if c[:2] == ["project", "item-edit"]]

    def graphql(self):
        return [c for c in self.calls if c[:2] == ["api", "graphql"]]


def run_main(argv, fake):
    out = io.StringIO()
    with redirect_stdout(out):
        code = rerank.main(argv, gh_runner=fake)
    return code, out.getvalue()


def planned_lines(output):
    return [re.sub(r"^(would|applied): ", "", line) for line in output.splitlines() if re.match(r"^(would|applied): ", line)]


class RankedItemWithoutCardNumber(unittest.TestCase):
    """Criterion 1."""

    def test_plan_raises_value_error_naming_the_issue(self):
        # Criterion 1: a ranked item without a Card number is named
        # Given a board whose ranked items include one with no Card number (issue #422)
        # When rerank.plan() places a card after an anchor
        # Then it raises ValueError naming #422, never KeyError
        items = _plan_items(PAGE1 + PAGE2)
        items.append({"id": "I9", "rank": 9, "card number": None, "issue": 422, "title": "no card"})
        try:
            rerank.plan(items, 1, [5])
        except ValueError as exc:
            self.assertIn("#422", str(exc))
        except (KeyError, TypeError) as exc:
            self.fail(f"plan() raised {type(exc).__name__}: {exc!r} instead of a ValueError naming #422")
        else:
            self.fail("plan() placed cards although a ranked item has no Card number")

    def test_main_prints_error_naming_the_issue_and_exits_non_zero(self):
        # Criterion 1: the command reports the item
        # Given a fake board with a ranked item (issue #422) that has no Card number
        # When rerank.main runs a dry run
        # Then it prints an ERROR line naming #422, returns non-zero, never prints ERROR: None, and writes nothing
        nodes = [_node("I1", 101, 1, 1), _node("I2", 102, 2, 2), _node("I9", 422, None, 3), _node("I5", 105, 5, 4)]
        fake = FakeGh(pages=[nodes])
        code, output = run_main(["--after", "1", "--cards", "5"], fake)
        self.assertNotEqual(code, 0)
        self.assertIn("ERROR:", output)
        self.assertIn("#422", output)
        self.assertNotIn("ERROR: None", output)
        self.assertNotIn("KeyError", output)
        self.assertEqual(fake.edits(), [])

    def test_unranked_item_without_card_number_does_not_stop_the_plan(self):
        # Criterion 1: only ranked items matter
        # Given a board where the item without a Card number has no Rank
        # When rerank.plan() places a card after an anchor
        # Then it still plans the same order
        items = _plan_items(PAGE1 + PAGE2)
        items.append({"id": "I9", "rank": None, "card number": None, "issue": 422, "title": "no card"})
        self.assertEqual([c for c, _, _ in rerank.plan(items, 1, [5])], [5, 2, 3, 4])

    def test_board_without_such_item_plans_as_before(self):
        # Criterion 1: characterisation, the plan is unchanged
        # Given a board where every ranked item has a Card number
        # When rerank.plan() places card 5 after card 1
        # Then it returns the same renumbering as before
        result = rerank.plan(_plan_items(PAGE1 + PAGE2), 1, [5])
        self.assertEqual([(c, r) for c, _, r in result], [(5, 2), (2, 3), (3, 4), (4, 5)])


class LightPagedBoardRead(unittest.TestCase):
    """Criterion 2."""

    def test_dry_run_reads_the_board_with_paged_api_graphql_and_no_body(self):
        # Criterion 2: the board read is light and paged
        # Given a fake runner serving a two-page board by cursor
        # When rerank.main runs a dry run
        # Then the board is read with api graphql over both pages and no call asks for body
        fake = FakeGh()
        code, output = run_main(["--after", "1", "--cards", "5"], fake)
        reads = fake.graphql()
        self.assertGreaterEqual(len(reads), 2, "the board read must follow hasNextPage over both pages")
        for call in reads:
            self.assertIsNone(re.search(r"\bbody\w*\b", " ".join(call)), "the board read asks for card bodies")
        self.assertIn("cursor=c1", " ".join(" ".join(c) for c in reads))
        self.assertEqual(code, 0)

    def test_no_project_item_list_view_or_field_list_call(self):
        # Criterion 2: the heavy gh project reads are gone
        # Given a fake runner recording every call
        # When rerank.main runs as a dry run and as an applied run
        # Then the board is read with api graphql and no call is project item-list, view or field-list
        for argv in (["--after", "1", "--cards", "5"], ["--after", "1", "--cards", "5", "--apply"]):
            fake = FakeGh()
            run_main(argv, fake)
            self.assertTrue(fake.graphql(), "the board was not read with api graphql")
            for call in fake.calls:
                self.assertNotEqual(call[:2], ["project", "item-list"])
                self.assertNotEqual(call[:2], ["project", "view"])
                self.assertNotEqual(call[:2], ["project", "field-list"])

    def test_printed_changes_match_plan(self):
        # Criterion 2: the printed changes are the plan
        # Given the two-page board fixture
        # When rerank.main runs a dry run
        # Then the planned lines printed equal what plan() computes on the fixture
        expected = [f"({c:03d}) rank {item['rank']} -> {r}" for c, item, r in rerank.plan(_plan_items(PAGE1 + PAGE2), 1, [5])]
        code, output = run_main(["--after", "1", "--cards", "5"], FakeGh())
        self.assertEqual(code, 0)
        self.assertEqual(planned_lines(output), expected)

    def test_apply_writes_each_change_with_ids_from_the_graphql_read(self):
        # Criterion 2: apply needs no extra project reads
        # Given the two-page board fixture, with project and field ids only in the graphql read
        # When rerank.main runs with --apply
        # Then one item-edit per change is made with those ids and it exits zero
        fake = FakeGh()
        code, _ = run_main(["--after", "1", "--cards", "5", "--apply"], fake)
        self.assertEqual(code, 0)
        self.assertEqual(len(fake.edits()), 4)
        for call in fake.edits():
            self.assertIn("PVT_1", call)
            self.assertIn("FLD_RANK", call)


class RateLimitAndPartialWrites(unittest.TestCase):
    """Criterion 3."""

    def test_rate_limit_on_the_board_read_names_it_and_writes_nothing(self):
        # Criterion 3: a rate limit is reported, not hidden
        # Given a fake runner whose graphql board read fails with the API rate limit exceeded message
        # When rerank.main runs as a dry run and as an applied run
        # Then it exits non-zero, the output names the rate limit, and no item-edit is made
        for argv in (["--after", "1", "--cards", "5"], ["--after", "1", "--cards", "5", "--apply"]):
            fake = FakeGh(graphql_error=RATE_LIMIT)
            code, output = run_main(argv, fake)
            self.assertTrue(fake.graphql(), "the board was not read with api graphql")
            self.assertNotEqual(code, 0)
            self.assertIn("rate limit", output.lower())
            self.assertEqual(fake.edits(), [])

    def test_failure_on_second_edit_stops_and_says_how_many_were_written(self):
        # Criterion 3: a partial apply is accounted for
        # Given a fake runner whose second item-edit fails
        # When rerank.main runs with --apply on a board with four changes
        # Then no further write follows, it exits non-zero, and the output says 1 of 4 changes were written
        fake = FakeGh(fail_edit_on=2)
        code, output = run_main(["--after", "1", "--cards", "5", "--apply"], fake)
        self.assertNotEqual(code, 0)
        self.assertEqual(len(fake.edits()), 2, "no write may follow the failed one")
        self.assertRegex(output.lower(), r"writ\w* 1 of 4")

    def test_dry_run_and_applied_run_print_the_same_planned_changes(self):
        # Criterion 3: dry run and applied run agree
        # Given the same fixture
        # When rerank.main runs once as a dry run and once with --apply
        # Then the planned change lines are identical once the would:/applied: prefix is removed
        _, dry = run_main(["--after", "1", "--cards", "5"], FakeGh())
        _, applied = run_main(["--after", "1", "--cards", "5", "--apply"], FakeGh())
        self.assertTrue(planned_lines(dry), "the dry run printed no planned change")
        self.assertTrue(all(line.startswith("would: ") for line in dry.splitlines()))
        self.assertTrue(all(line.startswith("applied: ") for line in applied.splitlines()))
        self.assertEqual(planned_lines(dry), planned_lines(applied))


if __name__ == "__main__":
    unittest.main()
