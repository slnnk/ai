---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, practice-discovery, metrics]
---
# Practice decisions and implementation results by weekly report

## Task

The user approved recording the decision, decision date, implementation
status and result link for each weekly study. Include all five studies from
the [early report](2026-12-15-agents-practice-review-weekly-early.md) and
summarize the results in the monthly brief.

## Context

The December 15 receipt predates the recommendations field. The archive
hash matched its receipt. The original task and [follow-up](2026-12-15-agents-weekly-decisions-1215.md)
identified the five recommendations. Discovery tracks the latest revision
of each URL and drops old review receipts after 90 days. Both properties
make those records unsuitable as the only location for long-lived decisions.

## Actions

Added a report and study ID index to the existing private state. Weekly
completion records pending decisions. Later decisions use the explicit
`decisions` action under the existing lock. No scheduled hook infers approval.
Tested the migration on a private copy first. Compared every other state
field before applying the same five-item batch to the live file. Verified
the live digest against the copy and read back all five local links.

```bash
python3 ~/ai/general/scripts/practice_monitor.py decisions --due 2026-12-15
python3 ~/ai/general/scripts/practice_monitor.py brief monthly
```

## Findings

All five decision dates are December 15, 2026. All five queue statuses remain
`reviewed`. The table distinguishes recommendations from user decisions.

| Study | Original | Decision | Implementation | Evidence |
|---|---|---|---|---|
| Model Citizen | proposed | accepted | implemented | [Preflight](2026-12-15-agents-experiment-preflight.md#findings) |
| Minimal Harness | deferred | merged | partial | [Test evidence](2026-12-15-agents-test-evidence-usage.md#findings) |
| DeepMind citation checking | deferred | deferred | not started | [Monthly follow-up](2026-12-15-agents-weekly-decisions-1215.md#changes) |
| OrcaReplay | rejected | rejected | not applicable | [Existing replay](2026-12-15-agents-weekly-decisions-1215.md#changes) |
| Production monitoring with Codex | rejected | rejected | not applicable | [Existing checks](2026-12-15-agents-weekly-decisions-1215.md#changes) |

The next weekly date remains December 21. Only citation checking appears
in the January 15 deferred list from the [central backlog](../../../TODO.md#knowledge-base).
The report digest, queue, scan results, schedules and original selections are
unchanged. The full script suite passed 322 tests without skips, including five
new tests for lifecycle, atomicity, expiry, version changes and external IDs.
Forced instruction lint found no issues in 11 files.

## Changes

Updated the [monitor](../../../general/scripts/practice_monitor.py),
[tests](../../../general/scripts/tests/test_practice_monitor.py), learning skill,
review procedure, script catalog and setup guide. The local
`~/ai-data/practice-discovery/state.json` occupied 340 KiB after migration.
Keep the compact study index while review continuity is needed. It survives
receipt expiry. The test receipt uses 4 KiB for verification. The temporary
copy was discarded.

## Status and risks

Implemented on December 15. Monthly totals count studies by report completion
period. Changes to older studies appear separately. The latest status points
to the dated evidence. Adoption alone does not demonstrate effectiveness.
The monitor remains local to this workstation.

## Portable lesson

[Record decisions and results](../../../general/skills/agent-learning/references/practice-reviews.md#record-decisions-and-results).

## Task metrics: agents-practice-decisions-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-decisions-20261215",
  "created": "2026-12-15T05:55:35.300097+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified migration on a copy and live state, five study decisions, one deferred item and unchanged schedules. 322 tests passed and forced lint clean.",
  "updated": "2026-12-15T05:59:27.617857+03:00"
}
```
