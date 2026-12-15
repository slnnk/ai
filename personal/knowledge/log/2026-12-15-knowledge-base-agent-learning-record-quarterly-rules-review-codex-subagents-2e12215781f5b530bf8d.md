---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: quarterly-rules-review-codex-subagents

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A stale-note listing uses the existing operational helper and does not launch an architecture audit.",
  "created": "2026-12-15T04:16:33.459169+00:00",
  "decisions": [
    {
      "at": "2026-12-15T04:36:31.220577+00:00",
      "counterexample": "Do not run a red and blue rules contest or hide the current architecture from a quarterly reviewer. Do not import this workflow into a monthly factual review.",
      "decision": "adopted",
      "exception": "Monthly knowledge reviews retain their separately approved tool-free API route. Procedure approval alone does not restart the Q4 review.",
      "expected": "Review the current architecture, current primary sources and alternatives under shared constraints. Give one fresh Codex subagent only the sanitized architecture comparison and selected public evidence, with instructions to make no tool calls. Keep the critique verbatim and answer material challenges. Keep the critical review pending when the required route is unavailable.",
      "revision": 2,
      "source": "2026-12-15 user approved the redesigned quarterly architecture review. See personal/knowledge/log/2026-12-15-knowledge-base-quarterly-agent-rules-review-2026-q4.md#approved-architecture-review-procedure.",
      "target": "/home/slnnk/ai/general/skills/knowledge-review/references/protocol.md#quarterly-codex-reviewers",
      "when": "The user has approved a quarterly agent architecture review."
    },
    {
      "at": "2026-12-15T04:43:15.793818+00:00",
      "counterexample": "A stale-note listing uses the existing operational helper and does not launch an architecture audit.",
      "decision": "adopted",
      "exception": "Operational checks and factual note staleness remain separate. Procedure approval alone does not start either review.",
      "expected": "Assess all 13 architecture areas and their interfaces against current primary practices, tools and alternatives. Monthly covers the past month and incremental evolution. Quarterly covers longer-term architecture and a design from scratch. Use the same native Codex second opinion without tools or a separate API. Preserve the critique and explain material challenges.",
      "revision": 3,
      "source": "2026-12-15 user approved shared monthly and quarterly architecture reviews. See personal/knowledge/log/2026-12-15-knowledge-base-quarterly-agent-rules-review-2026-q4.md#shared-monthly-and-quarterly-architecture-reviews.",
      "target": "/home/slnnk/ai/general/skills/knowledge-review/references/protocol.md#shared-scope",
      "when": "The user approves a monthly or quarterly agent architecture review."
    }
  ],
  "evaluations": [
    {
      "at": "2026-12-15T04:22:12.288328+00:00",
      "cause": "Native Codex fresh-turn reviewers were given the same injected AGENTS.md content containing relevant incumbent rules, despite four fork_turns none launches and zero recorded tool calls. The comparison was invalidated and the review left pending.",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-15-quarterly-rules-review-live-bootstrap",
      "expected": "Use a fresh Codex subagent with no inherited conversation for every quarterly reviewer role and judge order. Give it only its inspected role packet and require zero tool calls. Keep the reports verbatim and answer them separately against internal evidence. Leave the review pending if the required boundary cannot be maintained.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-knowledge-base-quarterly-agent-rules-review-2026-q4.md#restart-and-independence-check and private bootstrap-evidence.json",
      "target": "/home/slnnk/ai/general/skills/knowledge-review/references/protocol.md#quarterly-codex-reviewers"
    },
    {
      "at": "2026-12-15T04:52:18.851146+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-15-q4-architecture-audit",
      "expected": "Assess all 13 architecture areas and their interfaces against current primary practices, tools and alternatives. Monthly covers the past month and incremental evolution. Quarterly covers longer-term architecture and a design from scratch. Use the same native Codex second opinion without tools or a separate API. Preserve the critique and explain material challenges.",
      "outcome": "pass",
      "revision": 3,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-knowledge-base-quarterly-agent-rules-review-2026-q4.md#architecture-audit-completed and private architecture/critic.receipt.json",
      "target": "/home/slnnk/ai/general/skills/knowledge-review/references/protocol.md#shared-scope"
    }
  ],
  "exception": "Operational checks and factual note staleness remain separate. Procedure approval alone does not start either review.",
  "expected": "Assess all 13 architecture areas and their interfaces against current primary practices, tools and alternatives. Monthly covers the past month and incremental evolution. Quarterly covers longer-term architecture and a design from scratch. Use the same native Codex second opinion without tools or a separate API. Preserve the critique and explain material challenges.",
  "key": "quarterly-rules-review-codex-subagents",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T04:16:33.459169+00:00",
      "cause": "",
      "counterexample": "A scheduled monthly knowledge review does not use this quarterly route. A Codex reviewer that reads workspace files cannot supply a valid quarterly blind report.",
      "decision_point": "",
      "event_id": "2026-12-15-quarterly-rules-review-codex-subagents",
      "exception": "Monthly knowledge reviews keep their separately approved tool-free API route. The stopped 2026-Q4 run does not restart automatically.",
      "expected": "Use a fresh Codex subagent with no inherited conversation for every quarterly reviewer role and judge order. Give it only its inspected role packet and require zero tool calls. Keep the reports verbatim and answer them separately against internal evidence. Leave the review pending if the required boundary cannot be maintained.",
      "source": "2026-12-15 user decision in the quarterly review discussion. See personal/knowledge/log/2026-12-15-knowledge-base-quarterly-agent-rules-review-2026-q4.md.",
      "summary": "The user chose fresh Codex subagents for quarterly agent rules reviews without a separate API request.",
      "when": "The user has approved a quarterly agent rules review."
    }
  ],
  "repo": "",
  "revision": 3,
  "scope": "global",
  "summary": "Both agent architecture reviews cover the same system and use a fresh Codex subagent for a critical second opinion without a separate API.",
  "system": "knowledge-base",
  "target": "/home/slnnk/ai/general/skills/knowledge-review/references/protocol.md#shared-scope",
  "task_id": "",
  "updated": "2026-12-15T04:52:18.851146+00:00",
  "version": 1,
  "when": "The user approves a monthly or quarterly agent architecture review."
}
```
