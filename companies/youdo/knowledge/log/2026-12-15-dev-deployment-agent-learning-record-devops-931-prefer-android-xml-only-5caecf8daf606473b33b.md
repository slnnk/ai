---
system: dev-deployment
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: devops-931-prefer-android-xml-only

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-15T16:30:46.679252+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Keep a follow-up to MR !2941 limited to the endpoint XML if the user requests it. State the saved-value limitation and verify the replacement route. Do not retain or add Kotlin migration against this preference without further discussion.",
  "key": "devops-931-prefer-android-xml-only",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-15T16:30:46.679252+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-15-devops-931-android-xml-only-feedback",
      "expected": "Keep a follow-up to MR !2941 limited to the endpoint XML if the user requests it. State the saved-value limitation and verify the replacement route. Do not retain or add Kotlin migration against this preference without further discussion.",
      "source": "DevOps-931 Android MR review on 2026-12-15. The initial MR included a preference getter fallback in addition to the XML menu edit.",
      "summary": "The user preferred changing the Android DebuggingEvents address in XML without a Kotlin change."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user preferred changing the Android DebuggingEvents address in XML without a Kotlin change.",
  "system": "dev-deployment",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#android-xml-only-feedback-and-mailer-template-style-2026-12-15",
  "task_id": "DevOps-931",
  "updated": "2026-12-15T16:30:46.679252+00:00",
  "version": 1
}
```
