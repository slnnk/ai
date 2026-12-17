---
system: dev-deployment
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: devops-931-rabbitmq-private-no-source-filter

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T23:52:33.071796+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Keep the dev-single RabbitMQ AMQP listener on a private internal LoadBalancer without setting explicit source IP ranges.",
  "key": "devops-931-rabbitmq-private-no-source-filter",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T23:52:33.071796+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-16-devops-931-rabbitmq-no-source-filter",
      "expected": "Keep the dev-single RabbitMQ AMQP listener on a private internal LoadBalancer without setting explicit source IP ranges.",
      "source": "DevOps-931 scope correction on Helm MR !8, user approved publishing without source IP filters.",
      "summary": "The user corrected the Nomad node IP allowlist in Helm MR !8 and approved the replacement commit and CI."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user corrected the Nomad node IP allowlist in Helm MR !8 and approved the replacement commit and CI.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#remove-explicit-amqp-source-address-filters-from-helm-mr-8-2026-12-16",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T23:52:33.071796+00:00",
  "version": 1
}
```
