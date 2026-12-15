---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, experiments, metrics]
---
# Preflight checks for paired model experiments

## Task

The user approved five changes after the [Model Citizen pilot](2026-12-15-agents-weekly-decisions-1215.md#findings).
Implement a local check, require it for paired model experiments, compare
effective input hashes, stop invalid launches and record decisions in existing
task metrics. The approval covered local implementation without live model runs.

## Context

The earlier pilot reproduced a lost prompt edit and an unintended model
switch. Existing baseline checks measure task difficulty. The retrieval
benchmark compares saved input manifests after the run. Neither checks
prospective model pairs before dispatch. The shared scripts contained no
generic paired model launcher. Startup hooks and daily sync lack final
launch inputs, so the check belongs in the experiment driver.

## Actions

Implemented a local Python dispatch function and a check-only CLI. Both take
two specifications and one declared change or an intentional repeat. The
driver passes frozen input snapshots to the authorized callback after validating
the pair and recording its decision. Verified the skill link and rule retrieval.
Ran the full script suite and a disposable four-scenario matrix on the five
recipe symptoms from the pilot. Only recording callbacks ran.

## Findings

All 300 tests passed, including 11 new tests. The matrix stopped five lost
prompt edits and five extra model changes before the first callback. It
allowed five actual prompt edits and five intentional repeats. Snapshot
totals matched the 20 pair decisions. Separate tests covered changes after a
CLI check, mutation between callbacks, missing data, failed metrics writes,
renamed identical rule files, recovery and a failed first callback.

## Changes

- [Preflight](../../../general/scripts/agent_preflight.py) and [tests](../../../general/scripts/tests/test_agent_preflight.py).
- [Task metrics](../../../general/scripts/agent_metrics.py) retain first and
  latest outcomes per hashed pair ID without prompts, paths or model values.
  The existing daily snapshot summarizes both series for changed tasks.
- [Agent learning](../../../general/skills/agent-learning/SKILL.md) requires
  the [procedure](../../../general/skills/agent-learning/references/operations.md#pair-preflight).
  Updated the script catalog and other-PC guide. No extra software or hooks.

## Status and risks

Implemented on December 15. The gate covers launches through the wrapper.
Independent programs can bypass it. A driver must describe resolved inputs
accurately and use the snapshots. A successful preflight establishes neither
model behavior nor savings. No external actions or live trials took place.

## Portable lesson

[Paired experiment procedure](../../../general/skills/agent-learning/references/operations.md#pair-preflight).

## Task metrics: agents-experiment-preflight-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-experiment-preflight-20261215",
  "created": "2026-12-15T05:20:28.203462+03:00",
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
  "evidence": "300 tests passed. Offline matrix stopped 10 invalid pairs before either callback and admitted 10 valid pairs. Metrics agreed, agent lint clean. No live models.",
  "updated": "2026-12-15T05:25:57.855056+03:00"
}
```
