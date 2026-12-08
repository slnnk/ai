---
system: agents
status: verified
checked: 2026-12-01
tags: [agent-learning, agnix, ai-sync]
---
# Agents: Improve-style review of startup lint

## Task

Assess the Improve approach on the shared agent workflow. The user clarified that their manually invoked RP skill was outside the intended focus.

## Context

Normal startup calls [ai-sync](../../../general/knowledge/README.md#daily-sync), which attempts instruction lint before the same-day Git skip. A failed lint leaves a retry pending while sync continues.

## Actions

Looked for the exact access failure in local Codex tool results from November 25, November 26 and December 1, matched the results to calls invoking ai-sync, and counted affected top-level sessions once per day. Inspected the lint helper and ran `python3 ~/ai/general/scripts/agent_lint.py --force` locally.

## Findings

The sample contained the warning in six sessions on November 26 and three on December 1. The warning establishes that the affected invocations did not complete lint. It combines state access and input failures into one message without a stage or error code. This makes the historical outputs insufficient to identify the failing operation, even across repeated occurrences. The forced check on December 1 completed with nine files and zero errors, warnings or informational findings. The underlying intermittent cause remains unknown.

Evidence pointers: Codex session `01a2189f-21e0-7b81-a430-5771c126c72f` at line 89 and `01a23244-8996-7852-8511-7236bc44e3c0` at line 92. [Lint helper](../../../general/scripts/agent_lint.py) · [Sync caller](../../../general/scripts/ai-sync.sh)

## Changes

The review recorded the findings and updated the earlier RP assessment with the scope clarification.

## Status and risks

The review did not establish a time cost or a cause for the original failure.

## Implementation and verification

The user approved implementation on December 1. [The lint helper](../../../general/scripts/agent_lint.py) now reports the failed stage, exception class and symbolic OS error code when available. It omits raw error messages and paths. The existing failure status still leaves lint pending and allows startup sync to continue.

The 28 lint tests passed, including simulated input read and reread failures, report and checkpoint write failures, and a lock access failure through same-day sync. The forced check on the real configuration covered nine files with zero findings. The subsequent ordinary sync emitted no warning. The agent will use the new diagnostic when the warning next occurs. [Conditional follow-up](../../../TODO.md#knowledge-base)

A later December 1 startup reported `agent-lint: NOT CHECKED: input discovery failed (FileNotFoundError/ENOENT); retry pending`. This identifies the discovery stage and error class. An immediate forced check and a repeat of normal sync with temporary targeted tracing both succeeded. The failing path remains unknown, so the conditional follow-up stays open.

## Discovery fix after recurring ENOENT

A later ordinary sync reproduced the same error. A subsequent successful syscall trace showed that Python 3.8's recursive glob opened the Git metadata tree before the helper filtered the results. It opened `.git` or its descendants 1,638 times in that invocation. In a temporary fixture, removing an ignored directory under `.git/objects` just before the old helper opened it produced the same `FileNotFoundError/ENOENT` during discovery. This confirmed the failure mechanism. The earlier failed calls did not retain the exact path.

The helper now prunes excluded directories before descending and collects KB instruction entry points in one walk. If discovery raises `FileNotFoundError`, it starts over once. A persistent failure remains visible and preserves the previous successful snapshot. The production sync caller and its report-only behavior are unchanged.

The new tests cover pruning, disappearance during a walk and repeated failure without checkpoint replacement. All 163 script tests passed. A post-change syscall trace of normal sync showed zero Git metadata directories opened by the lint process. It checked the same 10 files with zero errors and the existing AS-021 warning in Humanizer. On December 7 the user closed the conditional follow-up after the discovery fix and regression checks.

## Portable lesson

none
