---
system: gitlab
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: mr-description-humanizer

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "A routine MR with a single-sentence description still gets the final Humanizer pass before saving its body. A title-only edit does not touch the MR description.",
  "created": "2026-12-18T17:21:37.919020+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-21T22:25:37.019914+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-22-devops-885-logreader-mr-description-humanizer",
      "expected": "Read and apply Humanizer in embedded mode as the final pass before saving each new or revised MR description, including one-sentence descriptions. Preserve the facts, required format and task link.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-885 work log LogReader CI and MR. MR !42 d79b14b verified against the prepared Russian description and 37-line approved patch. Branch created after announcement, unstaged deletion of devops/autotest.hcl preserved.",
      "target": "/home/slnnk/ai/general/knowledge/README.md#writing"
    },
    {
      "at": "2026-12-24T21:05:17.361034+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-25-devops-950-infra-tf-mr-description-humanizer",
      "expected": "Read and apply Humanizer in embedded mode as the final pass before saving each new or revised MR description, including one-sentence descriptions. Preserve the facts, required format and task link.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#vk-test-only-revision",
      "target": "/home/slnnk/ai/general/knowledge/README.md#writing"
    },
    {
      "at": "2026-12-29T13:57:25.843912+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-test-mr-description-humanizer",
      "expected": "Read and apply Humanizer in embedded mode as the final pass before saving each new or revised MR description, including one-sentence descriptions. Preserve the facts, required format and task link.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md",
      "target": "/home/slnnk/ai/general/knowledge/README.md#writing"
    }
  ],
  "exception": "This rule applies to MR description prose and does not change general writing rules for other fields or grant approval to publish.",
  "expected": "Read and apply Humanizer in embedded mode as the final pass before saving each new or revised MR description, including one-sentence descriptions. Preserve the facts, required format and task link.",
  "key": "mr-description-humanizer",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-18T17:21:37.919020+00:00",
      "cause": "",
      "counterexample": "A routine MR with a single-sentence description still gets the final Humanizer pass before saving its body. A title-only edit does not touch the MR description.",
      "decision_point": "",
      "event_id": "2026-12-18-mr-description-humanizer",
      "exception": "This rule applies to MR description prose and does not change general writing rules for other fields or grant approval to publish.",
      "expected": "Read and apply Humanizer in embedded mode as the final pass before saving each new or revised MR description, including one-sentence descriptions. Preserve the facts, required format and task link.",
      "source": "User follow-up in the 2026-12-18 discussion on Humanizer for Git merge request descriptions",
      "summary": "The user requires Humanizer for every merge request description.",
      "when": "The agent prepares or revises a merge request description."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user requires Humanizer for every merge request description.",
  "system": "gitlab",
  "target": "/home/slnnk/ai/general/knowledge/README.md#writing",
  "task_id": "",
  "updated": "2026-12-29T13:57:25.843912+00:00",
  "version": 1,
  "when": "The agent prepares or revises a merge request description."
}
```
