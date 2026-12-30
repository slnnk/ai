---
system: youtrack
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: youtrack-comment-review

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-11-11T17:55:29.957350+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-11-12T16:41:14.803521+00:00",
      "cause": "User rejected local-check details and MR sentence in the first draft, introducing task-specific formatting preferences. Corrected draft was approved and exact posted comment plus dedicated MR field independently verified; original corrected first attempt remains fail, recovered final not rescored.",
      "event_id": "DevOps-921-comment-first-attempt",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-android-farm-devops-921-apk-http-errors.md",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-11-12T17:17:20.906238+00:00",
      "cause": "Initial draft omitted problem description; user requested its addition. Revised exact text was approved and posted/readback verified. Keep original corrected attempt fail; recovered final not rescored.",
      "event_id": "DevOps-922-comment-first-attempt",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-android-farm-devops-922-wait-source-job.md",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-11-17T18:42:53.511296+00:00",
      "cause": "",
      "event_id": "devops-923-comment-draft-20261117",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-11-17-dev-deployment-devops-923-kyc-plan.md#youtrack-performed-work-comment-draft-2026-11-17",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-11-17T18:44:44.318473+00:00",
      "cause": "",
      "event_id": "devops-923-comment-publication-20261117",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-11-17-dev-deployment-devops-923-kyc-plan.md#approved-youtrack-comment-publication-2026-11-17",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-11-19T14:39:41.942603+00:00",
      "cause": "",
      "event_id": "devops-927-comment-74-125679",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-927 work log: checked issue and existing comments, posted user-provided wording with MR link after explicit request, verified exact text by GET.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-07T16:08:27.184105+00:00",
      "cause": "",
      "event_id": "2026-12-07-devops-936-comment",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-936 comment 74-125938. Checked existing comments and evidence, supplied a concise draft, removed the first-alert timestamp at user request, posted only after explicit approval and verified exact API readback.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-08T23:05:50.879933+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-939-youtrack-comment-first",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-939 approved draft and verified comment 74-125999: concise Russian Markdown covers the three confirmed public-test problems, leaves out checks as requested, links MR !1411, and was posted after exact text approval.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-10T13:37:06.310404+00:00",
      "cause": "",
      "event_id": "2026-12-10-devops-941-comment-publication",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-10-nexus-request-limit-93956044.md#devops-941-comment-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-10T14:37:54.076796+00:00",
      "cause": "",
      "event_id": "DevOps-942-posted-comment-verification",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-942 task note: context and prior comments inspected, user supplied final wording and approved posting, exact text and MR URL independently verified as comment 74-126053.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-10T14:43:20.409001+00:00",
      "cause": "",
      "event_id": "DevOps-943-s3-comment-published",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-10-selectel-content-call-masking-s3-endpoint-mrs.md#devops-943-youtrack-comment-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-14T21:37:38.807761+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-944-comment-content",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-944 draft: checked description, empty thread, merge, actual flag in develop and later job trace. Linked MR and successful separate job. No posting.",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-23T08:28:22.464547+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-949-comment-review",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-nexus-devops-949-neurovision.md#approved-youtrack-comment",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    },
    {
      "at": "2026-12-29T14:19:29.162593+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-youtrack-comment-review",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md#youtrack-draft",
      "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md"
    }
  ],
  "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
  "key": "youtrack-comment-review",
  "kind": "explicit",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-11T17:55:29.957350+00:00",
      "cause": "",
      "event_id": "discussion-learning-20261111-youtrack-comment-review",
      "expected": "Read issue context and applicable preferences, prepare the exact concise Markdown draft, check facts and relevant MR URLs, obtain explicit posting/update confirmation, verify readback and record original/final wording plus applicable outcomes.",
      "source": "User decision 2026-11-11 in current discussion: continuous learning, repository artifacts, YouTrack comments, confirmations retained; review November 20.",
      "summary": "User prioritized learning YouTrack task-comment content and formatting while retaining confirmation."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "User prioritized learning YouTrack task-comment content and formatting while retaining confirmation.",
  "system": "youtrack",
  "target": "/home/slnnk/ai/companies/youdo/CONTEXT.md",
  "task_id": "",
  "updated": "2026-12-29T14:19:29.162593+00:00",
  "version": 1
}
```
