import importlib.util, subprocess, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check-red-before-green.py"


def load_mod():
    spec = importlib.util.spec_from_file_location("check_red_before_green", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class RedBeforeGreenTests(unittest.TestCase):
    def setUp(self):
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

    def commit_paths(self, message, files):
        for rel, content in files.items():
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            self.git("add", rel)
        self.git("commit", "-m", message)
        return self.git("rev-parse", "HEAD")

    def test_refuses_commit_that_changes_tests_and_production(self):
        # Given a repo with a production file and a test file
        self.commit_paths("base", {
            "scripts/foo.py": "x = 1\n",
            "tests/test_foo.py": "def test_a():\n    pass\n",
        })
        # When one commit changes both
        sha = self.commit_paths("both", {
            "scripts/foo.py": "x = 2\n",
            "tests/test_foo.py": "def test_a():\n    pass\ndef test_b():\n    pass\n",
        })
        code, msg = self.mod.check(self.root, sha)
        # Then it refuses the combined RED/GREEN commit
        self.assertEqual(1, code)
        self.assertIn("tests and production", msg)

    def test_accepts_tests_only_commit(self):
        # Given a repo with production and tests
        self.commit_paths("base", {
            "scripts/foo.py": "x = 1\n",
            "tests/test_foo.py": "def test_a():\n    pass\n",
        })
        # When a commit adds only a test
        sha = self.commit_paths("red", {
            "tests/test_foo.py": "def test_a():\n    pass\ndef test_b():\n    pass\n",
        })
        code, msg = self.mod.check(self.root, sha)
        # Then it accepts
        self.assertEqual(0, code)

    def test_accepts_production_only_commit(self):
        # Given a repo with production and tests
        self.commit_paths("base", {
            "scripts/foo.py": "x = 1\n",
            "tests/test_foo.py": "def test_a():\n    pass\n",
        })
        # When a commit changes only production
        sha = self.commit_paths("green", {"scripts/foo.py": "x = 2\n"})
        code, msg = self.mod.check(self.root, sha)
        # Then it accepts
        self.assertEqual(0, code)


if __name__ == "__main__":
    unittest.main()
