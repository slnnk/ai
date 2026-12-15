---
system: dev-deployment
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: devops-931-omit-inactive-test15-branch

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T15:17:59.055971+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-15T15:20:35.015159+00:00",
      "cause": "",
      "contrast": "The approved local follow-up removed six lines for the inactive-stand exception. The 42 renders found no changed active VK or non-VK settings relative to the published source branch.",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-15-devops-931-test15-local-correction",
      "expected": "For DevOps-931 MR !140, use the standard recommendation paths on all VK stands. Keep the existing VK datacenter guard and leave old conditions outside this overlay untouched.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#remove-the-test15-condition-from-the-endpoint-patch-2026-12-15",
      "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#remove-the-test15-condition-from-the-endpoint-patch-2026-12-15"
    }
  ],
  "expected": "For DevOps-931 MR !140, use the standard recommendation paths on all VK stands. Keep the existing VK datacenter guard and leave old conditions outside this overlay untouched.",
  "key": "devops-931-omit-inactive-test15-branch",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T15:17:59.055971+00:00",
      "cause": "",
      "decision_point": "The first patch prioritized preservation of legacy paths after test15 had been confirmed inactive.",
      "event_id": "2026-12-15-devops-931-test15-condition-correction",
      "expected": "For DevOps-931 MR !140, use the standard recommendation paths on all VK stands. Keep the existing VK datacenter guard and leave old conditions outside this overlay untouched.",
      "source": "DevOps-931 MR !140 follow-up on 2026-12-15. The initial published patch retained a test15 branch although live Nomad and the user confirmed the stand was inactive.",
      "summary": "The user rejected carrying a test15-only recommendation branch into the new Nomad overlay after confirming test15 is disabled."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user rejected carrying a test15-only recommendation branch into the new Nomad overlay after confirming test15 is disabled.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#remove-the-test15-condition-from-the-endpoint-patch-2026-12-15",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T15:20:35.015159+00:00",
  "version": 1
}
```
