---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: advisory-usage-signals

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "An intentional stability check can return identical data three times. Do not book the repeated reads as token savings.",
  "created": "2026-12-15T02:45:37.416183+00:00",
  "decisions": [],
  "evaluations": [],
  "exception": "Missing or truncated results do not prove repetition. Keep reports advisory.",
  "expected": "Review matching full read groups and large outputs from the summary. Check intent and coverage before drawing conclusions.",
  "key": "advisory-usage-signals",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T02:45:37.416183+00:00",
      "cause": "",
      "counterexample": "An intentional stability check can return identical data three times. Do not book the repeated reads as token savings.",
      "decision_point": "",
      "event_id": "agents-usage-signals-20261215",
      "exception": "Missing or truncated results do not prove repetition. Keep reports advisory.",
      "expected": "Review matching full read groups and large outputs from the summary. Check intent and coverage before drawing conclusions.",
      "source": "personal/knowledge/log/2026-12-15-agents-test-evidence-usage.md#task",
      "summary": "The user approved advisory reporting of repeated KB reads and large command output.",
      "when": "Reading weekly token usage or its daily review signals."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user approved advisory reporting of repeated KB reads and large command output.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/references/operations.md#daily-improvement-checks",
  "task_id": "",
  "updated": "2026-12-15T02:45:37.416183+00:00",
  "version": 1,
  "when": "Reading weekly token usage or its daily review signals."
}
```
