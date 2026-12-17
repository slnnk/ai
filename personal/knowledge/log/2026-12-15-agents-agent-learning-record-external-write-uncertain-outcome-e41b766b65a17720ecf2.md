---
system: agents
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: external-write-uncertain-outcome

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "After an update request times out, a read-only lookup shows the desired change on the exact resource. Treat the write as complete and do not send a duplicate.",
  "created": "2026-12-15T22:12:41.826371+00:00",
  "decisions": [],
  "evaluations": [],
  "exception": "A definite refusal can establish non-application. A retry still requires applicable existing authorization.",
  "expected": "Reconcile actual state by operation or resource ID or intended effect via a read-only check. Do not retry after confirmed success. If still unknown, stop and report. Retry after confirmed non-application only within existing authorization.",
  "key": "external-write-uncertain-outcome",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T22:12:41.826371+00:00",
      "cause": "",
      "counterexample": "After an update request times out, a read-only lookup shows the desired change on the exact resource. Treat the write as complete and do not send a duplicate.",
      "decision_point": "",
      "event_id": "2026-12-16-weekly-review-2-external-write-recovery-decision",
      "exception": "A definite refusal can establish non-application. A retry still requires applicable existing authorization.",
      "expected": "Reconcile actual state by operation or resource ID or intended effect via a read-only check. Do not retry after confirmed success. If still unknown, stop and report. Retry after confirmed non-application only within existing authorization.",
      "source": "personal/knowledge/log/2026-12-16-agents-weekly-decisions-1216-2.md#external-write-recovery",
      "summary": "The user chose a shared rule for handling an external write with an uncertain outcome.",
      "when": "A timeout, interrupted response, or other uncertainty leaves an external write outcome unknown."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user chose a shared rule for handling an external write with an uncertain outcome.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md#external-changes",
  "task_id": "",
  "updated": "2026-12-15T22:12:41.826371+00:00",
  "version": 1,
  "when": "A timeout, interrupted response, or other uncertainty leaves an external write outcome unknown."
}
```
