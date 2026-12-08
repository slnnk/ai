---
system: gitlab-ci
status: verified
checked: 2026-12-08
tags: [agents, learning]
---
# Agent learning: repository-change-scope-review

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-11T17:55:29.770539+00:00",
  "decisions": [],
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
    }
  ],
  "expected": "Compare original and final task diffs with the requested scope, preserve unrelated work, retain both approvals, and record applicable first-attempt outcomes with source evidence.",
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
  "revision": 1,
  "scope": "current",
  "summary": "User prioritized learning the quality and scope of repository changes under supervised approvals.",
  "system": "gitlab-ci",
  "target": "/home/slnnk/ai/companies/youdo/skills/gitlab-workflow/references/publication.md",
  "task_id": "",
  "updated": "2026-12-08T12:29:53.864427+00:00",
  "version": 1
}
```
