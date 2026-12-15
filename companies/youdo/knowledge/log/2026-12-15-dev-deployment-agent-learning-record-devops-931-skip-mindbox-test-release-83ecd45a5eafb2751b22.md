---
system: dev-deployment
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: devops-931-skip-mindbox-test-release

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T20:32:42.589332+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Keep Mindbox MR !206 merged. Do not create a new tag or deploy Mindbox as part of this rollout. The old tag is not an outstanding point 4.2 requirement.",
  "key": "devops-931-skip-mindbox-test-release",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T20:32:42.589332+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-15-devops-931-skip-mindbox-tag-and-test-release",
      "expected": "Keep Mindbox MR !206 merged. Do not create a new tag or deploy Mindbox as part of this rollout. The old tag is not an outstanding point 4.2 requirement.",
      "source": "DevOps-931 follow-up at the 4.2 merge and tag check on 2026-12-15.",
      "summary": "The user skipped a new Mindbox master tag and test Nomad deployment for this window because the service is rarely deployed there."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user skipped a new Mindbox master tag and test Nomad deployment for this window because the service is rarely deployed there.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#user-skipped-the-mindbox-test-release-2026-12-15",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T20:32:42.589332+00:00",
  "version": 1
}
```
