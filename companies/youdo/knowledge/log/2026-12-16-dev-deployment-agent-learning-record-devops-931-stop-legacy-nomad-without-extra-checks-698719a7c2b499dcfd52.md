---
system: dev-deployment
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: devops-931-stop-legacy-nomad-without-extra-checks

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-16T00:57:26.421551+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Perform the scoped Nomad stop only and verify the resulting stopped state; leave other jobs, CI and storage untouched.",
  "key": "devops-931-stop-legacy-nomad-without-extra-checks",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-16T00:57:26.421551+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-16-devops-931-stop-fourteen",
      "expected": "Perform the scoped Nomad stop only and verify the resulting stopped state; leave other jobs, CI and storage untouched.",
      "source": "DevOps-931 user approval of point 5 stop-only operation on 2026-12-16.",
      "summary": "The user waived additional traffic and queue checks and authorized stopping the fourteen legacy shared VK Nomad jobs without purge."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user waived additional traffic and queue checks and authorized stopping the fourteen legacy shared VK Nomad jobs without purge.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#stop-fourteen-legacy-vk-nomad-jobs-2026-12-16",
  "task_id": "DevOps-931",
  "updated": "2026-12-16T00:57:26.421551+00:00",
  "version": 1
}
```
