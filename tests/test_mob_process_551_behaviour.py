"""Card 551 behavioural red: the public check's output pins the three acceptance criteria."""

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import mob_process as mob  # noqa: E402

os.environ.setdefault("GIT_CONFIG_GLOBAL", os.devnull)
os.environ.setdefault("GIT_CONFIG_NOSYSTEM", "1")


def make_issue(number):
    return {"number": number, "labels": [{"name": "card"}], "closedAt": "2026-11-01T00:00:00Z",
            "events": ({"event": "labeled", "label": {"name": "card"}},)}


class MobProcess551Behaviour(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.root = Path(self._tmpdir.name)
        (self.root / "docs" / "retros").mkdir(parents=True)
        (self.root / "board").mkdir()
        (self.root / ".mob" / "records").mkdir(parents=True)
        digest = mob.cards_hash([])
        legacy = {"schema": 1, "decision": "D134", "cutoff": "2026-10-01T00:00:00Z",
                  "cards": [], "cards_sha256": digest}
        (self.root / ".mob" / "records" / "LEGACY.json").write_text(json.dumps(legacy), encoding="utf-8")
        (self.root / "docs" / "decisions").mkdir(parents=True, exist_ok=True)
        (self.root / "docs" / "decisions" / "process-and-staffing.md").write_text(
            f"D134 sha256 of the list: {digest}\n", encoding="utf-8")
        self.issues = [make_issue(n) for n in range(1, 468)]
        self.git = lambda *args: ""

    def run_check_lines(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            mob.run_check(self.root, self.issues, git=self.git)
        return out.getvalue().splitlines()

    def exceeds_messages(self, lines):
        found = []
        for line in lines:
            if "exceeds the audit maximum" not in line:
                continue
            marker = "Cards number"
            found.append(line[line.index(marker):] if marker in line else line)
        return found

    def test_criterion_1_open_card_retro_not_over_limit(self):
        # Given closed issues up to 467, board/536-some-card.md, and a retro whose Cards line is 536
        # (criterion 1: an open card's retro passes)
        (self.root / "board" / "536-some-card.md").write_text("# x\n", encoding="utf-8")
        (self.root / "docs" / "retros" / "card-536.md").write_text("Cards: 536\n", encoding="utf-8")
        # When run_check runs
        messages = self.exceeds_messages(self.run_check_lines())
        # Then it prints no "exceeds the audit maximum" line for that retro
        self.assertEqual([], messages)

    def test_criterion_2_limit_is_highest_board_plus_fifty(self):
        # Given the highest closed issue 467 and the highest board file 548
        # (criterion 2: the limit is the highest card on the board or closed, plus 50)
        (self.root / "board" / "548-x.md").write_text("# x\n", encoding="utf-8")
        (self.root / "docs" / "retros" / "ok.md").write_text("Cards: 598\n", encoding="utf-8")
        (self.root / "docs" / "retros" / "bad.md").write_text("Cards: 599\n", encoding="utf-8")
        # When retros name cards 598 and 599
        messages = self.exceeds_messages(self.run_check_lines())
        # Then 598 passes and 599 is refused with "Cards number 599 exceeds the audit maximum 598"
        self.assertFalse(any(m.startswith("Cards number 598 exceeds") for m in messages), messages)
        self.assertIn("Cards number 599 exceeds the audit maximum 598", messages)

    def test_criterion_3_empty_board_uses_closed_only(self):
        # Given an empty board folder (criterion 3: no board files)
        (self.root / "docs" / "retros" / "ok.md").write_text("Cards: 517\n", encoding="utf-8")
        (self.root / "docs" / "retros" / "bad.md").write_text("Cards: 518\n", encoding="utf-8")
        # When the check runs
        messages = self.exceeds_messages(self.run_check_lines())
        # Then 517 passes and 518 gives "exceeds the audit maximum 517"
        self.assertFalse(any(m.startswith("Cards number 517 exceeds") for m in messages), messages)
        self.assertTrue(any("exceeds the audit maximum 517" in m for m in messages), messages)


if __name__ == "__main__":
    unittest.main()
