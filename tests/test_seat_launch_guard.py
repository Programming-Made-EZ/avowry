import importlib.util, json, tempfile, unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "check_seat_launch", Path(__file__).resolve().parents[1] / "scripts/check-seat-launch.py"
)
mod = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(mod)


class SeatLaunchGuardTests(unittest.TestCase):
    def write_row(self, path, **row):
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row) + "\n")

    def test_refuses_missing_launch_row(self):
        # Given a seat-use file with no row for the context
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            path.write_text("", encoding="utf-8")
            # When the guard checks that context
            code, msg = mod.check(path, "ctx-missing", now="2026-12-01T01:51:42Z")
            # Then it refuses an absent launch row
            self.assertEqual(1, code)
            self.assertIn("no launch row", msg)

    def test_refuses_probe_older_than_sixty_minutes(self):
        # Given a launch row whose probe is more than 60 minutes before ts
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            self.write_row(
                path, seat="grok", context="ctx-stale", ts="2026-12-01T01:51:42Z",
                probe_taken_at="2026-11-30T22:44:43Z", outcome="launched",
            )
            # When the guard checks it
            code, msg = mod.check(path, "ctx-stale", now="2026-12-01T01:51:42Z")
            # Then it refuses the pre-start probe
            self.assertEqual(1, code)
            self.assertIn("probe older than 60 minutes", msg)

    def test_accepts_fresh_probe_with_launch_row(self):
        # Given a launch row whose probe is 10 minutes before ts
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            self.write_row(
                path, seat="muse", context="ctx-ok", ts="2026-12-01T02:10:00Z",
                probe_taken_at="2026-12-01T02:00:00Z", outcome="launched",
            )
            # When the guard checks it
            code, msg = mod.check(path, "ctx-ok", now="2026-12-01T02:10:00Z")
            # Then it accepts
            self.assertEqual(0, code)
            self.assertIn("ok", msg)


if __name__ == "__main__":
    unittest.main()
