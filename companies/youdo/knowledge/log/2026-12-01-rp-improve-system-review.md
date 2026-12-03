---
system: rp
status: verified
checked: 2026-12-01
tags: [rp, agent-learning, reporting]
---
# RP: Improve-style review of report preparation

## Task

Run one manual Improve-style review of report preparation. Look for an uncaptured repeated pattern with a concrete cost and compare it with the current RP instructions.

## Context

The sample contains three distinct locally available RP runs. The October 8, October 23 and November 26 reports cover sprints 196, 198 and 203. Helper sessions were excluded from the run count.

## Actions

Matched local report artifacts to RP invocations in Codex history. Read relevant questions, answers and final report sections, then checked the clarification instructions in [RP](../../skills/rp/SKILL.md#daily-report) and searched the learning records for an existing rule.

## Findings

October 23 and November 26 both grouped independent outcomes into one answer field. October 23 received an itemized answer, so the cost of grouping is unproven for that run. On November 26, a single `Нет` answered a four-topic question that mixed open-ended and yes-or-no prompts. The report still carried all four topics forward as unconfirmed. This shows a repeated prompt shape with one observed case of an answer the agent could not map to individual topics. The time cost was not measured. The October 8 run supplied no second observed instance of the same consequence.

The current RP instructions call for targeted questions and carrying unresolved items forward. They do not specify how to group questions within one prompt. A proposed clarification is to send one batch with separately labeled items for independent outcomes, so each short answer has a clear subject. If an answer still cannot be mapped, keep the relevant items unconfirmed. The change needs a subsequent eligible run to check whether it helps.

Local evidence pointers are Codex session `01a11a33-fdf2-7ca0-80e0-46eda1811347` for October 8, `01a167d7-f049-7382-8eef-42c7e1e7b9a1` at line 276 for the October 23 answer, and `01a2189d-cd7d-71f1-84fb-01f09667ec78` at lines 139–145 for the November 26 answers. The [November 26 report](/home/slnnk/ai-data/rp/daily/2026-11-26.md) preserves the unconfirmed outcomes.

## Changes

Recorded the findings in this note. RP instructions, reports and backlog entries were outside the scope of the review.

## Status and risks

Review complete. The proposed wording is for discussion. The sample supports one concrete proposal and does not establish a recurring time cost or justify a routine.

The user clarified that RP is a personal, explicitly invoked workflow. The RP proposal is outside the scope of the general Improve-style review. The [startup lint review](../../../../personal/knowledge/log/2026-12-01-agents-improve-system-startup-lint.md) continues that discussion.

## Portable lesson

none
