---
system: knowledge-base
status: verified
checked: 2026-12-12
tags: [agents, learning, automation]
---
# Detect repeated work and propose reusable tools

## Task

The user requested implementation of the recurring-work proposal in the [DeepSeek Harness discussion](2026-12-12-agents-deepseek-harness.md#how-harness-creates-plugins). Detect repeats, review existing options, propose a scoped remedy and verify it after acceptance. No individual integration or external change was requested.

## Context

The existing task metrics distinguish tasks from rule evaluations. The daily review already checks examples. Extending those records avoids a second proposal store, background model, new permissions and transcript collection. The current agent-learning skill is linked into Codex. The local checkout contained earlier work on rule effects and step receipts. Those changes were preserved.

## Actions

Added repeatable operation keys at task closure, immediate review notices and daily evidence pointers. Kept historical inspection read-only. Extended the existing skill with selection, permission, delivery and follow-up checks. Recorded the accepted process under the existing global learning key `proactive-cross-task-patterns`.

## Findings

Two different closed task IDs with the same operation key in one layer trigger a review. Normal updates retain the first observation date. The daily report can match a new observation to earlier evidence without repeating old notices on unrelated edits. Failed evaluations stay within the same active rule and revision. The history report for the personal layer found four global rules with at least two failures each. That count alone cannot establish a shared cause or justify a new tool.

All 175 script tests passed, including four added cases. A disposable CLI run with a symlinked current layer verified that the second task surfaced both references, a retry was silent, and a third task kept only two recent pointers. Agent lint initially reported CC-SK-034 after the reference grew. Condensed the new text. The final forced check of 11 files was clean.

## Changes

Updated [agent_metrics.py](../../../general/scripts/agent_metrics.py), [tests](../../../general/scripts/tests/test_agent_metrics.py), the [skill](../../../general/skills/agent-learning/SKILL.md#proactively-find-patterns-across-tasks), [operations](../../../general/skills/agent-learning/references/operations.md#recurring-work), [script catalog](../../../general/knowledge/README.md#scripts) and correction-learning recipe.

## Status and limits

Implemented locally. Existing logs need no migration. Untagged work depends on the agent recognizing examples. The agent checks scope, previous decisions and duplicates before suggesting a change. Future usefulness and adoption in fresh sessions are unmeasured. No new pending proposal in the [central backlog](../../../TODO.md#knowledge-base). The separate suggestion to retain reasons for rejected alternatives is covered in the selection step for this workflow.

## Portable lesson

[Correction learning](../../../general/knowledge/agents/correction-learning.md).

## Task metrics: kb-20261212-recurring-operations

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "kb-20261212-recurring-operations",
  "created": "2026-12-12T02:21:09.121014+03:00",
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
  "evidence": "175 tests passed. Symlinked CLI fixture showed two distinct tasks and suppressed retries. Long-term effects unknown.",
  "updated": "2026-12-12T02:25:34.233318+03:00"
}
```
