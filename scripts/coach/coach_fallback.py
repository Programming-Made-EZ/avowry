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
import argparse, glob, json, os, re, subprocess, sys, time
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


def launch_argv(service, coach_dir, brief_file, mob_crosscli=None, repo_dir="."):
    coach_dir, brief_file = str(coach_dir), str(brief_file)
    if service == "muse":
        return ["muse", "exec", "--workspace", coach_dir, "--trust-workspace", "--approval-mode", "never",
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


def extract_fenced(text, heading):
    """The fenced block after `heading` in a fallback-coach reply (last match wins if the reply repeats)."""
    matches = list(re.finditer(re.escape(heading), text, flags=re.I))
    if not matches:
        return None
    rest = text[matches[-1].end():]
    fence = re.search(r"```(?:markdown|json|jsonl)?\n(.*?)```", rest, flags=re.S)
    return fence.group(1).strip() + "\n" if fence else None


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
    seen = {row.get("id") for row in existing if isinstance(row, dict)}
    merged = list(existing)
    for row in incoming:
        if isinstance(row, dict) and row.get("id") not in seen:
            merged.append(row)
            seen.add(row.get("id"))
    return merged


def findings_to_inbox_pending(rows):
    """COACH FINDING inbox entries for FAIL rows (COACH-BRIEF format)."""
    chunks = []
    for row in rows:
        if not isinstance(row, dict) or row.get("verdict") != "FAIL":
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
    latest = extract_fenced(output_text, "latest.md text that would have been written")
    if not latest:
        return False
    (coach_dir / "latest.md").write_text(latest, encoding="utf-8")
    incoming = []
    findings_text = extract_fenced(output_text, "findings.json additions that would have been written")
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
    inbox_text = extract_fenced(output_text, "inbox-pending.md text that would have been written")
    synthesized = findings_to_inbox_pending(incoming)
    if inbox_text or synthesized:
        pending = coach_dir / "inbox-pending.md"
        prior = pending.read_text(encoding="utf-8") if pending.exists() else ""
        addition = inbox_text or synthesized
        if addition.strip() not in prior:
            pending.write_text(prior + ("" if not prior or prior.endswith("\n") else "\n") + addition, encoding="utf-8")
    state_text = extract_fenced(output_text, "state.json text that would have been written")
    if state_text:
        (coach_dir / "state.json").write_text(state_text if state_text.endswith("\n") else state_text + "\n", encoding="utf-8")
    audits_text = extract_fenced(output_text, "audits.jsonl lines that would have been appended")
    if audits_text:
        with (coach_dir / "audits.jsonl").open("a", encoding="utf-8") as fh:
            for line in audits_text.splitlines():
                if line.strip():
                    fh.write(line.strip() + "\n")
    report = extract_fenced(output_text, "Dated report text that would have been appended")
    if report:
        from datetime import datetime, timezone
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        path = coach_dir / f"{stamp}.md"
        prior = path.read_text(encoding="utf-8") if path.exists() else ""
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


def run_fallback(probes, launches, facilitator_service, coach_dir, brief_file, runner=run_hard_timeout,
                 timeout_s=900, seat_use_path=None, ts=None):
    order = pick_order(probes, launches, facilitator_service)
    if not order:
        return {"exit": 3, "service": None, "reason": "no eligible non-Claude coach service (not a FAIL)"}
    ts = ts or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    tried = []
    for service in order:
        argv = launch_argv(service, coach_dir, brief_file)
        if seat_use_path:
            append_coach_launch_row(seat_use_path, service, MODELS.get(service, "default"), ts,
                                    f"LRU fallback pick; tried so far: {', '.join(tried) or 'none'}")
        brief_text = Path(brief_file).read_text(encoding="utf-8") if Path(brief_file).exists() else ""
        try:
            try:
                rc, out, timed_out = runner(argv, timeout_s, brief_text)
            except TypeError:
                rc, out, timed_out = runner(argv, timeout_s)
        except OSError as exc:
            tried.append(f"{service} could not start ({exc.__class__.__name__})")
            continue
        if timed_out:
            tried.append(f"{service} timed out at {timeout_s}s and was stopped by PID")
            continue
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
    result = run_fallback(latest_probes(a.repo), seat_launches(a.repo), a.facilitator_service or None,
                          a.coach_dir, brief, timeout_s=a.timeout,
                          seat_use_path=Path(a.repo) / ".mob/records/seat-use.jsonl")
    flush_inbox_pending(a.coach_dir, Path.home() / ".mob-inbox" / "avowry.md")
    if result.get("output"):
        Path(a.coach_dir, "fallback-last.txt").write_text(result["output"], encoding="utf-8")
        apply_fallback_outputs(a.coach_dir, result["output"])
    print(f"coach fallback: exit={result['exit']} service={result.get('service')} reason={result['reason']}")
    if result.get("output"):
        print(result["output"][-4000:])
    return result["exit"]


if __name__ == "__main__":
    raise SystemExit(main())
