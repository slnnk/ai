---
system: agents
status: verified
checked: 2026-12-18
tags: [agents, learning]
---
# Agent learning: ai-repo-exempt-first-git-gate

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "For a requested edit to a skill in ~/ai, edit in place and leave its publication to daily sync. For an equally clear implementation request in a service repository, state the repository, branch and base before beginning local work.",
  "created": "2026-11-03T23:18:05.180033+00:00",
  "decisions": [
    {
      "at": "2026-12-18T17:12:06.691971+00:00",
      "counterexample": "For a requested edit to a skill in ~/ai, edit in place and leave its publication to daily sync. For an equally clear implementation request in a service repository, state the repository, branch and base before beginning local work.",
      "decision": "adopted",
      "exception": "For implementation in another repository, follow the ordinary local branch announcement and checkout safety rules.",
      "expected": "Skip routine branch announcement for edits anywhere in ~/ai and KB bookkeeping. Preserve the existing daily Git sync and all other authorization boundaries.",
      "revision": 2,
      "source": "Codex thread 01a28a20-e490-7680-a4c4-969c28e7f548, 2026-12-18 Git workflow decision. The general confirmation rule changed while the existing ai repository exemption and daily sync remained in scope.",
      "target": "/home/slnnk/ai/AGENTS.md",
      "when": "The user authorizes edits to the ai instruction repository or KB bookkeeping."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-13T22:35:00.064569+00:00",
      "cause": "",
      "event_id": "ponytail-adoption-2026-11-14",
      "expected": "Do not request first-gate repository, branch/reuse and base confirmation for edits anywhere in ~/ai; preserve other Git and external-change permissions and ai-sync publication handling.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-knowledge-base-ponytail-review.md#selective-adoption-2026-11-14",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "exception": "For implementation in another repository, follow the ordinary local branch announcement and checkout safety rules.",
  "expected": "Skip routine branch announcement for edits anywhere in ~/ai and KB bookkeeping. Preserve the existing daily Git sync and all other authorization boundaries.",
  "key": "ai-repo-exempt-first-git-gate",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-03T23:18:05.180033+00:00",
      "cause": "",
      "event_id": "user-20261104-ai-repo-first-gate-exemption",
      "expected": "Do not request first-gate repository, branch/reuse and base confirmation for edits anywhere in ~/ai; preserve other Git and external-change permissions and ai-sync publication handling.",
      "source": "User correction in Codex session on 2026-11-04: first repository-edit approval must not apply to ai.",
      "summary": "User excluded the ai agent-instructions repository from the branch and base confirmation gate before repository edits."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "The ai instruction repository and KB bookkeeping are exempt from the local branch announcement.",
  "system": "agents",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-18T17:12:06.691971+00:00",
  "version": 1,
  "when": "The user authorizes edits to the ai instruction repository or KB bookkeeping."
}
```
