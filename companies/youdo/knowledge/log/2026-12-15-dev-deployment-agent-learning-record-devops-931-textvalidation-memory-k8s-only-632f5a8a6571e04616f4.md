---
system: dev-deployment
status: verified
checked: 2026-12-16
tags: [agents, learning]
---
# Agent learning: devops-931-textvalidation-memory-k8s-only

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T22:08:57.522290+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Change only request and limit to 256Mi on the dev-single TextValidation API container, preserve image and other settings, and leave Git, Helm, production and database unchanged unless separately requested. A later Helm deployment can replace the temporary live values.",
  "key": "devops-931-textvalidation-memory-k8s-only",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T22:08:57.522290+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-16-devops-931-textvalidation-memory-live-only",
      "expected": "Change only request and limit to 256Mi on the dev-single TextValidation API container, preserve image and other settings, and leave Git, Helm, production and database unchanged unless separately requested. A later Helm deployment can replace the temporary live values.",
      "source": "DevOps-931 follow-up on 2026-12-16. The user explicitly requested only Kubernetes temporarily and no Git changes.",
      "summary": "The user requested the TextValidation API memory increase only in Kubernetes and deferred Git changes."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user requested the TextValidation API memory increase only in Kubernetes and deferred Git changes.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#user-authorized-textvalidation-api-memory-patch-in-vk-kubernetes-2026-12-16",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T22:08:57.522290+00:00",
  "version": 1
}
```
