---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, verification, metrics]
---
# Verify test claims and flag repeated reads and large results

## Task

The user approved both local proposals after the [three offline pilots](2026-12-15-agents-three-offline-pilots.md#findings).
Verify test success against the latest run and flag repeated full KB reads
and unusually large command results in the token report.

## Context

The earlier claim checker missed Russian assertions and accepted an inflated
count. Existing local step hashes did not distinguish a later failed attempt.
Weekly sync already runs the full usage report and daily review already
consumes that summary. A prompt hook lacks the test command and suite scope.
Keep test verification in the runner and reuse the report and review paths.

## Actions

Added a local runner and a check-only mode. Exercised successful, narrower,
skipped, failed, interrupted and overlapping attempts, source edits during
and after a run, and unrelated bookkeeping. Extended the existing transcript
readers to correlate call IDs and returned text. Tested synthetic Codex and
Claude events, including batched JS extraction and the weekly summary reader.
No live transcript scan or new hook was needed.

## Findings

The final command ran through the helper with `general/scripts` as its input
tree and task ID `agents-test-evidence-usage-20261215`.

```bash
python3 -B -m unittest discover -s general/scripts/tests -p 'test_*.py' -q
```

The latest receipt confirmed 317 passes and zero skips. An earlier 316-test
run preceded the additional directory-change and wrapper control. An isolated
pytest fixture reported one pass and one skip. The check rejected two passes
and no skips. The instruction linter checked 11 files without findings.

The synthetic seven-day CLI report counted one repeated group after a content
change and one 40,001-character result. Exactly 40,000 characters did not
trigger the alert. The daily reader surfaced the new findings once and kept
the original requested-read statistic separate. Brief mode stayed one line.
The fixture does not establish savings on live tasks.

## Changes

- [Test runner](../../../general/scripts/agent_test_evidence.py) and [tests](../../../general/scripts/tests/test_agent_test_evidence.py).
- [Usage report](../../../general/scripts/token_usage.py), [signals](../../../general/scripts/token_usage_signals.py),
  [summary consumer](../../../general/scripts/agent_review.py) and [tests](../../../general/scripts/tests/test_token_usage.py).
- Linked the procedures from the shared instructions, learning skill and setup guide.
  Closed the two approved proposals in the [central backlog](../../../TODO.md#knowledge-base).

## Status and risks

Implemented on December 15. The single local receipt occupies 4 KiB under
`~/ai-data/agent-metrics/tests/` and supports checking the latest attempt.
Only runs through the helper update it. Define inputs and scope explicitly.
Other runners and unrecorded attempts require manual verification. A successful
subset cannot establish full coverage. Read signals require complete matching
results. The report excludes ambiguous multi-command wrappers from attribution.
The next normal weekly report will carry the signals to daily review.

## Portable lesson

[Test evidence](../../../general/skills/agent-learning/references/operations.md#test-evidence)
and [daily review](../../../general/skills/agent-learning/references/operations.md#daily-improvement-checks).

## Task metrics: agents-test-evidence-usage-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-test-evidence-usage-20261215",
  "created": "2026-12-15T05:37:28.721977+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified final receipt for 317 tests, zero skips. Pytest mismatch rejected, synthetic weekly CLI and daily summary signals verified. Forced lint clean.",
  "updated": "2026-12-15T05:46:43.596934+03:00"
}
```
