---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [codex, hooks, maintenance]
decision_state: cancelled
decision_scope: Proposed todo, knowledge-search and usage skills only
decision_summary: The user withdrew the three proposed skills. The existing maintenance hooks remain active.
decision_date: 2026-12-15
decision_source: 2026-12-15-knowledge-base-codex-request-baseline.md#skill-proposals-withdrawn
---
# Codex maintenance hooks and practice review delivery

## Summary

On 2026-12-15 the user approved moving the maintenance procedures to Codex
hooks with the existing practice monitor. A follow-up raised separating the
scripts. The previous conditional [maintenance proposal](../../../TODO.md#knowledge-base)
is closed. The monitored practice rollout and its research approvals remain
separate. No new skill or additional model is required for the hooks.

## Task

Keep local reports fast, run daily checks and change detection in long sessions,
retain retry, reminder and approval boundaries, and recover the existing active
task note after compaction. Preserve standalone sync for other clients.

## Actions

- Split out `general/scripts/ai_git_sync.sh`. Both entry points share the daily
  guard, exclusive root lock, Git safety checks, monthly and dated reminders,
  weekly usage, secret checks and successful publication receipt. No new
  approval is implied for other Git actions. Session startup alone cannot
  publish. The prompt path runs the Git phase before edits.
- The linked Codex config retains the prior Markdown feedback handler. Five
  handlers dispatch local lifecycle events through `codex_maintenance.py`.
  Two prompt handlers independently run `practice_monitor.py prepare` and
  `agnix_update.py` with native asynchronous execution. Only the current
  prompt receipt suppresses the fallback call to `ai-sync.sh`.
- Post-edit forced lint covers recognized instruction patches. Shell and
  uncovered changes retain agent-side verification. The local closeout tool
  records verified completion against the session metadata fingerprint.
  Stop can request one continuation for a directly observed KB patch lacking
  closeout. It only warns about unassigned changes or pending reports.
- The metrics helper registers explicitly open task notes and releases closed
  ones. Compaction records their references. Resume or post-compaction startup
  returns existing paths. State contains no prompt bodies, raw commands or
  transcript copies. The agent still maintains the actual checkpoint.
- Updated the [operating rules](../../../general/knowledge/README.md#daily-sync)
  and [other-PC guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#codex-configuration).
  Keep per-machine hook trust separate. See [Codex hooks](https://learn.chatgpt.com/docs/hooks).

## Verification

Codex CLI 0.177.4 hooks/list reported eight enabled, trusted handlers and no
discovery issues after local trust review. The previous Markdown hook and
unrelated configuration were preserved. No trust bypass or manual trust-hash
insertion was used. A real ephemeral client returned exact empty-list Markdown
from one shell action invoking only the report. Observed synchronous durations
were 189 ms for SessionStart, 190 ms for UserPromptSubmit and 80 ms for Stop.
The TODO, daily Git date, metrics, update and feed receipts stayed unchanged.
Forced lint also ran on live instruction patches. These are individual checks,
not latency guarantees.

The complete script suite passed 233 tests, including concurrent publication
against fake Git, failure and retry, review scheduling, checkpoint recovery,
change detection, prompt deduplication and the Stop loop guard. A local
configuration harness ran two three-second dummy network commands and three
foreground prompt-plus-report probes in 0.266, 0.302 and 0.273 s, respectively,
before either network job exited. Both were joined. No real Git failure, real
publication, forced network refresh, actual context compaction or automatic
review acknowledgment was attempted.

## Limits and checkpoint

The first daily task can still wait on Git and local metrics. Network jobs may
finish after a response or be interrupted by client shutdown. Their existing
receipts and retry rules still apply. Cross-session KB changes can cause advisory
warnings. A plan present only in chat has no registered task note to recover.
Session metadata under `~/ai-data/codex-maintenance/` is private, expires on later
startup after 30 days of inactivity and is not a second backlog. Initial state
used 12 KiB, including the shared lock. Keep the lock in place.

Implementation and checks are complete. No test process remains. No further
user action is needed on this workstation. On 2026-12-15 the user
[withdrew the three skill proposals](2026-12-15-knowledge-base-codex-request-baseline.md#skill-proposals-withdrawn).

## Script design rule

The user approved requiring a hook assessment during the design or revision of
scripts and maintenance procedures. The shared AGENTS file routes agents to
[Affected flow](../../../general/knowledge/README.md#affected-flow) before
design or edits. A periodic feed scan can reuse the existing event with
script-side retry and duplicate protection. A user-requested local list runs
on demand. A mandatory check must finish before its result is used. No hook,
runtime setting, skill or permission was added by this instruction change.

## Portable lesson

[Codex configuration](../../../general/knowledge/knowledge-base/setup-another-pc.md#codex-configuration)

## Task metrics: 2026-12-15-codex-maintenance-hooks

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-maintenance-hooks",
  "created": "2026-12-15T03:03:33.666858+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "workflow",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "233 tests. All eight handlers enabled and trusted. Live prompt had one report call and no redundant sync. Git concurrency, delayed collection and handoff verified in isolated tests.",
  "updated": "2026-12-15T03:18:06.961121+03:00"
}
```

## Task metrics: 2026-12-15-hook-aware-script-design

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-hook-aware-script-design",
  "created": "2026-12-15T03:22:58.189198+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "instructions",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified AGENTS routing and canonical section. Scoped lookup returns the active rule. 41 local tests passed. No runtime or permission change. Future spontaneous adherence not measured.",
  "updated": "2026-12-15T03:22:58.189258+03:00"
}
```
