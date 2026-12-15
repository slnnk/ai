---
system: dev-deployment
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: devops-931-defer-functional-tests-to-4-5

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T20:19:27.236740+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Run functional suites in point 4.5 after the coordinated switch. Keep technical checks for each wave. Do not re-deploy C2C test2 merely because !140 merged after its verified branch deployment.",
  "key": "devops-931-defer-functional-tests-to-4-5",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T20:19:27.236740+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-15-devops-931-defer-tests-after-full-switch",
      "expected": "Run functional suites in point 4.5 after the coordinated switch. Keep technical checks for each wave. Do not re-deploy C2C test2 merely because !140 merged after its verified branch deployment.",
      "source": "DevOps-931 follow-up on 2026-12-15 after user-run Jenkins 6047 and user-reported !140 merge.",
      "summary": "The user deferred standalone test2 suites and pilot functional autotests until the full switch."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user deferred standalone test2 suites and pilot functional autotests until the full switch.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#user-merged-140-and-deferred-functional-tests-to-point-45-2026-12-15",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T20:19:27.236740+00:00",
  "version": 1
}
```
