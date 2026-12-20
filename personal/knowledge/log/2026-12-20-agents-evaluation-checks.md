---
system: agents
status: verified
checked: 2026-12-20
tags: [practice-discovery, evaluation, verification]
---
# Verified reruns and offline evaluator checks

## Task

The user approved implementing both checks from the [December 20 offline pilots](2026-12-20-agents-evaluation-pilots.md#findings). Verify that a claimed rerun replaced the previous attempt for that task. Before a larger evaluation batch with a changed scorer or tool wrapper, check that its actual evaluation path distinguishes three saved outcomes.

## Context

The completion pilot showed that readback can correctly confirm a valid receipt without a new launch. The evaluator pilot distinguished a missing required action from a tool error and detected deliberately broken wrapper and scorer behavior. The [pair preflight](../../../general/skills/agent-learning/references/operations.md#pair-preflight) already checks paired launch inputs.

## Actions

- Added `attempt --task-id` and `check --after-attempt ID` to [the test evidence helper](../../../general/scripts/agent_test_evidence.py). A run saves the preceding valid attempt identifier under the receipt lock. The freshness check verifies the immediate predecessor, the latest success, suite, inputs and counts. Ordinary evidence checks remain available for saved and older receipts.
- Added `EvaluationCheck` and `check_evaluation` to [the experiment helper](../../../general/scripts/agent_preflight.py). A driver can supply a replay callback and the three saved cases as one optional check for `run_pair`. A standalone batch has the same check without paired dispatch. Incomplete configuration, an exception or an unexpected verdict blocks dispatch.
- Documented both triggers in [the learning skill](../../../general/skills/agent-learning/SKILL.md) and added [operation examples](../../../general/skills/agent-learning/references/operations.md#evaluation-replay-check). Existing callers can leave the new options unset. No hook or schedule was added.

## Findings

The [receipt tests](../../../general/scripts/tests/test_agent_test_evidence.py) cover unchanged receipts, immediate successful reruns, genuinely failed attempts, unrelated task IDs, malformed and invented IDs, and recovery from a corrupt old receipt. Older receipts still support ordinary checks. The [experiment tests](../../../general/scripts/tests/test_agent_preflight.py) verify that normal replay allows both dispatch callbacks, and that failures in the wrapper or scorer, an invalid verdict, incomplete configuration or a raised exception allow zero dispatch calls.

Both targeted unittest modules passed twice with the exact source and test inputs, with 24 passed and zero skipped each time. The ordinary check confirmed the saved receipt. The new freshness check rejected the unchanged attempt before launch and verified its actual successor after the second run. The initial wider receipt reported stale inputs during separate readback. The final checks track only the relevant scripts, their local dependencies and the two test modules.

Replayed the checksummed saved December 20 traces through the pilot's local wrapper and scorer, using the new production check. Normal replay passed all three cases. Dropping the failed tool event blocked on `tool_error`. Accepting a missing call blocked on `missing_required_tool`. The real callback remains responsible for applying the same evaluation path as the larger batch and feeding it saved input. Tests made no model calls.

## Changes

Recorded both accepted studies as implemented with their original decision date in [report 2026-12-20-2](2026-12-20-agents-practice-review-weekly-early-2.md#recommendations). The pilot record remains separate evidence. The report's 48 earlier decisions and archived bytes stayed unchanged. The weekly task closed, and all 31 deferred studies moved to the [January 15 monthly review](../../../TODO.md#knowledge-base) with their original conditions.

## Status and risks

The receipt guard verifies immediate succession for a stable task ID. It does not attribute a concurrent run when multiple callers reuse that same ID. The evaluation check verifies the supplied cases and real callback results. It does not estimate model performance or verify other evaluator behavior. No new batch or production deployment was run.

## Portable lesson

[Verify a claimed rerun](../../../general/skills/agent-learning/references/operations.md#test-evidence) and [check changed evaluation code on saved cases](../../../general/skills/agent-learning/references/operations.md#evaluation-replay-check).

## Task metrics: agents-evaluation-checks-20261220

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-evaluation-checks-20261220",
  "created": "2026-12-20T01:53:55.576281+03:00",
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
  "evidence": "Initial broad receipt became stale before readback. Two final target runs passed 24 with zero skips, prior receipt rejected as a claimed rerun, immediate successor verified, saved evaluator traces replayed and both mutations blocked. Verified 31 migrated conditions and closed weekly report.",
  "operations": {
    "evaluation-check-implementation": "2026-12-20T01:53:55.576345+03:00"
  },
  "updated": "2026-12-20T01:53:55.576354+03:00"
}
```
