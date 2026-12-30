---
system: youtrack
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: youtrack-comment-first-person-singular

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-10T14:37:53.947646+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-10T14:42:24.657211+00:00",
      "cause": "",
      "event_id": "DevOps-943-s3-comment-draft",
      "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-10-selectel-content-call-masking-s3-endpoint-mrs.md#devops-943-youtrack-comment-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-14T21:37:38.672693+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-944-comment-voice",
      "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-944 work log, December 15 draft describes actions with singular masculine verbs and avoids attributing the merge to the user.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-23T08:27:10.759156+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-949-first-draft",
      "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-nexus-devops-949-neurovision.md#first-youtrack-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-29T14:19:29.003878+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-youtrack-comment-first-person-singular",
      "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md#youtrack-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    }
  ],
  "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
  "key": "youtrack-comment-first-person-singular",
  "kind": "explicit",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-10T14:37:53.947646+00:00",
      "cause": "",
      "event_id": "DevOps-942-comment-singular-preference",
      "expected": "Use first-person singular for the user’s actions and masculine forms in the Russian past tense.",
      "source": "current/knowledge/log/2026-12-10-youdo-business-devops-942-runner-queue.md#youtrack-comment-posted-on-december-10",
      "summary": "The user asked for singular verbs in Russian YouTrack comments written on their behalf and supplied the masculine past-tense example."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user asked for singular verbs in Russian YouTrack comments written on their behalf and supplied the masculine past-tense example.",
  "system": "youtrack",
  "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md",
  "task_id": "",
  "updated": "2026-12-29T14:19:29.003878+00:00",
  "version": 1
}
```
