---
system: automation-services
status: verified
checked: 2026-12-09
tags: [agents, learning]
---
# Agent learning: devops-940-call-masking-nginx-template-com

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-09T01:00:05.141851+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Use call-masking.youdo.com as the shared template name in both inventories while preserving the rendered vhost behavior.",
  "key": "devops-940-call-masking-nginx-template-com",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-09T01:00:05.141851+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-940-template-com-correction",
      "expected": "Use call-masking.youdo.com as the shared template name in both inventories while preserving the rendered vhost behavior.",
      "source": "DevOps-940 user correction of the .sg template name during rollout preparation.",
      "summary": "The user corrected the shared nginx template name to use the production .com domain."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user corrected the shared nginx template name to use the production .com domain.",
  "system": "automation-services",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#nginx-naming-correction-and-manual-preflight",
  "task_id": "DevOps-940",
  "updated": "2026-12-09T01:00:05.141851+00:00",
  "version": 1
}
```
