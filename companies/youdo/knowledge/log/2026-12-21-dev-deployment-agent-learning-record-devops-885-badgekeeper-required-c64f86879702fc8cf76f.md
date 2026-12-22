---
system: dev-deployment
status: verified
checked: 2026-12-22
tags: [agents, learning]
---
# Agent learning: devops-885-badgekeeper-required

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-21T21:35:34.250445+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Include badgekeeper in the required C2C set. Web test YD-7994 calls BadgeKeeperApi.addUserBadge directly.",
  "key": "devops-885-badgekeeper-required",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-21T21:35:34.250445+00:00",
      "cause": "The first list covered startup and incorrectly treated a direct web test dependency as optional.",
      "decision_point": "",
      "event_id": "2026-12-22-devops-885-badgekeeper",
      "expected": "Include badgekeeper in the required C2C set. Web test YD-7994 calls BadgeKeeperApi.addUserBadge directly.",
      "source": "DevOps-885 discussion 2026-12-22, user correction after the 11-service proposal. youdo-web-testing e8e9a6bb8 CommonTestSuite.java:2765.",
      "summary": "The user requires badgekeeper for the C2C test environment."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user requires badgekeeper for the C2C test environment.",
  "system": "dev-deployment",
  "target": null,
  "task_id": "DevOps-885",
  "updated": "2026-12-21T21:35:34.250445+00:00",
  "version": 1
}
```
