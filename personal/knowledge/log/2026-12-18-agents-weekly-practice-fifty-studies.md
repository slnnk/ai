---
system: agents
status: verified
checked: 2026-12-18
tags: [practice-discovery, weekly, screening]
---
# Fifty detailed studies in weekly practice reviews

## Task

Increase the target and limit for weekly in-depth practice studies from 20 to 50.

## Context

The [December 16 decision](2026-12-16-agents-weekly-practice-review-flexible-capacity.md)
established flexible category targets and a shortfall explanation. The new
target applies to future scheduled and additional weekly reviews. Initial
screening still accounts for every new candidate version separately.

## Actions

Updated the monitor's category targets in the existing proportions to 20
confirmed needs, 20 promising developments and 10 unexpected ideas. The
monitor derives the total and the accepted external IDs from these targets.
The [procedure](../../../general/skills/agent-learning/references/practice-reviews.md)
and [setup guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery)
describe the new capacity. Revised the existing weekly-screening learning record.

## Findings

The shared script suite passed 350 tests with no skips. Fixtures verified a
50-study report with a redistributed 0/40/10 split, a 49-study report that
requires an explanation, rejection of a 51st study, and deferred decision
readback through `external-50`. The live weekly brief reports the new target
for December 21. The December 17 report still exposes its 20 saved decisions.

## Changes

Updated `practice_monitor.py`, its regression tests, the weekly procedure,
the setup guide and the existing learning record. Existing reports, review
dates and task state were left in place.

## Status and risks

The validation change is verified. Research time, candidate availability and
study quality at 50 remain unmeasured.

## Portable lesson

none

## Task metrics: agents-weekly-fifty-studies-20261218

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-fifty-studies-20261218",
  "created": "2026-12-18T19:56:58.606316+03:00",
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
  "evidence": "Full shared-script suite passed 350 tests. Live weekly brief and prior report decisions were verified. No live review was run.",
  "updated": "2026-12-18T19:56:58.606376+03:00"
}
```
