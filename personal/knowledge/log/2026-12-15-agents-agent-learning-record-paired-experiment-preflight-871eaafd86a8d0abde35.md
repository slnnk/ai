---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: paired-experiment-preflight

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "Identical prompts are valid for a model-only comparison. Block a prompt change when the final prompt did not change.",
  "created": "2026-12-15T02:24:56.044699+00:00",
  "decisions": [],
  "evaluations": [],
  "exception": "Ordinary calls and offline analysis of completed runs do not require a launch check.",
  "expected": "Declare one change or an intentional repeat. Use agent_preflight.run_pair on both final inputs before model dispatch. Stop on errors and record first and latest decisions in the open task.",
  "key": "paired-experiment-preflight",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T02:24:56.044699+00:00",
      "cause": "",
      "counterexample": "Identical prompts are valid for a model-only comparison. Block a prompt change when the final prompt did not change.",
      "decision_point": "",
      "event_id": "agents-preflight-adoption-20261215",
      "exception": "Ordinary calls and offline analysis of completed runs do not require a launch check.",
      "expected": "Declare one change or an intentional repeat. Use agent_preflight.run_pair on both final inputs before model dispatch. Stop on errors and record first and latest decisions in the open task.",
      "source": "personal/knowledge/log/2026-12-15-agents-experiment-preflight.md#task",
      "summary": "The user approved the local Model Citizen comparison preflight and metrics after the offline pilot.",
      "when": "Launching paired model experiments, including comparisons of instructions, models, tooling or token usage."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user approved the local Model Citizen comparison preflight and metrics after the offline pilot.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/references/operations.md#pair-preflight",
  "task_id": "",
  "updated": "2026-12-15T02:24:56.044699+00:00",
  "version": 1,
  "when": "Launching paired model experiments, including comparisons of instructions, models, tooling or token usage."
}
```
