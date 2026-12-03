---
system: knowledge-base
status: verified
checked: 2026-12-01
tags: [agents, skills, research]
---
# Matt Pocock skills assessment for local agent practices

## Task

Assess [Matt Pocock's skill collection](https://github.com/mattpocock/skills/tree/main/skills)
for helping agents apply existing DevOps knowledge and user corrections on their first attempt.

## Context

The local baseline is [task-scoped context loading](../../../general/knowledge/README.md#task-context-selection),
[verifiable results](../../../general/knowledge/README.md#verifiable-results),
and [correction learning](../../../general/knowledge/agents/correction-learning.md).
The prior [grilling assessment](2026-11-19-agents-memory-and-design-review-tools.md#matt-pocock-upstream-follow-up-2026-12-01)
and [teach assessment](2026-12-01-knowledge-base-skills-leaderboard-assessment.md#follow-up-on-matt-pococks-teach)
already address those two skills at the relevant scope.

## Actions

Read the repository README and screened the skill catalog at
[fe3b143](https://github.com/mattpocock/skills/commit/fe3b143d813e0d9f0b22531e4e4c5f239745d643).
Inspected the relevant skill instructions, linked formats, invocation metadata and
upstream reports of wrapper failures. Compared them with the current KB rules,
local verification records and the affected backlog.

## Findings

| Practice | Disposition and local evidence |
| --- | --- |
| [retro](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/retro/SKILL.md) | Adapt one check during an existing recurrence review. For a mechanically detectable mistake, identify the existing checker and obtain evidence from the ordinary entry point where the error escaped. Check invocation and delivery before proposing a rule, hook or replacement. The startup-lint incident established that a forced check could pass while normal startup intermittently left verification pending. The [KB feedback test](2026-11-25-knowledge-base-jcode-navigation-feedback.md#codex-activation) is a positive example: a real Codex `apply_patch` delivered the finding. This fits [agent-learning's repeat-error step](../../../general/skills/agent-learning/SKILL.md#if-the-error-repeats) without another retrospective or a new standing rule. |
| [writing-for-agents](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents/SKILL.md#context-pointers) | If the evidence shows a missed trigger, adjust the existing short pointer to name the situation that requires the canonical source. Keep case-specific details at that source. This fits an approved skill-description or AGENTS pointer edit. The baseline already uses scoped loading and observable completion. For example, the `android-dig` infrastructure/assertion/mixed-case examples are [already proposed](2026-12-01-knowledge-base-skills-leaderboard-assessment.md#candidate-changes-with-local-owners) for an approved trigger change. No current miss justifies an edit or a duplicate trial. |
| [domain-modeling](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/domain-modeling/SKILL.md) and `grill-with-docs` | Keep a term distinction or a decision rationale in the relevant map or existing decision record when it changes an operational choice. A general glossary and separate ADR hierarchy have no demonstrated local need. Keep superseded decisions searchable with their later status and scope, as required by the KB, instead of relying on Git history after deleting the previous ADR. Exhaustive questioning and default delegation add work. |
| [handoff](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/handoff/SKILL.md) and [wayfinder](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/wayfinder/SKILL.md) | Skip. Existing long-task records carry goal, approvals, decisions, checks and next action, with central TODO for remaining work. A separate temporary handoff loses durable context and a decision-ticket tree adds tracker upkeep. Neither resolves an observed gap. Keep the prior decision to decline a standalone startup/resumption evaluation. |
| [code-review](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/code-review/SKILL.md) | Skip the two mandatory reviewers. An ordinary reviewer can check the diff against the task and project rules under local review evidence requirements. Upstream explicitly starts two fresh agents, adding context and cost. The local independent-review triggers have a narrower scope. |
| [setup and tracker workflow](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/setup-matt-pocock-skills/SKILL.md) | Skip collection-wide setup. Repository scaffolding, tracker writes, triage labels and alternate implementation workflows add maintenance and do not address correction transfer. Treat the remaining specialist skills as task-specific tools outside this assessment's objective. |

[Codex metadata](https://learn.chatgpt.com/docs/build-skills#optional-metadata)
supports explicit-only invocation through `agents/openai.yaml`. The upstream
[invocation guide](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/.agents/invocation.md)
also directs wrappers to call a Skill tool. The [grilling guide](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/docs/productivity/grilling.md#common-questions)
reports that nested loading can fail. The two transferable techniques above use the
existing Markdown reads and process, with no wrapper dependency. No live invocation
or performance comparison was performed.

## Changes

Recorded the assessment in this note. Active instructions, runtime settings and
backlog decisions were outside implementation scope. No upstream code was executed.

## Status and risks

Research complete. No new experiment qualifies for the backlog. The [existing lint
follow-up](../../../TODO.md#knowledge-base) owns the next applicable recurrence,
if any. A future trigger edit should use the existing matched positive and negative
examples and require correct first-attempt routing without extra user correction.

## Adoption

The user approved implementing both techniques on December 1. The
[repeat-error procedure](../../../general/skills/agent-learning/SKILL.md#if-the-error-repeats)
now asks the agent to check invocation, detection and delivery in the ordinary
workflow before proposing a mechanical check. For a missed rule traced to its
routing instruction, it asks the agent to clarify the existing pointer and
identify a matching case and a similar case that should route differently.

The Android autotest examples remain candidates for a future trigger edit
supported by an observed routing failure. The [startup lint follow-up](../../../TODO.md#knowledge-base)
already covers a recurrence of that diagnostic. No additional tracker item or
live behavior trial was needed for this change.

## Portable lesson

none

## Task metrics: 2026-12-01-matt-pocock-skills-assessment

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-01-matt-pocock-skills-assessment",
  "created": "2026-12-01T23:26:27.032024+03:00",
  "first_result": "unknown",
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
  "evidence": "Pinned source comparison and approved adoption in the repeat-error procedure. Skill validation and forced instruction lint passed. Live activation not measured.",
  "updated": "2026-12-01T23:29:37.880608+03:00"
}
```
