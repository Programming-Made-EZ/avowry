import importlib.util, json, subprocess, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check-seat-started-after-launch-commit.py"


def load_mod():
    spec = importlib.util.spec_from_file_location("check_seat_started_after_launch_commit", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class SeatStartedAfterLaunchCommitTests(unittest.TestCase):
    def setUp(self):
        if not SCRIPT.is_file():
            raise FileNotFoundError("scripts/check-seat-started-after-launch-commit.py is missing")
        self.mod = load_mod()
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.git("init", "-b", "main")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")

    def tearDown(self):
        self.temp.cleanup()

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.root, check=True, capture_output=True, text=True, encoding="utf-8"
        ).stdout.strip()

    def write_launch(self, context, ts):
        path = self.root / ".mob/records/seat-use.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        row = {
            "seat": "copilot",
            "role": "developer",
            "context": context,
            "card": "556",
            "ts": ts,
            "probe_taken_at": "2026-12-01T02:40:48Z",
            "outcome": "launched",
        }
        path.write_text(json.dumps(row) + "\n", encoding="utf-8")
        self.git("add", ".mob/records/seat-use.jsonl")
        self.git("commit", "-m", "launch row " + context)
        return self.git("rev-parse", "HEAD")

    def test_refuses_process_start_before_launch_row_commit(self):
        # Given a launch row already on HEAD
        self.write_launch("ctx-early", "2026-12-01T02:45:58Z")
        # When a process start is stamped before that commit
        code, msg = self.mod.check(self.root, "ctx-early", started_at="2026-12-01T02:46:00Z")
        # Then it refuses a start that predates the launch-row commit
        self.assertEqual(1, code)
        self.assertIn("started before launch-row commit", msg)

    def test_accepts_process_start_after_launch_row_commit(self):
        # Given a launch row already on HEAD
        self.write_launch("ctx-ok", "2026-12-01T02:45:58Z")
        # When the process starts after that commit
        code, msg = self.mod.check(self.root, "ctx-ok", started_at="2099-01-01T00:00:01Z")
        # Then it accepts
        self.assertEqual(0, code)
        self.assertIn("ok", msg)

    def test_accepts_not_started_when_launch_row_ts_precedes_commit(self):
        # Given a launch row whose ts is before the commit that first contains it
        self.write_launch("ctx-idle", "2026-12-01T02:45:58Z")
        # When no process has started
        code, msg = self.mod.check(self.root, "ctx-idle", started_at=None)
        # Then it accepts: the row ts is write time, not a process start
        self.assertEqual(0, code)
        self.assertIn("not started", msg)

    def test_refuses_missing_launch_row_on_head(self):
        # Given a repository with no launch row for the context
        (self.root / "README").write_text("x\n", encoding="utf-8")
        self.git("add", "README")
        self.git("commit", "-m", "base")
        # When the guard checks that context
        code, msg = self.mod.check(self.root, "ctx-missing", started_at=None)
        # Then it refuses
        self.assertEqual(1, code)
        self.assertIn("no launch row", msg)


if __name__ == "__main__":
    unittest.main()
