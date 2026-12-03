---
system: agents
status: verified
checked: 2026-12-03
tags: [agents, learning]
---
# Agent learning: brief-concrete-responses

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-11T17:55:29.677180+00:00",
  "decisions": [
    {
      "at": "2026-11-24T22:57:34.303574+00:00",
      "decision": "adopted",
      "expected": "Keep user-facing replies brief and concrete. For each reported remaining action name the owner and concrete next step. State exactly what the user must do or decide when needed; when the agent owns the step, say when it will act and explicitly state when no user action is needed.",
      "revision": 2,
      "source": "November 25 conversation on the two pending learning checks: user explicitly requested concrete next actions in every handoff.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-26T15:43:42.125825+00:00",
      "cause": "The first answer explained listener ownership and runtime failure but omitted the concrete inventory dependency and what would have enabled a reserve-only startup.",
      "event_id": "2026-11-26-it-garage-de-02-brief-concrete-first-attempt",
      "expected": "Keep user-facing replies brief and concrete. For each reported remaining action name the owner and concrete next step. State exactly what the user must do or decide when needed; when the agent owns the step, say when it will act and explicitly state when no user action is needed.",
      "outcome": "fail",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "In the 2026-11-26 Codex VPN discussion, the user asked again for a concrete explanation of why the Ansible role could not bring up the reserve host. The follow-up used the supplied playbook logs to distinguish the Vault error, an endpoint-only false success, and the Certbot HTTP-01 failure.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T19:32:53.982077+00:00",
      "cause": "The answer omitted the action owner, the start condition, and the decision required from the user.",
      "event_id": "2026-12-01-improve-system-handoff",
      "expected": "Keep user-facing replies brief and concrete. For each reported remaining action name the owner and concrete next step. State exactly what the user must do or decide when needed; when the agent owns the step, say when it will act and explicitly state when no user action is needed.",
      "outcome": "fail",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "2026-12-01 Improve-style startup lint review. The previous answer proposed a diagnostic change. The user corrected the omission of a concrete plan.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-03T18:51:16.221907+00:00",
      "cause": "Final response covered the publication receipt but omitted the handoff for CI review and cutover.",
      "event_id": "2026-12-03-devops-931-mr-publication-next-step",
      "expected": "Keep user-facing replies brief and concrete. For each reported remaining action name the owner and concrete next step. State exactly what the user must do or decide when needed; when the agent owns the step, say when it will act and explicitly state when no user action is needed.",
      "outcome": "fail",
      "revision": 2,
      "rule_loaded": "unknown",
      "source": "DevOps-931: the user had to ask what happens next after three MRs were published. The publication response omitted the next action and its owner.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "expected": "Keep user-facing replies brief and concrete. For each reported remaining action name the owner and concrete next step. State exactly what the user must do or decide when needed; when the agent owns the step, say when it will act and explicitly state when no user action is needed.",
  "key": "brief-concrete-responses",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-11T17:55:29.677180+00:00",
      "cause": "",
      "event_id": "discussion-learning-20261111-brief-concrete-responses",
      "expected": "Keep user-facing replies brief and concrete; state the result and only material limitations or required next actions.",
      "source": "User decision 2026-11-11 in current discussion: continuous learning, repository artifacts, YouTrack comments, confirmations retained; review November 20.",
      "summary": "User rejected excessive unnecessary information and requested concrete answers."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "User rejected excessive unnecessary information and requested concrete answers.",
  "system": "agents",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-03T18:51:16.221907+00:00",
  "version": 1
}
```

## Decision example

In the [startup lint review](2026-12-01-agents-improve-system-startup-lint.md), the first handoff ended with a proposed diagnostic change. The user had to ask what would happen next. A complete handoff names the user decision, then says that the agent will make and verify the scoped change as soon as the user authorizes implementation. If the user has already authorized the change, carry out that step in the current turn.
