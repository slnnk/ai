---
system: dev-deployment
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: devops-931-dev-single-rabbitmq-reuse-youdo

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T23:49:19.020171+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Keep the change scoped to dev-single, preserve existing Vault-backed credentials, publish the chart MR only and leave deployment and DNS for their authorized owners.",
  "key": "devops-931-dev-single-rabbitmq-reuse-youdo",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T23:49:19.020171+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-16-devops-931-rabbitmq-pvc-approval",
      "expected": "Keep the change scoped to dev-single, preserve existing Vault-backed credentials, publish the chart MR only and leave deployment and DNS for their authorized owners.",
      "source": "DevOps-931 user approval of dev-single RabbitMQ chart scope on 2026-12-16.",
      "summary": "The user approved PVC-backed dev-single RabbitMQ, reuse of the existing youdo account and publication of the Helm MR, accepted old-state loss at rollout and retained ownership of the private DNS record."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user approved PVC-backed dev-single RabbitMQ, reuse of the existing youdo account and publication of the Helm MR, accepted old-state loss at rollout and retained ownership of the private DNS record.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#publish-the-dev-single-rabbitmq-persistence-and-private-amqp-chart-2026-12-16",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T23:49:19.020171+00:00",
  "version": 1
}
```
