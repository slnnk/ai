---
system: agents
status: verified
checked: 2026-12-18
tags: [agents, learning]
---
# Agent learning: practice-discovery-weekly-report-todo

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "When the user has not answered last week, keep its report open and investigate a new batch within the current capacity. Do not replace the first report or treat silence as acceptance.",
  "created": "2026-12-15T02:01:44.465909+00:00",
  "decisions": [
    {
      "at": "2026-12-15T02:59:26.959166+00:00",
      "counterexample": "When the user has not answered last week, keep its report open and investigate five new eligible leads for this week. Do not replace the first report or treat silence as acceptance.",
      "decision": "adopted",
      "exception": "Only weekly reports get this automatic decision task. Keep an existing task on retry. Do not invent studies when suitable leads are missing.",
      "expected": "Preserve one dated TODO per weekly practice review with recommendations. Keep the next batch independent. Revisit deferred ideas monthly and require explicit implementation approval. Record user decisions, dates, implementation status and result links per report and study in the monitor. Update after implementation and reconcile the TODO.",
      "revision": 2,
      "source": "personal/knowledge/log/2026-12-15-agents-practice-decisions.md#task: user approved tracking decisions and implementation separately in local state and backfilling the five studies.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
      "when": "Saving or following up on a weekly agent practice report."
    },
    {
      "at": "2026-12-15T21:38:10.133514+00:00",
      "counterexample": "When the user has not answered last week, keep its report open and investigate a new batch within the current capacity. Do not replace the first report or treat silence as acceptance.",
      "decision": "adopted",
      "exception": "Only weekly reports get this automatic decision task. Keep an existing task on retry. Do not invent studies when suitable leads are missing.",
      "expected": "Preserve one dated TODO per weekly practice review with recommendations. Keep the next batch independent. Revisit deferred ideas monthly and require explicit implementation approval. Record user decisions, dates, implementation status and result links per report and study in the monitor. Update after implementation and reconcile the TODO.",
      "revision": 3,
      "source": "personal/knowledge/log/2026-12-16-agents-weekly-practice-capacity.md#task",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
      "when": "Saving or following up on a weekly agent practice report."
    }
  ],
  "evaluations": [
    {
      "at": "2026-12-15T02:18:06.322932+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-weekly-decisions-20261215",
      "expected": "Preserve one dated TODO linked to each weekly practice review and its recommendations. An open task does not delay the next batch. Revisit deferred ideas monthly and wait for explicit implementation approval.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-weekly-decisions-1215.md: kept the dated report linked, checked the monthly reader selects only the deferred citation item and preserved the archived report.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions"
    },
    {
      "at": "2026-12-15T02:59:26.828249+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-practice-decisions-20261215",
      "expected": "Preserve one dated TODO linked to each weekly practice review and its recommendations. An open task does not delay the next batch. Revisit deferred ideas monthly and wait for explicit implementation approval.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-practice-decisions.md#findings: original report task retained with exactly one deferred study, archive verified and both next dates unchanged.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions"
    },
    {
      "at": "2026-12-17T21:00:51.309246+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-17-weekly-report-1216-3-decisions",
      "expected": "Preserve one dated TODO per weekly practice review with recommendations. Keep the next batch independent. Revisit deferred ideas monthly and require explicit implementation approval. Record user decisions, dates, implementation status and result links per report and study in the monitor. Update after implementation and reconcile the TODO.",
      "outcome": "pass",
      "revision": 3,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-17-agents-weekly-decisions-1216-3.md#changes",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions"
    }
  ],
  "exception": "Only weekly reports get this automatic decision task. Keep an existing task on retry. Do not invent studies when suitable leads are missing.",
  "expected": "Preserve one dated TODO per weekly practice review with recommendations. Keep the next batch independent. Revisit deferred ideas monthly and require explicit implementation approval. Record user decisions, dates, implementation status and result links per report and study in the monitor. Update after implementation and reconcile the TODO.",
  "key": "practice-discovery-weekly-report-todo",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T02:01:44.465909+00:00",
      "cause": "",
      "counterexample": "When the user has not answered last week, keep its report open and investigate five new eligible leads for this week. Do not replace the first report or treat silence as acceptance.",
      "decision_point": "",
      "event_id": "20261215-weekly-unanswered-reports",
      "exception": "Only weekly reports get this automatic decision task. Keep an existing task on retry. Do not invent studies when suitable leads are missing.",
      "expected": "Preserve one dated TODO linked to each weekly practice review and its recommendations. An open task does not delay the next batch. Revisit deferred ideas monthly and wait for explicit implementation approval.",
      "source": "personal/knowledge/log/2026-12-15-agents-weekly-report-followup.md",
      "summary": "The user wants to return to unanswered reports and continue receiving fresh weekly studies.",
      "when": "Saving or following up on a weekly agent practice report."
    }
  ],
  "repo": "",
  "revision": 3,
  "scope": "global",
  "summary": "The user wants to return to unanswered reports and continue receiving fresh weekly studies.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
  "task_id": "",
  "updated": "2026-12-17T21:00:51.309246+00:00",
  "version": 1,
  "when": "Saving or following up on a weekly agent practice report."
}
```
