---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [review, agent-rules, calendar]
---
# Independent monthly knowledge and quarterly rules reviews

## Task

Implement the agreed independent monthly knowledge review and quarterly agent
rules review for the shared knowledge base. Preserve factual staleness
verification and the existing user approval gates.

## Context

The December 7 staleness review reconciled 42 candidate dispositions.
The former reminder depended on a positive staleness count and on the month of
the last Git sync. Rule necessity, duplication and process cost warrant review
even without age-based candidates.

## Actions

- Extended the shared daily Git phase used by the Codex prompt hook and the
  shell fallback. The calendar phase records one offer per period in the TODO
  and preserves prior closed monthly entries. On a new quarter starting in
  January 2027, it includes the quarterly review in the same offer.
- Added the [knowledge-review skill](../../../general/skills/knowledge-review/SKILL.md)
  and [protocol](../../../general/skills/knowledge-review/references/protocol.md).
  They cover the isolated packet, preserved blind output, internal reply,
  red and blue proposals, blinded assessment and post-upgrade rechecks.

## Findings

The isolated route can use a direct stateless Responses API request with only
explicitly selected data. The local helper sends nothing and rejects mismatched
response receipts. A live review requires authorization for the selected
endpoint, account and packet. The offline pilot uses synthetic inputs.

The focused local suite passed 68 tests, with no skips. It covered the shared
calendar, zero and unavailable counts, legacy rows, duplicate prompts, daily
sync and dry-run behavior, and the isolated packet and report receipt. Forced
agent instruction lint covered 12 files with zero errors and zero warnings.

## Changes

Updated the shared sync caller, Codex notice forwarding, setup guide, and
local schedule, packet and client-flow tests.

## Open items

The first scheduled quarterly review is for 2027-Q1. The calendar will create
the period's TODO on active sync. No live audit or external packet disclosure
was part of this implementation.

## Portable lesson

Keep independence in the input and execution boundary. Save the original
response before internal interpretation, and test the behavior of proposed
rules on controlled local examples.
