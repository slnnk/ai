---
system: harness2
status: verified
checked: 2026-12-12
tags: [agents, knowledge-base, research]
---
# Harness2 implementation review for local rule retrieval and learning

## Summary

The first opportunity is in the rule query. Two active global rules surfaced as topical for `Harness2` because that word occurred only in their evaluation history. A phrase in a current decision example scored zero topical matches. A short applicability cue and a direct example link could address both symptoms. The second opportunity is to make the decision to change a rule depend on an observable change in behavior. In the GitLab CI pilot, 14 of 15 additional solver requests repeated the original prompt byte for byte.

## Task and evidence

Review Google's [research method](https://arxiv.org/abs/2610.14224) and [implementation](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md) for improving local rules and knowledge use. On December 12 the upstream main revision was `6868817518876de8fd170c6a8354daca273b6191`. I matched all 64 files under harness2 and tests, including fixtures, against the Git tree blob IDs and compared the package with the previous demo source. I read selected tests and analyzed saved pilot artifacts. This review used no new model runs or upstream test execution.

## How experience reaches the next task

1. The [scheduler](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/schedule.py#L619) runs the original configuration first. The [parallel path](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/recursion.py#L354) proposes changes to the general procedure and to domain knowledge from the same evidence, runs both, and combines them. The [sequential path](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/recursion.py#L463) carries a checkpoint, earlier proposals, and their outputs into the next round. At one step both use the same composition prompt.
2. The [context builder](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/context.py#L105) assembles task materials, execution traces, deliverables, decision notes, candidates and previous experience. It rejects declared answer paths and selected grading markers. These filters cannot catch every hint in a task description. A missing usable trajectory prevents a proposal. A rejected edit can be repaired using its previous contents and the validation error. [Retry test](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/tests/test_stage_retry.py#L71).
3. The [selection pool](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/selection.py#L93) contains only final candidates. At `k=1` the sole delivered composition bypasses comparative selection. At higher budgets a selector sees anonymized candidates. [Scoring](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/judge.py#L103) runs separately. Selection alone says nothing about improvement over the original answer.
4. The [reflection prompt](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/prompts.py#L1105) considers edits in all candidates, including rejected ones. It asks for the first observable behavioral difference, the effect of each edit, and at most one transferable lesson. An explicit `NO_ENTRY` can preserve the edit analysis without adding a lesson. The [parser](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/selection.py#L478) also returns an empty result on a failed or incomplete reflection. The [library](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/library.py#L43) requires a cue, a lesson and evidence. Confidence is optional and the check cannot establish causality. [Test of empty-library behavior](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/tests/test_workflow.py#L187).
5. The [domain library](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/library.py#L154) indexes cues and links full configurations. The [normal sweep](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/schedule.py#L737) retains the earlier task prefix. The previous material goes to the editor as examples. The next solver starts from its own baseline. The editor must choose what to transfer and recheck assumptions. [Instruction to the editor](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/prompts.py#L320).

## What the local runs establish

In the [GitLab CI comparison](2026-12-12-harness2-gitlab-ci-pilot.md), each task consumed four solver sessions, three editing sessions and one reflection. The first seven are accounted for by the [recursion ledger](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/ledger.py#L26). The scheduler calls [reflection separately](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/schedule.py#L574). I grouped the saved CLI usage by session label. Totals include cached input and output tokens.

| Stage | Sessions | Tokens |
|---|---:|---:|
| Original solver | 5 | 59,913 |
| Trial and final solvers | 15 | 179,818 |
| General and domain editors | 10 | 157,883 |
| Composer | 5 | 86,815 |
| Reflection | 5 | 96,230 |
| Total | 40 | 580,659 |

Among the 15 extra solver sessions, 14 repeated the original task prompt and operating instructions byte for byte, consuming 167,813 tokens. Thirteen returned the same parsed configuration. One changed only flag order. The only modified prompt concerned smoke job timing and returned the same configuration. All five compositions retained the base rules and all five reflections explicitly returned `NO_ENTRY`. The library remained empty. A repeated request can measure variability, and its cost cannot be claimed as savings for an equivalent experiment.

The adapter supplied a short synthetic trajectory plus the answer, with shell access disabled. It included the symptom section, short policy excerpts and AGENTS.md as inputs. It exposed only a single editable instruction file. All five baseline answers passed. The experiment measured concrete configuration proposals with precise constraints. It gave little evidence about search, tool choice, ambiguous diagnosis or correcting an initially wrong answer.

The [composition prompt](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/prompts.py#L916) treats a recurring failure as strong evidence while calling a defect in one sample noise. At one sample these instructions conflict. Its [example count](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/prompts.py#L953) interpolates an impossible 2/1. All five saved composition prompts contain that example. The effect on decisions is unknown. The [earlier cron run](2026-12-12-harness2-historical-linux-pilot.md) did produce a changed rule at the same budget.

## Local fit and decisions

### 1. Surface the decision at the point of use

**Adapt the cue index.** The current [query](../../../general/scripts/agent_learning.py) applies scope, task and disposition filters, then uses the whole serialized record for topical matching. It searches past events but excludes the Markdown example preserved after the record. The existing [example preservation test](../../../general/scripts/tests/test_agent_learning.py) checks survival across writes. Retrieval is a separate question.

Read-only observations before this review was entered into the learning records:

- `agent_learning.py query --scope personal --system knowledge-base --limit 60 Harness2` reported two topical hits and 29 background globals. Only evaluation events contained the term in both records. The two rules cover permission to implement and verification of results. Both remain binding.
- `agent_learning.py query --scope personal --system agents --limit 40 'reopen a source'` reported zero topical hits. The relevant global rule was 14th, beyond the default page of eight. `kb_find.py -l personal 'reopen a source'` located the [decision example](2026-11-13-agents-agent-learning-record-scoped-startup-resumption-9c040213e95f80a242c6.md#decision-example) directly. The same issue arises for the [supplied capabilities example](2026-11-12-agents-agent-learning-record-simplest-sufficient-solution-4cedeecedfca84d648d0.md#decision-example).
- This establishes a difference in what each search considers. It does not show that an agent skipped the rule in a new session. The existing [retrieval procedure](../../../general/skills/agent-learning/references/operations.md#retrieval-and-verification) requires continuation when needed.

Smallest candidate change in the existing query: after current filters, retain exact key precedence. Match current summary, expectation, key, system and the visible text of the local Decision example section. Keep history-only matches discoverable with their reason and lower priority. Preserve every active global obligation. Show a direct example anchor when present. Avoid following links across layers or indexing a linked note as part of a global rule. Older records without examples retain their current fields. A future regression check should exercise the two searches above, exact keys, history-only search, pagination, missing examples, supersession, and wrong-task and wrong-repository exclusions. The existing 72-condition suite tests KB retrieval. Add rule-query cases to the rule tests if implemented.

### 2. Require evidence for each proposed change

**Adapt only for inferred changes or repeated errors.** The [existing learning skill](../../../general/skills/agent-learning/SKILL.md) already distinguishes capture, reading, application, recovery and subsequent verification. Its decision examples already include exceptions. During a review of a proposed change, use one line in the existing task log for the decision that would have changed, the observation, and the counterexample. Keep following explicit user instructions immediately. A task-level pass alone cannot demonstrate that a particular edit helped.

[Case C01](2026-11-14-agents-p01-decision-cases-metrics.md#c01-inspect-supplied-capabilities-before-adding-acquisition-machinery) records an agent that read the simplicity rule but missed tooling inherited from the base image. A useful cue is a proposed downloader when only a derived build image has been inspected. The action is to check the inherited image and supported checkout first. Missing tooling or a required pinned binary is the counterexample. The original delivery was corrected. Independent transfer remains a separate question. The rule already has this example, so improving its visibility takes precedence over adding another instruction.

A useful division for future reviews is the behavior in the task and the measured effect of an edit. The first can pass while the second remains unknown. Reserve a positive effect for an observable improvement tied to the changed step. Record unchanged behavior, regressions or mixed causes in the analysis when present. An empty library requires checking the reflection result before drawing conclusions. A failed reflection and a deliberate decision to skip a lesson can look identical in the index.

### 3. Preserve a difficult case before spending on variants

**Adapt the experiment procedure.** For a future comparison use an archived failure and an adjacent case where the proposed remedy would be wrong. Check that the original failure can still be reproduced before spending the full comparison budget. If the baseline already passes every discriminating check, record the ceiling and keep the case as a regression control. Freeze criteria and output interpretation first. A known case can test reproduction. Reserve a different unseen case for transfer. The [existing protocol](2026-11-06-knowledge-base-merged-agent-experiments.md#common-proposed-protocol) already covers controlled inputs and repeated trials.

The [Helm assessment](2026-12-12-harness2-historical-linux-pilot.md#method-review) illustrates why the evaluator needs examples of borderline answers before scoring. The [November decision](2026-11-18-agents-p15-adoption-decision.md) also found four tied pairs with more input tokens. These results favor a small preflight when quality improvement is the objective. For future audits compare the actual submitted configuration and record any scoring change separately from the original measurement.

### 4. Reuse existing protections

- **Keep the existing scope model.** Domain membership alone cannot distinguish an employer, a repository, a task-only direction and an explicit cancellation. Local scope checks and [decision metadata](../../../general/knowledge/README.md#search-results-and-scoped-decisions) already handle those dimensions.
- **Reuse input fingerprints where needed.** [Run markers](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/runmark.py#L65) track task text and files. [Resume tests](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/tests/test_task_input_identity.py#L159) check changes to both. The existing [KB benchmark](../../../general/scripts/kb_benchmark.py) already freezes case definitions and sources. For future replay scripts include the model, effective rules and criteria in a manifest. The earlier temporary adapter reused an existing answer by path alone. This is a risk on rerun with changed inputs. No stale result was established in the completed comparison.
- **Use validation feedback for a bounded correction.** The [editor retry](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/recursion.py#L219) preserves good parts of a rejected edit. Existing local lint and first-attempt records cover much of this. A failed tool call warrants its own status. A retry must respect the same approvals.
- **Skip automatic skill activation.** The [trigger helper](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/tree.py#L192) uses a name check and an added instruction. Presence of a name gives no evidence that the situation calls for the skill. The [explicit opt-in case](2026-10-19-agents-agent-learning-record-superpowers-explicit-request-only-bdb10daec674929b6537.md) demonstrates why this matters. Keep the existing scoped triggers and report-only lint.
- **Skip automatic knowledge publication and the full loop on every request.** The library accepts a structurally complete lesson, even when its applicability elsewhere remains uncertain. The local workflow already reserves approval for new inferred rules. For this workload the evidence favors selective review of actual errors.

## Status

Research complete. On December 12 the user approved both proposals. [Implementation and verification](2026-12-12-knowledge-base-decision-search-and-pilot-check.md) supersede the proposal status for decision example retrieval and the baseline difficulty check. Earlier decisions on the rejected instruction paragraph, lifecycle hooks and startup trials still apply.

## Task metrics: 2026-12-12-harness2-review

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-12-harness2-review",
  "created": "2026-12-12T01:54:06.675590+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Pinned upstream implementation, saved session analysis and scoped retrieval examples in review.",
  "updated": "2026-12-12T01:54:06.675638+03:00"
}
```
