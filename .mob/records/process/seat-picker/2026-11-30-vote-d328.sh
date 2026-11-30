#!/bin/bash
# D328 re-vote. Voters from the picker, claude last (D327). Nothing is committed while this runs.
T="$TEMP/avowry-fac"; L="$T/d328-lock-lines.txt"
mkdir -p "$T"
: > "$L"
chk=$(bash $T/heavylock.sh check 2>&1); echo "$(date -u +%FT%TZ) lock check (other mobs by PID): $(echo "$chk" | tr '\n' ';')" >> "$L"
if echo "$chk" | grep -q '^busy'; then
  echo "$(date -u +%FT%TZ) override: qwen skipped because another mob holds the heavy lock; agy takes the QA role as well" >> "$L"
  ROLES="architect=muse,testauthor=agy,developer=codex,productmanager=grok,qareviewer=agy"
else
  bash $T/heavylock.sh acquire "D328 vote (qwen test author role)" >> "$L" 2>&1
  echo "$(date -u +%FT%TZ) heavy-avowry.lock taken: $(tr '\r\n' '  ' < "$USERPROFILE/.mob-locks/heavy-avowry.lock")" >> "$L"
  ROLES="architect=muse,testauthor=qwen,developer=codex,productmanager=grok,qareviewer=agy"
fi
echo "$(date -u +%FT%TZ) d328 PICK $(grep ^PICK $HOME/projects/phrase-lang/.mob/records/process/seat-picker/2026-11-30-d328-voters.txt | cut -d' ' -f2-) roles $ROLES" >> "$L"
cp "$L" "$HOME/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d328-ballots/heavy-lock-lines.txt" 2>/dev/null || mkdir -p "$HOME/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d328-ballots" && cp "$L" "$HOME/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d328-ballots/heavy-lock-lines.txt"
cd ~/mob-crosscli && env -u CURSOR_AGENT python decider.py --repo ~/projects/phrase-lang --proposal-file ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/proposal-d328.md --roles $ROLES --out ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d328-ballots --timeout 300 2>&1 | tee "$T/d328-decider.log" | tail -20
if [ -e "$USERPROFILE/.mob-locks/heavy-avowry.lock" ]; then bash $T/heavylock.sh release >/dev/null; echo "$(date -u +%FT%TZ) heavy-avowry.lock released" >> "$L"; fi