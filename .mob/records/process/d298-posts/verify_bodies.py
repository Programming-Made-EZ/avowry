"""Check every D298 post body (the dry-run files the posting used) for what must never be posted (coach WARN AC-050).

Usage: python verify_bodies.py <posts folder> <names file>
The names file (outside the repository) lists the names that must not appear, one per line.
"""
import os, re, sys
from pathlib import Path

folder, names_file = Path(sys.argv[1]), Path(sys.argv[2])
names = [l.strip() for l in names_file.read_text(encoding="utf-8").splitlines() if l.strip()]
account = os.path.basename(os.path.expanduser("~"))
problems, n = [], 0
for p in sorted(folder.glob("D*.md")):
    n += 1
    text = p.read_text(encoding="utf-8")
    title = text.split("\n", 1)[0]
    if not re.fullmatch(r"Decider D\d+: .+ \(ADOPTED\)", title):
        problems.append(f"{p.name}: title")
    if account in text or re.search(r"[A-Za-z]:[\/]+Users[\/]", text):
        problems.append(f"{p.name}: account path")
    for name in names:
        if re.search(r"\b%s\b" % re.escape(name), text):
            problems.append(f"{p.name}: a personal name")
    if re.search(r"/commit/|/commits/", text):
        problems.append(f"{p.name}: commit link")
    bare = [m for m in re.findall(r"(?<![\w`/#.-])([0-9a-f]{7,40})(?![\w`/-])", re.sub(r"`[^`\n]*`", "", text))
            if re.search(r"[a-f]", m) and re.search(r"\d", m)]
    if bare:
        problems.append(f"{p.name}: {len(bare)} commit-like ids outside code")
print(f"bodies checked: {n}; problems: {len(problems)}")
for line in problems:
    print(line)
sys.exit(1 if problems or n == 0 else 0)
