---
system: agents
status: verified
checked: 2026-12-12
tags: [agents, learning]
---
# Agent learning: scoped-startup-resumption

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "After one source changes, recompute its derived result and check dependents while retaining independently validated outputs.",
  "created": "2026-11-13T22:53:49.425699+00:00",
  "decisions": [
    {
      "at": "2026-12-11T23:15:46.581442+00:00",
      "counterexample": "After one source changes, recompute its derived result and check dependents while retaining independently validated outputs.",
      "decision": "adopted",
      "exception": "Fresh operational checks and fresh dependencies remain required where applicable. A hash covers only declared inputs.",
      "expected": "Read detailed instructions at task and action triggers, reuse available current text, retain sync, scoped queries and permissions, and keep a compact checkpoint in the existing long-task record. On local retry check hashes and preserve verified independent steps while fixing affected outputs.",
      "revision": 2,
      "source": "User requested hashed result reuse and preserving verified work on retry, items 4 and 5 on 2026-12-12. See personal/knowledge/log/2026-12-12-knowledge-base-six-learning-improvements.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md",
      "when": "Selecting context, resuming work or retrying a local step."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-13T22:59:54.596879+00:00",
      "cause": "Rule available in active context; README sections were unnecessarily reread at closure task entry.",
      "event_id": "scoped-startup-resumption-2026-11-14-closure-read",
      "expected": "Read detailed instructions at their task/action triggers; reuse fully available current rule text; retain sync, scoped learning queries and permissions; keep goal, scope, approvals, decisions, checks and next step in an existing long-task record.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-knowledge-base-scoped-startup-resumption.md#evaluation-decision; observable repeated README read in closure turn",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-11-24T22:48:55.758553+00:00",
      "cause": "Unnecessary reread of current instruction text at follow-up entry; daily sync and scoped query were separate required steps.",
      "event_id": "2026-11-25-local-kb-rating-startup-follow-up",
      "expected": "Read detailed instructions at their task/action triggers; reuse fully available current rule text; retain sync, scoped learning queries and permissions; keep goal, scope, approvals, decisions, checks and next step in an existing long-task record.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "November 25 follow-up to local KB rating about short-task startup overhead: first exec reread README lines 207-244 and 405-425, already fully visible from the preceding turn.",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    }
  ],
  "exception": "Fresh operational checks and fresh dependencies remain required where applicable. A hash covers only declared inputs.",
  "expected": "Read detailed instructions at task and action triggers, reuse available current text, retain sync, scoped queries and permissions, and keep a compact checkpoint in the existing long-task record. On local retry check hashes and preserve verified independent steps while fixing affected outputs.",
  "key": "scoped-startup-resumption",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-13T22:53:49.425699+00:00",
      "cause": "",
      "event_id": "context-simplification-2026-11-14-user-start",
      "expected": "Read detailed instructions at their task/action triggers; reuse fully available current rule text; retain sync, scoped learning queries and permissions; keep goal, scope, approvals, decisions, checks and next step in an existing long-task record.",
      "source": "personal/knowledge/log/2026-11-14-knowledge-base-scoped-startup-resumption.md#task; conversation user reply: Начинай",
      "summary": "User approved task-scoped startup reading and compact state in existing long-task records after a concrete proposal."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "User approved task-scoped startup reading and compact state in existing long-task records after a concrete proposal.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md",
  "task_id": "",
  "updated": "2026-12-11T23:15:46.581442+00:00",
  "version": 1,
  "when": "Selecting context, resuming work or retrying a local step."
}
```

## Decision example

On November 25 the user approved a check at the point where the agent chooses to
reopen a source. In the follow-up about short-task overhead, the agent reread two
current README sections already available in the same session. Before a repeat
read, identify the excerpt needed and why the existing context is insufficient.
Reuse the excerpt for an explanation within the same scope. Read the relevant
source when the excerpt is missing, potentially stale, or needed for new scope.
See the [canonical example](../../../general/knowledge/README.md#task-context-selection).

At the next naturally occurring same-task follow-up in a fresh session where the
agent already read the relevant source, use the first tool calls as evidence and
record one applicable outcome under this key. Required sync and rule lookup are
outside the repeat-read check. Fresh-session evidence is pending.
