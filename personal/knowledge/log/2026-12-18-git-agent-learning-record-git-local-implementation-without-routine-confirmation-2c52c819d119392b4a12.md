---
system: git
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: git-local-implementation-without-routine-confirmation

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "When a requested fix could target either of two maintained branches and choosing changes what will be delivered, confirm the base before creating or switching branches. A clear one-file fix on the established base needs only the announcement.",
  "created": "2026-12-18T17:11:59.184623+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-21T22:25:37.155453+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-22-devops-885-logreader-git-local-implementation-without-routine-confirmation",
      "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-885 work log LogReader CI and MR. MR !42 d79b14b verified against the prepared Russian description and 37-line approved patch. Branch created after announcement, unstaged deletion of devops/autotest.hcl preserved.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-24T21:05:17.045305+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-25-devops-950-infra-tf-git-local-implementation-without-routine-confirmation",
      "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#vk-test-only-revision",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-29T13:12:16.280148+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261229-temporal-grpc-local",
      "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-temporal-nomad-grpc.md#local-mr-preparation",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-29T13:57:25.548822+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-test-git-local-implementation-without-routine-confirmation",
      "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "exception": "Clarify a material ambiguity or actual checkout conflict before proceeding. Discussion grants no edit permission. The ai instruction repository and KB bookkeeping need no routine branch announcement.",
  "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
  "key": "git-local-implementation-without-routine-confirmation",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-18T17:11:59.184623+00:00",
      "cause": "",
      "counterexample": "When a requested fix could target either of two maintained branches and choosing changes what will be delivered, confirm the base before creating or switching branches. A clear one-file fix on the established base needs only the announcement.",
      "decision_point": "",
      "event_id": "user-2026-12-18-git-local-implementation-mode",
      "exception": "Clarify a material ambiguity or actual checkout conflict before proceeding. Discussion grants no edit permission. The ai instruction repository and KB bookkeeping need no routine branch announcement.",
      "expected": "Announce the repository, new or reused branch and base, then perform necessary local branch setup and the requested edits. Preserve unrelated work and keep explicit publication approval and all other authorization boundaries.",
      "source": "Codex thread 01a28a20-e490-7680-a4c4-969c28e7f548, 2026-12-18 Git workflow discussion: user explicitly accepted removing routine confirmation for clear local edits and retaining separate publication approval.",
      "summary": "The user removed routine pre-edit Git confirmation for clear implementation requests.",
      "when": "The user explicitly requests implementation and the scope, repository, branch or reuse, and base are clear."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "The user removed routine pre-edit Git confirmation for clear implementation requests.",
  "system": "git",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-29T13:57:25.548822+00:00",
  "version": 1,
  "when": "The user explicitly requests implementation and the scope, repository, branch or reuse, and base are clear."
}
```
