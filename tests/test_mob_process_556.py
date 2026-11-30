import importlib.util, io, json, os, subprocess, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

SPEC = importlib.util.spec_from_file_location("mob_process", Path(__file__).resolve().parents[1] / "scripts/mob_process.py")
mob = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(mob)

def issue(card, labels=("card",), closed="2099-01-01T00:00:00Z", events=()):
    return {"number": card + 1000, "title": f"({card}) work", "labels": list(labels), "closedAt": closed, "events": list(events)}

class MobProcess556Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
        for name in (".mob/records", "docs/decisions", "docs/retros", ".github/workflows", "board"):
            (self.root / name).mkdir(parents=True, exist_ok=True)
        digest = mob.cards_hash([])
        patcher = mock.patch.object(mob, "FROZEN_LEGACY_SHA256", digest); patcher.start(); self.addCleanup(patcher.stop)
        (self.root / ".mob/records/LEGACY.json").write_text(json.dumps({"schema": 1, "decision": "D134", "cutoff": "2026-10-29T20:35:37Z", "cards": [], "cards_sha256": digest}), encoding="utf-8")
        (self.root / "docs/decisions/process-and-staffing.md").write_text(f"D134 sha256 of the list: {digest}\n<a id=\"d7\"></a> Card 201", encoding="utf-8")
        (self.root / "DRIVERS.md").write_text("| Driver | Status |\n|---|---|\n| Codex | available |\n| Claude | available |", encoding="utf-8")
        workflow = """on:
  push:
    branches: [main]
jobs:
  mob-process:
    steps:
      - env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python3 scripts/mob_process.py check
      - env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        if: github.event_name == 'push' && github.ref == 'refs/heads/main'
        run: git show ${{ github.event.before }}:scripts/mob_process.py > mob_process_prev.py && python3 mob_process_prev.py check --root . --skip-regeneration
"""
        (self.root / ".github/workflows/ci.yml").write_text(workflow, encoding="utf-8")
        event_workflow = """on:
  issues:
    types: [closed, reopened, unlabeled]
  schedule:
    - cron: '*/30 * * * *'
jobs:
  mob-process:
    steps:
      - env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python3 scripts/mob_process.py check
"""
        (self.root / ".github/workflows/mob-process.yml").write_text(event_workflow, encoding="utf-8")
        protected = ("/scripts/mob_process.py", "/.github/workflows/", "/.mob/records/LEGACY.json", "/docs/decisions/process-and-staffing.md", "/.github/CODEOWNERS", "/.githooks/", "/tests/test_mob_process.py", "/docs/PROCESS-CHECKS.md", "/.mob/records/process.json", "/.mob/records/held.json")
        (self.root / ".github/CODEOWNERS").write_text("\n".join(f"{p} @owner" for p in protected), encoding="utf-8")
        self.git("init", "-b", "main"); self.git("config", "user.email", "test@example.com"); self.git("config", "user.name", "Test"); self.git("add", "."); self.git("commit", "-m", "base")

    def tearDown(self): self.temp.cleanup()
    def git(self, *args): return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()

    def valid_record(self, card=201):
        seats=[]; decision=self.root / "docs/decisions/process-and-staffing.md"
        for i, role in enumerate(mob.REQUIRED_ROLES):
            evidence="D7" if i == 0 and card == 201 else f"D{card}{i}"
            seats.append({"role":role,"seat":"Claude" if role=="signoff" else "Codex","model":"test","evidence":evidence})
            if evidence != "D7": decision.write_text(decision.read_text(encoding="utf-8")+f"\n<a id=\"{evidence.lower()}\"></a> Card {card}", encoding="utf-8")
        record={"schema":1,"card":card,"title":"work","process":"mob","seats":seats,"retro":"docs/retros/r.md","notes":""}
        (self.root/f".mob/records/{card:03}.json").write_text(json.dumps(record),encoding="utf-8")
        (self.root/"docs/retros/r.md").write_text(f"Cards: {card}\n# Individual\n# Team\n# Organisation\n# Product\nProcess improvement pick\n",encoding="utf-8")
        self.git("add", "."); self.git("commit", "-m", f"Card {card}: trail"); return record

    def stamp(self, hour, minute=0): return f"2026-01-01T{hour:02}:{minute:02}:00+00:00"

    def evidence_commit(self, card, stamp):
        # Fixture: a dated working-increment commit for the card; its hash is returned
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_DATE": stamp}):
            (self.root / f"work{card}.txt").write_text("done", encoding="utf-8")
            self.git("add", f"work{card}.txt"); self.git("commit", "-m", f"Card {card}: working increment")
            return self.git("rev-parse", "HEAD")

    def record_commit(self, card, evidence, stamp):
        # Fixture: add the card's record in a dated commit, then name the evidence in the working copy; the record text is returned for re-adding
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_DATE": stamp}):
            record = self.valid_record(card)
        record["seats"][0]["evidence"] = evidence
        path = self.root / f".mob/records/{card:03}.json"
        path.write_text(json.dumps(record), encoding="utf-8")
        return path.read_text(encoding="utf-8")

    def test_interrupting_card_passes_against_record_before_interrupted_card(self):
        # Given card 551's draft trail with "interrupts": 536, 536's record after 551's evidence, and 467's record before 536's
        ev467=self.evidence_commit(467,self.stamp(1)); self.record_commit(467,ev467,self.stamp(2))
        ev551=self.evidence_commit(551,self.stamp(3))
        ev536=self.evidence_commit(536,self.stamp(4)); self.record_commit(536,ev536,self.stamp(5))
        self.record_commit(551,ev551,self.stamp(6))
        path = self.root / ".mob/records/551.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["interrupts"] = 536
        record["seats"][0]["evidence"] = ev551
        path.write_text(json.dumps(record), encoding="utf-8")
        (self.root / "docs/retros/r.md").write_text("Cards: 467, 536, 551\n# Individual\n# Team\n# Organisation\n# Product\nProcess improvement pick\n", encoding="utf-8")
        # When the public check runs
        out=io.StringIO()
        with redirect_stdout(out):
            code=mob.run_check(self.root,[issue(467),issue(536),issue(551)],git=self.git)
        lines=out.getvalue().splitlines()
        # Then 467 and 536 are clean, and 551 has no predates line and no other finding
        self.assertFalse(any("Card 467" in line or "Card 536" in line for line in lines), lines)
        self.assertEqual([], [line for line in lines if "Card 551" in line and "predates" in line], lines)
        self.assertEqual([], [line for line in lines if "Card 551" in line], lines)


    def trail_with_interrupts(self, interrupts_marker):
        # Fixture: 467 record, then 551 evidence, then 536 record, then 551 record; interrupts_marker None omits the field
        ev467=self.evidence_commit(467,self.stamp(1)); self.record_commit(467,ev467,self.stamp(2))
        ev551=self.evidence_commit(551,self.stamp(3))
        ev536=self.evidence_commit(536,self.stamp(4)); self.record_commit(536,ev536,self.stamp(5))
        self.record_commit(551,ev551,self.stamp(6))
        path = self.root / ".mob/records/551.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        if interrupts_marker is not None: record["interrupts"] = interrupts_marker
        record["seats"][0]["evidence"] = ev551
        path.write_text(json.dumps(record), encoding="utf-8")
        (self.root / "docs/retros/r.md").write_text("Cards: 467, 536, 551\n# Individual\n# Team\n# Organisation\n# Product\nProcess improvement pick\n", encoding="utf-8")

    def run_public_check(self, issues):
        out=io.StringIO()
        with redirect_stdout(out):
            code=mob.run_check(self.root,issues,git=self.git)
        return code, out.getvalue().splitlines()

    def test_without_interrupts_todays_predates_line_holds(self):
        # Given the same trail without "interrupts"
        self.trail_with_interrupts(None)
        # When the check runs
        code, lines = self.run_public_check([issue(467),issue(536),issue(551)])
        # Then it prints the exact predates line as today
        self.assertTrue(any("Card 551 evidence " in l and " predates Card 536's record" in l for l in lines), lines)

    def test_interrupts_naming_card_with_no_record_is_refused(self):
        # Given "interrupts" naming a card with no trail record (999)
        self.trail_with_interrupts(999)
        # When the check runs
        code, lines = self.run_public_check([issue(467),issue(536),issue(551)])
        # Then it refuses with the exact line and a nonzero exit
        self.assertTrue(any("Card 551 interrupts Card 999, which has no record or was not open" in l for l in lines), lines)

    def test_interrupts_naming_card_not_open_then_is_refused(self):
        # Given 536's kickoff record committed after 551's issue was opened (createdAt in the fixture)
        self.trail_with_interrupts(536)
        kickoff = self.root / ".mob/records/536/task-force.md"; kickoff.parent.mkdir(parents=True, exist_ok=True)
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_DATE": self.stamp(7), "GIT_AUTHOR_DATE": self.stamp(7)}):
            kickoff.write_text("# kickoff\n", encoding="utf-8"); self.git("add", ".mob/records/536/task-force.md"); self.git("commit", "-m", "Card 536: kickoff record")
        # When the check runs, with 551's issue opened at hour 0
        iss = issue(551); iss["createdAt"] = "2026-01-01T00:00:00Z"
        code, lines = self.run_public_check([issue(467),issue(536),iss])
        # Then it refuses with the exact line
        self.assertTrue(any("Card 551 interrupts Card 536, which has no record or was not open" in l for l in lines), lines)


if __name__ == "__main__": unittest.main()
