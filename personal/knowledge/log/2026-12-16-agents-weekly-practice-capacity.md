---
system: agents
status: verified
checked: 2026-12-16
tags: [practice-discovery, weekly]
---
# Weekly practice review capacity of twenty studies

## Task

The user asked to expand the weekly practice review from five studies to twenty and keep the existing category proportions. The new allocation is eight confirmed needs, eight promising developments, and four unexpected ideas.

## Context

The [review procedure](../../../general/skills/agent-learning/references/practice-reviews.md) requires screening every new version independently of the detailed study limit. The limit affects weekly report selection and recommendations. It does not change discovery, review dates, stored decisions, or the approval needed for implementation.

## Actions

Updated the weekly monitor's category limits and tied the recommendation cap and external ID range to their sum. Kept the same command syntax. Queue studies use the repeated category flags, while external studies count toward their categories in the report and the same total cap. Updated the review procedure and [setup guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery).

## Findings

Disposable fixtures cover a full 8/8/4 allocation, overflow in each category, a twenty-first recommendation in a mixed report, and all twenty external IDs. The last external ID is available to the decision register and monthly deferral lookup. Existing fixtures still cover five-study reports, old receipts, pending decisions and dated deferrals.

The test evidence helper verified 28 monitor tests and all 345 script tests without skips in Moscow time. The read-only weekly brief reports the new allocation and still shows December 21 as the next weekly review. The monthly brief remains due January 15 with the same two deferrals. The live discovery state, TODO and the December 15 and 16 review archives kept their original hashes.

## Changes

The [weekly monitor](../../../general/scripts/practice_monitor.py), its tests, the linked procedure, the setup guide and the active learning records reflect the new capacity. Existing weekly reports, discovery state, review dates and TODO entries retain their original contents.

## Status and risks

The larger limit applies to the next regular or separately requested weekly review. No review was run for this change. Actual study quality, review time and resource use at the new capacity remain unmeasured.

## Portable lesson

none

## Task metrics: agents-weekly-practice-capacity-20261216

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-practice-capacity-20261216",
  "created": "2026-12-16T00:38:55.836296+03:00",
  "first_result": "unknown",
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
  "evidence": "Verified 28 monitor tests and 345 total script tests with no skips. Live read-only brief shows 8/8/4 and the existing dates. Hashes of the discovery state, TODO and review archives are unchanged.",
  "updated": "2026-12-16T00:38:55.836354+03:00"
}
```
