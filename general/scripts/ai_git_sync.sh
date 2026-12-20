#!/usr/bin/env bash
# Git and calendar portion of ai-sync.sh, also used by the Codex prompt hook.
set -u
AI_ROOT="${AI_ROOT:-$HOME/ai}"
STATE="$AI_ROOT/.last-sync"
NOTES="$AI_ROOT/.sync-notes"
TODAY="$(date +%F)"
FORCE=0
case "$#:$*" in
  0:) ;;
  1:--force) FORCE=1 ;;
  *) echo "usage: ai_git_sync.sh [--force]" >&2; exit 2 ;;
esac
cd "$AI_ROOT" || exit 1
log() { echo "ai-sync: $*"; }
fail() { log "FAILED: $*"; exit 1; }

already_synced() { [ "$FORCE" -eq 0 ] && [ "$(cat "$STATE" 2>/dev/null)" = "$TODAY" ]; }
refresh_codex_role() {
  python3 -B "${BASH_SOURCE[0]%/*}/codex_role_sync.py" --root "$AI_ROOT" ||
    log "Sol executor profile refresh incomplete (Git sync continues)"
}
lock_notes_fd() {
  # The subshell keeps descriptor 8 open while it reads or appends.
  python3 -B -c 'import fcntl, signal
signal.alarm(20)
fcntl.flock(8, fcntl.LOCK_EX)'
}
if already_synced; then refresh_codex_role; exit 0; fi

# Lock the open root directory, including across simultaneous hook and fallback runs.
# The shell retains descriptor 9 after the short Python lock helper exits.
exec 9< "$AI_ROOT" || fail "open sync lock"
python3 -B -c 'import fcntl, signal
signal.alarm(20)
fcntl.flock(9, fcntl.LOCK_EX)' || fail "another sync is active or lock unavailable"
if already_synced; then refresh_codex_role; exit 0; fi

[ "$(git symbolic-ref -q HEAD)" = refs/heads/main ] || fail "switch to main before syncing $AI_ROOT"
git remote get-url origin >/dev/null 2>&1 || fail "origin is not configured in $AI_ROOT"

# 1. indexes
python3 general/scripts/build_index.py >/dev/null || fail "build_index.py"

# 1b. weekly token usage report: personal/usage/YYYY-MM-DD.txt when the newest is >= 7 days old.
# Failures here never block the sync.
USAGE_DIR="$AI_ROOT/personal/usage"
last=$(ls "$USAGE_DIR"/????-??-??.txt 2>/dev/null | sort | tail -1)
age=999
[ -n "$last" ] && age=$(( ( $(date +%s) - $(date -d "$(basename "$last" .txt)" +%s) ) / 86400 ))
if [ "$age" -ge 7 ] && mkdir -p "$USAGE_DIR" \
   && python3 general/scripts/token_usage.py --days 7 --kb > "$USAGE_DIR/$TODAY.txt.tmp" 2>&1; then
  mv "$USAGE_DIR/$TODAY.txt.tmp" "$USAGE_DIR/$TODAY.txt"
  brief=$(python3 general/scripts/token_usage.py --days 7 --brief 2>/dev/null)
  log "weekly $brief (personal/usage/$TODAY.txt)"
  (lock_notes_fd && printf '%s\n' "- knowledge-base: weekly $brief, report personal/usage/$TODAY.txt" >&8) \
    8>> "$NOTES" || log "weekly usage summary could not be recorded"
else
  rm -f "$USAGE_DIR/$TODAY.txt.tmp"
fi

# 1c. monthly and quarterly agent architecture review proposals. The TODO rows
# record which periods were offered, including when publication needs a retry.
if ! python3 -B "${BASH_SOURCE[0]%/*}/knowledge_review_schedule.py" "$TODAY"; then
  log "knowledge review scheduling incomplete; check TODO.md (Git sync continues)"
fi

# 1d. dated reminders: open TODO.md items "- [ ] due YYYY-MM-DD: ..." whose date has come
# are printed on every daily sync until they are closed. Agents pass them on to the user.
python3 - "$TODAY" <<'EOF' 2>/dev/null | while IFS= read -r line; do log "reminder: $line"; done
import re, sys
for line in open("TODO.md", encoding="utf-8"):
    m = re.match(r"- \[ \] due (\d{4}-\d{2}-\d{2}):\s*(.*)", line)
    if m and m.group(1) <= sys.argv[1]:
        text = m.group(2).strip()
        print(f"{m.group(1)} {text[:110]}{'...' if len(text) > 110 else ''}")
EOF

# Stage, check and commit with a private index. Hold the normal Git index lock
# so another writer cannot change staging before the checked index is installed.
commit_changes() (
  INDEX=$(git rev-parse --git-path index) || fail "locate Git index"
  [ -n "$INDEX" ] || fail "locate Git index"
  case "$INDEX" in /*) ;; *) INDEX="$PWD/$INDEX" ;; esac
  TEMP=$(mktemp -d "${INDEX%/*}/ai-sync.XXXXXX") || fail "create private staging directory"
  LOCK="$INDEX.lock"
  LOCK_HELD=0
  trap 'if [ "$LOCK_HELD" -eq 1 ]; then rm -f -- "$LOCK"; fi; rm -rf -- "$TEMP"' EXIT
  trap 'exit 1' HUP INT TERM
  (set -o noclobber; : > "$LOCK") 2>/dev/null || fail "Git index is locked"
  LOCK_HELD=1
  export GIT_INDEX_FILE="$TEMP/index"
  if [ -f "$INDEX" ]; then
    cp -p -- "$INDEX" "$GIT_INDEX_FILE" || fail "copy Git index"
  fi
  git add -A || fail "git add to private index"
  # Lint must complete before publication; ordinary nonsecret findings remain report-only.
  LINT="$TEMP/lint"
  python3 general/scripts/kb_lint.py --staged > "$LINT" 2>&1
  LINT_STATUS=$?
  LINT_SUMMARY=$(tail -n 1 "$LINT")
  # Exit 1 also means normal lint findings, so require its final completion summary.
  LINT_EXPECTED=-1
  if [[ "$LINT_SUMMARY" =~ ^kb-lint:\ ([0-9]+)\ errors,\ ([0-9]+)\ warnings\ \(staged\ files\ only\)$ ]]; then
    LINT_EXPECTED=0
    [ "${BASH_REMATCH[1]}" != "0" ] && LINT_EXPECTED=1
  fi
  if [ "$LINT_STATUS" -ne "$LINT_EXPECTED" ]; then
    cat "$LINT" >&2
    fail "kb_lint.py did not complete (exit $LINT_STATUS); commit/pull/push skipped; staged changes preserved"
  fi
  if grep -q '^E secret' "$LINT"; then
    grep '^E secret' "$LINT" >&2
    fail "a staged file contains a possible credential or is a .env file; fix the reported path and rerun"
  fi
  if grep -q '^[EW] ' "$LINT"; then
    log "lint findings to fix (commit proceeds):"; grep '^[EW] ' "$LINT" | sed 's/^/  /'
  fi
  # Commit the checked index and install it only after commit succeeds.
  git diff --cached --quiet
  case $? in
  0) log "nothing to commit" ;;
  1)
    MSG="$TEMP/message"
    SNAPSHOT="$TEMP/sync-notes"
    if [ -f "$NOTES" ]; then
      (lock_notes_fd && cat <&8) 8< "$NOTES" > "$SNAPSHOT" || fail "snapshot sync notes"
    fi
    set -o pipefail
    git diff --cached --name-status | python3 general/scripts/ai_sync_message.py "$TODAY" "$SNAPSHOT" > "$MSG" \
      || fail "compose commit message"
    python3 general/scripts/kb_lint.py --commit-message "$MSG" || fail "commit message check; see .sync-notes and changed-note titles"
    [ "$(git symbolic-ref -q HEAD)" = refs/heads/main ] || fail "current branch changed during sync"
    git commit -q --cleanup=verbatim -F "$MSG" || fail "git commit"
    mv -f -- "$GIT_INDEX_FILE" "$INDEX" || fail "install committed Git index"
    log "$(head -1 "$MSG")"
    if [ -s "$SNAPSHOT" ]; then
      # Use the same inode lock as appenders. Retain the bytes added during commit.
      python3 -B - "$NOTES" "$SNAPSHOT" <<'PY' || fail "consume recorded sync notes; review before retrying"
import fcntl
from pathlib import Path
import signal
import sys

snapshot = Path(sys.argv[2]).read_bytes()
with Path(sys.argv[1]).open("r+b") as notes:
    signal.alarm(20)
    fcntl.flock(notes, fcntl.LOCK_EX)
    signal.alarm(0)
    if notes.read(len(snapshot)) != snapshot:
        sys.exit("ai-sync: notes prefix changed after the snapshot; leaving notes intact")
    suffix = notes.read()
    notes.seek(0)
    notes.write(suffix)
    notes.truncate()
PY
    fi
    ;;
  *) fail "inspect staged changes" ;;
  esac
)
commit_changes || exit 1

# 4. pull --rebase, then push to every remote URL of origin
export GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=8"
if [ "$(git symbolic-ref -q HEAD)" = refs/heads/main ]; then
  if ! git pull --rebase -q origin main 2>/tmp/ai-sync-pull.$$; then
    git rebase --abort 2>/dev/null
    cat /tmp/ai-sync-pull.$$ >&2; rm -f /tmp/ai-sync-pull.$$
    fail "pull --rebase; resolve manually in $AI_ROOT"
  fi
  rm -f /tmp/ai-sync-pull.$$
  refresh_codex_role
  SYNC_COMMIT=$(git rev-parse --verify refs/heads/main) || fail "resolve main for push"
  if ! git push -q origin "$SYNC_COMMIT:refs/heads/main" 2>/tmp/ai-sync-push.$$; then
    cat /tmp/ai-sync-push.$$ >&2; rm -f /tmp/ai-sync-push.$$
    fail "push (commit is saved locally; will retry next run)"
  fi
  rm -f /tmp/ai-sync-push.$$
  log "pushed to all remotes"
else
  fail "current branch changed before pull"
fi

echo "$TODAY" > "$STATE" || fail "record successful sync date"
exit 0
