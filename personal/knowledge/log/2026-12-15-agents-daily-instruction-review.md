---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, metrics, knowledge-base]
---
# Daily review of instruction scope and repeated work

## Task

The user approved extending daily analysis to find instruction limits, duplicate
rules, avoidable reads, repeated errors, unnecessary actions and manual work worth
automating. Diagnosis is proactive. Implementation of each remedy needs approval.

## Context

The trusted prompt hook and the fallback already call the same metrics preparation.
Existing recurrence checks cover two distinct closed tasks with one operation or
two failed evaluations of an active rule revision. The December 15 review was
already complete. Its state and snapshot must remain unchanged.

## Actions

Compared the old size warning with early detection and checked section lengths
against the actual Markdown navigator. Ran an isolated preparation twice with
the current KB, a temporary receipt directory, a simulated next day and a stub
for usage totals. Ran the full local test suite and the instruction linter.

## Findings

The old warning applies only above 5,632 bytes. The new check flagged 5,625
bytes and three sections containing separately triggered rules. The registry
description in `repos.md` takes 7 lines out of 120. A registry-only lookup
can stop before the next heading. The four named triggers for editing, review,
simplicity and Git each returned their complete text independently. The other
two candidates were Layers (22 direct lines of 48) and Frontmatter (12 of 47).
The latter often needs bookkeeping at the same time. Nesting does not prove waste.
The weekly usage summary has incomplete parser coverage. No repeated full reads
appeared in its top five. No matching repeated prose blocks were observed.

The first full run exposed an optional-field lookup on a minimal snapshot.
After making the reminder compatible with partial input, 253 tests passed.
This included prompt and fallback collection, threshold transitions, duplicate
and fenced text, pending reuse, acknowledgment, missing input and an updated
task with no new avoidable actions. The local collector took a median 8.26 ms
over ten warm calls. The simulated first call produced four instruction signals.
The repeat preserved the snapshot digest and did not announce them again.

## Changes

The [collector](../../../general/scripts/agent_review.py) feeds the existing
[metrics helper](../../../general/scripts/agent_metrics.py). Its baseline moves
on acknowledged review. The [learning procedure](../../../general/skills/agent-learning/references/operations.md#daily-improvement-checks)
requires impact assessment, a concrete proposal and verification after approval.
No new hook, timer, service or permission. No changes to the global entry point.

## Status and risks

Implemented on December 15. The next normal review will collect the first live
baseline. Detection is heuristic and does not establish savings or behavior
change. Evidence for the separate [backlog](../../../TODO.md#knowledge-base)
decision is the size and section comparison above. A suitable control checks
that a focused registry lookup still leaves all approval rules accessible for
publication. Evaluate a separate rules directory only if focused lookup still
fails after simpler changes.

The user subsequently approved the instruction proposal on December 15.
The [implementation and checks](2026-12-15-agents-instruction-scope.md#findings)
confirmed that the registry lookup now returns seven lines and preserves both
approval stages.

## Portable lesson

[Daily metrics](../../../general/knowledge/README.md#daily-sync)

## Task metrics: daily-instruction-review-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "daily-instruction-review-20261215",
  "created": "2026-12-15T03:46:33.906800+03:00",
  "first_result": "fail",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "01a2770b-7c65-7622-8d41-f42759860e71",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Initial minimal snapshot fixture exposed missing field. After recovery, 253 tests passed, including prompt and fallback. A live-input preview in temporary state verified initial detection and pending reuse.",
  "updated": "2026-12-15T03:51:15.355997+03:00"
}
```
