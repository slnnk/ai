---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: agnix-required-after-agent-changes

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-10-19T20:29:20.567953+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-01T20:29:37.771308+00:00",
      "cause": "",
      "event_id": "2026-12-01-matt-pocock-practices-adoption",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Forced post-edit agent-lint checked 11 files with zero findings during the Matt Pocock practices adoption.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T23:03:49.274553+00:00",
      "cause": "",
      "event_id": "2026-12-12-query-examples-agnix",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-knowledge-base-decision-search-and-pilot-check.md: forced agent lint after editing both skill entrypoints and operations reference, reviewed 11 files with no findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T23:16:51.303157+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-12-six-learning-agnix",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-knowledge-base-six-learning-improvements.md: forced agnix after editing the learning skill, its reference and README. Eleven files checked without findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T23:25:33.987175+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "kb-20261212-recurring-operations-lint",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-knowledge-base-recurring-operations.md#findings. Forced agnix after the skill changes, inspected the informational finding and confirmed the final clean report.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T23:29:07.320057+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "kb-20261212-research-source-coverage-lint",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-agents-deepseek-harness.md#research-procedure-update. Forced instruction lint on the changed skill, 11 files clean.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T00:17:32.886423+00:00",
      "cause": "",
      "contrast": "Mandatory report-only lint remains enabled. Covered apply_patch edits can now supply the same evidence automatically.",
      "decision_point": "Forced lint ran for the tracked config and later through PostToolUse.",
      "effect": "unchanged",
      "event_id": "2026-12-15-codex-maintenance-lint",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "2026-12-15 knowledge-base-codex-maintenance-hooks.md. Changed instructions, config and hook scripts followed by successful forced lint in CLI and explicit verification.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T01:28:28.622506+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-harness-catalog-agnix",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Practice review procedure change. Post-edit forced hook checked 11 files with no findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T02:12:34.981257+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-instruction-scope-20261215-lint",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-instruction-scope.md: reviewed forced lint receipt for the final AGENTS.md patch, 11 files, no diagnostics.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T02:25:57.597702+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-experiment-preflight-20261215",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-experiment-preflight.md#changes: forced lint after skill, operations and setup edits checked 11 files without findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T02:46:43.476820+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-test-evidence-usage-20261215",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-test-evidence-usage.md#findings: explicit forced lint after the final shared instructions and skill edits, 11 files with zero findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T02:59:27.362159+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "agents-practice-decisions-20261215",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-practice-decisions.md#findings: forced lint of final skill, review reference and shared instruction updates, no findings.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
  "key": "agnix-required-after-agent-changes",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-10-19T20:29:20.567953+00:00",
      "cause": "",
      "event_id": "0bfabf80-f159-4d1b-8c24-44132a5423be",
      "expected": "Before final response after changing agent instructions, skills including references/scripts, or settings, run agent_lint.py --force with additional repository-local paths as needed, review findings and report results or pending failure. Normal ai-sync runs a change-aware fallback before daily Git skip; no auto-fix or new external permissions.",
      "source": "User request 2026-10-19: Сделай сразу и обязательную и через синхронизацию.",
      "summary": "User chose mandatory report-only agnix after instruction/skill/settings edits plus change-aware ai-sync fallback; supersedes personal optional pilot mode."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "User chose mandatory report-only agnix after instruction/skill/settings edits plus change-aware ai-sync fallback; supersedes personal optional pilot mode.",
  "system": "knowledge-base",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-15T02:59:27.362159+00:00",
  "version": 1
}
```
