---
system: selectel
status: verified
checked: 2026-12-09
tags: [agents, learning]
---
# Agent learning: devops-940-c2c-inherited-gitlab-db-addr

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-09T00:37:08.373901+00:00",
  "decisions": [],
  "evaluations": [],
  "expected": "Preserve inherited DB_ADDR for Call Masking; verify the effective GitLab variable reference and resolved C2C endpoint before proposing an override.",
  "key": "devops-940-c2c-inherited-gitlab-db-addr",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-09T00:37:08.373901+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-940-inherited-db-addr-correction",
      "expected": "Preserve inherited DB_ADDR for Call Masking; verify the effective GitLab variable reference and resolved C2C endpoint before proposing an override.",
      "source": "DevOps-940 user correction and read-only GitLab group variable, Terraform hostname, and DNS verification.",
      "summary": "The initial address check compared an unresolved GitLab variable reference with a hostname."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The initial address check compared an unresolved GitLab variable reference with a hostname.",
  "system": "selectel",
  "target": "/home/slnnk/ai/companies/youdo/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#manual-production-ci-patch",
  "task_id": "DevOps-940",
  "updated": "2026-12-09T00:37:08.373901+00:00",
  "version": 1
}
```
