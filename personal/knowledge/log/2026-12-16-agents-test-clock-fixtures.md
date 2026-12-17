---
system: agents
status: verified
checked: 2026-12-16
tags: [agents, tests, practice-discovery]
---
# Deterministic calendar fixtures for practice reviews and notices

## Task

The user accepted `external-1` from the [December 16 practice review](2026-12-16-agents-practice-review-weekly-early.md#recommendations). Fix the calendar and notice test fixtures so that their timestamps, local dates and isolated subprocesses agree. Keep the four other review decisions pending.

## Context

The practice monitor used a patched calendar date while its discovery scan recorded the host instant. The notice test selected its fixture day in the parent and supplied a replacement environment without the timezone to the child. Around midnight in Moscow, one focused test made two feed calls over two fixture dates where four were expected. The other recognized one repeat notice where two were expected.

## Actions

Reproduced both failures with the test evidence helper before editing. In the [practice monitor fixture](../../../general/scripts/tests/test_practice_monitor.py), use one explicit instant for both the calendar and scan timestamps. Verify repeat reuse before midnight and refresh at midnight. In the [hook fixture](../../../general/scripts/tests/test_codex_maintenance.py), pass the parent timezone in the allowlisted environment and use the explicit instant for the isolated hook, its synthetic sync receipt and watcher calls. The weekly notice test replaces the independent daily metrics subprocess with a silent stub. Its previous fixture marked daily metrics reviewed, and the separate combined-review test still uses the real daily fixture.

## Findings

The rollover case checks one same-day collection and the local date of the midnight refresh. The notice case checks that submit and stop both deliver their original messages and each registers a new first notice after midnight. It keeps the existing warning and corrupt-state checks. Two disposable controls demonstrated sensitivity to using the prior scan's wrong day and treating a repeated notice as a first occurrence. Each failed at its intended assertion.

The full script unittest suite passed all 343 tests with zero skips under `TZ=Europe/Moscow` and again under `TZ=UTC`. The test evidence helper verified each run against the exact suite and script tree. Agent lint reported no findings.

## Changes

Changed the two test modules. Production scheduling, notice delivery, the review calendar and the archived report remain unchanged.

## Status and risks

The [backlog entry](../../../TODO.md#knowledge-base) remains open for four undecided studies. The result applies to the fixture behavior and provides no new evidence about production time handling.

## Portable lesson

none

## Task metrics: agents-test-clock-20261216

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-test-clock-20261216",
  "created": "2026-12-16T00:31:40.298998+03:00",
  "first_result": "unknown",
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
  "evidence": "Full script suites passed 343 tests with no skips in Moscow and UTC. Disposable wrong-day and duplicate classification controls failed at the intended assertions.",
  "updated": "2026-12-16T00:31:40.299243+03:00"
}
```
