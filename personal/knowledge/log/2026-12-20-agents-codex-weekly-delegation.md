---
system: agents
status: verified
checked: 2026-12-20
tags: [codex, automation, delegation]
---
# Codex delegation modes by weekly allowance

## Task

Implement the user's approved main-agent delegation policy based on remaining
weekly Codex allowance. Refresh in the background on new messages at most once
per minute. Do not keep a polling process running between messages.

## Context

The [paired pilot](2026-12-20-agents-sol-delegation-pilot.md) measured extra time
and token use for short checks delegated to Sol. The user selected solo for more
than 60% remaining, soft for more than 30% through 60% or unavailable data, and
strict for 0% through 30%. Explicit overrides, permissions and independent
reviews still apply. The mode cannot bypass a service limit.

## Actions

- Added a bounded, model-free [App Server account read](https://learn.chatgpt.com/docs/app-server#6-rate-limits-chatgpt).
  The helper reads the weekly Codex bucket and computes remaining as 100 minus the reported used percentage.
- Added a detached worker triggered by the existing prompt handler. It makes
  at most one read attempt per minute and uses a shared file lock, including
  across concurrent prompts. It does not run other prompt hooks or wait for
  model output. Each account read has a four-second deadline.
- The hook reads the local cache without waiting for the worker. It injects
  the current instruction for each prompt and reports a change only when the
  selected mode differs from the preceding prompt in the same chat. A new
  or expired cache yields soft. A prior value can be used for up to five minutes
  and never past the weekly reset. The fallback uses the same cache and worker.
- Revised the existing [rule](2026-11-08-agents-agent-learning-record-single-sol-default-cf35be39d800327224ba.md)
  and its [canonical instructions](../../../general/knowledge/README.md#economical-tool-use).
  Kept the sync receipt, trusted hook registration and permissions in place.

## Findings

- The live read-only probe returned 98% remaining and selected solo in 1.004
  seconds after the deadline adjustment. An earlier two-second deadline
  sometimes expired. The live background worker updated the local snapshot
  0.858 seconds after marking its attempt, after the initiating command exited.
  Agent command sandboxing prevented standalone App Server startup without
  the separately approved diagnostic invocation.
- Thirty Codex tests passed with no skips. The isolated prompt handler fixture
  held the RPC open while the hook exited, then released it and observed the
  result on the following prompt. Cold wrapper times were 0.179, 0.208 and
  0.186 seconds. Warm times were 0.220, 0.214 and 0.141 seconds. These timings
  used mocked KB maintenance and do not estimate the existing live sync work.
- Tests cover the conversion from used to remaining, threshold edges including
  zero, a missing or wrong bucket, reset and expiry, minute throttling after
  failure, contention, stats ambiguity, subagent exclusions and repeated
  UserPromptSubmit without repeating sync. The instruction lint reported
  zero findings.

## Changes

Added `codex_delegation.py`, its tests and the existing hook integration. Updated
`AGENTS.md`, the canonical economical tool use and setup notes, and the active
learning record. No Git publication, settings change or new hook registration.

## Status and risks

Implemented 2026-12-20. The configured prompt handler was exercised locally
with a mocked sync path. The live check used the authorized standalone route
and did not start a model. The first prompt can use soft until the worker has
published a sample. Later observations can include work from other clients
and overlapping sessions. They do not measure usage caused by a mode or prompt.

The live cache and aggregate are retained in the private
`~/ai-data/codex-maintenance/delegation/` directory (12 KiB allocated at
closeout) for refresh coalescing, observations and fallback. They contain no
prompts, transcripts, account identifiers or credentials. Read the aggregate
with the helper's `--stats` option. No task-started worker remained active
when the lock and refresh state were checked.

## Portable lesson

Retrospective on session `01a29069-5925-7f92-8687-69bed7eff789` (2026-12-20).
The agent knew the weekly balance was observable and heard that delegation
had extended the user's allowance. It proposed a retrospective comparison
before the user suggested switching modes (rollout lines 461–496). The pilot
could not establish optimal thresholds. A useful design question was whether
the preferred tradeoff changed with the remaining allowance.

The asynchronous hook guidance was available at line 511. The agent proposed
two-minute reuse at line 701, then a longer blocking timeout at line 758.
The user separated refresh from consumption at line 782. The key distinction
was that the prompt required a mode immediately but could tolerate an older
reading or soft fallback. This reasoning would not apply to a decision
requiring fresh authorization.

## Task metrics: codex-weekly-delegation-2026-12-20

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "codex-weekly-delegation-2026-12-20",
  "created": "2026-12-20T01:50:15.157669+03:00",
  "first_result": "fail",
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
  "evidence": "Approved event-driven design implemented. Thirty targeted tests and live App Server read/background receipt verified. First standalone probe required approved execution outside the agent sandbox.",
  "updated": "2026-12-20T01:59:12.070023+03:00"
}
```
