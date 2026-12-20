---
system: agents
status: verified
checked: 2026-12-20
tags: [agents, learning]
---
# Agent learning: revisit-design-tradeoffs

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A routine label edit needs no design review. A timeout on every prompt warrants checking whether the prompt can proceed safely without a fresh reading.",
  "created": "2026-12-19T23:05:10.326105+00:00",
  "decisions": [
    {
      "at": "2026-12-19T23:07:03.381214+00:00",
      "counterexample": "A routine label edit needs no design review. A timeout on every prompt warrants checking whether the prompt can proceed safely without a fresh reading.",
      "decision": "adopted",
      "exception": "Skip routine changes without these tradeoffs.",
      "expected": "Before choosing architecture compare materially different approaches against the same criteria, justify the recommendation or explain why only one works. Preserve approvals. Check the original goal, conditions favoring each option, data freshness and removable dependencies.",
      "revision": 2,
      "source": "User approved the independent comparison of architectural alternatives following the Superpowers brainstorming discussion on 2026-12-20.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#simplicity",
      "when": "Choosing architecture, resolving competing goals or encountering significant constraints."
    }
  ],
  "evaluations": [],
  "exception": "Skip routine changes without these tradeoffs.",
  "expected": "Before choosing architecture compare materially different approaches against the same criteria, justify the recommendation or explain why only one works. Preserve approvals. Check the original goal, conditions favoring each option, data freshness and removable dependencies.",
  "key": "revisit-design-tradeoffs",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-19T23:05:10.326105+00:00",
      "cause": "",
      "counterexample": "A routine label edit needs no design review. A timeout on every prompt warrants checking whether the prompt can proceed safely without a fresh reading.",
      "decision_point": "The agent proposed longer waits after two timeouts despite the goal of reducing latency.",
      "event_id": "2026-12-20-weekly-delegation-retrospective-approved",
      "exception": "Skip routine changes without these tradeoffs.",
      "expected": "Check the original goal, conditions that favor different options, data freshness and whether blocking dependencies can be removed.",
      "source": "User approval after retrospective in personal/knowledge/log/2026-12-20-agents-codex-weekly-delegation.md, Portable lesson",
      "summary": "User approved four questions for reconsidering design decisions.",
      "when": "Choosing architecture, resolving competing goals or encountering significant constraints."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "Compare architectural alternatives independently and reconsider design tradeoffs.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md#simplicity",
  "task_id": "",
  "updated": "2026-12-19T23:07:03.381214+00:00",
  "version": 1,
  "when": "Choosing architecture, resolving competing goals or encountering significant constraints."
}
```
