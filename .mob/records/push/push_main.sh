#!/bin/bash
# One push at a time (D315): push main to origin through the pre-push hook over SSH with keepalives.
# The script itself appends a start row and an end row to .mob/records/push/push-log.jsonl (CC-001, AC-229);
# the rows are committed with the facilitator's next commit. The error field has any home path written as ~
# (coach WARN AC-328: a refused push's error held the absolute repo path with the account name).
T="$TEMP/avowry-fac"; LOCK="$T/push.lock"; LOG="$T/push-log.txt"
REPO=~/projects/phrase-lang; JL="$REPO/.mob/records/push/push-log.jsonl"
# Agent shells set CLICOLOR_FORCE=1, which colourises `gh --json` in the pre-push hook.
unset CLICOLOR_FORCE FORCE_COLOR CLICOLOR
export NO_COLOR=1 GH_FORCE_TTY=0 GH_PAGER=cat
row() { python -c "import json,sys; print(json.dumps(dict(zip(sys.argv[1::2], sys.argv[2::2]))))" "$@" >> "$JL"; }
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK")" 2>/dev/null; then echo "$(date -u +%FT%TZ) push running (pid $(cat "$LOCK")); this commit goes with the next push" >> "$LOG"; exit 0; fi
echo $$ > "$LOCK"
cd "$REPO" || exit 1
while :; do
  HEADSHA=$(git rev-parse HEAD); BASE=$(git rev-parse --short refs/remotes/origin/main); S=$(date +%s); ST=$(date -u +%FT%TZ)
  echo "$ST push start $HEADSHA" >> "$LOG"; row event start sha "${HEADSHA:0:7}" start "$ST" from "$BASE" pid "$$"
  OUT="$T/push-current.txt"; GIT_SSH_COMMAND="ssh -o ServerAliveInterval=30 -o ServerAliveCountMax=60" git push git@github.com:Programming-Made-EZ/avowry.git "$HEADSHA:refs/heads/main" > "$OUT" 2>&1
  rc=$?; cat "$OUT" >> "$LOG"; ET=$(date -u +%FT%TZ); D=$(( $(date +%s)-S ))
  echo "$ET push rc=$rc dur=${D}s sha=$HEADSHA" >> "$LOG"
  ERR=$(grep -E '::error::|error:|fatal:|Connection reset' "$OUT" | tr -d '\r' | paste -sd ' ' - | sed -E 's#[A-Za-z]:[\\/]+Users[\\/]+[^\\/ ]+[\\/]+#~/#g; s#/c/Users/[^/ ]+/#~/#g'); [ $rc -eq 0 ] && ERR=""
  row event end sha "${HEADSHA:0:7}" start "$ST" end "$ET" duration_s "$D" rc "$rc" range "$BASE..${HEADSHA:0:7}" error "$ERR"
  [ $rc -ne 0 ] && break
  git update-ref refs/remotes/origin/main "$HEADSHA"
  [ "$(git rev-parse HEAD)" = "$HEADSHA" ] && break
done
rm -f "$LOCK"
