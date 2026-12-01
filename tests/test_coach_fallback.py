import importlib.util, json, os, sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock

SPEC = importlib.util.spec_from_file_location("coach_fallback", Path(__file__).resolve().parents[1] / "scripts/coach/coach_fallback.py")
fb = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(fb)


class CoachFallbackTests(unittest.TestCase):
    # Criterion 1: an account-wide limit goes straight to the LRU non-Claude coach
    def test_five_hour_limit_skips_sonnet(self):
        # Given a Claude launch output that says it hit the 5-hour limit
        out = "You've hit your 5-hour limit · resets 9pm"
        # When the wake classifies it
        step = fb.next_step_after_claude(out)
        # Then it goes straight to the non-Claude fallback, never to sonnet
        self.assertEqual("fallback", step)

    def test_weekly_limit_skips_sonnet(self):
        # Given a weekly-limit output (account-wide, like the 5-hour limit)
        out = "You've hit your weekly limit · resets Dec 1, 10pm"
        # When classified
        step = fb.next_step_after_claude(out)
        # Then straight to fallback
        self.assertEqual("fallback", step)

    def test_lru_pick_excludes_and_orders(self):
        # Given probes where codex, grok and agy are ok, and launches where codex was used least recently
        probes = {"codex": {"ok": True}, "grok": {"ok": True}, "agy": {"ok": True},
                  "claude": {"ok": True}, "qwen": {"ok": True}, "muse": {"ok": True}, "copilot": {"ok": False}}
        launches = [{"seat": "grok", "ts": "2026-11-30T10:00:00Z"}, {"seat": "agy", "ts": "2026-11-30T11:00:00Z"},
                    {"seat": "codex", "ts": "2026-11-30T09:00:00Z"}]
        # When the coach service is picked, excluding the facilitator's service (muse)
        order = fb.pick_order(probes, launches, facilitator_service="muse")
        # Then codex is first (least recently used), claude/qwen/muse/copilot never appear, codex stays eligible (no --write rule),
        # and grok/agy are skipped because they have no read-tool coach launcher in launch_argv
        self.assertEqual("codex", order[0])
        self.assertEqual(["codex"], order)

    def test_launch_argv_shapes(self):
        # Given the coach folder and brief
        coach_dir, brief = "COACHDIR", "BRIEF.md"
        # When each supported service's argv is built
        muse = fb.launch_argv("muse", coach_dir, brief)
        codex = fb.launch_argv("codex", coach_dir, brief)
        cursor = fb.launch_argv("cursor", coach_dir, brief)
        # Then muse is sandboxed with approvals off, codex is read-only, cursor is ask mode, and an unknown service gets no launch
        self.assertIn("--approval-mode", muse); self.assertIn("never", muse)
        self.assertIn("--disable-request-user-input", muse); self.assertNotIn("--disable-sandbox", muse)
        self.assertIn("read-only", codex)
        self.assertIn("ask", cursor)
        self.assertIsNone(fb.launch_argv("qwen", coach_dir, brief))

    def test_codex_adapter_uses_repo_dir_not_cwd(self):
        # Given wake-coach.ps1 has Set-Location'd to the coach folder, so cwd is not the repo
        repo = Path(tempfile.mkdtemp()) / "phrase-lang"
        # When the Codex argv is built with an explicit repo_dir
        argv = fb.launch_argv("codex", "COACHDIR", "BRIEF.md", repo_dir=str(repo))
        # Then the adapter path is under the repo, never under the coach folder
        self.assertEqual(str(repo / ".mob" / "records" / "162" / "codex_stdin_adapter.py"), argv[1])
        self.assertNotIn(".mob-coach", argv[1])

    def test_nonzero_rc_without_verdict_tries_next_candidate(self):
        # Given Codex starts but the adapter path is wrong, so python exits 2 with no COACH VERDICT
        probes = {"codex": {"ok": True}}
        def runner(argv, timeout, stdin_text=None):
            return 2, "can't open file 'C:\\x\\.mob-coach\\avowry\\.mob\\records\\162\\codex_stdin_adapter.py'", False
        # When the fallback runs
        result = fb.run_fallback(probes, [], facilitator_service="grok", coach_dir=".", brief_file="b",
                                 runner=runner, repo_dir=".")
        # Then it is not reported as a successful coach run
        self.assertEqual(3, result["exit"])
        self.assertIn("without a coach verdict", result["reason"])

    def test_coach_launch_row_written(self):
        # Given a temp seat-use file
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            # When a coach launch row is appended
            fb.append_coach_launch_row(path, "codex", "gpt-5.6-sol", "2026-11-30T19:00:00Z", "fallback after weekly limit")
            # Then the row carries role coach and the service
            row = json.loads(path.read_text(encoding="utf-8").strip())
            self.assertEqual("coach", row["role"]); self.assertEqual("codex", row["seat"])

    # Criterion 2: a model-specific limit tries the smaller Claude model first
    def test_model_specific_limit_tries_sonnet_first(self):
        # Given an Opus output naming a model-specific limit (not the 5-hour limit)
        out = "claude-opus-5-5 model limit reached for this model; try again later"
        # When classified
        step = fb.next_step_after_claude(out)
        # Then sonnet is tried before any other service
        self.assertEqual("sonnet", step)

    def test_no_limit_text_means_no_fallback(self):
        # Given a normal launch output
        # When classified
        step = fb.next_step_after_claude("session started ok")
        # Then no fallback step is taken
        self.assertEqual("none", step)

    def test_blocked_session_without_limit_text_falls_back(self):
        # Given a Claude copy that started already blocked, with no 'limit' in the launch stdout
        # When the wrapper looks at launch text plus the live session state
        # Then it still goes to the non-Claude fallback, and a healthy idle session does not
        self.assertTrue(fb.should_run_fallback("backgrounded copy started as 6b0c0af9", "blocked"))
        self.assertFalse(fb.should_run_fallback("session started ok", "idle"))
        self.assertFalse(fb.should_run_fallback("claude-opus-5-5 model limit reached", "blocked"))

    # Criterion 3: a hang or no candidate ends with a reason, never a block
    def test_hung_process_stopped_at_timeout(self):
        # Given a process that never returns
        argv = [sys.executable, "-c", "import time; time.sleep(30)"]
        # When it is run under a 1-second hard timeout
        started = time.monotonic()
        rc, out, timed_out = fb.run_hard_timeout(argv, 1)
        elapsed = time.monotonic() - started
        # Then it is stopped by its PID at the timeout and the call returns promptly
        self.assertTrue(timed_out); self.assertLess(elapsed, 15)

    def test_no_candidate_ends_with_reason(self):
        # Given no eligible service at all
        probes = {"claude": {"ok": True}, "qwen": {"ok": True}}
        # When the fallback runs
        result = fb.run_fallback(probes, [], facilitator_service="muse", coach_dir=".", brief_file="b", runner=lambda a, t: (0, "", False))
        # Then it ends with exit-3 semantics and a stated reason, not a FAIL
        self.assertEqual(3, result["exit"]); self.assertIn("no eligible", result["reason"])

    def test_inbox_pending_flushed(self):
        # Given a sandboxed coach's inbox-pending.md in the coach folder and the real inbox
        with tempfile.TemporaryDirectory() as td:
            coach_dir = Path(td) / "coach"; coach_dir.mkdir()
            (coach_dir / "inbox-pending.md").write_text("### COACH FINDING: test entry\n", encoding="utf-8")
            inbox = Path(td) / "inbox.md"; inbox.write_text("## OPEN\n\n## ACKNOWLEDGED\n", encoding="utf-8")
            # When the unsandboxed wrapper flushes it
            flushed = fb.flush_inbox_pending(coach_dir, inbox)
            # Then the entry lands in the inbox and the pending file is emptied
            self.assertTrue(flushed)
            self.assertIn("COACH FINDING: test entry", inbox.read_text(encoding="utf-8"))
            self.assertEqual("", (coach_dir / "inbox-pending.md").read_text(encoding="utf-8"))

    def test_apply_fallback_outputs_writes_latest_md_with_service_and_model(self):
        # Given a read-only fallback coach reply that cannot write the coach folder
        sample = """
## latest.md text that would have been written

```markdown
# avowry-coach latest: FAIL
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
- Open FAILs: AC-334.
```

## findings.json additions that would have been written

```json
[{"id": "AC-334", "verdict": "FAIL", "status": "open"}]
```

## state.json text that would have been written

```json
{"last_audited_line": 358, "last_audit_utc": "2026-11-30T19:15:14Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
```

COACH VERDICT FAIL 556-red-1 open-FAILs=AC-334
"""
        with tempfile.TemporaryDirectory() as td:
            coach_dir = Path(td)
            (coach_dir / "findings.json").write_text("[]\n", encoding="utf-8")
            (coach_dir / "2026-11-30.md").write_text("# report\n", encoding="utf-8")
            (coach_dir / "audits.jsonl").write_text("", encoding="utf-8")
            # When the unsandboxed wrapper applies the reply
            applied = fb.apply_fallback_outputs(coach_dir, sample)
            # Then latest.md names the service and model, findings and state are written, and the verdict is FAIL
            latest = (coach_dir / "latest.md").read_text(encoding="utf-8")
            self.assertTrue(applied)
            self.assertIn("OpenAI Codex", latest)
            self.assertIn("gpt-5.6-sol", latest)
            findings = json.loads((coach_dir / "findings.json").read_text(encoding="utf-8"))
            self.assertEqual("AC-334", findings[-1]["id"])
            state = json.loads((coach_dir / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(358, state["last_audited_line"])

    def test_apply_fallback_outputs_skips_broken_findings_json(self):
        # Given a coach folder whose findings.json is structurally invalid (extra closing brace)
        sample = """
## latest.md text that would have been written

```markdown
# avowry-coach latest: FAIL
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
- Open FAILs: AC-334.
```

## findings.json additions that would have been written

```json
[{"id": "AC-334", "verdict": "FAIL", "status": "open", "rule": "seats-rulings", "cycle_id": "556-red-1", "card": "556", "evidence": "launch rows after seats", "ts": "2026-11-30T19:15:14Z"}]
```

## state.json text that would have been written

```json
{"last_audited_line": 358, "last_audit_utc": "2026-11-30T19:15:14Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
```
"""
        with tempfile.TemporaryDirectory() as td:
            coach_dir = Path(td)
            broken = '[\n  {"id": "AC-049"}\n  },\n  {"id": "AC-050"}\n]\n'
            (coach_dir / "findings.json").write_text(broken, encoding="utf-8")
            # When the unsandboxed wrapper applies the reply
            applied = fb.apply_fallback_outputs(coach_dir, sample)
            # Then latest.md and state.json are written, findings.json is left untouched,
            # and the new FAIL lands in findings-pending.json plus inbox-pending.md
            self.assertTrue(applied)
            self.assertIn("OpenAI Codex", (coach_dir / "latest.md").read_text(encoding="utf-8"))
            self.assertEqual(broken, (coach_dir / "findings.json").read_text(encoding="utf-8"))
            pending = json.loads((coach_dir / "findings-pending.json").read_text(encoding="utf-8"))
            self.assertEqual("AC-334", pending[-1]["id"])
            state = json.loads((coach_dir / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(358, state["last_audited_line"])
            inbox = (coach_dir / "inbox-pending.md").read_text(encoding="utf-8")
            self.assertIn("AC-334", inbox)
            self.assertIn("COACH FINDING", inbox)

    def test_apply_skips_git_diff_fixture_and_reads_backtick_headings(self):
        # Given a live fallback reply that uses ## `latest.md` headings, then later
        # echoes our own tests as a git diff whose +## fixture headings would otherwise
        # win last-match and overwrite the real audit (card 548, live 12:18 PT apply)
        sample = """The audit remains FAIL.

## `latest.md`

```markdown
# avowry-coach latest: FAIL
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
- Open FAILs: AC-334, AC-335, AC-339, AC-340.
```

## `findings.json` additions

```json
[{"id": "AC-339", "verdict": "FAIL", "status": "open", "rule": "task-force", "cycle_id": "548-red", "card": "548", "evidence": "same-commit task-force", "ts": "2026-11-30T20:18:04Z"}]
```

## `state.json`

```json
{"last_audited_line":365,"last_audit_utc":"2026-11-30T20:18:04Z","coach_session":"fallback-openai-codex-gpt-5.6-sol"}
```

## `audits.jsonl` additions

```jsonl
{"card":"548","audited_utc":"2026-11-30T20:18:04Z","verdict":"FAIL","coach":"avowry-coach"}
```

## `2026-11-30.md` addition

```markdown
## 12:18 PT audit of cycle 548-apply: FAIL
```

## `inbox-pending.md`

```markdown
### 2026-11-30 12:18 PT COACH FINDING: task-force: AC-339
```

diff --git a/tests/test_coach_fallback.py b/tests/test_coach_fallback.py
+## latest.md text that would have been written
+
+```markdown
+# avowry-coach latest: FAIL
+- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
+- Open FAILs: AC-334.
+```
+
+## state.json text that would have been written
+
+```json
+{"last_audited_line": 358, "last_audit_utc": "2026-11-30T19:15:14Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
+```
"""
        with tempfile.TemporaryDirectory() as td:
            coach_dir = Path(td)
            (coach_dir / "findings.json").write_text(
                '[\n  {"id": "AC-049"}\n  },\n  {"id": "AC-050"}\n]\n', encoding="utf-8"
            )
            (coach_dir / "audits.jsonl").write_text("", encoding="utf-8")
            # When the unsandboxed wrapper applies the reply
            applied = fb.apply_fallback_outputs(coach_dir, sample)
            # Then the real 12:18 audit lands, not the +prefixed fixture, and state is line 365
            self.assertTrue(applied)
            latest = (coach_dir / "latest.md").read_text(encoding="utf-8")
            self.assertFalse(latest.lstrip().startswith("+"))
            self.assertIn("OpenAI Codex", latest)
            self.assertIn("gpt-5.6-sol", latest)
            self.assertIn("AC-339", latest)
            self.assertIn("AC-340", latest)
            state = json.loads((coach_dir / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(365, state["last_audited_line"])
            self.assertEqual("2026-11-30T20:18:04Z", state["last_audit_utc"])
            pending = json.loads((coach_dir / "findings-pending.json").read_text(encoding="utf-8"))
            self.assertEqual("AC-339", pending[-1]["id"])
            inbox = (coach_dir / "inbox-pending.md").read_text(encoding="utf-8")
            self.assertIn("AC-339", inbox)
            audits = (coach_dir / "audits.jsonl").read_text(encoding="utf-8")
            self.assertIn("2026-11-30T20:18:04Z", audits)
            stamp = time.strftime("%Y-%m-%d", time.gmtime())
            report = (coach_dir / f"{stamp}.md").read_text(encoding="utf-8")
            self.assertIn("12:18 PT audit", report)

    def test_extract_prefers_newer_audited_line_over_later_older_fence(self):
        # Given a fallback reply whose last latest.md fence is the older 12:18
        # audit (last_audited_line 365) after an earlier 12:36 fence (line 367)
        sample = """
## `latest.md`

```markdown
# avowry-coach latest: FAIL
- Time: 2026-11-30T20:36:18Z (12:36 PT, 2026-11-30).
- Cycles audited: 548-adapter-fix; lines 359-367.
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
```

## `state.json`

```json
{"last_audited_line": 367, "last_audit_utc": "2026-11-30T20:36:18Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
```

## `latest.md`

```markdown
# avowry-coach latest: FAIL
- Time: 2026-11-30T20:18:04Z (12:18 PT, 2026-11-30).
- Cycles audited: 548-apply; lines 359-365.
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
```

## `state.json`

```json
{"last_audited_line": 365, "last_audit_utc": "2026-11-30T20:18:04Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
```
"""
        # When extract_fenced chooses among the repeated fences
        latest = fb.extract_fenced(sample, "`latest.md`")
        state = fb.extract_fenced(sample, "`state.json`")
        # Then the 12:36 / line-367 audit wins, not the later 12:18 fence
        self.assertIn("12:36", latest)
        self.assertIn("359-367", latest)
        self.assertNotIn("12:18", latest)
        self.assertIn("367", state)
        self.assertNotIn("365", state)

    def test_apply_does_not_rewind_last_audited_line(self):
        # Given a coach folder already at line 367 and a later reply that
        # re-emits only the older 12:18 latest.md (live 12:51 PT regression)
        sample = """
## `latest.md`

```markdown
# avowry-coach latest: FAIL
- Time: 2026-11-30T20:18:04Z (12:18 PT, 2026-11-30).
- Cycles audited: 548-apply; lines 359-365.
- Fallback service/model: OpenAI Codex, gpt-5.6-sol.
```

## `state.json`

```json
{"last_audited_line": 365, "last_audit_utc": "2026-11-30T20:18:04Z", "coach_session": "fallback-openai-codex-gpt-5.6-sol"}
```
"""
        with tempfile.TemporaryDirectory() as td:
            coach_dir = Path(td)
            (coach_dir / "latest.md").write_text(
                "# avowry-coach latest: FAIL\n- Time: 2026-11-30T20:36:18Z (12:36 PT).\n",
                encoding="utf-8",
            )
            (coach_dir / "state.json").write_text(
                '{"last_audited_line": 367, "last_audit_utc": "2026-11-30T20:36:18Z", '
                '"coach_session": "fallback-openai-codex-gpt-5.6-sol"}\n',
                encoding="utf-8",
            )
            (coach_dir / "findings.json").write_text("[]\n", encoding="utf-8")
            # When the wrapper applies the older reply
            applied = fb.apply_fallback_outputs(coach_dir, sample)
            # Then latest.md and state.json stay at line 367
            self.assertTrue(applied)
            self.assertIn("12:36", (coach_dir / "latest.md").read_text(encoding="utf-8"))
            state = json.loads((coach_dir / "state.json").read_text(encoding="utf-8"))
            self.assertEqual(367, state["last_audited_line"])
            self.assertEqual("2026-11-30T20:36:18Z", state["last_audit_utc"])

    def test_build_fallback_brief_names_unaudited_cycles(self):
        # Given state.json at line 367 and a later 548-review cycle
        with tempfile.TemporaryDirectory() as td:
            coach = Path(td)
            (coach / "state.json").write_text(
                '{"last_audited_line": 367, "last_audit_utc": "2026-11-30T20:36:18Z"}\n',
                encoding="utf-8",
            )
            lines = ['{"cycle_id": "old", "sha": "aaaaaaa"}'] * 367
            lines.append('{"cycle_id": "548-review", "sha": "e136093"}')
            (coach / "cycles.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
            # When the fallback brief is built from live state
            brief = fb.build_fallback_brief(coach, head_sha="e136093")
            # Then it names the unaudited 548-review line and does not freeze 359-365
            self.assertIn("548-review", brief)
            self.assertIn("368", brief)
            self.assertIn("last_audited_line is 367", brief)
            self.assertIn("e136093", brief)
            self.assertNotIn("359 fac-muse", brief)

    def test_brief_does_not_claim_origin_equals_head_from_head_alone(self):
        # Given only a HEAD sha (origin/main was not read)
        with tempfile.TemporaryDirectory() as td:
            coach = Path(td)
            (coach / "state.json").write_text(
                '{"last_audited_line": 385}\n', encoding="utf-8"
            )
            (coach / "cycles.jsonl").write_text(
                '{"cycle_id": "556-ac344-green", "sha": "f72b834"}\n', encoding="utf-8"
            )
            # When the fallback brief is built from that HEAD sha
            brief = fb.build_fallback_brief(coach, head_sha="f72b83451a0bc0df61e336bbe033f36e381f41ae")
            # Then it does not claim origin/main equals HEAD, and it still names HEAD
            self.assertNotIn("HEAD = origin/main =", brief)
            self.assertIn("f72b83451a0bc0df61e336bbe033f36e381f41ae", brief)

    def test_brief_names_head_and_origin_separately_when_they_differ(self):
        # Given a HEAD sha that is ahead of origin/main
        with tempfile.TemporaryDirectory() as td:
            coach = Path(td)
            (coach / "state.json").write_text(
                '{"last_audited_line": 385}\n', encoding="utf-8"
            )
            (coach / "cycles.jsonl").write_text(
                '{"cycle_id": "556-ac344-green", "sha": "f72b834"}\n', encoding="utf-8"
            )
            # When the brief is built with both refs
            brief = fb.build_fallback_brief(
                coach,
                head_sha="f72b83451a0bc0df61e336bbe033f36e381f41ae",
                origin_sha="f28503fe947242fdd45965a2919d568dfea6a74f",
            )
            # Then it reports them separately and never claims they are equal
            self.assertIn("HEAD = f72b83451a0bc0df61e336bbe033f36e381f41ae", brief)
            self.assertIn("origin/main = f28503fe947242fdd45965a2919d568dfea6a74f", brief)
            self.assertNotIn("HEAD = origin/main =", brief)

    def test_brief_may_say_equal_only_when_both_refs_match(self):
        # Given HEAD and origin/main that resolve to the same sha
        with tempfile.TemporaryDirectory() as td:
            coach = Path(td)
            (coach / "state.json").write_text(
                '{"last_audited_line": 386}\n', encoding="utf-8"
            )
            (coach / "cycles.jsonl").write_text(
                '{"cycle_id": "556-ac344-norefactor", "sha": "a5df0c5"}\n', encoding="utf-8"
            )
            sha = "a5df0c5187a765280d68fa786089c9c12b36fa05"
            # When the brief is built with matching refs
            brief = fb.build_fallback_brief(coach, head_sha=sha, origin_sha=sha)
            # Then it may report them as equal
            self.assertIn(f"HEAD = origin/main = {sha}", brief)

    def test_muse_argv_uses_cmd_wrapper_not_bare_name(self):
        # Given LOCALAPPDATA holds Programs/muse/muse.cmd (Windows wrapper; Popen(['muse']) is FileNotFoundError)
        with tempfile.TemporaryDirectory() as td:
            cmd = Path(td) / "Programs" / "muse" / "muse.cmd"
            cmd.parent.mkdir(parents=True)
            cmd.write_text("@echo off\n", encoding="utf-8")
            env = {**os.environ, "LOCALAPPDATA": td}
            env.pop("MUSE_CMD", None)
            # When the muse coach argv is built
            with mock.patch.dict(os.environ, env, clear=True):
                argv = fb.launch_argv("muse", "COACHDIR", "BRIEF.md")
            # Then argv[0] is that muse.cmd path, never the bare name that Popen cannot start
            self.assertEqual(str(cmd), argv[0])
            self.assertNotEqual("muse", argv[0])
            self.assertIn("--approval-mode", argv)
            self.assertIn("never", argv)

    def test_muse_argv_prefers_MUSE_CMD(self):
        # Given MUSE_CMD names an existing launcher
        with tempfile.TemporaryDirectory() as td:
            custom = Path(td) / "muse-custom.cmd"
            custom.write_text("@echo off\n", encoding="utf-8")
            # When the muse coach argv is built
            with mock.patch.dict(os.environ, {"MUSE_CMD": str(custom)}):
                argv = fb.launch_argv("muse", "COACHDIR", "BRIEF.md")
            # Then argv[0] is MUSE_CMD
            self.assertEqual(str(custom), argv[0])

    def test_run_fallback_writes_outcome_when_muse_cannot_start(self):
        # Given muse raises FileNotFoundError and codex then returns a coach verdict
        probes = {"muse": {"ok": True}, "codex": {"ok": True}}
        launches = [{"seat": "codex", "ts": "2026-12-01T00:00:00Z"}]
        calls = []
        def runner(argv, timeout, stdin_text=None):
            calls.append(argv[0])
            if argv[0] == "muse" or str(argv[0]).lower().endswith("muse.cmd"):
                raise FileNotFoundError("The system cannot find the file specified")
            return 0, "COACH VERDICT PASS x open-FAILs=none", False
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            brief = Path(td) / "brief.txt"
            brief.write_text("audit", encoding="utf-8")
            # When the fallback runs
            result = fb.run_fallback(
                probes, launches, facilitator_service="grok", coach_dir=td,
                brief_file=str(brief), runner=runner, seat_use_path=path,
                ts="2026-12-01T01:53:22Z", repo_dir=".",
            )
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            # Then muse has a failed outcome, codex has a success outcome, and the coach ran
            self.assertEqual(0, result["exit"])
            self.assertEqual("codex", result["service"])
            outcomes = {(r["seat"], r.get("event"), r.get("outcome")) for r in rows}
            self.assertIn(("muse", None, "launched"), outcomes)
            self.assertIn(("muse", "outcome", "failed"), outcomes)
            self.assertIn(("codex", None, "launched"), outcomes)
            self.assertIn(("codex", "outcome", "success"), outcomes)
            muse_out = next(r for r in rows if r.get("event") == "outcome" and r["seat"] == "muse")
            self.assertIn("FileNotFoundError", muse_out.get("reason") or "")

    def test_brief_echo_of_verdict_template_is_not_usable(self):
        # Given Muse JSON that only echoes the brief's "COACH VERDICT <PASS|WARN|FAIL>" template, then 429
        echoed = (
            'prompt":"end with COACH VERDICT. End with exactly: COACH VERDICT <PASS|WARN|FAIL> ids"}\n'
            'API error 429: Subscription quota exhausted. (rate_limit_error)\n'
        )
        # When usability is judged
        # Then it is not a coach audit (a real verdict is COACH VERDICT PASS|WARN|FAIL)
        self.assertFalse(fb.coach_reply_usable(0, echoed))
        self.assertTrue(fb.coach_reply_usable(0, "COACH VERDICT WARN fac-1750-ac350 open-FAILs=none\n"))

    def test_muse_quota_stream_without_real_verdict_tries_next_candidate(self):
        # Given Muse starts (no FileNotFoundError) but its JSON stream has only the brief echo and a 429
        probes = {"muse": {"ok": True}, "codex": {"ok": True}}
        launches = [{"seat": "codex", "ts": "2026-12-01T00:00:00Z"}]
        muse_out = (
            'prompt":"end with COACH VERDICT. End with exactly: COACH VERDICT <PASS|WARN|FAIL> <cycle ids>"}\n'
            '{"payload":{"reason":"API error 429: Subscription quota exhausted. (rate_limit_error)"}}\n'
            "run ended with Failed: API error 429\n"
        )
        def runner(argv, timeout, stdin_text=None):
            if "muse" in str(argv[0]).lower():
                return 0, muse_out, False
            return 0, "COACH VERDICT PASS x open-FAILs=none", False
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "seat-use.jsonl"
            brief = Path(td) / "brief.txt"
            brief.write_text("audit", encoding="utf-8")
            # When the fallback runs
            result = fb.run_fallback(
                probes, launches, facilitator_service="grok", coach_dir=td,
                brief_file=str(brief), runner=runner, seat_use_path=path,
                ts="2026-12-01T02:15:15Z", repo_dir=".",
            )
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            # Then Muse is not reported as a successful coach; Codex is
            self.assertEqual(0, result["exit"])
            self.assertEqual("codex", result["service"])
            outcomes = {(r["seat"], r.get("event"), r.get("outcome")) for r in rows}
            self.assertIn(("muse", "outcome", "failed"), outcomes)
            self.assertIn(("codex", "outcome", "success"), outcomes)


if __name__ == "__main__": unittest.main()
