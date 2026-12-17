---
system: dev-deployment
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: devops-931-c2c-same-version-no-resets

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T22:05:49.047689+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "During this DevOps-931 wave use the existing application tag on each authorized stand and explicitly disable RESTORE, REDIS, RABBIT, ELASTIC, S3, NGINX, RESTORE_B2B_ELASTIC, WEB_STATIC, MICROSERVICES and SUGGESTIONS_REINDEX. Verify accepted params and actual deployment. Do not extrapolate permission to a future incompatible rollout.",
  "key": "devops-931-c2c-same-version-no-resets",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T22:05:49.047689+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-16-devops-931-c2c-4-4-ten-switches-disabled",
      "expected": "During this DevOps-931 wave use the existing application tag on each authorized stand and explicitly disable RESTORE, REDIS, RABBIT, ELASTIC, S3, NGINX, RESTORE_B2B_ELASTIC, WEB_STATIC, MICROSERVICES and SUGGESTIONS_REINDEX. Verify accepted params and actual deployment. Do not extrapolate permission to a future incompatible rollout.",
      "source": "DevOps-931 step 4.4 user-approved C2C deployment scope on 2026-12-16.",
      "summary": "The user authorized the C2C wave on each current exact version with ten named reset and optional deployment controls disabled."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user authorized the C2C wave on each current exact version with ten named reset and optional deployment controls disabled.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#user-authorized-same-version-test12-pilot-2026-12-16",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T22:05:49.047689+00:00",
  "version": 1
}
```
