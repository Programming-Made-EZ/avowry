"""Install the versioned coach launcher (the owner's requirement of 2026-11-29 21:22 PT: the mob owns the coach's
launcher under version control; Dispatch only runs it).

python scripts/coach/install_coach.py [--dry-run]    (run from the repository root)

Copies scripts/coach/launcher/wake-coach.ps1, coach-settings.json and COACH-BRIEF.md into %USERPROFILE%/.mob-coach/avowry/, after
copying each file it replaces to <name>.bak-before-install-<UTC stamp>. Data files there (cycles.jsonl, findings.json,
state.json, the reports, latest.md, SESSION.txt) are never touched. Prints one line per file: same, installed, or would
install."""
import datetime, filecmp, os, shutil, sys

FILES = ("wake-coach.ps1", "coach-settings.json", "COACH-BRIEF.md")
src = os.path.join("scripts", "coach", "launcher")
dst = os.path.join(os.environ["USERPROFILE"], ".mob-coach", "avowry")
dry = "--dry-run" in sys.argv
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
for name in FILES:
    a, b = os.path.join(src, name), os.path.join(dst, name)
    if os.path.exists(b) and filecmp.cmp(a, b, shallow=False):
        print(f"{name}: same")
        continue
    if dry:
        print(f"{name}: would install")
        continue
    if os.path.exists(b):
        shutil.copyfile(b, f"{b}.bak-before-install-{stamp}")
    shutil.copyfile(a, b)
    print(f"{name}: installed (old copy kept as {name}.bak-before-install-{stamp})")
