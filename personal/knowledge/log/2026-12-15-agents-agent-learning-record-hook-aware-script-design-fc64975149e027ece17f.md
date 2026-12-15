---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: hook-aware-script-design

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A report requested by the user runs on demand. A periodic independent feed scan can use an asynchronous prompt hook with scheduling and retry limits in the script, without a second invocation on the same event.",
  "created": "2026-12-15T00:22:44.216286+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-15T00:27:50.950962+00:00",
      "cause": "",
      "contrast": "Design review only. No implementation or timed comparison.",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-15-stage5-fact-check-design",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-practice-discovery.md#stage-5-design-discussion. Compared active UserPromptSubmit and fallback callers with the daily review path before proposing reuse for fact checks.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T00:51:15.492656+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-daily-instruction-review-hook-design",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-daily-instruction-review.md#actions. Both existing callers use agent_metrics.py prepare. Tested equivalent results through the prompt handler and the fallback. No new trigger or duplicate scan.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T01:21:37.721733+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-best-of-agent-harnesses-catalog",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-best-of-agent-harnesses.md Catalog coverage. Checked the Codex hook, sync fallback, monitor and eight-row limit before recommending reuse of existing collection.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T02:01:44.735343+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "weekly-report-followup-hook-20261215",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-weekly-report-followup.md. Checked Codex and sync callers. Only completion writes the report task. Tested unchanged daily scheduling and report retries.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T02:25:57.460004+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-experiment-preflight-20261215",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-experiment-preflight.md#context: checked configured prompt hooks, daily fallback and benchmark callers. Only the driver has both launch inputs. Reused the daily metrics path without adding a startup handler.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T02:46:43.341387+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-test-evidence-usage-20261215",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-test-evidence-usage.md#context: checked weekly sync and daily consumption, kept test evidence scoped to its runner and used the existing triggers.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    },
    {
      "at": "2026-12-15T02:59:27.080437+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-practice-decisions-20261215",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-practice-decisions.md#actions: reused weekly completion, explicit decision action and monthly brief. Verified scheduling and hook fallback without a new trigger.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow"
    }
  ],
  "exception": "An on-demand helper can stay on demand. A design review does not authorize enabling hooks or expanding permissions.",
  "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
  "key": "hook-aware-script-design",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-15T00:22:44.216286+00:00",
      "cause": "",
      "counterexample": "A report requested by the user runs on demand. A periodic independent feed scan can use an asynchronous prompt hook with scheduling and retry limits in the script, without a second invocation on the same event.",
      "decision_point": "",
      "event_id": "2026-12-15-hook-aware-script-design",
      "exception": "An on-demand helper can stay on demand. A design review does not authorize enabling hooks or expanding permissions.",
      "expected": "Identify the trigger and dependencies at design time. Reuse an existing handler when appropriate. Keep deterministic work testable, periodic state in the script and an equivalent fallback for other clients. Avoid duplicate work and check latency and failure behavior.",
      "source": "2026-12-15. User approved the design-time check after asking whether future script changes would account for hooks. See personal/knowledge/log/2026-12-15-knowledge-base-codex-maintenance-hooks.md#script-design-rule",
      "summary": "Consider existing hooks and fallback callers when designing or changing scripts and maintenance procedures.",
      "when": "Proposing, designing or editing scripts or maintenance workflows."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "Consider existing hooks and fallback callers when designing or changing scripts and maintenance procedures.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/knowledge/README.md#affected-flow",
  "task_id": "",
  "updated": "2026-12-15T02:59:27.080437+00:00",
  "version": 1,
  "when": "Proposing, designing or editing scripts or maintenance workflows."
}
```
