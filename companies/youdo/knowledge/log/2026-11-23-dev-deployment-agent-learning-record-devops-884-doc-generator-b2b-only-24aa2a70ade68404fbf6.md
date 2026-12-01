---
system: dev-deployment
status: verified
checked: 2026-11-26
tags: [agents, learning]
---
# Agent learning: devops-884-doc-generator-b2b-only

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-23T15:54:32.666431+00:00",
  "decisions": [
    {
      "at": "2026-11-26T16:20:41.889393+00:00",
      "decision": "adopted",
      "expected": "For DevOps-884 plan one shared youdo-business-doc-generator replica in dev-single and remove the generator from ephemeral B2B deploy after switching consumers.",
      "revision": 3,
      "source": "DevOps-884 user request on 2026-11-26 to move the generator from B2B deploy to one shared instance in dev-single",
      "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#doc-generator-shared-cutover-plan-2026-11-26"
    },
    {
      "at": "2026-11-26T16:50:04.242442+00:00",
      "decision": "adopted",
      "expected": "For this DevOps-884 cutover prepare the Jenkins catalog removal and the Business routing cleanup as separate MRs. The user waived the DOCX/PDF smoke and fresh B2B stand verification.",
      "revision": 4,
      "source": "User steering for DevOps-884 after the four-step cutover plan, requesting preparation of steps 2 and 4 and waiving steps 1 and 3",
      "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#b2b-cutover-mr-branch-proposals"
    }
  ],
  "evaluations": [],
  "expected": "For this DevOps-884 cutover prepare the Jenkins catalog removal and the Business routing cleanup as separate MRs. The user waived the DOCX/PDF smoke and fresh B2B stand verification.",
  "key": "devops-884-doc-generator-b2b-only",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-23T15:54:32.666431+00:00",
      "cause": "",
      "event_id": "devops-884-doc-generator-excluded-20261123",
      "expected": "Keep youdo-business-doc-generator in the Jenkins B2B flow and exclude it from the DevOps-884 dev-single target count. Continue with taskqualitycontrol and HoustonV2Mock.",
      "source": "User decision in the DevOps-884 discussion on 2026-11-23",
      "summary": "User excluded the already-onboarded B2B doc generator from the shared rollout."
    }
  ],
  "repo": "",
  "revision": 4,
  "scope": "current",
  "summary": "User requested the Jenkins and Business cutover MRs and waived the functional and fresh-stand checks.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#b2b-cutover-mr-branch-proposals",
  "task_id": "DevOps-884",
  "updated": "2026-11-26T16:50:04.242442+00:00",
  "version": 1
}
```
