---
system: agents
status: verified
checked: 2026-12-01
tags: [agents, learning]
---
# Agent learning: superpowers-explicit-request-only

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-10-19T18:02:37.849515+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-11-26T15:01:01.332310+00:00",
      "cause": "Explicit opt-in rule was present in the supplied AGENTS.md and was overlooked.",
      "event_id": "2026-11-26-it-garage-de-02-superpowers-first-attempt",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Codex discussion about VPN port 443 on it-garage-de-02. User corrected automatic systematic-debugging activation. The agent stopped applying the skill.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T14:28:00.607351+00:00",
      "cause": "",
      "event_id": "2026-12-01-local-trusttunnel-status",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "December 1 local TrustTunnel status and follow-up Cudy diagnostic. Applied the supplied explicit opt-in rule during a VPN failure investigation and invoked only agent-learning.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T19:45:33.643355+00:00",
      "cause": "",
      "event_id": "2026-12-01-agent-repository-discovery",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "2026-12-01, discussion about tracking new agent rules and skill repositories. Current AGENTS.md opt-in rule loaded and no Superpowers skill invoked.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:26:27.250102+00:00",
      "cause": "",
      "event_id": "2026-12-01-matt-pocock-skills-assessment",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Codex Matt Pocock skills assessment, 2026-12-01. Only the requested research skill and the applicable local learning and prose procedures were used.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:34:52.504340+00:00",
      "cause": "",
      "event_id": "2026-12-01-skills-sh-hot-top25-skill-scope",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Skills.sh Hot assessment used requested research skill plus local learning and prose guidance without invoking Superpowers in this task.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
  "key": "superpowers-explicit-request-only",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-10-19T18:02:37.849515+00:00",
      "cause": "",
      "event_id": "user-2026-10-19-superpowers-opt-in",
      "expected": "Do not automatically invoke any superpowers skill, including using-superpowers; use them only when explicitly requested for the current task.",
      "source": "User request in Codex on 2026-10-19: add a global rule that superpowers skills are used only on demand.",
      "summary": "Use superpowers skills only on explicit user request."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "Use superpowers skills only on explicit user request.",
  "system": "agents",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-01T20:34:52.504340+00:00",
  "version": 1
}
```
