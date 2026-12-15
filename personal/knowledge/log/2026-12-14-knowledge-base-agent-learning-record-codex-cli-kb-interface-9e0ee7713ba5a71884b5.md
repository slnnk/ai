---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: codex-cli-kb-interface

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A request to simplify TODO listing in Codex calls for keeping the existing prompt, while an explicit request for a standalone terminal utility can justify a separate command.",
  "created": "2026-12-14T22:08:28.571333+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-14T22:34:57.080358+00:00",
      "cause": "",
      "contrast": "Both variants used the same Codex CLI with the existing todo.py and no new user-facing command.",
      "decision_point": "Kept ordinary TODO prompts in Codex CLI and its current renderer.",
      "effect": "unchanged",
      "event_id": "2026-12-15-local-report-paired-run-interface",
      "expected": "Keep Codex CLI as the preferred user interface for everyday knowledge-base tasks. Existing scripts can run behind it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "2026-12-15 knowledge-base-codex-request-baseline.md, approved diff and local paired CLI trials",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-12-14T22:42:40.986732+00:00",
      "cause": "",
      "contrast": "The ordinary prompt and existing interface remained in place in both the paired trial and the follow-up.",
      "decision_point": "Preserved plain todo in Codex CLI after reviewing the shell prefix and hook contracts.",
      "effect": "unchanged",
      "event_id": "2026-12-15-todo-direct-output-research",
      "expected": "Keep Codex CLI as the preferred user interface for everyday knowledge-base tasks. Existing scripts can run behind it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "2026-12-15 Codex request baseline, search fix and CLI output review",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    }
  ],
  "exception": "A user request for a separate interface changes this choice for that task.",
  "expected": "Keep Codex CLI as the preferred user interface for everyday knowledge-base tasks. Existing scripts can run behind it.",
  "key": "codex-cli-kb-interface",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-14T22:08:28.571333+00:00",
      "cause": "",
      "counterexample": "A request to simplify TODO listing in Codex calls for keeping the existing prompt, while an explicit request for a standalone terminal utility can justify a separate command.",
      "decision_point": "The assistant proposed an additional ai CLI while discussing how to reduce the overhead of listing tasks in Codex.",
      "event_id": "2026-12-15-todo-codex-cli-preference",
      "exception": "A user request for a separate interface changes this choice for that task.",
      "expected": "Keep Codex CLI as the preferred user interface for everyday knowledge-base tasks. Existing scripts can run behind it.",
      "source": "2026-12-15 TODO discussion, user response to the unified ai CLI proposal",
      "summary": "The user declined a separate ai CLI for everyday knowledge-base work and prefers Codex CLI.",
      "when": "Choosing an interface for TODO listing, knowledge search or similar routine reports."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user declined a separate ai CLI for everyday knowledge-base work and prefers Codex CLI.",
  "system": "knowledge-base",
  "target": "/home/slnnk/ai/general/knowledge/README.md",
  "task_id": "",
  "updated": "2026-12-14T22:42:40.986732+00:00",
  "version": 1,
  "when": "Choosing an interface for TODO listing, knowledge search or similar routine reports."
}
```
