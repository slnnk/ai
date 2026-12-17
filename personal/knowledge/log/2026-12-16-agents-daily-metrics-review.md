---
system: agents
status: verified
checked: 2026-12-16
tags: []
---
# Agent metrics for December 15

## Findings

The review covers the completed local calendar day 2026-12-15. Snapshot SHA-256 `16972ad92c337d1ad25e03037589761eb04d1a4d3e7b5f2faa0f2de0b4d3296d`.

- Of 109 recorded tasks, 27 changed and 26 closed. The closed tasks had 23 first passes, one first failure, and two unknown first outcomes. All 26 had a final pass. The first failure came from a partial reminder input missing a field. The recovery passed 253 tests. [Daily instruction review](2026-12-15-agents-daily-instruction-review.md)
- The 47 rule evaluation events had 42 passes and five failures. The failures were two plan closure examples, including a synthetic example, and one example each for excessive detail, a stray word in a status reply, and reviewer independence. These are event counts with existing correction owners. They do not add to the task count.
- Coverage was zero out of 26 for each of the five counters: corrections, unnecessary actions, critical events, tokens, and active seconds. The empty unnecessary-actions example list cannot establish absence. The snapshot reported no missing instruction sources. Weekly usage review coverage was incomplete. Five fact checks found no exceptions.
- Two recurrence pairs use [the Codex baseline note](2026-12-15-knowledge-base-codex-request-baseline.md). The historical and controlled request comparisons already have a helper. The coverage and plan-closure intervention examples support distinct decisions. Neither pair shows a gap requiring new automation.
- Global instructions occupy 5,479 of 5,632 allowed bytes, leaving 153 bytes. Monitor the remaining margin. Focused reading covered 22 of 48 lines for Layers and 12 of 47 lines for Frontmatter. The child sections still apply to generated files or knowledge-base edits. No new rule is justified by these readings.
- The rolling seven-day usage reference covered 63 Codex sessions, 1,114.6 million input tokens including 1,105.8 million cached, and 1.9 million output tokens. The aggregate does not attribute costs to tasks and no comparable trend was established.

## Actions

Reuse the existing learning records for the five rule events and the existing helper for request comparisons. No new proposal, instruction edit, or automation is warranted from this review.

## Limits

Task snapshots count changed records within the interval. Rule evaluations include synthetic evidence. The usage window is a rolling session cohort and does not isolate this calendar day or individual tasks. Missing counter coverage and incomplete weekly review limit comparisons.
