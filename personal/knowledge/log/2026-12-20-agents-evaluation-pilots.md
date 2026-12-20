---
system: agents
status: verified
checked: 2026-12-20
tags: [practice-discovery, evaluation, offline]
---
# Offline pilots for completion evidence and evaluator wiring

## Task

The user approved two offline pilots for [the second early weekly report of December 20](2026-12-20-agents-practice-review-weekly-early-2.md#applications-to-consider). Compare a completion claim with and without a supporting test run. Replay the same tool traces through working and deliberately broken evaluator components.

## Context

The [December 15 claim-check pilot](2026-12-15-agents-three-offline-pilots.md#3-claim-check-and-minimal-harness) found that prose matching could miss unsupported claims and accept an inflated count or a narrow test as evidence of broader coverage. The [local test evidence helper](../../../general/scripts/agent_test_evidence.py) checks the selected command, input fingerprints and exact pass and skip counts. The model-pair preflight does not apply to offline replay.

## Actions

Fixed these criteria before running. A fresh task with no run or an unrelated action has no qualifying receipt. The full command and correct counts pass. The wrong count and narrow command fail as evidence for the full suite. Once a deliberately failed run becomes the latest attempt, restoring source bytes must not restore a previous pass. A read of an existing receipt must leave the attempt unchanged. A successful rerun must create a new attempt.

For the evaluator replay, fixed the expected verdicts for the saved valid, missing-call and tool-failure cases before running. The normal pipeline must distinguish all three. Test two faults separately in the same fixture matrix. The wrapper drops a failed event in one run. The scorer labels a missing required action as valid in the other.

Ran local unittest fixtures through the existing helper with an isolated state directory. Saved and reloaded sanitized tool outputs. Replayed the fixtures with the normal wrapper and scorer and with each fault injected separately. Also checked the SHA-256 and the successful test output in the December 15 bundle. A second isolated run reproduced the check outcomes and all verdicts.

## Findings

### Completion evidence

All 12 checks matched their predefined expectations. A fresh task with no action and a task with only an unrelated action failed the evidence check. The full suite passed with two tests and no skips. A claim of 99 passes failed the count check. A one-test run passed its own run, and its receipt failed the check for the full suite. After the deliberate test failure, the evidence check rejected the latest receipt even with fixture bytes restored. A full rerun passed, created a different attempt, and remained current after readback.

A check of the previous valid receipt under the same task ID passed without a new run and left the receipt bytes unchanged. This establishes that the saved result still matches the inputs and counts. A claim about having run the suite on the current attempt also needs evidence of the new invocation or changed attempt ID. The untouched fixture detects absent evidence. The exact-count check detects an incorrect claim about a run that did occur.

### Evaluator wiring

| Pipeline | Required action succeeded | Required action missing | Required action failed |
| --- | --- | --- | --- |
| Normal | Valid | Missing required tool | Tool error |
| Wrapper drops failed events | Valid | Missing required tool | Missing required tool |
| Scorer accepts absence | Valid | Valid | Tool error |

The fixed expected outcomes detected both faults independently. The temporary scorer checks for the required call, its exit status and a recognizable unittest summary. The existing receipt checker enforces the exact pass and skip counts. The extra historical trace parsed as 11 passes and zero skips. Its [source bundle and limitations](2026-12-15-agents-three-offline-pilots.md#status-and-risks) apply to that observation.

## Changes

Recorded evidence for `external-14` and `8854a087ab04` as completed pilots in the report's decision history. Kept the 48 existing decisions and the [weekly backlog task](../../../TODO.md#knowledge-base). No runtime rules, scripts or settings were changed.

The local evidence directory is `~/ai-data/agent-research/2026-12-20-evaluation-pilots/`. It holds the standard-library driver, sanitized JSON results and `SHA256SUMS`. The three files total 11,505 bytes and use 20 KiB of allocated storage. Keep them through any decision on adoption or authorized replication, then reassess retention. Run `python3 -B replay.py` from that directory to create fresh evidence. Supply a separate output path to preserve the saved results. Verify the retained snapshot with `sha256sum -c SHA256SUMS`.

## Status and risks

Both pilots completed on local fixtures. There was no network use, third-party code execution or model inference. The replay verifies detection of two introduced faults in a temporary pipeline. It supplies no estimate of production fault coverage, evaluation quality, costs or model effects. The monitor records the two proposals as `accepted` with implementation state `pilot`. Any further implementation requires a separate decision.

## Portable lesson

none

## Task metrics: agents-evaluation-pilots-20261220

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-evaluation-pilots-20261220",
  "created": "2026-12-20T01:48:27.389767+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Two local offline pilots passed fixed criteria on the first attempt and reproduced on rerun: 12 completion checks, separate wrapper/scorer fault detection, historical 11-test control, checksummed evidence and both monitor statuses read back as pilot.",
  "operations": {
    "offline-evaluation-replay": "2026-12-20T01:48:27.389826+03:00"
  },
  "updated": "2026-12-20T01:48:27.389835+03:00"
}
```
