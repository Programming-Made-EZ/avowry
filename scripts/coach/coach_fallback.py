"""Non-Claude coach fallback for the Avowry coach wake (card 548; owner requirement 2026-11-29 21:22 PT, D330 (b)).

The Claude coach is tried first by wake-coach.ps1. When Claude is out, this module picks the
least-recently-used eligible non-Claude service (excluding claude, qwen and the facilitator's
current service, with no --write rule), launches it with the read-only coach invocation under a
hard timeout, writes a seat-use launch row with role "coach", and never blocks: a hang is stopped
by its own PID at the timeout and no candidate ends with exit 3 and a stated reason (not a FAIL).

CLI (run by the unsandboxed wake-coach.ps1 wrapper):
  python scripts/coach/coach_fallback.py --repo <repo> --coach-dir <dir> --facilitator-service <svc>
      [--brief-file <path>] [--timeout 900] [--claude-output <text>]
Exit codes: 0 a fallback coach ran; 3 no coach could run (reason printed, not a FAIL).
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ACCOUNT_WIDE = ("5-hour limit", "5 hour limit", "weekly limit")
MODEL_SPECIFIC = ("model limit", "model-specific", "model specific")
ALWAYS_EXCLUDED = {"claude", "qwen"}
MODELS = {"codex": "gpt-5.6-sol", "grok": "grok-4.6", "agy": "gemini-3.8-flash-medium",
          "cursor": "default", "muse": "default", "copilot": "auto"}


def classify_claude_output(text):
    low = (text or "").lower()
    if any(p in low for p in ACCOUNT_WIDE):
        return "account_wide"
    if any(p in low for p in MODEL_SPECIFIC):
        return "model_specific"
    if "limit" in low or "blocked" in low:
        return "blocked_other"
    return None


def next_step_after_claude(text):
    kind = classify_claude_output(text)
    if kind == "account_wide":
        return "fallback"
    if kind == "model_specific":
        return "sonnet"
    if kind == "blocked_other":
        return "fallback"
    return "none"


def should_run_fallback(launch_out, session_state=None):
    """True when the wrapper must leave Claude and run the LRU non-Claude coach.

    A copy can start already blocked on the weekly window with no 'limit' text in
    the launch stdout; session state 'blocked' is enough (card 548, live 11:55 PT).
    """
    step = next_step_after_claude(launch_out)
    if step == "fallback":
        return True
    if step == "sonnet":
        return False
    return (session_state or "").lower() in ("blocked", "limit")


def pick_order(probes, launches, facilitator_service=None, excluded=()):
    excluded = set(excluded) | ALWAYS_EXCLUDED | ({facilitator_service} if facilitator_service else set())
    last, count = {}, {}
    for row in launches:
        svc = row.get("seat") or row.get("service")
        ts = row.get("ts") or ""
        if not svc:
            continue
        count[svc] = count.get(svc, 0) + 1
        last[svc] = max(last.get(svc, ""), ts)
    eligible = [s for s, p in probes.items() if p.get("ok") and s not in excluded and launch_argv(s, ".", ".") is not None]
    return sorted(eligible, key=lambda s: (last.get(s, ""), count.get(s, 0), s))


def resolve_muse_executable():
    """Windows Popen(['muse']) is FileNotFoundError; muse.cmd is the wrapper (card 548, AC-349)."""
    env = os.environ.get("MUSE_CMD")
    if env and Path(env).is_file():
        return env
    local = os.environ.get("LOCALAPPDATA") or ""
    cmd = Path(local) / "Programs" / "muse" / "muse.cmd"
    if cmd.is_file():
        return str(cmd)
    found = shutil.which("muse")
    if found:
        return found
    return "muse"


def launch_argv(service, coach_dir, brief_file, mob_crosscli=None, repo_dir="."):
    coach_dir, brief_file = str(coach_dir), str(brief_file)
    if service == "muse":
        return [resolve_muse_executable(), "exec", "--workspace", coach_dir, "--trust-workspace", "--approval-mode", "never",
                "--disable-request-user-input", "--json", "--max-model-steps", "120", "--prompt-file", brief_file]
    if service == "codex":
        # On this machine `codex` is a PowerShell shim a child process cannot start; the committed
        # adapter runs the machine-local launcher and passes the brief on stdin (card 162 record).
        adapter = Path(repo_dir) / ".mob/records/162/codex_stdin_adapter.py"
        return [sys.executable, str(adapter), "exec", "--skip-git-repo-check", "--sandbox", "read-only"]
    if service == "cursor":
        base = mob_crosscli or str(Path.home() / "mob-crosscli")
        return [sys.executable, str(Path(base) / "cursor_reply.py"), "--mode", "ask", "--prompt-file", brief_file]
    return None


def run_hard_timeout(argv, timeout_s, stdin_text=None):
    proc = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    try:
        out, _ = proc.communicate(input=stdin_text, timeout=timeout_s)
        return proc.returncode, out or "", False
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        else:
            proc.kill()
        try:
            out, _ = proc.communicate(timeout=30)
        except Exception:
            out = ""
        return None, out or "", True


def append_coach_launch_row(seat_use_path, service, model, ts, reason):
    row = {"seat": service, "service": service, "role": "coach", "context": f"coach-{service}-{ts[:10]}",
           "card": "process", "ts": ts, "declared_model": model,
           "declared_reason": f"override: coach fallback (card 548, D330 (b)): {reason}",
           "work_type": "coach", "outcome": "launched"}
    with open(seat_use_path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row) + "\n")
    return row


def append_coach_outcome_row(seat_use_path, service, launched_at, ts, outcome, duration_s, reason=None):
    row = {"seat": service, "service": service, "role": "coach",
           "context": f"coach-{service}-{launched_at[:10]}", "card": "process", "ts": ts,
           "event": "outcome", "outcome": outcome, "duration_s": duration_s,
           "launched_at": launched_at, "actual_model_by_wrapper_config": MODELS.get(service, "default")}
    if reason:
        row["reason"] = reason
    with open(seat_use_path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row) + "\n")
    return row


def _line_is_git_diff(text, match_start):
    """True when the heading sits on a unified-diff line (`+## ...` or `-## ...`)."""
    line_start = text.rfind("\n", 0, match_start) + 1
    prefix = text[line_start:match_start]
    stripped = prefix.lstrip()
    return stripped.startswith(("+", "-"))


def _fence_is_unified_diff(block):
    lines = [ln for ln in block.splitlines() if ln.strip()]
    return bool(lines) and all(ln.startswith(("+", "-")) for ln in lines)


def _is_markdown_heading_line(text, match_start):
    line_start = text.rfind("\n", 0, match_start) + 1
    line_end = text.find("\n", match_start)
    if line_end < 0:
        line_end = len(text)
    return text[line_start:line_end].lstrip().startswith("#")


def _audit_rank(block):
    """(last_audited_line, last_audit_utc) from a latest.md or state.json block.

    Missing values rank as -1 / "" so a dated audit beats an undated fixture.
    """
    line = -1
    m = re.search(r'"last_audited_line"\s*:\s*(\d+)', block)
    if m:
        line = int(m.group(1))
    else:
        m = re.search(r'lines?\s+\d+\s*[-–]\s*(\d+)', block, flags=re.I)
        if m:
            line = int(m.group(1))
    ts = ""
    m = re.search(r'"last_audit_utc"\s*:\s*"([^"]+)"', block)
    if m:
        ts = m.group(1)
    else:
        m = re.search(r'Time:\s*(\d{4}-\d{2}-\d{2}T[\d:]+Z)', block)
        if m:
            ts = m.group(1)
    return (line, ts)


def existing_audited_line(coach_dir):
    path = Path(coach_dir) / "state.json"
    if not path.exists():
        return None
    try:
        return int(json.loads(path.read_text(encoding="utf-8")).get("last_audited_line"))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return None


def would_rewind(existing_line, incoming_text):
    """True when incoming latest.md/state.json names an earlier last_audited_line."""
    if existing_line is None:
        return False
    incoming_line, _ = _audit_rank(incoming_text or "")
    return incoming_line >= 0 and incoming_line < existing_line


def later_cycles(coach_dir):
    """(last_audited_line, [(line_no, row), ...]) for cycles after state.json."""
    last = existing_audited_line(coach_dir) or 0
    rows = []
    path = Path(coach_dir) / "cycles.jsonl"
    if path.exists():
        n = 0
        for raw in path.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            n += 1
            if n <= last:
                continue
            try:
                rows.append((n, json.loads(raw)))
            except json.JSONDecodeError:
                rows.append((n, {"cycle_id": f"line-{n}"}))
    return last, rows


def read_git_refs(repo):
    """HEAD and origin/main from separate git rev-parse calls (AC-346)."""
    def rev(name):
        try:
            return subprocess.check_output(
                ["git", "-C", repo, "rev-parse", name], text=True, timeout=30
            ).strip()
        except (OSError, subprocess.SubprocessError):
            return ""
    return rev("HEAD"), rev("origin/main")


def ref_clause(head_sha="", origin_sha=""):
    """Git ref sentence for the wake brief. Equal only when both shas match."""
    if head_sha and origin_sha:
        if head_sha == origin_sha:
            return f"HEAD = origin/main = {head_sha}. "
        return f"HEAD = {head_sha}. origin/main = {origin_sha}. "
    if head_sha:
        return f"HEAD = {head_sha}. "
    if origin_sha:
        return f"origin/main = {origin_sha}. "
    return ""


def build_fallback_brief(coach_dir, head_sha="", origin_sha=""):
    """Wake brief from live state.json + cycles.jsonl, never a frozen cycle list.

    Live 12:51 PT: a stale wake-message.txt asked Codex to re-audit lines 359-365,
    so the reply re-emitted the 12:18 latest.md and last-match rewound line 367.
    AC-346: never write HEAD = origin/main unless both refs were read and match.
    """
    last, rows = later_cycles(coach_dir)
    if rows:
        listed = ", ".join(
            f"{n} {row.get('cycle_id') or ''} {row.get('sha') or ''}".strip()
            for n, row in rows
        )
        audit_bit = (
            f"state.json last_audited_line is {last}. "
            f"Audit every later cycles.jsonl line in order ({listed})."
        )
    else:
        audit_bit = (
            f"state.json last_audited_line is {last} and cycles.jsonl has no later line. "
            "Re-check every open finding and the inbox; write the heartbeat."
        )
    head = ref_clause(head_sha, origin_sha)
    return (
        "audit new cycles: you are the fallback Avowry coach (card 548, D330 (b)) on a "
        "non-Claude service while Claude is on its weekly limit until Dec 1 10 PM PT. "
        "Read COACH-BRIEF.md in this folder. "
        f"{audit_bit} Re-check open FAILs against current git ({head}"
        "do not rewind last_audited_line). You are read-only on ~/projects/phrase-lang. "
        "If the sandbox cannot write this folder, put the FULL audit in your reply "
        "(latest.md, findings additions, state.json, audits.jsonl, dated report, "
        "inbox-pending) and end with COACH VERDICT. End with exactly: "
        "COACH VERDICT <PASS|WARN|FAIL> <cycle ids> open-FAILs=<ids or none>\n"
    )


def extract_fenced(text, heading):
    """The fenced block after `heading` in a fallback-coach reply.

    Among usable matches, a higher last_audited_line / later Time wins so a new
    reply that embeds an older latest.md (live 12:51 PT, 12:18 fence after 12:36)
    cannot rewind the ledger. Git-diff heading lines (`+## ...` or `-## ...`)
    and fence bodies that are themselves a unified diff are skipped so a coach
    that echoes our tests cannot overwrite the real audit (card 548, live 12:18
    PT apply). Markdown heading lines (`## ...`) beat inline mentions. Equal
    ranks keep last-match as the tie-breaker.
    """
    headings = heading if isinstance(heading, (tuple, list)) else (heading,)
    usable = []
    for h in headings:
        for m in re.finditer(re.escape(h), text, flags=re.I):
            if _line_is_git_diff(text, m.start()):
                continue
            rest = text[m.end():]
            fence = re.search(r"```(?:markdown|json|jsonl)?\n(.*?)```", rest, flags=re.S)
            if not fence:
                continue
            block = fence.group(1).strip() + "\n"
            if _fence_is_unified_diff(block):
                continue
            usable.append((m.start(), block, _is_markdown_heading_line(text, m.start())))
    if not usable:
        return None
    headed = [item for item in usable if item[2]]
    chosen = headed or usable
    chosen.sort(key=lambda item: (_audit_rank(item[1]), item[0]))
    return chosen[-1][1]


def load_json_list(path):
    """A JSON array from path, or None when the file exists but is not valid JSON.

    A broken findings.json is never rewritten: the wrapper writes findings-pending.json
    instead so the coach reply still lands.
    """
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return []
    try:
        data = json.loads(text, strict=False)
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, list) else [data]


def merge_finding_rows(existing, incoming):
    """Keep existing order; an incoming row with the same id replaces the prior (coach recheck)."""
    by_id = {}
    order = []
    for row in existing:
        if not isinstance(row, dict):
            continue
        fid = row.get("id")
        if fid not in by_id:
            order.append(fid)
        by_id[fid] = row
    for row in incoming:
        if not isinstance(row, dict):
            continue
        fid = row.get("id")
        if fid not in by_id:
            order.append(fid)
        by_id[fid] = row
    return [by_id[fid] for fid in order]


def findings_to_inbox_pending(rows):
    """COACH FINDING inbox entries for FAIL rows (COACH-BRIEF format)."""
    chunks = []
    for row in rows:
        if not isinstance(row, dict) or row.get("verdict") != "FAIL":
            continue
        if (row.get("status") or "").lower() == "resolved":
            continue
        fid = row.get("id") or "AC-???"
        rule = row.get("rule") or "rule"
        cycle = row.get("cycle_id") or ""
        card = row.get("card") or ""
        evidence = row.get("evidence") or ""
        ts = row.get("ts") or ""
        heading_time = ts.replace("T", " ").replace("Z", " UTC") if ts else "undated"
        chunks.append(
            f"### {heading_time} COACH FINDING: {rule}: {fid}\n"
            f"Finding: {fid} (cycle {cycle}, card {card})\n"
            f"Rule: {rule}\n"
            f"Evidence: {evidence}\n"
            "To resolve: the evidence named in the finding; only the coach resolves this, "
            "after re-checking, or the owner waives it.\n\n"
        )
    return "".join(chunks)


def apply_fallback_outputs(coach_dir, output_text):
    """Write latest.md, findings, state, audits and the dated report from a read-only coach's reply.

    Criterion 1: latest.md names the service and model. The read-only sandbox cannot write the
    coach folder; the unsandboxed wrapper applies the reply after saving fallback-last.txt.
    A structurally invalid findings.json is left untouched; new rows go to findings-pending.json.
    """
    coach_dir = Path(coach_dir)
    coach_dir.mkdir(parents=True, exist_ok=True)
    prior_line = existing_audited_line(coach_dir)
    latest = extract_fenced(output_text, (
        "latest.md text that would have been written",
        "`latest.md`",
    ))
    if not latest:
        return False
    if not would_rewind(prior_line, latest):
        (coach_dir / "latest.md").write_text(latest, encoding="utf-8")
    incoming = []
    findings_text = extract_fenced(output_text, (
        "findings.json additions that would have been written",
        "`findings.json` additions",
    ))
    if findings_text:
        try:
            incoming = json.loads(findings_text)
        except json.JSONDecodeError:
            incoming = []
        if not isinstance(incoming, list):
            incoming = [incoming]
        path = coach_dir / "findings.json"
        existing = load_json_list(path)
        if existing is None:
            pending_path = coach_dir / "findings-pending.json"
            prior = load_json_list(pending_path) or []
            pending_path.write_text(json.dumps(merge_finding_rows(prior, incoming), indent=2) + "\n", encoding="utf-8")
        else:
            path.write_text(json.dumps(merge_finding_rows(existing, incoming), indent=2) + "\n", encoding="utf-8")
    inbox_text = extract_fenced(output_text, (
        "inbox-pending.md text that would have been written",
        "`inbox-pending.md`",
    ))
    synthesized = findings_to_inbox_pending(incoming)
    if inbox_text or synthesized:
        pending = coach_dir / "inbox-pending.md"
        prior = pending.read_text(encoding="utf-8") if pending.exists() else ""
        addition = inbox_text or synthesized
        if _fence_is_unified_diff(prior) or not prior.strip():
            pending.write_text(addition if addition.endswith("\n") else addition + "\n", encoding="utf-8")
        elif addition.strip() not in prior:
            pending.write_text(prior + ("" if prior.endswith("\n") else "\n") + addition, encoding="utf-8")
    state_text = extract_fenced(output_text, (
        "state.json text that would have been written",
        "`state.json`",
    ))
    if state_text and not would_rewind(prior_line, state_text):
        (coach_dir / "state.json").write_text(state_text if state_text.endswith("\n") else state_text + "\n", encoding="utf-8")
    audits_text = extract_fenced(output_text, (
        "audits.jsonl lines that would have been appended",
        "`audits.jsonl` additions",
    ))
    if audits_text:
        audits_path = coach_dir / "audits.jsonl"
        existing_lines = audits_path.read_text(encoding="utf-8").splitlines() if audits_path.exists() else []
        while existing_lines and existing_lines[-1].startswith("+"):
            existing_lines.pop()
        new_rows = []
        seen = set(existing_lines)
        for line in audits_text.splitlines():
            raw = line.strip()
            if not raw or raw.startswith(("+", "-")):
                continue
            try:
                json.loads(raw)
            except json.JSONDecodeError:
                continue
            if raw not in seen:
                new_rows.append(raw)
                seen.add(raw)
        audits_path.write_text("\n".join(existing_lines + new_rows) + ("\n" if existing_lines or new_rows else ""), encoding="utf-8")
    from datetime import datetime, timezone
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    report = extract_fenced(output_text, (
        "Dated report text that would have been appended",
        f"`{stamp}.md` addition",
        "`2026-11-30.md` addition",
    ))
    if report:
        path = coach_dir / f"{stamp}.md"
        prior = path.read_text(encoding="utf-8") if path.exists() else ""
        lines = prior.splitlines()
        while lines and lines[-1].startswith("+"):
            lines.pop()
        cleaned = "\n".join(lines)
        if cleaned != prior.rstrip("\n"):
            prior = cleaned + ("\n" if cleaned else "")
            path.write_text(prior, encoding="utf-8")
        if report.strip() not in prior:
            path.write_text(prior + ("\n" if prior and not prior.endswith("\n") else "") + report, encoding="utf-8")
    return True


def flush_inbox_pending(coach_dir, inbox_path):
    pending = Path(coach_dir) / "inbox-pending.md"
    if not pending.exists() or not pending.read_text(encoding="utf-8").strip():
        return False
    text = pending.read_text(encoding="utf-8")
    inbox = Path(inbox_path)
    body = inbox.read_text(encoding="utf-8") if inbox.exists() else "## OPEN\n\n## ACKNOWLEDGED\n"
    marker = "## ACKNOWLEDGED"
    entry = text.rstrip() + "\n\n"
    body = body.replace(marker, entry + marker, 1) if marker in body else body.rstrip() + "\n\n" + entry
    inbox.write_text(body, encoding="utf-8")
    pending.write_text("", encoding="utf-8")
    return True


def latest_probes(repo):
    probes = {}
    for name in sorted(glob.glob(str(Path(repo) / ".mob/records/probes/2026-??-??.jsonl"))):
        for line in Path(name).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            svc, taken = row.get("driver"), row.get("taken_at") or ""
            if svc and (svc not in probes or taken > probes[svc].get("taken_at", "")):
                probes[svc] = {"ok": bool(row.get("ok")), "taken_at": taken, "model": row.get("model", "")}
    return probes


def seat_launches(repo):
    path = Path(repo) / ".mob/records/seat-use.jsonl"
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                if row.get("event") is None:
                    rows.append(row)
    return rows


def coach_reply_usable(rc, out):
    """True when the candidate produced a real COACH VERDICT PASS|WARN|FAIL, not a brief echo.

    Muse JSON streams echo the wake brief, which contains the template
    'COACH VERDICT <PASS|WARN|FAIL>'. That substring is not an audit (AC-352).
    """
    text = out or ""
    stripped = text.replace("COACH VERDICT <PASS|WARN|FAIL>", "")
    if re.search(r"COACH VERDICT (PASS|WARN|FAIL)\b", stripped):
        return True
    if rc not in (0, None) or not text.strip():
        return False
    low = text.lower()
    if "can't open file" in low or "no such file" in low:
        return False
    if "quota exhausted" in low or "rate_limit_error" in low:
        return False
    return False


def run_fallback(probes, launches, facilitator_service, coach_dir, brief_file, runner=run_hard_timeout,
                 timeout_s=900, seat_use_path=None, ts=None, repo_dir="."):
    order = pick_order(probes, launches, facilitator_service)
    if not order:
        return {"exit": 3, "service": None, "reason": "no eligible non-Claude coach service (not a FAIL)"}
    ts = ts or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    tried = []
    for service in order:
        argv = launch_argv(service, coach_dir, brief_file, repo_dir=repo_dir)
        launched_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) if ts is None else ts
        if seat_use_path:
            append_coach_launch_row(seat_use_path, service, MODELS.get(service, "default"), launched_at,
                                    f"LRU fallback pick; tried so far: {', '.join(tried) or 'none'}")
        brief_text = Path(brief_file).read_text(encoding="utf-8") if Path(brief_file).exists() else ""
        t0 = time.monotonic()
        try:
            try:
                rc, out, timed_out = runner(argv, timeout_s, brief_text)
            except TypeError:
                rc, out, timed_out = runner(argv, timeout_s)
        except OSError as exc:
            duration_s = round(time.monotonic() - t0, 1)
            end_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            tried.append(f"{service} could not start ({exc.__class__.__name__})")
            if seat_use_path:
                append_coach_outcome_row(seat_use_path, service, launched_at, end_ts, "failed", duration_s,
                                        f"could not start ({exc.__class__.__name__})")
            continue
        duration_s = round(time.monotonic() - t0, 1)
        end_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        if timed_out:
            tried.append(f"{service} timed out at {timeout_s}s and was stopped by PID")
            if seat_use_path:
                append_coach_outcome_row(seat_use_path, service, launched_at, end_ts, "timeout", duration_s,
                                        f"timed out at {timeout_s}s and was stopped by PID")
            continue
        if not coach_reply_usable(rc, out):
            tried.append(f"{service} exited {rc} without a coach verdict")
            if seat_use_path:
                append_coach_outcome_row(seat_use_path, service, launched_at, end_ts, "failed", duration_s,
                                        f"exited {rc} without a coach verdict")
            continue
        if seat_use_path:
            append_coach_outcome_row(seat_use_path, service, launched_at, end_ts, "success", duration_s)
        return {"exit": 0, "service": service, "model": MODELS.get(service, "default"), "rc": rc, "output": out,
                "reason": f"fallback coach ran on {service} ({MODELS.get(service, 'default')})"}
    return {"exit": 3, "service": None, "reason": "every fallback candidate timed out or failed: " + "; ".join(tried) + " (not a FAIL)"}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="."); ap.add_argument("--coach-dir", required=True)
    ap.add_argument("--facilitator-service", default=""); ap.add_argument("--brief-file", default="")
    ap.add_argument("--timeout", type=int, default=900); ap.add_argument("--claude-output", default="")
    ap.add_argument("--apply-file", default="", help="apply an existing fallback-last.txt without launching a coach")
    a = ap.parse_args(argv)
    if a.apply_file:
        text = Path(a.apply_file).read_text(encoding="utf-8")
        ok = apply_fallback_outputs(a.coach_dir, text)
        flush_inbox_pending(a.coach_dir, Path.home() / ".mob-inbox" / "avowry.md")
        print(f"coach fallback: applied existing reply to {a.coach_dir} latest.md={'yes' if ok else 'no'}")
        return 0 if ok else 3
    step = next_step_after_claude(a.claude_output) if a.claude_output else "fallback"
    if step == "none":
        print("coach fallback: no limit in the Claude output; no fallback step (not a FAIL)"); return 3
    if step == "sonnet":
        print("coach fallback: model-specific limit; wake-coach.ps1 tries claude-sonnet-5-5 first (not a FAIL)"); return 3
    brief = a.brief_file or str(Path(a.coach_dir) / "wake-message.txt")
    if not a.brief_file:
        head, origin = read_git_refs(a.repo)
        Path(brief).write_text(
            build_fallback_brief(a.coach_dir, head_sha=head, origin_sha=origin),
            encoding="utf-8",
        )
    result = run_fallback(latest_probes(a.repo), seat_launches(a.repo), a.facilitator_service or None,
                          a.coach_dir, brief, timeout_s=a.timeout,
                          seat_use_path=Path(a.repo) / ".mob/records/seat-use.jsonl",
                          repo_dir=a.repo)
    if result.get("exit") == 0 and result.get("output"):
        Path(a.coach_dir, "fallback-last.txt").write_text(result["output"], encoding="utf-8")
        apply_fallback_outputs(a.coach_dir, result["output"])
    flush_inbox_pending(a.coach_dir, Path.home() / ".mob-inbox" / "avowry.md")
    print(f"coach fallback: exit={result['exit']} service={result.get('service')} reason={result['reason']}")
    if result.get("output"):
        print(result["output"][-4000:])
    return result["exit"]


if __name__ == "__main__":
    raise SystemExit(main())
