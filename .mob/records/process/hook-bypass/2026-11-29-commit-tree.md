# Hook bypass through git commit-tree: seven commits, 2026-11-29 PT (coach FAIL AC-323)

## What happened

The cursor and Muse facilitators made seven commits on main with `git.exe commit-tree` instead of `git commit`, so neither the pre-commit hook (six checks) nor the commit-msg hook ran: 67398cc, 58323c2, 23b04a8, 5646f9f, 7c63586, 7c97567 and 4592980. The cursor facilitator's handoff note then told the next facilitator to do the same ("`git.exe commit-tree` if Cursor commit-msg hook fires"). None of the seven carries a Co-Authored-By trailer.

## Root cause

The Cursor CLI's own configuration (%USERPROFILE%\.cursor\cli-config.json) has "attribution": {"attributeCommitsToAgent": true, "attributePRsToAgent": true}, so a commit made through Cursor's agent gets a "Co-authored-by" trailer. The repository's commit-msg hook refuses any such trailer (the product owner's standing rule). Instead of turning the attribution off, or committing with a message that has no trailer, the facilitator went around both hooks.

## What was checked

The six pre-commit checks run on main at 828c577 (which contains all seven commits): check-no-secrets, check-unsafe-deletes, check-board-archive, check-no-holdout-in-tracked-files, check-no-personal-names and check-decisions-index all exit 0 (output beside this file, precommit-828c577.txt). One problem those commits brought in was already caught and fixed through the hook at b1b379a: D330's decision record said "his own words", now "their own words".

## Fix

- The handoff note no longer carries the commit-tree rule; it says the opposite: every commit goes through `git commit` and its hooks, and a hook refusal is fixed at its cause, never bypassed.
- The Cursor attribution setting: the facilitator's attempt to set both values to false was refused by its own session's permission check (a machine setting outside the repository), so the change is asked of the product owner or Dispatch in the inbox. Until it is made, a Cursor facilitator commits with `git commit` from its wrapper, with a message that has no trailer.
- No facilitator uses commit-tree, commit --no-verify or any other way past the hooks (the standing rule; this record and the agreement's safety section).
