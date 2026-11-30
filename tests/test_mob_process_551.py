"""Card 551: the retro Cards audit maximum counts open board cards, not only closed issues."""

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


class MobProcess551(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.root = Path(self._tmpdir.name)
        (self.root / "docs" / "retros").mkdir(parents=True)
        (self.root / "board").mkdir()
        (self.root / ".mob" / "records").mkdir(parents=True)
        legacy = {"schema": 1, "decision": "D134", "cutoff": "2026-10-01T00:00:00Z",
                  "cards": [], "cards_sha256": mob.cards_hash([])}
        (self.root / ".mob" / "records" / "LEGACY.json").write_text(json.dumps(legacy), encoding="utf-8")
        (self.root / "docs" / "decisions" / "process-and-staffing.md").parent.mkdir(parents=True, exist_ok=True)
        (self.root / "docs" / "decisions" / "process-and-staffing.md").write_text(
            f"D134 sha256 of the list: {mob.cards_hash([])}\n", encoding="utf-8")
        self.issues = [make_issue(n) for n in range(1, 468)]

    def _maximum(self):
        return mob.retro_cards_audit_maximum(self.root, self.issues)

    def test_criterion_1_open_card_retro_not_over_limit(self):
        # Given board/536 and a retro naming 536
        (self.root / "board" / "536-some-card.md").write_text("# x\n", encoding="utf-8")
        retro = self.root / "docs" / "retros" / "card-536.md"
        retro.write_text("Cards: 536\n", encoding="utf-8")
        # When retro_cards runs with the audit maximum
        _found, errors = mob.retro_cards(self.root, [retro], self._maximum())
        # Then no exceeds-the-audit-maximum error
        self.assertFalse(any("exceeds the audit maximum" in e for e in errors), errors)

    def test_criterion_2_limit_is_highest_board_plus_fifty(self):
        # Given highest board 548
        (self.root / "board" / "548-x.md").write_text("# x\n", encoding="utf-8")
        maximum = self._maximum()
        self.assertEqual(maximum, 598)
        ok = self.root / "docs" / "retros" / "ok.md"
        ok.write_text("Cards: 598\n", encoding="utf-8")
        bad = self.root / "docs" / "retros" / "bad.md"
        bad.write_text("Cards: 599\n", encoding="utf-8")
        _f1, e1 = mob.retro_cards(self.root, [ok], maximum)
        self.assertEqual(e1, [])
        _f2, e2 = mob.retro_cards(self.root, [bad], maximum)
        self.assertEqual(len(e2), 1)
        self.assertIn("Cards number 599 exceeds the audit maximum 598", e2[0])

    def test_criterion_3_empty_board_uses_closed_only(self):
        # Given no board files
        maximum = self._maximum()
        self.assertEqual(maximum, 517)
        ok = self.root / "docs" / "retros" / "ok.md"
        ok.write_text("Cards: 517\n", encoding="utf-8")
        bad = self.root / "docs" / "retros" / "bad.md"
        bad.write_text("Cards: 518\n", encoding="utf-8")
        _f1, e1 = mob.retro_cards(self.root, [ok], maximum)
        self.assertEqual(e1, [])
        _f2, e2 = mob.retro_cards(self.root, [bad], maximum)
        self.assertIn("exceeds the audit maximum 517", e2[0])


if __name__ == "__main__":
    unittest.main()