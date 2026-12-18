---
system: gitlab-ci
status: verified
checked: 2026-12-18
tags: [agents, learning]
---
# Agent learning: create-ready-gitlab-merge-requests

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-18T15:05:40.405489+00:00",
  "decisions": [
    {
      "at": "2026-12-18T17:16:59.440918+00:00",
      "decision": "adopted",
      "expected": "Create new MRs as Ready and prepare conventional metadata independently. Include pending checks in the check results. Explain deployment dependencies when they affect authorization or scope. Existing MR readiness changes require explicit approval.",
      "revision": 2,
      "source": "Codex thread 01a28a20-e490-7680-a4c4-969c28e7f548, 2026-12-18 publication decision. The user narrowed ordinary review to the actual diff and check results while retaining the existing Ready convention and separate authorization.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/conventions.md"
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-18T16:09:25.765961+00:00",
      "cause": "",
      "event_id": "devops-923-monitoring-ready-mr6-20261118",
      "expected": "Propose and create new MRs as Ready. State pending checks and dependencies separately. Existing MR readiness changes require explicit approval.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-11-17-dev-deployment-devops-923-kyc-plan.md#monitoring-template-removal-mr-published-2026-11-18",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/conventions.md"
    },
    {
      "at": "2026-12-14T14:56:41.179769+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-944-youdoapp-ready",
      "expected": "Propose and create new MRs as Ready. State pending checks and dependencies separately. Existing MR readiness changes require explicit approval.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-944 publication proposal explicitly specifies Ready. CI caveats and test results are outside the MR body. Publication verification remains separate.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/conventions.md"
    }
  ],
  "expected": "Create new MRs as Ready and prepare conventional metadata independently. Include pending checks in the check results. Explain deployment dependencies when they affect authorization or scope. Existing MR readiness changes require explicit approval.",
  "key": "create-ready-gitlab-merge-requests",
  "kind": "explicit",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-18T15:05:40.405489+00:00",
      "cause": "",
      "event_id": "devops-923-no-draft-mrs-20261118",
      "expected": "Propose and create new MRs as Ready. State pending checks and dependencies separately. Existing MR readiness changes require explicit approval.",
      "source": "current/knowledge/log/2026-11-17-dev-deployment-devops-923-kyc-plan.md#user-correction-about-draft-mrs-2026-11-18",
      "summary": "User requires new GitLab MRs to be created without Draft"
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "current",
  "summary": "User requires new GitLab MRs to be created without Draft",
  "system": "gitlab-ci",
  "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/conventions.md",
  "task_id": "",
  "updated": "2026-12-18T17:16:59.440918+00:00",
  "version": 1
}
```
