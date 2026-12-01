#!/usr/bin/env python3
"""Salvage and check the coach findings ledger (AC-357, CC-015).

Usage:
  python scripts/check-coach-ledger.py --coach-dir DIR
  python scripts/check-coach-ledger.py --coach-dir DIR --repair [--extra FILE]

Exit 0 when findings.json parses as a JSON array, pending ids are present in
the canonical file (or pending is empty), and latest.md plus state.json exist.
Exit 1 with one stderr line otherwise.

A salvage recovers extra `},` tokens between objects and raw newlines inside
strings. It never drops a recovered finding. --repair writes the salvaged
canonical array, field-merges findings-pending.json and optional extra rows,
then clears pending to [].
"""
import argparse, json, re, shutil, sys
from pathlib import Path


def salvage_findings_text(text):
    """Recover a findings array from text that may contain extra braces and raw newlines."""
    if text is None:
        return []
    stripped = text.strip()
    if not stripped:
        return []
    try:
        data = json.loads(text, strict=False)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        pass
    compact = text
    previous = None
    while previous != compact:
        previous = compact
        compact = re.sub(r"},(\s*}),+(\s*\{)", r"},\2", compact)
    try:
        data = json.loads(compact, strict=False)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        return None


def patch_finding_rows(existing, incoming):
    """Keep existing order; incoming fields update a matching id without dropping others."""
    by_id = {}
    order = []
    for row in existing or []:
        if not isinstance(row, dict):
            continue
        fid = row.get("id")
        if fid not in by_id:
            order.append(fid)
        by_id[fid] = dict(row)
    for row in incoming or []:
        if not isinstance(row, dict):
            continue
        fid = row.get("id")
        if fid not in by_id:
            order.append(fid)
            by_id[fid] = dict(row)
        else:
            merged = dict(by_id[fid])
            merged.update(row)
            by_id[fid] = merged
    return [by_id[fid] for fid in order]


def _load_pending(path):
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return []
    data = json.loads(text)
    return data if isinstance(data, list) else [data]


def repair_findings_ledger(coach_dir, extra_incoming=None):
    """Salvage findings.json, merge pending and extra rows, write valid JSON, clear pending."""
    coach_dir = Path(coach_dir)
    path = coach_dir / "findings.json"
    text = path.read_text(encoding="utf-8") if path.is_file() else "[]\n"
    salvaged = salvage_findings_text(text)
    if salvaged is None:
        return False
    pending = _load_pending(coach_dir / "findings-pending.json")
    merged = patch_finding_rows(salvaged, pending)
    merged = patch_finding_rows(merged, extra_incoming)
    bak = coach_dir / "findings.json.bak-before-repair"
    if path.is_file() and not bak.is_file():
        shutil.copyfile(path, bak)
    path.write_text(json.dumps(merged, indent=2) + "\n", encoding="utf-8")
    (coach_dir / "findings-pending.json").write_text("[]\n", encoding="utf-8")
    return True


def check(coach_dir):
    coach_dir = Path(coach_dir)
    path = coach_dir / "findings.json"
    if not path.is_file():
        return 1, "findings.json missing"
    try:
        rows = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return 1, "malformed findings.json"
    if not isinstance(rows, list):
        return 1, "malformed findings.json"
    pending_path = coach_dir / "findings-pending.json"
    if pending_path.is_file():
        pending_text = pending_path.read_text(encoding="utf-8")
        if pending_text.strip():
            pending = json.loads(pending_text)
            if not isinstance(pending, list):
                pending = [pending]
            ids = {row.get("id") for row in rows if isinstance(row, dict)}
            missing = [row.get("id") for row in pending if isinstance(row, dict) and row.get("id") not in ids]
            if missing:
                return 1, "pending not merged: %s" % ",".join(str(m) for m in missing)
    if not (coach_dir / "latest.md").is_file():
        return 1, "latest.md missing"
    if not (coach_dir / "state.json").is_file():
        return 1, "state.json missing"
    return 0, "ok"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--coach-dir", required=True)
    ap.add_argument("--repair", action="store_true")
    ap.add_argument("--extra", default="", help="optional JSON list of extra finding rows to merge")
    a = ap.parse_args(argv)
    coach = Path(a.coach_dir)
    extra = None
    if a.extra:
        extra = json.loads(Path(a.extra).read_text(encoding="utf-8"))
        if not isinstance(extra, list):
            extra = [extra]
    if a.repair:
        if not repair_findings_ledger(coach, extra_incoming=extra):
            sys.stderr.write("repair failed: findings.json unrecoverable\n")
            return 1
    code, msg = check(coach)
    stream = sys.stdout if code == 0 else sys.stderr
    stream.write(msg + "\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
