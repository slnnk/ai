---
system: agents
status: verified
checked: 2026-12-17
tags: [practice-discovery, weekly, decisions]
---
# Decisions on the third December 16 weekly practice review

## Task

Record the user’s December 17 confirmation of all 20 recommendations from the [third December 16 weekly practice review](2026-12-16-agents-practice-review-weekly-early-3.md#recommendations). The user confirmed 11 rejections and nine deferrals with the original conditions. The confirmation covers recording the decisions.

## Context

The monitor showed 20 pending decisions for report `2026-12-16-3`. The [December 17 review](2026-12-17-agents-practice-review-weekly-early-1.md#studies) kept the existing approach to recovery. The [second report’s timing measurements](2026-12-16-agents-weekly-decisions-1216-2.md#local-shell-startup) measured shell startup. Neither case met the corresponding deferral condition in this report.

## Actions

Compare the report, backlog and monitor by study ID. Record the 20 confirmed decisions with the December 17 decision date. Keep the nine deferrals in the existing backlog entry and check the monthly brief against those IDs.

## Findings

| No. | Study | Decision | Reason or condition |
| --- | --- | --- | --- |
| 1 | `6cba35aeb17f` Per-turn checkpoint streams | Deferred | Revisit after a concurrent session recovery problem. |
| 2 | `610f3b0dc0b7` Resume to interactive input | Deferred | Revisit after a repeatable local resume delay. |
| 3 | `04442f534164` Publish generated wikis | Rejected | Existing reviewed maps and lint cover the current workflow. |
| 4 | `e394ad6f6bc5` Capture a sanitized startup diagnostic | Deferred | Revisit after a comparable local failure with missing structured output. |
| 5 | `4ff04ed3bf0b` Add a quality checklist | Rejected | Existing evidence and baseline difficulty reviews cover the mechanism. |
| 6 | `4841cea58727` Add a migration procedure | Rejected | Existing affected-flow checks and supervised review cover the mechanism. |
| 7 | `9f9369c97f57` Change approval gates | Rejected | The reviewed source gives no evidence that a local gate should change. |
| 8 | `7fe34790a5d5` Calibrate a model-graded rubric | Deferred | Revisit after diagnosing a verified scoring gap. |
| 9 | `6dc584cb66a2` Use separate reply and delivery deadlines | Deferred | Revisit for an explicitly timed task with optional input. |
| 10 | `d8939898edc0` Compare semantic code retrieval | Deferred | Revisit after representative verified symbol search misses. |
| 11 | `f713492268aa` Install a compression proxy | Rejected | Use its prefix parity idea only in a relevant approved comparison. |
| 12 | `040e36aca042` Query large tool output through a local index | Deferred | Revisit after missed evidence in repeated runs with the existing bounded commands. |
| 13 | `77bda206320f` Install a second planning store | Rejected | Existing task notes carry the required checkpoint. |
| 14 | `eb6e876743b6` Score fault location and category | Deferred | Revisit once manual localization review has a measured bottleneck. |
| 15 | `238bcf0b8259` Install Inspect AI | Rejected | Existing controlled comparisons cover the current cases. |
| 16 | `b9c0926f7b65` Move execution to Managed Agents | Rejected | There is no verified managed execution need. |
| 17 | `36f18acd7afd` Add a general first-response metric | Rejected | The current metric already separates first and final outcomes. |
| 18 | `ecd886b36726` Compare per-document attribution | Deferred | Revisit after repeated attribution errors on evidence-heavy synthesis. |
| 19 | `f2d1f0d9644c` Install PDD Kit | Rejected | No untested critical invariant was identified for the current tasks. |
| 20 | `6a936dba0695` Index session transcripts with Deja Vu | Rejected | The added retention serves no established need. |

## Changes

The monitor readback matched all 20 IDs and the December 17 decision date. It lists 11 rejected studies as `not_applicable` and nine deferred studies as `not_started`. The monthly brief matched the nine deferred IDs and conditions in the same order. The [source review](2026-12-16-agents-practice-review-weekly-early-3.md) retained its original SHA-256 digest.

## Status and risks

The [central backlog](../../../TODO.md#knowledge-base) retains the nine deferrals for monthly review. Reconsider each study when its recorded condition is met. No implementation or pilot was started.

## Portable lesson

none

## Task metrics: agents-weekly-decisions-20261216-3

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-decisions-20261216-3",
  "created": "2026-12-17T23:59:54.577567+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "review",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "personal/knowledge/log/2026-12-17-agents-weekly-decisions-1216-3.md#changes",
  "updated": "2026-12-18T00:00:51.158585+03:00",
  "operations": {
    "weekly-practice-decisions": "2026-12-18T00:00:51.158533+03:00"
  }
}
```
