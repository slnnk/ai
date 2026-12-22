---
system: gitlab-ci
status: verified
checked: 2026-12-22
tags: [agents, learning]
---
# Agent learning: repository-change-scope-review

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-11T17:55:29.770539+00:00",
  "decisions": [
    {
      "at": "2026-12-18T17:16:59.286165+00:00",
      "decision": "adopted",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain the actual publication approval for the reviewed diff and record applicable first-attempt outcomes with source evidence.",
      "revision": 2,
      "source": "Codex thread 01a28a20-e490-7680-a4c4-969c28e7f548, 2026-12-18 decisions: routine local approval removed and one explicit approval to publish the reviewed diff retained.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-12T16:32:52.111215+00:00",
      "cause": "",
      "event_id": "DevOps-921-scope-first-attempt",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-android-farm-devops-921-apk-http-errors.md",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-11-12T17:10:58.185461+00:00",
      "cause": "",
      "event_id": "DevOps-922-scope-first-attempt",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-android-farm-devops-922-wait-source-job.md",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-08T12:29:53.864427+00:00",
      "cause": "Both approvals preceded their actions. Reviewed staged patch and published commit contained only the two requested job variable assignments.",
      "event_id": "2026-12-08-youdo-call-masking-mr-5-ffmpeg",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-08-gitlab-ci-call-masking-mr-5-ffmpeg.md",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-08T22:14:23.452256+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-932-vkcloud-tf",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-nomad-test-devops-932-client-scale-down.md",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-09T11:44:07.339244+00:00",
      "cause": "Both approvals preceded their actions. The full staged diff and published commit matched the reviewed single-file Nomad port mapping change.",
      "event_id": "2026-12-09-call-masking-nomad-ports-mr-6",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-101-nomad-port-failure",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-09T11:53:41.706379+00:00",
      "cause": "Local preparation and publication followed their respective approvals, and the complete staged diff and published commit matched the reviewed one-line HCL change.",
      "event_id": "2026-12-09-call-masking-rabbitmq-url-mr-7",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-102-worker-rabbitmq-uri-failure",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-09T12:24:00.063903+00:00",
      "cause": "Local preparation and publication followed their respective approvals, and the staged diff and published commit contained only the approved service tags.",
      "event_id": "2026-12-09-call-masking-traefik-route-mr-8",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-103-internal-traefik-route-missing",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-09T13:31:31.569890+00:00",
      "cause": "Local preparation and publication followed their respective approvals, and the complete staged diff and published commit matched the approved one-line worker change.",
      "event_id": "2026-12-09-call-masking-worker-exolve-forwarding-url-mr-9",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#worker-exolve-forwarding-url",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-10T14:24:53.904630+00:00",
      "cause": "",
      "event_id": "2026-12-10-devops-942-gate-tag-mr",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-942 MR !4023 and task note: reviewed one tag change, two approvals, scoped staged diff and independently verified commit and MR.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-14T14:56:40.915910+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-944-youdoapp-scope",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-944 preparation: compared clean 605f044f base and actual diff. Only six added lines in the approved Ruby setup. Snapshot matched and publication kept separate.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    },
    {
      "at": "2026-12-21T21:58:12.829435+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-22-devops-885-jenkins-copy-repository-change-scope-review",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain the actual publication approval for the reviewed diff and record applicable first-attempt outcomes with source evidence.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "DevOps-885 2026-12-22 separate Jenkins job section, current/knowledge/log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md. User approved exact copy, branch and job only. 4285d17 verified 100% copy, no MR.",
      "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md"
    }
  ],
  "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain the actual publication approval for the reviewed diff and record applicable first-attempt outcomes with source evidence.",
  "key": "repository-change-scope-review",
  "kind": "explicit",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-11T17:55:29.770539+00:00",
      "cause": "",
      "event_id": "discussion-learning-20261111-repository-change-scope-review",
      "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
      "source": "User decision 2026-11-11 in current discussion: continuous learning, repository artifacts, YouTrack comments, confirmations retained; review November 20.",
      "summary": "User prioritized learning the quality and scope of repository changes under supervised approvals."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "current",
  "summary": "User prioritized learning the quality and scope of repository changes and kept explicit diff approval before publication.",
  "system": "gitlab-ci",
  "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md",
  "task_id": "",
  "updated": "2026-12-21T21:58:12.829435+00:00",
  "version": 1
}
```
