#!/usr/bin/env bash
# ai-sync.sh — once-a-day commit and push of the ~/ai knowledge base.
#
# Fallback for clients without the trusted prompt hooks.
#   - checks changed agent instructions/skills/settings with report-only agnix;
#   - checks daily metrics, public practice feeds and pending review periods;
#   - if ~/ai/.last-sync already holds today's date, Git work is skipped;
#   - otherwise it rebuilds the indexes, commits any changes, pulls with rebase,
#     pushes to all remotes and records today's date.
#
# Commit message: subject lists the touched areas (company, general/<tech>, ...);
# body groups distinct final work summaries by system, followed by file counts
# and up to eight reference notes. .sync-notes is emptied after the
# commit. Agents append with:  echo "- <system>: <what changed and why>" >> ~/ai/.sync-notes
#
# Usage:
#   ai-sync.sh            run if not yet run today
#   ai-sync.sh --force    run even if already synced today
#   ai-sync.sh --dry-run  show what would be committed, change nothing
#   ai-sync.sh --status   print the last sync date and exit
#
# Once a week (newest personal/usage/*.txt older than 7 days) it also writes a token usage
# report with general/scripts/token_usage.py --kb and adds a one-line summary to the commit.
#
# Starting in November 2026, on the first sync of a month with notes due for review
# (not necessarily day 1), add/update its TODO.md item and offer the review once.
# Every daily sync prints open TODO.md items "- [ ] due YYYY-MM-DD: ..." whose date has come.
#
# Exit codes: 0 synced or nothing to do; 1 sync failed (state file not updated,
# so the next call retries); 2 usage error.
#
# The state file is per machine and is not tracked in git.

set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 1
AI_ROOT="${AI_ROOT:-$HOME/ai}"
STATE="$AI_ROOT/.last-sync"
NOTES="$AI_ROOT/.sync-notes"   # one final result/reason/check/risk line per task, cleared after commit
TODAY="$(date +%F)"
FORCE=0; DRY=0

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=1 ;;
    --dry-run) DRY=1 ;;
    --status) echo "last sync: $(cat "$STATE" 2>/dev/null || echo never)"; exit 0 ;;
    -h|--help) sed -n '2,/^set -u/{/^#/p}' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "ai-sync: unknown option $arg" >&2; exit 2 ;;
  esac
done

cd "$AI_ROOT" || { echo "ai-sync: $AI_ROOT not found" >&2; exit 1; }

log() { echo "ai-sync: $*"; }
fail() { log "FAILED: $*"; exit 1; }

# Exit before any working-file/index/state mutation or scheduled generation.
if [ "$DRY" -eq 1 ]; then
  exec python3 -B general/scripts/ai_sync_preview.py --root "$AI_ROOT"
fi

# Daily local agnix maintenance is independent of the Git sync date.
if ! python3 -B general/scripts/agnix_update.py; then
  log "agnix update pending; continuing with the available linter"
fi

# Agent lint runs even after today's Git sync, catching edits between tasks.
# It is report-only: errors remain visible/pending and never block knowledge sync.
if ! python3 -B general/scripts/agent_lint.py --root "$AI_ROOT"; then
  log "agent lint needs review or could not complete; retry remains pending (Git sync continues)"
fi

# Prepare evidence once per review interval, including after today's Git skip.
# The current agent performs the analysis; this never launches a model or timer.
if ! python3 -B general/scripts/agent_metrics.py --root "$AI_ROOT" prepare; then
  log "daily metrics analysis pending: collection failed; do not claim it completed"
fi

# Public GET only. A stopped or interrupted scan cannot advance the local receipt.
if ! timeout 50s python3 -B general/scripts/practice_monitor.py --root "$AI_ROOT" prepare; then
  log "practice monitoring incomplete; check practice_monitor.py status (Git sync continues)"
fi

if [ "$FORCE" -eq 0 ] && [ "$(cat "$STATE" 2>/dev/null)" = "$TODAY" ]; then
  exit 0
fi

exec bash "$SCRIPT_DIR/ai_git_sync.sh" "$@"
