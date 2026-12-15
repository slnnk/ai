---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, knowledge-base]
---
# Shorter global instructions and focused repository lookups

## Task

The user selected item 5 after a read-only backlog assessment. This approved
the [instruction proposal](2026-12-15-agents-daily-instruction-review.md#findings)
only. Other [backlog items](../../../TODO.md#knowledge-base) remain open.

## Context

The registry heading contained the workflow and both approval stages. A reader
requesting registry guidance alone received all 120 lines. The shared entry
point occupied 5,625 bytes, above the daily review's 90% warning threshold.

## Actions

Saved the working copies before editing to include earlier local changes.
Compared both versions through `kb_find.navigate_note` and ran
`agent_review.collect` without modifying daily review state. Checked the edit
and publication instructions separately from the registry lookup.

## Findings

The new lookup returns the same first seven lines. All 38 anchors still resolve.
The bodies of Affected flow, Review evidence, Simplicity, Checkout and Git
changes, Supervised Git/MR training and External changes match the originals.
Both confirmations remain explicit in the entry point. The exemption for KB
work applies only to the first gate. The size fell to 4,978 bytes. The daily
review no longer flags the size or registry scope. Forced instruction lint
reported zero findings across 11 files.

## Changes

Shortened [AGENTS.md](../../../AGENTS.md). Promoted
[Repository workflow details](../../../general/knowledge/README.md#repository-workflow-details)
and four child headings by one level. The existing layout now supports focused
reads without a separate rules directory.

## Status and risks

Implemented on December 15. The checks measure returned text and rule coverage.
Actual token savings and future agent compliance remain unmeasured.

## Portable lesson

none

## Task metrics: agents-instruction-scope-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-instruction-scope-20261215",
  "created": "2026-12-15T05:10:27.895704+03:00",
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
  "evidence": "All 289 tests passed. Registry 120 to 7 lines, 38 anchors preserved, unchanged approval text in README. Forced lint clean on 11 files.",
  "updated": "2026-12-15T05:13:10.451763+03:00"
}
```
