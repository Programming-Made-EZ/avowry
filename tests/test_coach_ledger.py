import importlib.util, json, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check-coach-ledger.py"


def load_mod():
    spec = importlib.util.spec_from_file_location("check_coach_ledger", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class CoachLedgerTests(unittest.TestCase):
    def setUp(self):
        if not SCRIPT.is_file():
            raise FileNotFoundError("scripts/check-coach-ledger.py is missing")
        self.mod = load_mod()
        self.temp = tempfile.TemporaryDirectory()
        self.coach = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_salvage_recovers_extra_brace_and_raw_newlines(self):
        # Given a findings.json with an extra closing brace and a raw newline in evidence
        broken = (
            '[\n'
            '  {"id": "AC-049", "evidence": "line1\nline2", "status": "resolved"},\n'
            '  },\n'
            '  {"id": "AC-050", "evidence": "ok", "status": "open"}\n'
            ']\n'
        )
        # When the salvage reconstructs the array
        rows = self.mod.salvage_findings_text(broken)
        # Then both findings survive and the evidence keeps the inner newline
        self.assertEqual(["AC-049", "AC-050"], [row["id"] for row in rows])
        self.assertIn("line1", rows[0]["evidence"])
        self.assertIn("line2", rows[0]["evidence"])

    def test_repair_merges_pending_without_dropping_history(self):
        # Given a broken canonical ledger and a pending file with later ids
        broken = (
            '[\n'
            '  {"id": "AC-049", "verdict": "FAIL", "status": "resolved", "evidence": "old"},\n'
            '  },\n'
            '  {"id": "AC-050", "verdict": "WARN", "status": "open", "evidence": "later"}\n'
            ']\n'
        )
        (self.coach / "findings.json").write_text(broken, encoding="utf-8")
        pending = [
            {"id": "AC-357", "verdict": "WARN", "status": "open", "evidence": "malformed"},
            {"id": "AC-050", "status": "resolved", "resolved_by": "coach"},
        ]
        (self.coach / "findings-pending.json").write_text(
            json.dumps(pending, indent=2) + "\n", encoding="utf-8"
        )
        extra = [
            {"id": "AC-357", "verdict": "FAIL", "checklist": "CC-015"},
            {"id": "AC-358", "verdict": "FAIL", "status": "open", "evidence": "stale probe"},
        ]
        # When the ledger is repaired
        ok = self.mod.repair_findings_ledger(self.coach, extra_incoming=extra)
        # Then findings.json parses, every historical id remains, pending is merged, and extras land
        self.assertTrue(ok)
        rows = json.loads((self.coach / "findings.json").read_text(encoding="utf-8"))
        by_id = {row["id"]: row for row in rows}
        self.assertEqual(["AC-049", "AC-050", "AC-357", "AC-358"], [row["id"] for row in rows])
        self.assertEqual("old", by_id["AC-049"]["evidence"])
        self.assertEqual("resolved", by_id["AC-050"]["status"])
        self.assertEqual("later", by_id["AC-050"]["evidence"])
        self.assertEqual("FAIL", by_id["AC-357"]["verdict"])
        self.assertEqual("malformed", by_id["AC-357"]["evidence"])
        self.assertEqual("FAIL", by_id["AC-358"]["verdict"])
        self.assertEqual([], json.loads((self.coach / "findings-pending.json").read_text(encoding="utf-8")))

    def test_check_refuses_malformed_findings(self):
        # Given a coach dir whose findings.json does not parse
        (self.coach / "findings.json").write_text(
            '[\n  {"id": "AC-049"}\n  },\n  {"id": "AC-050"}\n]\n', encoding="utf-8"
        )
        (self.coach / "findings-pending.json").write_text("[]\n", encoding="utf-8")
        (self.coach / "audits.jsonl").write_text(
            '{"card":556,"audited_utc":"2026-12-01T03:31:33Z","verdict":"FAIL"}\n',
            encoding="utf-8",
        )
        (self.coach / "state.json").write_text(
            '{"last_audited_line": 403, "last_audit_utc": "2026-12-01T03:31:33Z"}\n',
            encoding="utf-8",
        )
        (self.coach / "latest.md").write_text("# avowry-coach latest: FAIL\n", encoding="utf-8")
        # When the integrity check runs
        code, msg = self.mod.check(self.coach)
        # Then it refuses
        self.assertEqual(1, code)
        self.assertIn("malformed", msg)

    def test_check_accepts_repaired_ledger(self):
        # Given a repaired canonical ledger with pending merged and an audit for the state line
        rows = [
            {"id": "AC-049", "verdict": "FAIL", "status": "resolved"},
            {"id": "AC-357", "verdict": "FAIL", "status": "open"},
            {"id": "AC-358", "verdict": "FAIL", "status": "open"},
        ]
        (self.coach / "findings.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        (self.coach / "findings-pending.json").write_text("[]\n", encoding="utf-8")
        (self.coach / "audits.jsonl").write_text(
            '{"card":556,"audited_utc":"2026-12-01T03:31:33Z","verdict":"FAIL","note":"Line 403"}\n',
            encoding="utf-8",
        )
        (self.coach / "state.json").write_text(
            '{"last_audited_line": 403, "last_audit_utc": "2026-12-01T03:31:33Z"}\n',
            encoding="utf-8",
        )
        (self.coach / "latest.md").write_text(
            "# Avowry coach latest\n- Overall: FAIL\n- Open FAIL ids: AC-357, AC-358\n",
            encoding="utf-8",
        )
        # When the integrity check runs
        code, msg = self.mod.check(self.coach)
        # Then it accepts
        self.assertEqual(0, code)
        self.assertIn("ok", msg)


if __name__ == "__main__":
    unittest.main()
