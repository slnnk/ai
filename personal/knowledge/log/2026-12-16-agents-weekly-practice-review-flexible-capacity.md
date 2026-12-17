---
system: agents
status: verified
checked: 2026-12-16
tags: [practice-discovery, weekly, screening]
---
# Complete twenty weekly practice studies with flexible category targets

## Task

The user confirmed that weekly practice reviews should complete twenty detailed
studies when enough suitable candidates are available. The eight confirmed
needs, eight promising developments and four unexpected ideas are starting
targets. Reassign unfilled places across categories. Count completed research
that recommends against adoption and keep the initial screening count separate.
Give the user a table from the specific review and explain any shortfall.

## Context

The [second December 16 review](2026-12-16-agents-practice-review-weekly-early-2.md)
registered twelve studies, eight developments and four unexpected ideas.
Its eight places for confirmed needs were unused. It met the earlier category
limits. The new user decision changes future reviews. The
[previous capacity change](2026-12-16-agents-weekly-practice-capacity.md)
documents the earlier contract.

## Actions

Traced the weekly brief, completion validation, external study parser,
receipt, TODO, decision readback and monthly summary. The Codex and shell
hooks call only daily preparation. Applied the same new check to scheduled
and additional weekly completions and preserved the existing receipt and
decision schemas.

## Findings

The [monitor](../../../general/scripts/practice_monitor.py) returns
`slot_targets` and `study_limit` in the weekly brief. A report can use
the total of twenty in any category mix. Queue and external studies share
that ceiling. For fewer than twenty recommendations, completion requires a
nonempty `## Study shortfall` section before writing a TODO or saving the
receipt. The [procedure](../../../general/skills/agent-learning/references/practice-reviews.md)
asks the reviewer to check the available candidates, account for the final
category mix and describe the reason. A single empty category is insufficient.

The monitor compares distinct queue IDs with the recommendation lines and
validates their relationship to screening decisions. It checks the presence
of a shortfall explanation. The reviewer checks its substance and reconciles
the complete study table with the recommendation list. Historical reports
keep their original structure and decisions.

## Changes

Updated the monitor, its regression tests, the weekly practice procedure and
the setup guide. The focused monitor suite passed 32 tests. It checks the
0/16/4 split with three rejected recommendations, the 21st queued and mixed
recommendation, all twenty external IDs, rejection of a missing or blank
explanation, and explained completions at nineteen and zero studies.
It also verifies that initial screening never adds studies to the monthly
total and that a rejected completion leaves the queue, TODO and display
cache unchanged.

All 349 shared-script tests passed with no skips. Instruction lint found
no errors or warnings. Readback reproduced the existing report digests,
five, five and twelve recommendations, and 22 monthly studies. The weekly
brief exposes the new targets. The live discovery state and TODO were
byte-for-byte unchanged after the checks.

## Status and risks

The December 16 reports, their decision tasks and schedule remain intact.
The new completion contract will first apply to the next registered weekly
review.

## Portable lesson

none

## Task metrics: agents-weekly-flexible-capacity-20261216

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-flexible-capacity-20261216",
  "created": "2026-12-16T01:06:36.850872+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "automation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified redistribution, twenty-first study refusal, a missing or blank shortfall, explained nineteen and zero studies, and legacy readback. The full shared-script suite passed 349 tests with zero skips.",
  "updated": "2026-12-16T01:06:36.850953+03:00"
}
```
