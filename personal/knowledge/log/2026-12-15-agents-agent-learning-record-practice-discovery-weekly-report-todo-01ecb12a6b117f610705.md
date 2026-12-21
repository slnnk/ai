---
system: agents
status: verified
checked: 2026-12-21
tags: [agents, learning]
---
# Agent learning: practice-discovery-weekly-report-todo

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "For 41 rejections and nine deferrals, record all and close the weekly task without asking. If one item warrants a pilot, ask only about that pilot.",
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
    },
    {
      "at": "2026-12-17T21:13:23.440933+00:00",
      "counterexample": "When a new weekly report still needs decisions, keep its dated task open and start the next independent review on schedule.",
      "decision": "adopted",
      "exception": "Keep existing separate follow-ups outside a scoped migration. A report remains open while any study needs a decision or accepted work is unfinished.",
      "expected": "Create one dated TODO for each new weekly report. Keep it open while decisions or accepted work are pending. Once only deferred studies remain, move them into the monthly task and retain the report ID, source, study IDs, conditions and decision links. Update the count and next monthly date through the practice monitor. Require explicit implementation approval.",
      "revision": 4,
      "source": "personal/knowledge/log/2026-12-18-agents-monthly-deferred-practices.md#task",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
      "when": "Saving or following up on a weekly agent practice report."
    },
    {
      "at": "2026-12-20T21:40:37.812464+00:00",
      "counterexample": "For 41 rejections and nine deferrals, record all and close the weekly task without asking. If one item warrants a pilot, ask only about that pilot.",
      "decision": "adopted",
      "exception": "Respect explicit user overrides. Implementation and pilots still require approval.",
      "expected": "Decide and record practice rejections and deferrals without confirmation. Ask only for implementation approval, including pilots. Reconcile each dated weekly TODO and consolidate deferred studies in the monthly task with report IDs, evidence, conditions and dates. Keep pending proposals and unfinished accepted work open.",
      "revision": 5,
      "source": "User direction after the 2026-12-21 weekly report decisions. Future rejections and deferrals need no user consent. Involve the user only for implementation.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
      "when": "Completing or following up on weekly, additional or monthly agent practice reviews."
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
  "exception": "Respect explicit user overrides. Implementation and pilots still require approval.",
  "expected": "Decide and record practice rejections and deferrals without confirmation. Ask only for implementation approval, including pilots. Reconcile each dated weekly TODO and consolidate deferred studies in the monthly task with report IDs, evidence, conditions and dates. Keep pending proposals and unfinished accepted work open.",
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
  "revision": 5,
  "scope": "global",
  "summary": "Keep weekly decisions by report and consolidate eligible deferred studies into one monthly backlog task.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions",
  "task_id": "",
  "updated": "2026-12-20T21:40:37.812464+00:00",
  "version": 1,
  "when": "Completing or following up on weekly, additional or monthly agent practice reviews."
}
```
