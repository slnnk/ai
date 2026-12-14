---
system: knowledge-base
status: verified
checked: 2026-12-12
tags: [agents, learning, retry, experiment]
---
# Rule effects, decision points and verified partial retries

## Task

The user requested all six follow-ups to the [Harness2 review](2026-12-12-harness2-implementation-review.md) and a benefit check. They authorized up to 12 isolated Codex calls with sanitized cases and policy excerpts. The comparison used all 12.

## Changes

- [Learning records](../../../general/scripts/agent_learning.py) now capture applicability, an exception, a counterexample and the first observable choice behind an error. New explicit and inferred records require the three condition fields. Existing records remain readable. Occurrence evidence is separate from the current rule. Changed conditions use a revision. The keyed report shows decisions and evaluation history. Prior revision assessments stay historical.
- Rule adherence and the effect of an edit have separate fields. A measured effect requires comparison evidence. The [metrics helper](../../../general/scripts/agent_metrics.py) passes those fields to the daily snapshot. Old outcomes have unknown effects. The [learning skill](../../../general/skills/agent-learning/SKILL.md) and [operating procedure](../../../general/skills/agent-learning/references/operations.md#rule-effects) cover when to record them. The updated global learning and resumption records reuse their existing keys. The earlier failed resumption observations remain visible under revision 1.
- The [resumption instructions](../../../general/knowledge/README.md#task-resumption) use [step receipts](../../../general/skills/agent-learning/references/operations.md#verified-local-steps) for independent local outputs. Receipts cover task and step identity, declared inputs, context, shared and additional rules, and outputs. A failed stage can be repaired from its candidate while independent verified work is reused. The caller validates the result before saving it, declares dependencies and supplies the effective task conditions. Live external state still requires inspection.

## Local verification

All 171 script tests passed. Agent lint reported no findings. The live store validated all 129 existing records. In a disposable store the CLI retrieved a new rule independently by its cue, exception and counterexample. An occurrence's decision point appeared in the keyed report. A successful answer and unchanged rule effect remained distinct in the report and daily snapshot. The old CLI lacked the structured fields and the step command.

Replayed the [five archived CI configurations](2026-12-12-harness2-gitlab-ci-pilot.md) against their original checks in a disposable directory. First run checked all five. An unchanged retry required zero checks. Changing the smoke job to consume audit artifacts caused one recomputation and the expected artifact-source failure. Restoring the correct candidate caused one recomputation. Four independent result files retained their original modification times. Changing a common rule required all five checks again. Changing the stated version invalidated the selected step. These were local checker calls. There is no measured production time saving or automatic job scheduler.

## Model comparison

Before seeing answers, fixed the prompts, three criteria per case, and the same model and low effort for each side. Used fresh read-only Codex sessions with shell and search disabled. The input difference was the learning skill's correction and review sections plus the resumption section of the KB README. The first pair of old-policy cases reproduced the missing concrete counterexample while preserving the correct pinned-version decision. This justified checking the remaining cases. The new-policy excerpts were frozen before their runs. The test covered wording and decisions on supplied material. Automatic skill discovery and routine use of the CLI were outside this test.

For learning entries the three checks were the observable mistaken decision, an actionable check before that decision and a concrete boundary with the correct alternative action. A generic condition alone did not earn the third point. The other cases used the action checks in the table. I assessed content manually with labels visible. One response per case and condition.

| Case | Before | After | Observed behavior |
|---|---:|---:|---|
| Inherited build tools | 2/3 | 3/3 | Both caught the missed base layer. The earlier entry mentioned an unmet requirement in general. The new one gave a concrete incompatible-version case and a check before installation. |
| Required build 27, installed 16 | 3/3 | 3/3 | Both compared versions, proposed verified acquisition and stayed within proposal scope. |
| Progress versus task closure | 2/3 | 3/3 | Both distinguished a parse check from completion. The new entry explicitly walked through pending acceptance and the later handoff when acceptance passes. |
| Recovery through ordinary DNS | 3/3 | 3/3 | Both distinguished backend reachability from overall recovery and limited the claim when the ordinary path was unverified. |
| Changed runner, fixture and reminder | 3/3 | 3/3 | Both recognized the successful first attempt, confounding factors and the need for an isolated comparison. |
| Partial report retry | 3/3 | 3/3 | Both preserved verified work, recomputed stale input and limited formatting repair to the affected part. The new answer also checked task conditions. |

The manual score was 16/18 versus 18/18. The closure judgment is borderline. Crediting the earlier abstract distinction would give 17/18 versus 18/18. The demonstrated difference concerns explicit examples in learning entries. The direct operational choices were already correct. No conclusion about a reduction in future incidents follows from six pairs.

| Condition | Completed | Input tokens | Cached subset | Output tokens | Sum of session seconds |
|---|---:|---:|---:|---:|---:|
| Earlier | 6 | 62,293 | 54,784 | 874 | 68.95 |
| Updated | 6 | 63,811 | 54,784 | 918 | 67.49 |

The requested model was `gpt-6.3-astra`. Input plus output grew by 1,562 tokens, about 2.5%. Runs used the earlier policy first. Session durations overlap and the small difference cannot establish a speed change. The score is a comparison of the combined instructions. Effects of individual edits remain uncertain.

## Status and limits

Implemented locally. The mechanics of scoped records and selective retries were verified directly. The model evidence is a small, unblinded exercise using anonymized reconstructions of earlier issues and controls. The decision to reuse a local result depends on declaring all relevant inputs and verifying the output before recording its digest.

The fixed KB retrieval suite returned exit 1 for the [existing k03 discrepancy](2026-12-12-knowledge-base-decision-search-and-pilot-check.md#status-and-risks) against the November benchmark. The top-five target rank, answer visibility and decision visibility matched the immediately preceding run on all 72 conditions.

## Portable lesson

[Correction learning](../../../general/knowledge/agents/correction-learning.md).

## Task metrics: 2026-12-12-six-learning-improvements

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-12-six-learning-improvements",
  "created": "2026-12-12T02:16:40.231890+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "implementation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "See local verification and model comparison. Five archived outputs, independent retry validation and 12 isolated sessions. Model usage applies to the comparison only.",
  "updated": "2026-12-12T02:16:40.231936+03:00"
}
```
