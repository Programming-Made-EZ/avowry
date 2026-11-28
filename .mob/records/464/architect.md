# Design: Avowry Card 464 (`scripts/check-retro-pushed.py`)

<!-- Architect note (agy gemini-3.8-flash-medium, ctx-464a, read-only on the rebuilt bundle in architect-bundle-manifest.md); saved 2026-11-28T14:22:45Z from date -u; 118 s; agy's file links removed. -->

### 1. Commit Lookup and Reachability Verification
- **Find newest commit:** Run `git log -n 1 --format=%H -- <retro_path>` inside the repository root (`cwd=root` or `git -C <root>`). `<retro_path>` is resolved relative to `<root>`.
- **Reachability check:** Run `git merge-base --is-ancestor <commit> refs/remotes/origin/main` inside `<root>`.
  - Exit code `0`: `<commit>` is an ancestor of / equal to `refs/remotes/origin/main` (pushed).
  - Exit code `1`: `<commit>` is not an ancestor of `refs/remotes/origin/main` (not pushed).
  - Exit code `128` (or other non-zero): error (e.g. ref missing).
- **Local git only:** Never calls `git fetch`, `git ls-remote`, or `gh`.

---

### 2. "Cannot Tell" Conditions and Exact Messages
A retro "cannot tell" if prerequisites for reachability verification are absent. It always prints to `sys.stderr` and exits `1` (never `0`):
1. **Git missing:** `FileNotFoundError` invoking `git`.  
   Message: `<file>: cannot tell: git executable not found`
2. **Path outside repository:** Path does not resolve inside `<root>`.  
   Message: `<file>: cannot tell: path outside repository`
3. **No origin remote:** Remote `origin` not listed in `git remote`.  
   Message: `<file>: cannot tell: no origin remote`
4. **No `refs/remotes/origin/main`:** Ref check `git rev-parse --verify --quiet refs/remotes/origin/main` fails.  
   Message: `<file>: cannot tell: no refs/remotes/origin/main`
5. **Retro with no commit yet:** `git log -n 1 --format=%H -- <file>` yields empty stdout.  
   Message: `<file>: cannot tell: retro has no commit yet`

---

### 3. Argument Handling and Retro Selection
- **Module reuse:** Reuses `check-retro-followups.py` by file-path import via `importlib.util` (exact pattern from `check-retro-pick.py` lines 20–25).
- **Default (no argument):** Calls `followups.default_retros(args.root)`, checking retros under `<root>/docs/retros/*.md` dated on or after cutoff `2026-11-27` (using `followups.retro_date`). Retros dated before `2026-11-27` are skipped.
- **Path arguments (`retros`):** Checks specified retro paths regardless of date.
- **Option `--root DIR`:** Defaults to `Path(__file__).resolve().parents[1]`. Specifies repository root for `<root>/docs/retros/` and as git working directory.

---

### 4. Exit Codes and Output Line Formats
- **Exit codes:** `0` when every checked retro passes; `1` if any retro is not pushed or cannot tell.
- **Line formats (`<file>:<commit>: <reason>`):**
  - **Pushed:** (Exit 0; optional stdout line): `<file>:<commit>: pushed to origin/main`
  - **Not pushed:** (Exit 1; stderr): `<file>:<commit>: not reachable from origin/main`
  - **Cannot tell:** (Exit 1; stderr): `<file>:<commit_or_->: cannot tell: <reason>` (e.g., `<file>:-: cannot tell: retro has no commit yet` or `<file>: cannot tell: no refs/remotes/origin/main`).

---

### 5. Checklist Line for `checklists/done-retro.md`
- **Location:** Line 20 (new line appended to the end of the file, preserving all existing 19 lines unchanged).
- **Exact line:**
```markdown
- A retro is not complete until its commit is on origin/main. Evidence: `scripts/check-retro-pushed.py`. Card: #464
```

---

### 6. Test Fixtures (`tests/test_retro_pushed_464.py`)
All fixtures use `tempfile.TemporaryDirectory()`; no test calls network or touches real repository remotes:
- **Origin repository:** `git init --bare <dir>/origin.git` with symbolic-ref `refs/heads/main`.
- **Working repository:** `git clone <dir>/origin.git <dir>/work` (sets `origin` to the file path).
- **Fixed author and date:** Run git commit with fixed env vars (`GIT_AUTHOR_NAME="Test"`, `GIT_AUTHOR_EMAIL="test@example.com"`, `GIT_AUTHOR_DATE="2026-11-28T12:00:00Z"`, `GIT_COMMITTER_DATE="2026-11-28T12:00:00Z"`).
- **Push cycle:** Commit retro; verify check exits 1 naming retro and commit; run `git push origin main` inside `<dir>/work` only; verify check exits 0.
- **Post-push edit:** Modify and commit retro after push; verify check exits 1.
- **No-origin repository:** `git init <dir>/no_origin`, commit retro without remotes; verify check exits 1 with `"cannot tell"`.

## Outside check of the design's checklist line (D310 (a); facilitator, 2026-11-28T14:22:45Z from date -u)

The design's exact line was appended to a scratch copy of checklists/ and mob-defaults' loop_checklists.py was run on it and on the real checklists at 14:22:30Z. Both exit 1 with the same 5 older decider.md problems (the baseline since card 463); the line adds no problem. The line:

- A retro is not complete until its commit is on origin/main. Evidence: `scripts/check-retro-pushed.py`. Card: #464

Next: the red, started by the facilitator seating the test author after the coach's verdict on this record (D308, D310, AC-099).
