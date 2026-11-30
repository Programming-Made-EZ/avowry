#!/bin/bash
# D327 vote, written whole with the file tool. Voters from the picker, Claude excluded as a recorded override
# (Dispatch 16:15 PT, .mob/records/process/dispatch-2026-11-29-1615.md). Nothing is committed while this runs.
T="$TEMP/avowry-fac"; L="$T/d327-lock-lines.txt"
chk=$(bash $T/heavylock.sh check 2>&1); echo "$(date -u +%FT%TZ) lock check (other mobs by PID): $(echo "$chk" | tr '\n' ';')" >> "$L"
if echo "$chk" | grep -q '^busy'; then
  echo "$(date -u +%FT%TZ) override: qwen skipped because another mob holds the heavy lock; agy takes the QA role as well" >> "$L"
  ROLES="architect=grok,testauthor=agy,developer=cursor,productmanager=muse,qareviewer=agy"
else
  bash $T/heavylock.sh acquire "D327 vote (qwen qa role)" >> "$L" 2>&1
  echo "$(date -u +%FT%TZ) heavy-avowry.lock taken: $(tr '\r\n' '  ' < "$USERPROFILE/.mob-locks/heavy-avowry.lock")" >> "$L"
  ROLES="architect=grok,testauthor=agy,developer=cursor,productmanager=muse,qareviewer=qwen"
fi
cd ~/mob-crosscli && env -u CURSOR_AGENT python decider.py --repo ~/projects/phrase-lang --proposal-file ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/proposal-d327.md --roles $ROLES --out ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d327-ballots --timeout 300 2>&1 | tail -7 | cut -c1-300
if [ -e "$USERPROFILE/.mob-locks/heavy-avowry.lock" ]; then bash $T/heavylock.sh release >/dev/null; echo "$(date -u +%FT%TZ) heavy-avowry.lock released" >> "$L"; fi
