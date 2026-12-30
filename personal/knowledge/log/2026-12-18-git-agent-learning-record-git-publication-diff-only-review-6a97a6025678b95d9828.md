---
system: git
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: git-publication-diff-only-review

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "For a one-line fix that triggers only normal checks, show the diff and checks and publish after approval without asking for the MR title. If opening the MR would release artifacts or deploy, explain that effect and obtain explicit permission covering it before publication.",
  "created": "2026-12-18T17:16:50.236195+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-21T21:58:13.151416+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-22-devops-885-jenkins-copy-git-publication-diff-only-review",
      "expected": "Show the actual diff and check results for explicit approval to publish. That approval covers reviewed task-only staging, commit, source-branch push and MR creation/update. Prepare conventional metadata independently, inspect CI effects, verify the MR and report its link and pipeline status.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-885 2026-12-22 separate Jenkins job section, current/knowledge/log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md. User approved exact copy, branch and job only. 4285d17 verified 100% copy, no MR.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-24T21:06:40.314537+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-25-devops-950-infra-tf-publication",
      "expected": "Show the actual diff and check results for explicit approval to publish. That approval covers reviewed task-only staging, commit, source-branch push and MR creation/update. Prepare conventional metadata independently, inspect CI effects, verify the MR and report its link and pipeline status.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#vk-test-publication-on-2026-12-25",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-29T13:57:26.005973+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-test-git-publication-diff-only-review",
      "expected": "Show the actual diff and check results for explicit approval to publish. That approval covers reviewed task-only staging, commit, source-branch push and MR creation/update. Prepare conventional metadata independently, inspect CI effects, verify the MR and report its link and pipeline status.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "exception": "Review-only, local-only and discussion requests grant no publication permission. Changed diffs require fresh review and approval. Material ambiguity must be resolved. Risky CI effects and restricted Git operations retain separate explicit authorization.",
  "expected": "Show the actual diff and check results for explicit approval to publish. That approval covers reviewed task-only staging, commit, source-branch push and MR creation/update. Prepare conventional metadata independently, inspect CI effects, verify the MR and report its link and pipeline status.",
  "key": "git-publication-diff-only-review",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-18T17:16:50.236195+00:00",
      "cause": "",
      "counterexample": "For a one-line fix that triggers only normal checks, show the diff and checks and publish after approval without asking for the MR title. If opening the MR would release artifacts or deploy, explain that effect and obtain explicit permission covering it before publication.",
      "decision_point": "",
      "event_id": "user-2026-12-18-git-publication-diff-only",
      "exception": "Review-only, local-only and discussion requests grant no publication permission. Changed diffs require fresh review and approval. Material ambiguity must be resolved. Risky CI effects and restricted Git operations retain separate explicit authorization.",
      "expected": "Show the actual diff and check results for explicit approval to publish. That approval covers reviewed task-only staging, commit, source-branch push and MR creation/update. Prepare conventional metadata independently, inspect CI effects, verify the MR and report its link and pipeline status.",
      "source": "Codex thread 01a28a20-e490-7680-a4c4-969c28e7f548, 2026-12-18 Git publication discussion: user explicitly accepted the diff-only review mode.",
      "summary": "The user limited routine Git publication review to the actual task diff and check results.",
      "when": "Requesting approval for ordinary Git publication of completed local work."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user limited routine Git publication review to the actual task diff and check results.",
  "system": "git",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-29T13:57:26.005973+00:00",
  "version": 1,
  "when": "Requesting approval for ordinary Git publication of completed local work."
}
```
