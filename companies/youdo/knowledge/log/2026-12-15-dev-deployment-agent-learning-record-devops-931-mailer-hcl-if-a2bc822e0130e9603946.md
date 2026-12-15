---
system: dev-deployment
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: devops-931-mailer-hcl-if

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T16:30:46.815265+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-15T16:31:53.107275+00:00",
      "cause": "",
      "contrast": "Replaced prior interpolation ternary with an HCL template if block. Offline Nomad output verified identical across three datacenters and GitLab verified the published patch.",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-15-devops-931-mailer-if-published",
      "expected": "Use native Nomad HCL template if, else and endif directives for the Pechkin selection. Keep the generated test job identical for VK, public-test and Yandex.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#android-xml-only-feedback-and-mailer-template-style-2026-12-15",
      "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#android-xml-only-feedback-and-mailer-template-style-2026-12-15"
    }
  ],
  "expected": "Use native Nomad HCL template if, else and endif directives for the Pechkin selection. Keep the generated test job identical for VK, public-test and Yandex.",
  "key": "devops-931-mailer-hcl-if",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T16:30:46.815265+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-15-devops-931-mailer-if-request",
      "expected": "Use native Nomad HCL template if, else and endif directives for the Pechkin selection. Keep the generated test job identical for VK, public-test and Yandex.",
      "source": "DevOps-931 Mailer MR !57 review on 2026-12-15. The previous revision used a conditional expression inside interpolation.",
      "summary": "The user requested replacing the Mailer Pechkin ternary with an if block."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user requested replacing the Mailer Pechkin ternary with an if block.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#android-xml-only-feedback-and-mailer-template-style-2026-12-15",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T16:31:53.107275+00:00",
  "version": 1
}
```
