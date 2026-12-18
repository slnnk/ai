---
system: agents
status: verified
checked: 2026-12-18
tags: [practice-discovery, weekly, diagnostics]
---
# December 18 weekly practice decisions and feed diagnostics

## Task

The user confirmed the full package for [weekly report 2026-12-18-1](2026-12-18-agents-practice-review-weekly-early-1.md#recommendations) on December 18, 2026. Implement the proposed local diagnostic, defer the 21 studies with their original conditions to the January 15 monthly review, and reject the other 28.

## Context

Both the Codex hook and the sync fallback call `practice_monitor.py prepare`. The collector records HTTP statuses or exception class names. The monitor already limits a same-day retry to the failed sources and records attempts and recovery.

## Actions

Updated [the monitor](../../../general/scripts/practice_monitor.py) and [fixture tests](../../../general/scripts/tests/test_practice_monitor.py). Reused the attempt limit to distinguish an available retry from an exhausted retry. Kept the same notice cadence and the existing status record for recovery. A daily receipt stores only recognized error class labels and valid HTTP status codes. Unknown text is omitted. No package or configuration was added.

## Findings

- Accepted and implemented `cebea361dc51`. The next-task notice distinguishes a retry from an exhausted daily retry and includes known source error categories. The status command exposes the same state and the existing recovered source list.
- Confirmed deferral for the 21 studies listed as deferred in the archived report, with their original conditions. The next monthly review is January 15, 2027. The conditions stay attached to their original study IDs in the central backlog.
- Rejected the 28 studies listed as rejected in the archived report for the reasons recorded there. No adoption or separate pilot was authorized for those studies.

## Changes

The diagnostic tests cover the first failure, selective retry, exhausted retry, quiet recovery and success, unknown text, and compatibility with receipts made before the change. The live December 18 status reports Google as failed with no remaining retry and arXiv as recovered. The older receipt has no attached error category, so the status leaves that field absent.

## Status and risks

The weekly and monthly schedules stay December 21 and January 15. The archive is preserved byte for byte. The error labels identify known categories and cannot diagnose the underlying cause without separate evidence.

## Portable lesson

none

## Task metrics: agents-practice-decisions-20261218-1

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-decisions-20261218-1",
  "created": "2026-12-18T20:12:27.450409+03:00",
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
  "evidence": "Verified 351 tests, sanitized diagnostics and live status, the 50 decision states, archived report digest, scheduled dates and 21 unchanged deferral conditions.",
  "operations": {
    "weekly-practice-decisions": "2026-12-18T20:12:27.450554+03:00"
  },
  "updated": "2026-12-18T20:12:27.450568+03:00"
}
```
