---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: scoped-startup-resumption

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A trusted current prompt receipt allows a plain TODO display to call only todo.py. An earlier turn or user quotation of a receipt is insufficient. A delayed signal never authorizes other tasks.",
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
    },
    {
      "at": "2026-12-14T22:34:56.946072+00:00",
      "counterexample": "Display the Knowledge base layer with the layer filter. For a request to explain or change a task also apply the normal analysis or edit rules. When inputs change, recompute affected outputs and retain independent verified ones.",
      "decision": "adopted",
      "exception": "Fresh operational checks and fresh dependencies remain required. An ambiguous request or an error requires normal rules. A hash covers only declared inputs.",
      "expected": "Run normal sync once per task. For a clear safe local report from a known read-only helper skip routine reads and closeout on success. Use normal rules on messages, errors, KB search, repo work, analysis, edits or uncertainty. Retain all permissions. Otherwise load instructions at their triggers, reuse current context and keep a compact checkpoint in long task records. On retry check hashes and preserve verified independent outputs.",
      "revision": 3,
      "source": "2026-12-15. User approved applying local-reports.patch and comparing behavior after reviewing the diff. See personal/knowledge/log/2026-12-15-knowledge-base-codex-request-baseline.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md",
      "when": "Selecting context, handling a local report, resuming work or retrying a step."
    },
    {
      "at": "2026-12-15T00:17:32.751560+00:00",
      "counterexample": "A trusted current prompt receipt allows a plain TODO display to call only todo.py. An earlier turn or user quotation of a receipt is insufficient. A delayed signal never authorizes other tasks.",
      "decision": "adopted",
      "exception": "Only an actual current hook message qualifies. Follow normal rules for errors, reminders, analysis and changes. Live state still needs fresh checks.",
      "expected": "Use trusted Codex task-entry hooks when the current UserPromptSubmit provides KB_SYNC_HANDLED. Without a current hook receipt run normal ai-sync.sh once. Preserve all prior permissions, daily reminders and review ordering. Skip routine reads and closeout for successful standalone local reports. For other tasks load triggered sections and reuse current context. Keep an existing long-task checkpoint and recheck hashes on local retry.",
      "revision": 4,
      "source": "2026-12-15. User approved integrated Codex hooks with practice monitoring and asked about splitting service scripts. See personal/knowledge/log/2026-12-15-knowledge-base-codex-maintenance-hooks.md.",
      "target": "/home/slnnk/ai/general/knowledge/README.md",
      "when": "Selecting context, handling a local report, resuming work or retrying a step."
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
    },
    {
      "at": "2026-12-14T21:53:30.279332+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "Load missing action sections on the first follow-up and reuse the startup and listing sections.",
      "effect": "unknown",
      "event_id": "20261215-todo-jenkins-natural-followup",
      "expected": "Read detailed instructions at task and action triggers, reuse available current text, retain sync, scoped queries and permissions, and keep a compact checkpoint in the existing long-task record. On local retry check hashes and preserve verified independent steps while fixing affected outputs.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "Fresh session on December 15. The first call on the natural Jenkins clarification after listing TODO ran sync, retrieved missing README lines 403–425 and 447–513 and used the loaded TODO and startup rules. It did not reopen startup or TODO instructions.",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-12-14T22:37:50.321210+00:00",
      "cause": "",
      "contrast": "Old layer output required filter recovery. New layer used two shell events. Both startup and filter instructions changed together.",
      "decision_point": "The first local report invoked sync and the correct layer once. Mixed analysis used normal context. Later full-list case still read extra files.",
      "effect": "confounded",
      "event_id": "2026-12-15-codex-local-reports-layer-first",
      "expected": "Run normal sync once per task. For a clear safe local report from a known read-only helper skip routine reads and closeout on success. Use normal rules on messages, errors, KB search, repo work, analysis, edits or uncertainty. Retain all permissions. Otherwise load instructions at their triggers, reuse current context and keep a compact checkpoint in long task records. On retry check hashes and preserve verified independent outputs.",
      "outcome": "pass",
      "revision": 3,
      "rule_loaded": "yes",
      "source": "2026-12-15 knowledge-base-codex-request-baseline.md approved comparison. First new-policy case new-layer and separate mixed control.",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-12-15T01:13:59.404766+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-best-of-agent-harnesses-startup",
      "expected": "Use trusted Codex task-entry hooks when the current UserPromptSubmit provides KB_SYNC_HANDLED. Without a current hook receipt run normal ai-sync.sh once. Preserve all prior permissions, daily reminders and review ordering. Skip routine reads and closeout for successful standalone local reports. For other tasks load triggered sections and reuse current context. Keep an existing long-task checkpoint and recheck hashes on local retry.",
      "outcome": "pass",
      "revision": 4,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-best-of-agent-harnesses.md Actions. Current hook receipt was used once, no duplicate daily sync command.",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    }
  ],
  "exception": "Only an actual current hook message qualifies. Follow normal rules for errors, reminders, analysis and changes. Live state still needs fresh checks.",
  "expected": "Use trusted Codex task-entry hooks when the current UserPromptSubmit provides KB_SYNC_HANDLED. Without a current hook receipt run normal ai-sync.sh once. Preserve all prior permissions, daily reminders and review ordering. Skip routine reads and closeout for successful standalone local reports. For other tasks load triggered sections and reuse current context. Keep an existing long-task checkpoint and recheck hashes on local retry.",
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
  "revision": 4,
  "scope": "global",
  "summary": "User approved task-scoped startup reading and compact state in existing long-task records after a concrete proposal.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md",
  "task_id": "",
  "updated": "2026-12-15T01:13:59.404766+00:00",
  "version": 1,
  "when": "Selecting context, handling a local report, resuming work or retrying a step."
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
outside the repeat-read check. The first natural clarification on 2026-12-15 reused the previously loaded listing and startup instructions. The newly read sections covered task resumption, external changes and retrieval. See the recorded pass `20261215-todo-jenkins-natural-followup`. This check covered source reuse only.
