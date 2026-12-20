---
system: agents
status: verified
checked: 2026-12-20
tags: [agents, learning]
---
# Agent learning: single-sol-default

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "At 70% remaining, run a short check directly in Astra. At 25% remaining, that same check goes to the one Sol executor. A plain TODO listing can still use its standalone helper.",
  "created": "2026-11-08T22:20:10.589717+00:00",
  "decisions": [
    {
      "at": "2026-11-18T21:41:05.975494+00:00",
      "decision": "adopted",
      "expected": "Use one Sol agent by default. Add helpers only with explicit authorization for the current task or when Review evidence calls for one independent design reviewer. File count and log length alone do not authorize delegation.",
      "revision": 2,
      "source": "personal/knowledge/log/2026-11-19-agents-memory-and-design-review-tools.md#standing-review-trigger",
      "target": "/home/slnnk/ai/general/knowledge/README.md#economical-tool-use"
    },
    {
      "at": "2026-12-15T03:10:20.707457+00:00",
      "counterexample": "Read one file directly. Delegate a planned implementation and checks to one Sol executor.",
      "decision": "adopted",
      "exception": "Keep short actions local, honor overrides and disclose fallback if the role and explicit model selection are unavailable.",
      "expected": "Keep planning, decisions and verification with gpt-6.3-astra medium. Spawn one sol_executor (gpt-6.2-sol medium) for substantive bounded execution with checks. Preserve approvals and the independent review rule.",
      "revision": 3,
      "source": "2026-12-15 user requested Astra medium planning and Sol medium execution and authorized implementation after checking Codex defaults",
      "target": "/home/slnnk/ai/general/knowledge/README.md#economical-tool-use",
      "when": "The main Codex agent has a substantive executable task."
    },
    {
      "at": "2026-12-15T03:35:36.417657+00:00",
      "counterexample": "Delegate checking Codex CLI ! support in the official documentation to Sol. For a plain TODO listing, Astra runs the known helper directly.",
      "decision": "adopted",
      "exception": "The main agent can run known helpers for standalone local reports. Explicit user overrides and task-specific exceptions take precedence. If the role is unavailable, request the same model and effort when supported. Otherwise disclose the limitation and proceed locally.",
      "expected": "Keep analysis, planning, approvals, decisions, required instruction reads, evidence review and the final answer with GPT-6.3 Astra medium. Delegate even short technical checks, research, web and documentation lookups, commands, edits and tests to one GPT-6.2 Sol medium sol_executor. Reuse it for follow-ups. Preserve approvals and the independent review rule.",
      "revision": 4,
      "source": "2026-12-15 Codex CLI ! support discussion: the user asked to prevent Astra from doing six research tool calls under the short-action exception and approved delegating technical execution of any length to the Sol executor.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#economical-tool-use",
      "when": "A Codex task requires technical execution, even a single short check."
    },
    {
      "at": "2026-12-19T22:54:15.107252+00:00",
      "counterexample": "At 70% remaining, run a short check directly in Astra. At 25% remaining, that same check goes to the one Sol executor. A plain TODO listing can still use its standalone helper.",
      "decision": "adopted",
      "exception": "Explicit user overrides and task exceptions take precedence. Standalone local reports, independent review, project rules and approval gates apply in every mode; subagents never delegate. Without the current hook marker, use the bounded local selector once; soft if unavailable.",
      "expected": "Astra owns planning, approvals and final results. When the weekly allowance remaining exceeds 60%, Astra executes directly. At more than 30% through 60% or when unavailable, Astra handles short work directly and uses one Sol for substantial work. At 0% through 30%, delegate technical work including short checks to one Sol; respect service limits at 0%. Reuse the executor and retain approval and review rules.",
      "revision": 5,
      "source": "User approved weekly Codex delegation modes on 2026-12-20 after the paired pilot. Evidence: personal/knowledge/log/2026-12-20-agents-codex-weekly-delegation.md.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#economical-tool-use",
      "when": "The main Codex agent selects execution for the current prompt."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-12T08:18:56.293951+00:00",
      "cause": "",
      "event_id": "karpathy-review-20261112",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-knowledge-base-karpathy-guidelines-review.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-11-12T15:48:23.406015+00:00",
      "cause": "",
      "event_id": "ecc-review-20261112-single-agent",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-agents-ecc-local-approaches.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-11-12T16:33:39.461318+00:00",
      "cause": "",
      "event_id": "incident3296907-single-agent",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-11-12-corporate-network-job3296907-vpn-nexus-diagnostics.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-11-13T19:40:17.444881+00:00",
      "cause": "",
      "event_id": "2026-11-13-dline-de-jackett-deployment-first-attempt",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-home-network-dline-de-jackett-deployment.md#final-outcome-and-home-server-decision",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    },
    {
      "at": "2026-11-13T22:53:49.533326+00:00",
      "cause": "",
      "event_id": "scoped-startup-resumption-2026-11-14-single-sol",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-knowledge-base-scoped-startup-resumption.md#actions; task executed by root only, no helpers spawned",
      "target": "/home/slnnk/ai/general/knowledge/README.md"
    }
  ],
  "exception": "Explicit user overrides and task exceptions take precedence. Standalone local reports, independent review, project rules and approval gates apply in every mode; subagents never delegate. Without the current hook marker, use the bounded local selector once; soft if unavailable.",
  "expected": "Astra owns planning, approvals and final results. When the weekly allowance remaining exceeds 60%, Astra executes directly. At more than 30% through 60% or when unavailable, Astra handles short work directly and uses one Sol for substantial work. At 0% through 30%, delegate technical work including short checks to one Sol; respect service limits at 0%. Reuse the executor and retain approval and review rules.",
  "key": "single-sol-default",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-08T22:20:10.589717+00:00",
      "cause": "",
      "event_id": "01a1bcf1-a791-7c02-bb84-f2fba14ef1a4-single-sol-f420d5dd1d",
      "expected": "Use one Sol agent by default; add same-model or cheaper helpers only with explicit authorization for the current task. File count and log length alone do not authorize delegation.",
      "source": "User decision after E01 comparison in current Codex conversation; single-agent Sol retained.",
      "summary": "User selected one Sol agent after reviewing the delegation comparison."
    }
  ],
  "repo": "",
  "revision": 5,
  "scope": "global",
  "summary": "Codex applies the current weekly allowance mode to decide whether Astra works directly or uses one Sol executor.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md#economical-tool-use",
  "task_id": "",
  "updated": "2026-12-19T22:54:15.107252+00:00",
  "version": 1,
  "when": "The main Codex agent selects execution for the current prompt."
}
```
