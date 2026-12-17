---
system: dev-deployment
status: verified
checked: 2026-12-17
tags: [agents, learning]
---
# Agent learning: vk-singleton-test-services-use-kubernetes

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "Keep the existing per-stand Nomad deployment path for Escrow while retiring its separate singleton router path.",
  "created": "2026-12-17T14:50:50.237648+00:00",
  "decisions": [],
  "evaluations": [],
  "exception": "Only VK singleton test deployments are covered. Existing per-stand delivery, public-test and production are separate.",
  "expected": "Deploy new VK singleton test services directly to Kubernetes. Leave singleton test services absent from the VK test Nomad inventory absent there.",
  "key": "vk-singleton-test-services-use-kubernetes",
  "kind": "explicit",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-17T14:50:50.237648+00:00",
      "cause": "",
      "counterexample": "Keep the existing per-stand Nomad deployment path for Escrow while retiring its separate singleton router path.",
      "decision_point": "",
      "event_id": "2026-12-17-devops-931-vk-test-singleton-kubernetes",
      "exception": "Only VK singleton test deployments are covered. Existing per-stand delivery, public-test and production are separate.",
      "expected": "Deploy new VK singleton test services directly to Kubernetes. Leave singleton test services absent from the VK test Nomad inventory absent there.",
      "source": "DevOps-931 follow-up user decision on 2026-12-17",
      "summary": "The user chose Kubernetes for new singleton test services in VK and ruled out recreating services absent from VK test Nomad there.",
      "when": "Planning delivery for a new VK singleton test service or evaluating whether a retired service needs a VK test Nomad deployment path."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user chose Kubernetes for new singleton test services in VK and ruled out recreating services absent from VK test Nomad there.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/systems/dev-deployment/overview.md#singleton-test-services",
  "task_id": "",
  "updated": "2026-12-17T14:50:50.237648+00:00",
  "version": 1,
  "when": "Planning delivery for a new VK singleton test service or evaluating whether a retired service needs a VK test Nomad deployment path."
}
```
