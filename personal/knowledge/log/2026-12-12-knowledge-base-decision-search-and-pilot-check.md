---
system: knowledge-base
status: verified
checked: 2026-12-12
tags: [agents, retrieval, experiments]
---
# Decision example retrieval and baseline difficulty for quality comparisons

## Task

The user approved both changes from the [Harness2 review](2026-12-12-harness2-implementation-review.md#local-fit-and-decisions). Improve scoped rule lookup and check whether a quality comparison can expose the intended difference before spending its full budget.

## Context

The rule query searched past events as part of the current rule and ignored Markdown examples. In the [five-case GitLab CI pilot](2026-12-12-harness2-gitlab-ci-pilot.md#results) the baseline already passed 30/30 checks. The user authorized implementation of the protocol and retrieval changes.

## Actions

Captured the original query results and reproduced three failing regression tests before changing the implementation. Compared the returned keys and resolved example anchors through `kb_find.py --section`. Reviewed the protocol against saved outcomes and the [positive and negative fixtures](2026-11-14-agents-p01-decision-cases-metrics.md#prospective-case-set-and-evaluator-oracles).

## Findings

For `--scope personal --system agents`, the rule for `reopen a source` moved from position 14 to 1 and the rule for `inspect supplied capabilities` moved from 5 to 1. The `startup lint review` example remained first. All three anchors opened the intended section. The two `Harness2` hits came only from evaluation events. The same 31 global keys remained available for each of the four queries.

The archived GitLab comparison would stop at the baseline because all five original answers passed every check. Its 35 further calls measured overhead and variation. The earlier tool-acquisition example would warrant a quality comparison only after reproducing the missed base-image check and validating the contrasting case that requires acquiring a missing binary. The protocol is a documented decision step. This review used archived data and did not measure future agent behavior.

## Changes

Updated [agent_learning.py](../../../general/scripts/agent_learning.py), its [tests](../../../general/scripts/tests/test_agent_learning.py), the [learning skill](../../../general/skills/agent-learning/SKILL.md), its [operations reference](../../../general/skills/agent-learning/references/operations.md#baseline-difficulty-check), the [research skill](../../../general/skills/research-agent-practices/SKILL.md), and the [experiment protocol](2026-11-06-knowledge-base-merged-agent-experiments.md#common-proposed-protocol). Existing evidence records and their scope filters remain compatible.

## Status and risks

Implemented locally. Matching is literal. Embedded example labels are searchable, while linked documents require their own lookup. The baseline check applies to quality comparisons. Efficiency trials can still compare passing solutions.

All 167 script tests passed, including rule-query regression cases for example headings and labels, multi-term history matches, scope isolation and pagination. Agent lint reported no findings.

The fixed 72-condition KB suite returned exit 1 against the November 4 baseline. The same run on the committed scripts and knowledge at `dcb0086befda0ad44dbea566fc61080360ebe9ab` returned the same three flags for one condition, `k03/operational/default_and`. The expected note was seventh in both runs. The [November 19 report](2026-11-19-knowledge-base-staged-secrets-and-directory-errors.md#findings) records this earlier discrepancy. All 72 target ranks within the first five, answer visibility and decision visibility matched between the committed and working versions. One unrelated result list also included a previous pilot note. The accepted benchmark remains fixed.

## Portable lesson

[Baseline difficulty check](../../../general/skills/agent-learning/references/operations.md#baseline-difficulty-check)

none

## Task metrics: 2026-12-12-decision-search-and-pilot-check

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-12-decision-search-and-pilot-check",
  "created": "2026-12-12T02:03:38.674409+03:00",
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
  "evidence": "Verified example pointers and preserved coverage on four queries, 167 passing tests, and an identical previous KB benchmark discrepancy on committed inputs. Reviewed documented pilot decisions against recorded evidence.",
  "updated": "2026-12-12T02:03:38.674461+03:00"
}
```
