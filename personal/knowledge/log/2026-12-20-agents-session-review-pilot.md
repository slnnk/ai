---
system: agents
status: verified
checked: 2026-12-20
tags: [codex, automation, review]
---
# Four-week Codex session review pilot

## Task

The user approved a four-week retrospective trial to find opportunities missed
by in-session learning. Assess useful changes, repeat failures and review costs.
The approval covers a fresh reviewer for each weekly sample. Rule changes and
an extension require separate decisions.

## Context

The [delegation retrospective](2026-12-20-agents-codex-weekly-delegation.md#portable-lesson)
showed how a working solution can hide a missed alternative. Daily task metrics
alone cannot reconstruct that choice.

## Actions

The main prompt handler checks a local schedule. Review weeks start on
2026-12-21, 2026-12-28, 2027-01-04 and 2027-01-11. The respective first
eligible dates are 2026-12-28, 2027-01-04, 2027-01-11 and 2027-01-18 in Moscow.
Delayed weeks remain pending in order. Follow the
[review procedure](../../../general/skills/agent-learning/references/session-pilot.md).
The [selector](../../../general/scripts/session_pilot.py) scans only at review
time. Its status command reads this note for reviewed weeks.

## Findings

A read-only selection check over available December 14–20 logs found 48
eligible sessions, excluded 44 child logs and selected three candidates and
one control at the soft cap. No pilot review was consumed. The isolated
hook and selector suite passed 24 cases without skips, including calendar
edges, duplicate suppression, delayed reviews, sampling, token counts and
the four-report stop. No live reviewer has run for this pilot.

## Changes

Added the local selector, prompt reminder, agent-learning procedure and
offline tests. No new registered hook, daemon or transcript copy.

## Status and risks

Configured on 2026-12-20. The [central backlog](../../../TODO.md#knowledge-base)
tracks evaluation. The helper uses a one-hour local claim at
`~/ai-data/agent-metrics/session-pilot.lock` containing only a week number.
Completion is recorded here. Keyword selection may miss cases. A completed
answer does not establish successful work. Reviewer tokens exclude main-agent
overhead and observed allowance changes may include other tasks.

## Weekly reports

## Task metrics: session-review-pilot-20261220

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "session-review-pilot-20261220",
  "created": "2026-12-20T02:14:40.042775+03:00",
  "first_result": "unknown",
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
  "evidence": "Pilot configured. Verified 24 offline cases and selector dry run. Weekly outcomes remain unobserved.",
  "updated": "2026-12-20T02:14:40.042831+03:00"
}
```

## Week 1, December 21–27, 2026

Solo. The independent reviewer sampled six flagged sessions and two controls out of 20 eligible sessions. Seven subagents were excluded. No unreadable files or invalid events. Cases 2 and 4 lacked usable context after filtering. Evidence is limited to one short episode per case.

Case 1 localized latency while preserving uncertainty. Case 5 reflected a changed requirement. Case 6 distinguished historical projections from measured effects. Controls 7 and 8 supplied usable wording and separated configuration from actual usage. Case 3 suggests one possible overstatement about cold caches and rate limits (medium confidence). A cold cache establishes repeated downloads, while quota exhaustion depends on volume and limits. Existing material assumption guidance covers the distinction. No confirmed new rule gap or repeat failure. No change proposed.

Reviewer usage was 92,042 tokens including 90,534 input (69,265 cached) and 1,508 output. Both readings returned the same 100% sample from December 29 at 14:11:26 MSK, resetting January 5 at 14:11:26 MSK. Attributable allowance cost is unknown.
<!-- session-pilot:1:reviewed -->
