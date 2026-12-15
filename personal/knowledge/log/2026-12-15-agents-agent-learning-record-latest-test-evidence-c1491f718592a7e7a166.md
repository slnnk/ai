---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: latest-test-evidence

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A newer focused run cannot confirm the full suite. Report its actual scope or rerun the full suite if authorized.",
  "created": "2026-12-15T02:45:37.287859+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-15T02:59:27.222960+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-practice-decisions-20261215",
      "expected": "Verify the latest attempt, command, relevant input hashes and pass and skip counts before reporting success. Use local test evidence for supported runs.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-practice-decisions.md#findings: checked full script suite command, inputs, 322 passes and zero skips against the latest receipt after a focused run.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/references/operations.md#test-evidence"
    }
  ],
  "exception": "For other runners verify the same facts manually. Unrelated bookkeeping outside the scope does not invalidate a pass.",
  "expected": "Verify the latest attempt, command, relevant input hashes and pass and skip counts before reporting success. Use local test evidence for supported runs.",
  "key": "latest-test-evidence",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T02:45:37.287859+00:00",
      "cause": "",
      "counterexample": "A newer focused run cannot confirm the full suite. Report its actual scope or rerun the full suite if authorized.",
      "decision_point": "",
      "event_id": "agents-test-evidence-20261215",
      "exception": "For other runners verify the same facts manually. Unrelated bookkeeping outside the scope does not invalidate a pass.",
      "expected": "Verify the latest attempt, command, relevant input hashes and pass and skip counts before reporting success. Use local test evidence for supported runs.",
      "source": "personal/knowledge/log/2026-12-15-agents-test-evidence-usage.md#task",
      "summary": "The user approved checking test claims against actual run scope, counts and relevant edits.",
      "when": "Running tests and reporting their results."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user approved checking test claims against actual run scope, counts and relevant edits.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/references/operations.md#test-evidence",
  "task_id": "",
  "updated": "2026-12-15T02:59:27.222960+00:00",
  "version": 1,
  "when": "Running tests and reporting their results."
}
```
