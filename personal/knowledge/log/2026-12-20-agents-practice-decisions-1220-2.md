---
system: agents
status: verified
checked: 2026-12-20
tags: [practice-discovery, weekly, decisions]
---
# Decisions for the second December 20 early agent practice report

## Task

On December 20, 2026, the user confirmed `Отложить 31, отклонить 17 и оставить две проверки открытыми для обсуждения` for the [second early weekly report of December 20](2026-12-20-agents-practice-review-weekly-early-2.md#recommendations).

## Context

The [decision procedure](../../../general/skills/agent-learning/references/practice-reviews.md#record-decisions-and-results) stores decisions separately from the recommendations in the archived report. Before this decision, the monitor showed 50 pending studies. The weekly task and the January 15, 2027 consolidated monthly task were both open.

## Actions

Matched the 50 study IDs and recommendation classifications across the archived table, the recommendation list, the weekly TODO entry and the monitor. Recorded the 48 approved outcomes together using `practice_monitor.py decisions --report-id 2026-12-20-2`.

## Findings

The user rejected 17 studies and deferred 31 under their [original conditions](2026-12-20-agents-practice-review-weekly-early-2.md#recommendations). The rejected studies have implementation status `not_applicable`. All 31 deferrals have status `not_started`. The two proposals remain pending for discussion.

- `external-14` checks whether a completion scorer rejects an untouched fixture and accepts the matching completed fixture using the same input and scorer. For example, a passing claim with no tool actions should fail for lack of evidence. A valid run with the expected suite and count should pass. The untouched fixture by itself cannot detect a claim that 99 tests passed when the completed receipt says 11. That requires an explicit assertion about the suite and count, as found in the [existing offline claim-check trial](2026-12-15-agents-three-offline-pilots.md#3-claim-check-and-minimal-harness). The proposed check can use saved evidence without model calls.
- `8854a087ab04` checks the scorer and tool wrapper when an approved evaluation batch changes either component. Compare saved traces with the required tool succeeding, the required call missing, and the required tool returning an error. Verify that the expected verdicts distinguish the three cases and that the check detects a deliberately broken scorer or wrapper. The existing [pair preflight](../../../general/skills/agent-learning/references/operations.md#pair-preflight) verifies the evaluation inputs. The proposed check would verify how recorded execution outputs are interpreted.

## Changes

Read back the 48 decisions, dates, implementation statuses and source links. Verified that both pending proposals and the archive digest stayed unchanged. The 31 deferrals remain under the open weekly task. Their original conditions appear in the monthly brief, and the consolidated January 15 task still contains 109 studies from seven reports.

## Status and risks

The [central backlog](../../../TODO.md#knowledge-base) retains the two open proposals and the report's original deferral conditions. The user authorized recording the outcomes. Neither check was approved or run.

## Portable lesson

none

## Task metrics: agents-practice-decisions-20261220-2

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-decisions-20261220-2",
  "created": "2026-12-20T01:44:21.795556+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified all 48 decisions, dates, implementation statuses and links, unchanged pending items and archive digest, exact 31 original conditions in the open weekly task and monthly brief, and unchanged consolidated monthly count of 109 studies in seven reports.",
  "operations": {
    "weekly-practice-decisions": "2026-12-20T01:44:21.795616+03:00"
  },
  "updated": "2026-12-20T01:44:21.795624+03:00"
}
```
