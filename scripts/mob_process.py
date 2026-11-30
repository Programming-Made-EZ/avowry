#!/usr/bin/env python3
"""D134's independent, read-only mob accountability gate and MOB.md generator."""

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REQUIRED_ROLES = ("ready", "slice", "red", "green", "ship", "signoff")
OPTIONAL_ROLES = ("refactor",)
# D134/D135: the frozen list of legacy cards. The pin lives in the checker so that extending LEGACY.json also needs a
# change to this file, which the PREVIOUS checker version (run by CI on every push) judges and rejects.
FROZEN_LEGACY_SHA256 = "2618ef6c69243938dfad116f9f99e772d8a48dd3256b264a1a098ec1d42788d1"
STATE_RE = re.compile(r"<!-- mob-state: (\{[^\n]*\}) -->")
CARD_RE = re.compile(r"^\((\d+)\)\s")
GH_LIMIT = 5000


def command(args, cwd=None, stdin=None):
    if stdin is not None:
        # raw bytes in and out (one latin-1 character per byte), so object sizes can be read exactly and a tree or blob cannot break the decoding
        result = subprocess.run(args, cwd=cwd, capture_output=True, input=stdin.encode("utf-8"))
        if result.returncode:
            raise RuntimeError(result.stderr.decode("utf-8", "replace").strip() or f"command failed: {args[0]}")
        return result.stdout.decode("latin-1")
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"command failed: {args[0]}")
    return result.stdout.strip()


class Stdin(str):
    """An argument that is not passed to git but fed to its standard input (it travels through any git callable as an argument)."""


def git_command(root, *args):
    given = [a for a in args if isinstance(a, Stdin)]
    return command(["git", *(a for a in args if not isinstance(a, Stdin))], root, str(given[0]) if given else None)


ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def gh_json(args):
    last = None
    for attempt in range(3):
        try:
            # Git Bash login shells often set CLICOLOR_FORCE, which colourises gh JSON
            # (Expecting value: line 1 column 1). This gh (2.94) has no --color flag;
            # strip ANSI and rely on NO_COLOR from push_main.sh.
            return json.loads(ANSI_RE.sub("", command(["gh", *args])))
        except (RuntimeError, ValueError) as exc:
            last = exc
            if attempt < 2:
                time.sleep(0.1)
    raise RuntimeError(f"gh failed after 3 attempts: {last}")


def cards_hash(cards):
    value = ",".join(str(card) for card in sorted(cards))
    return hashlib.sha256(value.encode()).hexdigest()


def labels(issue):
    return {item["name"] if isinstance(item, dict) else item for item in issue.get("labels", [])}


def card_number(issue):
    match = CARD_RE.match(issue.get("title", ""))
    return int(match.group(1)) if match else None


def read_issues(runner=gh_json):
    issues = runner(["issue", "list", "--state", "closed", "--label", "card", "--limit", str(GH_LIMIT),
                     "--json", "number,title,labels,closedAt"])
    other = runner(["issue", "list", "--state", "closed", "--limit", str(GH_LIMIT),
                    "--json", "number,title,labels,closedAt"])
    if len(issues) == GH_LIMIT or len(other) == GH_LIMIT:
        raise RuntimeError(f"gh issue list returned the {GH_LIMIT} item limit; audit is incomplete")
    by_number = {item["number"]: item for item in other}
    by_number.update({item["number"]: item for item in issues})
    repo = runner(["repo", "view", "--json", "nameWithOwner"])["nameWithOwner"]
    # Read every closed issue's timeline: a removed `card` label must not make the
    # very unlabeled event we are looking for disappear from the audit population.
    def timeline(item):
        pages = runner(["api", f"repos/{repo}/issues/{item['number']}/timeline", "--paginate", "--slurp",
                        "-H", "Accept: application/vnd.github+json"])
        # --slurp returns a list of pages; a fake runner may return the flat event list directly.
        item["events"] = [event for page in pages for event in (page if isinstance(page, list) else [page])]
        return item

    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(timeline, (by_number[number] for number in sorted(by_number))))


def load_records(root):
    records = {}
    for path in sorted((root / ".mob/records").glob("[0-9][0-9][0-9].json")):
        try:
            records[int(path.stem)] = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as exc:
            records[int(path.stem)] = {"_error": str(exc)}
    return records


def driver_names(root):
    names = set()
    for line in (root / "DRIVERS.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            first = line.split("|")[1].strip().split()
            if first and first[0].lower() not in {"driver", "---"}:
                names.add(first[0].lower())
    return names


def git_call(git, *args):
    return git(*args)


CONTEXT_RE = re.compile(r"^\W*ctx-(\d+)\W*$", re.IGNORECASE)


def seat_identity(seat):
    """D145 C4: a seat is its driver (first word, lower-cased) plus an optional integer context id (ctx-<digits>); more than one ctx id makes the context ambiguous (None, True)."""
    words = str(seat).split()
    contexts = [int(m.group(1)) for m in map(CONTEXT_RE.match, words[1:]) if m]
    return (words[0].lower() if words else "", contexts[0] if len(contexts) == 1 else None, len(contexts) > 1)


def seats_distinct(first, second):
    (driver_a, ctx_a, many_a), (driver_b, ctx_b, many_b) = seat_identity(first), seat_identity(second)
    if many_a or many_b:
        return False
    return driver_a != driver_b or (ctx_a is not None and ctx_b is not None and ctx_a != ctx_b)


def previous_record(card, record_commits, commit_order):
    # D159 C1: a record counts only if its commit sits strictly earlier in history than this card's own record commit
    here = commit_order.get(record_commits.get(card))
    if here is None:
        return None
    # D159 C1: of the strictly earlier records, the one added nearest to this card's own record (largest history position), never the largest card number
    earlier = [(commit_order[commit], n) for n, commit in record_commits.items() if commit_order.get(commit, here) < here]
    return max(earlier)[1] if earlier else None


RECORD_PATH_RE = re.compile(r"^\.mob/records/(\d+)\.json$")


def read_evidence_commits(git, values, commit_order):
    """One `git cat-file --batch` for every evidence value, each asked as its commit (an annotated tag peels to it).

    Returns {value: (commit sha, message, committer instant as ISO 8601)} for the values that are commits reachable from HEAD
    (a key of commit_order); a missing, ambiguous, non-commit or unreachable value is absent."""
    found = {}
    if not values:
        return found
    try:
        output = git_call(git, "cat-file", "--batch", Stdin("".join(f"{v}\n{v}^{{commit}}\n" for v in values)))
    except (RuntimeError, subprocess.CalledProcessError):
        # a git callable that cannot feed standard input (or a failing batch): read each value with today's per-value calls
        for value in values:
            read_evidence_one(git, found, value)
        return found
    entries = parse_cat_file_batch(output, 2 * len(values))
    # each value was asked bare first (git says "ambiguous" for a short sha that is not unique, as merge-base fails today), then as its commit
    for value, bare, (kind, sha, payload) in zip(values, entries[0::2], entries[1::2]):
        if bare[0] == "tag":
            read_evidence_one(git, found, value)
            continue
        head, _, body = payload.decode("utf-8", "replace").partition("\n\n")
        stamp = re.search(r"^committer .* (\d+) [+-]\d{4}$", head, re.M)
        if bare[0] == "ambiguous" or kind != "commit" or sha not in commit_order or not stamp:
            continue
        # the same instant git's %cI gives (the printed offset is not kept: every comparison is of instants)
        when = dt.datetime.fromtimestamp(int(stamp.group(1)), dt.timezone.utc)
        found[value] = (sha, body, when.isoformat())
    return found


def read_evidence_one(git, found, value):
    """Today's per-value reads, shared by the annotated-tag path and the batch-failure fallback (slice Note 4: for an annotated tag
    `show %cI` prints the tag's header, so the caller's date parse raises as today)."""
    try:
        git_call(git, "merge-base", "--is-ancestor", value, "HEAD")
        found[value] = (git_call(git, "rev-parse", value), git_call(git, "show", "-s", "--format=%B", value),
                        git_call(git, "show", "-s", "--format=%cI", value))
    except (RuntimeError, subprocess.CalledProcessError):
        pass


def parse_cat_file_batch(output, count):
    """The first `count` entries of `git cat-file --batch` output (one latin-1 character per byte) as (kind, sha, payload);
    `missing` and `ambiguous` entries are (that word, None, b"")."""
    data, pos, entries = output.encode("latin-1"), 0, []
    for _ in range(count):
        end = data.find(b"\n", pos)
        header = data[pos:end if end >= 0 else len(data)].decode("utf-8", "replace")
        pos = len(data) if end < 0 else end + 1
        if header.endswith((" missing", " ambiguous")):
            entries.append((header.rsplit(" ", 1)[1], None, b""))
            continue
        sha, kind, size = header.split(" ")
        entries.append((kind, sha, data[pos:pos + int(size)]))
        pos += int(size) + 1
    return entries


def read_record_commits(root, records, git, commit_order):
    """Each record's first commit and its committer date: one `git log` pass over .mob/records, then a `--follow` walk only for the
    renamed records and the records the pass did not find. Returns ({card: sha}, {card: ISO date}); a card no walk finds is absent."""
    record_commits, record_dates, renamed = {}, {}, set()
    try:
        current = date = None
        for line in git_call(git, "log", "--name-status", "-M", "--diff-filter=AR", "--format=COMMIT:%H%x09%cI", "--", ".mob/records").splitlines():
            if line.startswith("COMMIT:"):
                current, date = line[7:].split("\t", 1)
                continue
            parts = line.split("\t")
            found = [RECORD_PATH_RE.search(p) for p in parts[1:]]
            if parts[0].startswith("R"):
                renamed.update(int(m.group(1)) for m in found if m)
            elif parts[0] == "A" and found and found[0] and int(found[0].group(1)) in records:
                card = int(found[0].group(1))
                if card not in record_commits or commit_order.get(current, 10**9) < commit_order.get(record_commits[card], 10**9):
                    record_commits[card], record_dates[card] = current, date
    except (RuntimeError, subprocess.CalledProcessError):
        pass
    for card in sorted(records):
        if card in record_commits and card not in renamed:
            continue
        record_commits.pop(card, None)
        record_dates.pop(card, None)
        path = root / f".mob/records/{card:03}.json"
        try:
            record_commits[card], record_dates[card] = git_call(git, "log", "--diff-filter=A", "--follow", "--format=%H%x09%cI", "--", str(path.relative_to(root))).splitlines()[-1].split("\t", 1)
        except (RuntimeError, IndexError, subprocess.CalledProcessError):
            pass
    return record_commits, record_dates


def check_records(root, issues, git):
    errors, records = [], load_records(root)
    closed = {card_number(i): i for i in issues if "card" in labels(i) and "not-card" not in labels(i) and card_number(i)}
    legacy = set(json.loads((root / ".mob/records/LEGACY.json").read_text(encoding="utf-8"))["cards"])
    drivers = driver_names(root)
    decision_text = "\n".join(p.read_text(encoding="utf-8") for p in sorted((root / "docs/decisions").glob("*.md")))
    for card in sorted(set(closed) - legacy):
        if card not in records:
            errors.append(f"Card {card:03} has no trail record")
    commit_evidence = {}
    commit_order = {sha: i for i, sha in enumerate(git_call(git, "rev-list", "--topo-order", "--reverse", "HEAD").split())}
    cited = {str(s["evidence"]) for r in records.values() if isinstance(r.get("seats"), list)
             for s in r["seats"] if isinstance(s, dict) and "evidence" in s}
    evidence_values = sorted(v for v in cited if not re.fullmatch(r"D\d+", v, re.I) and v.strip() and "\n" not in v)
    evidence_info = read_evidence_commits(git, evidence_values, commit_order)
    record_commits, record_dates = read_record_commits(root, records, git, commit_order)
    for card, record in sorted(records.items()):
        path = root / f".mob/records/{card:03}.json"
        required = {"schema", "card", "title", "process", "seats", "retro", "notes"}
        record_keys = set(record)
        allowed_keys = required if "interrupts" not in record else required | {"interrupts"}
        if (record.get("_error") or record_keys != allowed_keys or record.get("schema") != 1 or record.get("card") != card
                or ("interrupts" in record and not isinstance(record["interrupts"], int))):
            errors.append(f"Card {card:03} record does not match schema 1 or its filename")
            continue
        interrupted = record.get("interrupts")
        if interrupted is not None:
            false_interrupt = interrupted not in records
            if not false_interrupt:
                created = (closed.get(card) or {}).get("createdAt")
                try:
                    kickoff_when = git_call(git, "log", "--diff-filter=A", "--follow", "--format=%cI", "--", f".mob/records/{interrupted}/task-force.md").splitlines()[-1]
                except (RuntimeError, IndexError, subprocess.CalledProcessError):
                    kickoff_when = None
                try:
                    if created and kickoff_when and dt.datetime.fromisoformat(kickoff_when.replace("Z", "+00:00")) > dt.datetime.fromisoformat(created.replace("Z", "+00:00")):
                        false_interrupt = True
                except (ValueError, TypeError):
                    pass
            if false_interrupt:
                errors.append(f"Card {card:03} interrupts Card {interrupted:03}, which has no record or was not open")
        seats = record.get("seats", [])
        if (not isinstance(seats, list) or any(not isinstance(s, dict) for s in seats)
                or any(not isinstance(s.get(key), str) or not s[key].strip()
                       for s in seats for key in ("role", "seat", "model", "evidence"))):
            errors.append(f"Card {card:03} has a seat with an empty seat, model or evidence field")
            continue
        roles = [seat.get("role") for seat in seats]
        required_roles = [role for role in roles if role in REQUIRED_ROLES]
        if (sorted(required_roles) != sorted(REQUIRED_ROLES) or len(roles) != len(set(roles))
                or any(role not in REQUIRED_ROLES + OPTIONAL_ROLES for role in roles)
                or any(set(s) != {"role", "seat", "model", "evidence"} for s in seats)):
            errors.append(f"Card {card:03} must have exactly the six required role seats")
            continue
        if any(not str(s[key]).strip() for s in seats for key in ("seat", "model", "evidence")):
            errors.append(f"Card {card:03} has a seat with an empty seat, model or evidence field")
            continue
        if any(str(s["seat"]).split()[0].lower() not in drivers for s in seats):
            errors.append(f"Card {card:03} has a seat not listed in DRIVERS.md")
        by_role = {s["role"]: s for s in seats}
        if not seats_distinct(by_role["signoff"]["seat"], by_role["green"]["seat"]):
            errors.append(f"Card {card:03} signoff seat must differ from green seat")
        evidence = [str(s["evidence"]) for s in seats]
        if len(set(evidence)) != len(evidence):
            errors.append(f"Card {card:03} seats require distinct evidence")
        for value in evidence:
            if re.fullmatch(r"D\d+", value, re.I):
                anchor = re.search(rf'<a id=["\']{re.escape(value.lower())}["\'].*?(?=<a id=|\Z)', decision_text, re.I | re.S)
                if not anchor:
                    errors.append(f"Card {card:03} evidence {value} has no decision anchor")
                elif not re.search(rf"\bCard 0*{card}\b", anchor.group(0)):
                    errors.append(f"Card {card:03} evidence {value} decision does not mention Card {card}")
            else:
                try:
                    found = evidence_info.get(value)
                    if found is None or not re.search(rf"\bCard 0*{card}\b", found[1]):
                        raise RuntimeError("wrong message")
                    resolved, when = found[0], found[2]
                    if resolved == record_commits.get(card):
                        errors.append(f"Card {card:03} evidence {value} is the record's own commit")
                    if card in closed and dt.datetime.fromisoformat(when.replace("Z", "+00:00")) > dt.datetime.fromisoformat(closed[card]["closedAt"].replace("Z", "+00:00")):
                        errors.append(f"Card {card:03} evidence {value} is dated after issue closure")
                    interrupted = record.get("interrupts")
                    previous = previous_record(interrupted if interrupted is not None else card, record_commits, commit_order)
                    if previous and dt.datetime.fromisoformat(when.replace("Z", "+00:00")) < dt.datetime.fromisoformat(record_dates[previous].replace("Z", "+00:00")):
                        errors.append(f"Card {card:03} evidence {value} predates Card {previous:03}'s record")
                    if resolved in commit_evidence and commit_evidence[resolved] != card:
                        errors.append(f"Card {card:03} evidence {value} is reused by Card {commit_evidence[resolved]:03}")
                    commit_evidence[resolved] = card
                except (RuntimeError, subprocess.CalledProcessError):
                    errors.append(f"Card {card:03} evidence {value} is not a reachable matching commit")
        if card in closed:
            try:
                added = record_dates[card]
                if dt.datetime.fromisoformat(added.replace("Z", "+00:00")) > dt.datetime.fromisoformat(closed[card]["closedAt"].replace("Z", "+00:00")):
                    errors.append(f"Card {card:03} record was first committed after issue closure")
            except (RuntimeError, IndexError, ValueError, subprocess.CalledProcessError):
                errors.append(f"Card {card:03} record has no first-commit date")
        retro = root / str(record["retro"])
        try:
            retro.resolve().relative_to((root / "docs/retros").resolve())
            under_retros = True
        except ValueError:
            under_retros = False
        if not retro.is_file() or not under_retros:
            errors.append(f"Card {card:03} record retro does not name an existing file under docs/retros")
        else:
            covered, retro_errors = retro_cards(root, [retro], retro_cards_audit_maximum(root, issues))
            if retro_errors or card not in covered:
                errors.append(f"Card {card:03} record retro does not cover the card")
            text = retro.read_text(encoding="utf-8")
            headings = ("Individual", "Team", r"Organi[sz]ation", "Product")
            if any(not re.search(rf"(?mi)^#+\s+{heading}\s*$", text) for heading in headings) or "Process improvement pick" not in text:
                errors.append(f"Card {card:03} record retro is missing required sections or Process improvement pick")
    return errors


def board_card_maximum(root):
    numbers = []
    board = root / "board"
    if board.is_dir():
        for path in board.glob("*.md"):
            match = re.match(r"^(\d+)-", path.name)
            if match:
                numbers.append(int(match.group(1)))
    return max(numbers) if numbers else 0


def retro_cards_audit_maximum(root, issues):
    closed_max = max((item["number"] for item in issues), default=0)
    return max(closed_max, board_card_maximum(root)) + 50


def retro_cards(root, paths=None, maximum=None):
    found, errors = set(), []
    for path in sorted(paths or (root / "docs/retros").glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("Cards:"):
                continue
            value = line[6:].strip()
            if not re.fullmatch(r"\d+(?:-\d+)?(?:\s*,\s*\d+(?:-\d+)?)*", value):
                errors.append(f"{path.as_posix()} has an invalid Cards line")
                continue
            for part in re.split(r"\s*,\s*", value):
                bounds = [int(x) for x in part.split("-")]
                if len(bounds) == 2 and bounds[0] > bounds[1]:
                    errors.append(f"{path.as_posix()} Cards range starts after it ends")
                    continue
                if bounds[-1] - bounds[0] > 250:
                    errors.append(f"{path.as_posix()} Cards range is wider than 250 numbers")
                    continue
                if maximum is not None and bounds[-1] > maximum:
                    errors.append(f"{path.as_posix()} Cards number {bounds[-1]} exceeds the audit maximum {maximum}")
                    continue
                found.update(range(bounds[0], bounds[-1] + 1))
    return found, errors


def check_retros(root, expected, maximum=None):
    found, errors = retro_cards(root, maximum=maximum)
    for card in sorted(expected - found):
        errors.append(f"Card {card:03} has no retro Cards entry")
    return errors


def check_legacy(root, issues):
    path = root / ".mob/records/LEGACY.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"LEGACY.json is unreadable: {exc}"]
    errors = []
    digest = cards_hash(data.get("cards", []))
    if data.get("schema") != 1 or data.get("decision") != "D134" or data.get("cards_sha256") != digest:
        errors.append("LEGACY.json schema, decision, or cards_sha256 is not frozen")
    decision = (root / "docs/decisions/process-and-staffing.md").read_text(encoding="utf-8")
    match = re.search(r"sha256 of the list:\s*([0-9a-f]{64})", decision, re.I)
    if not match or match.group(1).lower() != digest:
        errors.append("LEGACY.json card hash does not equal the D134 pinned hash")
    if digest != FROZEN_LEGACY_SHA256:
        errors.append("LEGACY.json differs from the frozen list pinned in the checker (D134/D135)")
    cutoff = dt.datetime.fromisoformat(data.get("cutoff", "").replace("Z", "+00:00"))
    legacy = set(data.get("cards", []))
    for item in issues:
        if card_number(item) in legacy and dt.datetime.fromisoformat(item["closedAt"].replace("Z", "+00:00")) > cutoff:
            errors.append(f"Legacy Card {card_number(item):03} closed after the cutoff")
    return errors


def check_events(root, issues):
    records, errors = load_records(root), []
    legacy = set(json.loads((root / ".mob/records/LEGACY.json").read_text(encoding="utf-8"))["cards"])
    for item in issues:
        card = card_number(item)
        was_card = "card" in labels(item) or any(
            event.get("label", {}).get("name") == "card" for event in item.get("events", [])
        )
        if not card or not was_card:
            continue
        events = item.get("events", [])
        if any(event.get("event") == "unlabeled" and event.get("label", {}).get("name") == "card" for event in events):
            errors.append(f"Card {card:03} has an unlabeled event")
        if any(event.get("event") == "reopened" for event in events) and card not in legacy and not str(records.get(card, {}).get("notes", "")).strip():
            errors.append(f"Card {card:03} was reopened but its record notes are empty")
    return errors


WINDOW_CATEGORIES = ("task-force declaration", "slice decision", "loop-boundary re-rank", "card-text or declaration fix", "mid-card addition")


def seat_errors(path, index, reply):
    seat = reply.get("role") if isinstance(reply.get("role"), str) and reply.get("role").strip() else f"seat {index + 1}"
    errors = []

    def missing(field):
        value = reply.get(field)
        return not isinstance(value, str) or not value.strip()

    for field in ("model", "context", "probe_reference"):
        if missing(field):
            errors.append(f"{path.name}: {seat}: {field} is missing or empty")
    if missing("reply"):
        errors.append(f"{path.name}: {seat}: reply is missing or empty")
    elif reply["reply"] not in ("NO OBJECTION", "OBJECTION"):
        errors.append(f"{path.name}: {seat}: reply must be exactly NO OBJECTION or OBJECTION")
    elif reply["reply"] == "OBJECTION" and missing("condition"):
        errors.append(f"{path.name}: {seat}: an OBJECTION needs a non-empty condition")
    return errors


def window_errors(path, data):
    errors = []
    if data.get("category") not in WINDOW_CATEGORIES:
        errors.append(f"{path.name}: category must be one of the closed list ({', '.join(WINDOW_CATEGORIES)})")
    ended = data.get("ended_at")
    if not isinstance(ended, str) or not ended.strip():
        errors.append(f"{path.name}: ended_at is missing or empty")
    replies = data.get("replies")
    for index, reply in enumerate(replies if isinstance(replies, list) else []):
        if isinstance(reply, dict):
            errors.extend(seat_errors(path, index, reply))
        else:
            errors.append(f"{path.name}: seat {index + 1} is not an object")
    return errors


def check_windows(root):
    errors = []
    for path in sorted((root / ".mob/records/decisions").glob("[0-9][0-9][0-9]-*.json")):
        errors.extend(window_errors(path, json.loads(path.read_text(encoding="utf-8"))))
    return errors


def check_workflows(root):
    errors = []
    ci = root / ".github/workflows/ci.yml"
    text = ci.read_text(encoding="utf-8") if ci.exists() else ""
    ci_block = job_block(text)
    if not valid_job(ci_block, previous=True):
        errors.append("ci.yml must contain the mob-process job running the checker")
    event = root / ".github/workflows/mob-process.yml"
    event_text = event.read_text(encoding="utf-8") if event.exists() else ""
    event_block = job_block(event_text)
    if (not event.exists()
            or not all(word in event_text for word in ("issues:", "closed", "reopened", "unlabeled", "schedule:"))
            or not valid_job(event_block, previous=False)
            or "mob_process_prev.py" in event_block):
        errors.append("mob-process.yml must run for issue events and on a schedule")
    owners = root / ".github/CODEOWNERS"
    owner_text = owners.read_text(encoding="utf-8") if owners.exists() else ""
    required = ("/scripts/mob_process.py", "/.github/workflows/", "/.mob/records/LEGACY.json",
                "/docs/decisions/process-and-staffing.md", "/.github/CODEOWNERS", "/.githooks/",
                "/tests/test_mob_process.py", "/docs/PROCESS-CHECKS.md", "/.mob/records/process.json",
                "/.mob/records/held.json")
    for path in required:
        if not re.search(rf"(?m)^{re.escape(path)}\s+\S+", owner_text):
            errors.append(f"CODEOWNERS must protect {path}")
    return errors


def job_block(text):
    match = re.search(r"(?ms)^  mob-process:\s*$.*?(?=^  [A-Za-z0-9_-]+:\s*$|\Z)", text)
    return match.group(0) if match else ""


def valid_job(block, previous=False):
    unsafe = re.search(r"(?mi)^\s*(?:if:\s*.*false|continue-on-error:)|\|\|\s*true", block)
    current = "python3 scripts/mob_process.py check" in block
    checker_steps = re.findall(r"(?ms)^\s*-\s+(.*?)(?=^\s*-\s+|\Z)", block)
    authenticated = all("GH_TOKEN:" in step for step in checker_steps if "mob_process.py" in step)
    old = all(x in block for x in ("github.event.before", "mob_process_prev.py", "check --root . --skip-regeneration"))
    push_main = all(x in block for x in ("github.event_name == 'push'", "refs/heads/main"))
    return bool(block and current and authenticated and not unsafe
                and (old and push_main if previous else True))


def check_issue_labels(issues):
    errors = []
    for item in issues:
        issue_labels = labels(item)
        if "card" not in issue_labels and "not-card" not in issue_labels:
            errors.append(f"Closed issue #{item['number']} has neither card nor not-card label")
        if "card" in issue_labels and card_number(item) is None:
            errors.append(f"Closed card issue #{item['number']} title has no (N) prefix")
    return errors


def render_mob(root, issues, git, as_of=None):
    records = load_records(root)
    legacy = json.loads((root / ".mob/records/LEGACY.json").read_text(encoding="utf-8"))["cards"]
    as_of = as_of or git_call(git, "rev-parse", "--short", "HEAD")
    generated = git_call(git, "show", "-s", "--format=%cI", as_of)
    ratchet = json.loads((root / "board/usable-v1-ratchet.json").read_text(encoding="utf-8")) if (root / "board/usable-v1-ratchet.json").exists() else {"must_pass": [], "suspended": {}}
    suspended = ", ".join(sorted(ratchet.get("suspended", {}))) or "none"
    held = json.loads((root / ".mob/records/held.json").read_text(encoding="utf-8")) if (root / ".mob/records/held.json").exists() else []
    process = json.loads((root / ".mob/records/process.json").read_text(encoding="utf-8")) if (root / ".mob/records/process.json").exists() else {"state": "self-attested", "note": "D134 owner actions pending"}
    closed = {card_number(i): i for i in issues if card_number(i)}
    recent = sorted(records, key=lambda c: closed.get(c, {}).get("closedAt", ""), reverse=True)[:10]
    retros = sorted((root / "docs/retros").glob("*.md"))
    latest_retro = retros[-1].relative_to(root).as_posix() if retros else "docs/retros/"
    state = {"as_of": as_of, "generated_at": generated, "done": sorted(set(records) | set(legacy)),
             "records": len(records), "legacy": len(legacy), "retros": len(retros)}
    lines = [f"Usable v1: {len(ratchet.get('must_pass', []))} bars ratcheted, suspended: [{suspended}]",
             f"<!-- mob-state: {json.dumps(state, sort_keys=True, separators=(',', ':'))} -->", "", "# Mob status", "",
             "## Held cards", ""]
    lines.extend([f"- {x['card']}: {x['reason']}" for x in held] or ["- None"])
    lines += ["", "## Process state", "", f"- {process.get('state', 'unknown')}: {process.get('note', '')}", "",
              "## Recently Done", ""]
    for card in recent:
        seats = ", ".join(f"{s['role']}={s['seat']} ({s['model']})" for s in records[card].get("seats", []))
        retro = records[card].get("retro", "")
        lines.append(f"- Card {card:03}: {seats}; [retro]({retro})")
    if not recent:
        lines.append("- None")
    lines += ["", "## Counts", "", f"- Records: {len(records)}", f"- Legacy: {len(legacy)}", f"- Retros: {len(retros)}", "",
              "## Links", "", "- [Drivers](DRIVERS.md)", f"- [Latest retro]({latest_retro})", ""]
    return "\n".join(lines)


def check_mob(root, issues, git, skip_regeneration=False):
    path = root / "MOB.md"
    if not path.exists():
        return ["MOB.md is missing"]
    current_bytes = path.read_bytes()
    current = current_bytes.decode("utf-8")
    matches = STATE_RE.findall(current)
    if len(matches) != 1:
        return ["MOB.md must contain exactly one mob-state comment"]
    if re.search(r"\b[0-9a-fA-F]{40}\b", current):
        return ["MOB.md must not contain a 40-character commit hash"]
    try:
        state = json.loads(matches[0])
        git_call(git, "merge-base", "--is-ancestor", state["as_of"], "HEAD")
        count = int(git_call(git, "rev-list", "--count", f"{state['as_of']}..HEAD", "--", ".", ":(exclude)MOB.md"))
    except (KeyError, ValueError, RuntimeError, subprocess.CalledProcessError):
        return ["MOB.md as_of is not an ancestor of HEAD"]
    errors = []
    if count > 3:
        errors.append(f"MOB.md is {count} non-MOB commits stale (maximum 3)")
    expected_done = sorted(set(load_records(root)) | set(json.loads((root / ".mob/records/LEGACY.json").read_text(encoding="utf-8"))["cards"]))
    if state.get("done") != expected_done:
        errors.append("MOB.md done list does not equal record and legacy cards")
    if not skip_regeneration and current_bytes != render_mob(root, issues, git, state["as_of"]).encode("utf-8"):
        errors.append("MOB.md is not byte-identical to write-mob-md output")
    return errors


def check_process_wiki(root):
    """Card 234 criterion 2: the process wiki must pass scripts/check-process-wiki.py; any failure to run it fails too."""
    script = root / "scripts" / "check-process-wiki.py"
    if not script.is_file():
        return [f"process-wiki: checker script is missing ({script.name})"]
    try:
        result = subprocess.run([sys.executable, str(script), "--root", str(root)], capture_output=True, text=True,
                                encoding="utf-8", timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        return [f"process-wiki: checker could not run: {exc!r}"]
    if result.returncode == 0:
        return []
    lines = [line.strip() for line in result.stderr.splitlines() if line.strip()]
    return [f"process-wiki: {line}" for line in lines] or [f"process-wiki: checker exited {result.returncode} with no findings"]


def check_restart_record(root):
    """Card 234 criterion 3: restart record must pass scripts/check-restart-record.py; run failures fail closed."""
    script = root / "scripts" / "check-restart-record.py"
    if not script.is_file():
        return [f"restart-record: checker script is missing ({script.name})"]
    try:
        result = subprocess.run([sys.executable, str(script), "--root", str(root)], capture_output=True, text=True,
                                encoding="utf-8", timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        return [f"restart-record: checker could not run: {exc!r}"]
    if result.returncode == 0:
        return []
    lines = [line.strip() for line in result.stderr.splitlines() if line.strip()]
    return [f"restart-record: {line}" for line in lines] or [f"restart-record: checker exited {result.returncode} with no findings"]


def check_repeat_evidence(root):
    """Card 264 criterion 1: the committed 20-run record must pass scripts/check-repeat-evidence.py; run failures fail closed."""
    script = root / "scripts" / "check-repeat-evidence.py"
    if not script.is_file():
        return [f"repeat-evidence: checker script is missing ({script.name})"]
    try:
        result = subprocess.run([sys.executable, str(script), "--root", str(root)], capture_output=True, text=True,
                                encoding="utf-8", timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        return [f"repeat-evidence: checker could not run: {exc!r}"]
    if result.returncode == 0:
        return []
    lines = [line.strip() for line in result.stderr.splitlines() if line.strip()]
    return [f"repeat-evidence: {line}" for line in lines] or [f"repeat-evidence: checker exited {result.returncode} with no findings"]


def closed_card_numbers(issues):
    """Closed card issues that need a retro Cards entry: a card issue closed as not planned carries not-card, as check_records already treats it."""
    return {card_number(i) for i in issues if "card" in labels(i) and "not-card" not in labels(i) and card_number(i)}


def run_check(root, issues, git=None, skip_regeneration=False):
    git = git or (lambda *args: git_command(root, *args))
    legacy = json.loads((root / ".mob/records/LEGACY.json").read_text(encoding="utf-8"))["cards"]
    closed_cards = closed_card_numbers(issues)
    errors = []
    maximum = retro_cards_audit_maximum(root, issues)
    for check in (lambda: check_records(root, issues, git), lambda: check_retros(root, closed_cards | set(legacy), maximum),
                  lambda: check_legacy(root, issues), lambda: check_mob(root, issues, git, skip_regeneration),
                  lambda: check_events(root, issues), lambda: check_workflows(root), lambda: check_issue_labels(issues), lambda: check_windows(root),
                  lambda: check_process_wiki(root), lambda: check_restart_record(root),
                  lambda: check_repeat_evidence(root)):
        try:
            errors.extend(check())
        except (OSError, ValueError, RuntimeError, TypeError, AttributeError, KeyError) as exc:
            errors.append(f"check could not read its input: {exc!r}")
    if errors:
        for error in errors:
            print(f"::error::mob-process: {error}")
        return 1
    print(f"mob-process: OK ({len(closed_cards)} closed cards, {len(load_records(root))} records, {len(legacy)} legacy)")
    return 0


def page_path(root, page_id):
    if page_id == "core/index":
        return root / "docs/process-wiki/INDEX.md"
    kind, _, slug = page_id.partition("/")
    folder = {"role": "roles", "rules": "rules", "howto": "howto"}.get(kind)
    if not folder or not slug:
        raise RuntimeError(f"unknown page id: {page_id}")
    return root / "docs/process-wiki" / folder / f"{slug}.md"


def build_seat_prompt(root, brief):
    brief_path = root / "docs/process-wiki/briefs" / f"{brief}.md"
    if not brief_path.is_file():
        raise RuntimeError(f"missing brief: {brief}")
    pages_line = next((line for line in brief_path.read_text(encoding="utf-8").splitlines() if line.startswith("Pages:")), "")
    if not pages_line:
        raise RuntimeError(f"missing Pages line in brief: {brief}")
    page_ids = [part.strip() for part in pages_line[len("Pages:"):].split(",") if part.strip()]
    payload = ""
    for page_id in page_ids:
        page = page_path(root, page_id)
        if not page.is_file():
            raise RuntimeError(f"missing page: {page_id}")
        payload += page.read_text(encoding="utf-8")
    print(f"bytes: {len(payload.encode('utf-8'))}")
    if payload:
        print(payload, end="" if payload.endswith("\n") else "\n")
    return 0


def main(argv=None, issue_reader=read_issues):
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("check", "write-mob-md", "seat-prompt"))
    parser.add_argument("brief", nargs="?")
    parser.add_argument("--root", type=Path)
    parser.add_argument("--skip-regeneration", action="store_true",
                        help="skip only MOB.md's byte-for-byte regeneration comparison")
    args = parser.parse_args(argv)
    root = args.root.resolve() if args.root else Path(__file__).resolve().parents[1]
    try:
        if args.command == "seat-prompt":
            if not args.brief:
                raise RuntimeError("missing brief")
            return build_seat_prompt(root, args.brief)
        issues = issue_reader()
        git = lambda *values: git_command(root, *values)
        if args.command == "check":
            return run_check(root, issues, git, args.skip_regeneration)
        (root / "MOB.md").write_text(render_mob(root, issues, git), encoding="utf-8", newline="\n")
        print("mob-process: wrote MOB.md")
        return 0
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"::error::mob-process: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
