---
system: agents
status: verified
checked: 2026-12-18
tags: []
---
# Agent metrics for December 17

## Task

Review the daily metrics snapshot for the completed local calendar day of December 17, 2026.

## Context

The pending snapshot was `~/ai-data/agent-metrics/snapshot-2026-12-18.json` with SHA-256 `2cf5041c98c1e133e6ed5ec2df0ac9fde0889c5ab9962f0a3b0990c80e013b20`. Its usage reference covers a rolling seven-day session cohort.

## Actions

Check closed records and rule evaluations separately. Compare the recurrence examples with the existing practice workflow and review instruction scope, usage coverage and fact observations.

## Findings

- Three of 120 recorded tasks changed during the interval and all three closed with a final pass. One first delivery passed and two were unknown. The company publication record documents the approved scope and a published diff matching the review. The [weekly report](2026-12-17-agents-practice-review-weekly-early-1.md#findings) and its [decision audit](2026-12-17-agents-practice-decisions-1217-1.md#findings) verify their completed outputs and leave both first results unknown.
- The one assessed correction count was zero. The other two counts were unknown. Unnecessary actions, critical events, tokens and active time were unassessed in all three records. The [preceding review](2026-12-17-agents-daily-metrics-review.md#findings) had seven final passes, two first passes, one first failure and four unknown first outcomes. Coverage and task mix prevent a reliable quality comparison.
- Three rule evaluations passed with the rules recorded as loaded. Two cover preserving unrelated changes and one covers reviewing repository artifact names. These are rule events counted separately from task results.
- Four distinct closed records triggered the `weekly-practice-review` recurrence. The [second December 16 review](2026-12-16-agents-practice-review-weekly-early-2.md#context) documents a scan-only first delivery that missed the requested full review. The [December 17 review](2026-12-17-agents-practice-review-weekly-early-1.md#findings) contains both screening and studies. The snapshot supplies no evidence of another occurrence of that omission.
- Two distinct closed records triggered `weekly-practice-decisions`. Both the [December 16 batch](2026-12-16-agents-weekly-decisions-1216-2.md#findings) and the [December 17 batch](2026-12-17-agents-practice-decisions-1217-1.md#findings) used the existing monitor to record decisions separately by report ID and link their evidence. Interpretation of recommendations and user decisions still requires judgment.
- No new or missing instruction findings were reported. The global instructions occupy 5,479 of 5,632 allowed bytes, leaving 153 bytes. The two existing heading scope signals still call for reading their subsections when work involves generated data or knowledge-base writes. The December 15 weekly KB usage source was incomplete. Five local fact observations reported no exceptions.
- The rolling seven-day reference covered 74 Codex sessions, 1,513.7 million input tokens including 1,503.4 million cache reads, and 2.1 million output tokens. The preceding 64-session cohort overlaps this one.

## Changes

Saved the daily findings and their supporting references.

Continue using the [existing weekly review and decision workflow](../../../general/skills/agent-learning/references/practice-reviews.md#weekly-recommendations-and-user-decisions). The prior scan-only omission is covered by the existing [skill verification guidance](../../../general/skills/agent-learning/SKILL.md#verification-and-review). A request limited to collection still uses the scan-only path. The current review supports no new automation, instruction change or backlog item.

## Limits

The snapshot covers changed records in one interval. Final verification cannot recover an unobserved first delivery. Unknown action counts and incomplete weekly KB access coverage prevent a claim that there was no avoidable work. Rolling cohort usage cannot be assigned to this day or to individual tasks.
