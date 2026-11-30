#!/bin/bash
# D329 re-vote. Voters from the picker, claude last (D327). Nothing is committed while this runs.
T="$TEMP/avowry-fac"; L="$T/d329-lock-lines.txt"
mkdir -p "$T"
: > "$L"
chk=$(bash $T/heavylock.sh check 2>&1); echo "$(date -u +%FT%TZ) lock check (other mobs by PID): $(echo "$chk" | tr '\n' ';')" >> "$L"
PICK=$(grep ^PICK "$HOME/projects/phrase-lang/.mob/records/process/seat-picker/2026-11-30-d329-voters.txt" | awk '{print $2}')
architect=$(echo $PICK | cut -d, -f1)
testauthor=$(echo $PICK | cut -d, -f2)
developer=$(echo $PICK | cut -d, -f3)
productmanager=$(echo $PICK | cut -d, -f4)
qareviewer=$(echo $PICK | cut -d, -f5)
if echo "$chk" | grep -q '^busy'; then
  ROLES="architect=$architect,testauthor=$testauthor,developer=$developer,productmanager=$productmanager,qareviewer=$qareviewer"
else
  bash $T/heavylock.sh acquire "D329 vote ($testauthor test author role)" >> "$L" 2>&1
  echo "$(date -u +%FT%TZ) heavy-avowry.lock taken: $(tr '\r\n' '  ' < "$USERPROFILE/.mob-locks/heavy-avowry.lock")" >> "$L"
  ROLES="architect=$architect,testauthor=$testauthor,developer=$developer,productmanager=$productmanager,qareviewer=$qareviewer"
fi
echo "$(date -u +%FT%TZ) d329 PICK $PICK roles $ROLES" >> "$L"
mkdir -p "$HOME/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d329-ballots"
cp "$L" "$HOME/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d329-ballots/heavy-lock-lines.txt"
cd ~/mob-crosscli && env -u CURSOR_AGENT python decider.py --repo ~/projects/phrase-lang --proposal-file ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/proposal-d329.md --roles $ROLES --out ~/projects/phrase-lang/.mob/records/process/owner-2026-11-28/d329-ballots --timeout 300 2>&1 | tail -20
if [ -e "$USERPROFILE/.mob-locks/heavy-avowry.lock" ]; then bash $T/heavylock.sh release >/dev/null; echo "$(date -u +%FT%TZ) heavy-avowry.lock released" >> "$L"; fi