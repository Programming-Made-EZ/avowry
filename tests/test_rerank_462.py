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
        items = _plan_items(PAGE1 + PAGE2)
        items.append({"id": "I9", "rank": None, "card number": None, "issue": 422, "title": "no card"})
        self.assertEqual([c for c, _, _ in rerank.plan(items, 1, [5])], [5, 2, 3, 4])

    def test_board_without_such_item_plans_as_before(self):
        result = rerank.plan(_plan_items(PAGE1 + PAGE2), 1, [5])
        self.assertEqual([(c, r) for c, _, r in result], [(5, 2), (2, 3), (3, 4), (4, 5)])


class LightPagedBoardRead(unittest.TestCase):
    """Criterion 2."""

    def test_dry_run_reads_the_board_with_paged_api_graphql_and_no_body(self):
        fake = FakeGh()
        code, output = run_main(["--after", "1", "--cards", "5"], fake)
        reads = fake.graphql()
        self.assertGreaterEqual(len(reads), 2, "the board read must follow hasNextPage over both pages")
        for call in reads:
            self.assertIsNone(re.search(r"\bbody\w*\b", " ".join(call)), "the board read asks for card bodies")
        self.assertIn("cursor=c1", " ".join(" ".join(c) for c in reads))
        self.assertEqual(code, 0)

    def test_no_project_item_list_view_or_field_list_call(self):
        for argv in (["--after", "1", "--cards", "5"], ["--after", "1", "--cards", "5", "--apply"]):
            fake = FakeGh()
            run_main(argv, fake)
            self.assertTrue(fake.graphql(), "the board was not read with api graphql")
            for call in fake.calls:
                self.assertNotEqual(call[:2], ["project", "item-list"])
                self.assertNotEqual(call[:2], ["project", "view"])
                self.assertNotEqual(call[:2], ["project", "field-list"])

    def test_printed_changes_match_plan(self):
        expected = [f"({c:03d}) rank {item['rank']} -> {r}" for c, item, r in rerank.plan(_plan_items(PAGE1 + PAGE2), 1, [5])]
        code, output = run_main(["--after", "1", "--cards", "5"], FakeGh())
        self.assertEqual(code, 0)
        self.assertEqual(planned_lines(output), expected)

    def test_apply_writes_each_change_with_ids_from_the_graphql_read(self):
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
        for argv in (["--after", "1", "--cards", "5"], ["--after", "1", "--cards", "5", "--apply"]):
            fake = FakeGh(graphql_error=RATE_LIMIT)
            code, output = run_main(argv, fake)
            self.assertTrue(fake.graphql(), "the board was not read with api graphql")
            self.assertNotEqual(code, 0)
            self.assertIn("rate limit", output.lower())
            self.assertEqual(fake.edits(), [])

    def test_failure_on_second_edit_stops_and_says_how_many_were_written(self):
        fake = FakeGh(fail_edit_on=2)
        code, output = run_main(["--after", "1", "--cards", "5", "--apply"], fake)
        self.assertNotEqual(code, 0)
        self.assertEqual(len(fake.edits()), 2, "no write may follow the failed one")
        self.assertRegex(output.lower(), r"writ\w* 1 of 4")

    def test_dry_run_and_applied_run_print_the_same_planned_changes(self):
        _, dry = run_main(["--after", "1", "--cards", "5"], FakeGh())
        _, applied = run_main(["--after", "1", "--cards", "5", "--apply"], FakeGh())
        self.assertTrue(planned_lines(dry), "the dry run printed no planned change")
        self.assertTrue(all(line.startswith("would: ") for line in dry.splitlines()))
        self.assertTrue(all(line.startswith("applied: ") for line in applied.splitlines()))
        self.assertEqual(planned_lines(dry), planned_lines(applied))


if __name__ == "__main__":
    unittest.main()
