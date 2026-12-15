---
system: agents
status: verified
checked: 2026-12-15
tags: [practice-discovery, todo]
---
# Keeping weekly practice reports available for user decisions

## Task

The user wants to be able to leave a weekly review unanswered, return to its five studies later and still receive a fresh batch the following week. They allowed the proposed outcome categories where useful. One dated task per report keeps the decision visible without creating five separate tasks.

## Context

The [early weekly review](2026-12-15-agents-practice-review-weekly-early.md) had five reviewed versions and a separate proposal for Model Citizen. The [screening workflow](2026-12-15-agents-best-of-agent-harnesses.md#weekly-screening-of-all-new-versions) already handles new and retained leads. Its 90-day history cannot serve as the permanent user backlog.

## Actions

Attached the five recommendations to one dated task in [Knowledge base](../../../TODO.md#knowledge-base). The Model Citizen comparison criteria remain there. The dated report and its receipt are unchanged. Tested two subsequent weeks without user replies, including a retry after an interrupted state save and a monthly brief after receipt expiry.

## Findings

The [weekly completion command](../../../general/scripts/practice_monitor.py) validates a recommendation for each selected ID and writes a linked report task with its Russian display title before acknowledging completion. A retry reuses the same task. The next weekly selection does not consult previous decisions. Monthly briefs extract deferred studies from all open reports. No new hook or scheduling change is required.

For December 15 the agent recommends considering the Model Citizen comparison check. Minimal Harness is deferred to the existing claim-check assessment and DeepMind citation checking to the monthly review. OrcaReplay and production monitoring overlap with existing controls. These are recommendations awaiting the user's judgment. No adoption was authorized.

Passed 38 practice tests, 24 TODO tests and 10 notice tests. A disposable copy of the real queue and TODO retained all three reports and 15 studies after simulated December 21 and 28 runs. The real queue remained at 153 pending entries with its original file digest. The live monthly brief returned the two deferred IDs. The local Russian display cache at `~/ai-data/todo/display-ru.json` occupies 152 KiB and remains necessary for normal backlog rendering.

## Changes

Updated the [monitor tests](../../../general/scripts/tests/test_practice_monitor.py), [review procedure](../../../general/skills/agent-learning/references/practice-reviews.md), [setup guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery), monitor and central TODO. The recommendations are separate from discovery statuses. Only the historical December 15 task was populated directly from the prior review.

## Status and risks

The December 15 report remains open for the user. New studies depend on available relevant leads and an active session. The next weekly and monthly dates remain December 21 and January 15. No background job or external change was made.

## Portable lesson

none

## Task metrics: agents-weekly-followup-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-followup-20261215",
  "created": "2026-12-15T04:58:18.646634+03:00",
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
  "evidence": "Tested unanswered weekly reports using two new five-study batches, monthly deferred list, retry after interrupted save and 72 tests. Verified first report on the live backlog.",
  "updated": "2026-12-15T05:01:44.837463+03:00"
}
```
