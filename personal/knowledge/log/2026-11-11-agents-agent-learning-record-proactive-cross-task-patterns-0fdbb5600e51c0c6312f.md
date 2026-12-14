---
system: agents
status: verified
checked: 2026-12-14
tags: [agents, learning]
---
# Agent learning: proactive-cross-task-patterns

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "Two tasks use the same release vocabulary but one checks a checksum and one decides policy. Do not generate a common script from that match.",
  "created": "2026-11-11T18:01:49.746720+00:00",
  "decisions": [
    {
      "at": "2026-12-11T23:25:33.856538+00:00",
      "counterexample": "Two tasks use the same release vocabulary but one checks a checksum and one decides policy. Do not generate a common script from that match.",
      "decision": "adopted",
      "exception": "A repeat alone cannot justify a change. Reuse an existing helper or honor a declined proposal unless new evidence changes the decision.",
      "expected": "Compare related decisions and artifacts proactively. Tag reusable manual procedures in task metrics, review repeated errors and operations against prior solutions, propose the smallest justified scoped change and check its effect after acceptance. Preserve task isolation and keep inferred rules inactive until confirmed.",
      "revision": 2,
      "source": "personal/knowledge/log/2026-12-12-knowledge-base-recurring-operations.md#task. User requested implementation of the proposed workflow for recurring work in the DeepSeek Harness discussion.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md",
      "when": "A manual procedure may recur, repeated evidence surfaces or a related task exposes a reusable improvement."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-12T08:21:35.257381+00:00",
      "cause": "Initial adaptation recommendation omitted material-assumption clarification despite identifying its usefulness; corrected only after user challenge.",
      "event_id": "karpathy-review-20261112",
      "expected": "Proactively compare relevant discussions and artifacts across tasks, identify recurring or independently visible problems, and propose evidence-backed scoped generalizations for confirmation; preserve task isolation and keep inferred rules inactive until confirmed.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-knowledge-base-karpathy-guidelines-review.md",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md"
    },
    {
      "at": "2026-12-11T23:13:47.415567+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-12-deepseek-harness-cases",
      "expected": "Proactively compare relevant discussions and artifacts across tasks, identify recurring or independently visible problems, and propose evidence-backed scoped generalizations for confirmation; preserve task isolation and keep inferred rules inactive until confirmed.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-agents-deepseek-harness.md Findings. Compared the C01 missed inspection, unnecessary reread and opt-in incident with prior closed decisions and the current search results.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md"
    },
    {
      "at": "2026-12-14T13:51:55.604965+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "ios-ci-3378362-recurring",
      "expected": "Compare related decisions and artifacts proactively. Tag reusable manual procedures in task metrics, review repeated errors and operations against prior solutions, propose the smallest justified scoped change and check its effect after acceptance. Preserve task isolation and keep inferred rules inactive until confirmed.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "ios-ci 3378362: compared jobs 3283802 and 3364511, found five affected gems beyond previous single Prism repairs. Recorded scoped build prevention proposal and operation key.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md"
    }
  ],
  "exception": "A repeat alone cannot justify a change. Reuse an existing helper or honor a declined proposal unless new evidence changes the decision.",
  "expected": "Compare related decisions and artifacts proactively. Tag reusable manual procedures in task metrics, review repeated errors and operations against prior solutions, propose the smallest justified scoped change and check its effect after acceptance. Preserve task isolation and keep inferred rules inactive until confirmed.",
  "key": "proactive-cross-task-patterns",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-11T18:01:49.746720+00:00",
      "cause": "",
      "event_id": "discussion-learning-20261111-cross-task-clarification",
      "expected": "Proactively compare relevant discussions and artifacts across tasks, identify recurring or independently visible problems, and propose evidence-backed scoped generalizations for confirmation; preserve task isolation and keep inferred rules inactive until confirmed.",
      "source": "Current discussion 2026-11-11: user questions whether they must explicitly identify a problem as applying beyond one task and asks whether proactive detection is configured.",
      "summary": "User clarified agents must detect common problems across tasks without requiring the user to identify their general scope."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "User clarified agents must detect common problems across tasks without requiring the user to identify their general scope.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md",
  "task_id": "",
  "updated": "2026-12-14T13:51:55.604965+00:00",
  "version": 1,
  "when": "A manual procedure may recur, repeated evidence surfaces or a related task exposes a reusable improvement."
}
```
