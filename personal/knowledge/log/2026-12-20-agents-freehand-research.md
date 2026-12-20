---
system: agents
status: verified
checked: 2026-12-20
tags: [agent-harness, context-management]
---
# FreeHand research and local fit

## Task

Review the [FreeHand repository](https://github.com/microsoft/FreeHand), verify its distinctive behaviors and assess whether they address a local need.

## Context

Read source at commit [deb5893](https://github.com/microsoft/FreeHand/tree/deb58939a78916349ffe50c50deeae555c7e770f) and the [authors' paper v1](https://arxiv.org/html/2612.02442v1). The benchmark runtime and the current interactive application have different features.

## Findings

- The native runtime tells the model about Bash, the editable transcript and a resource footer in a short [base prompt](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/prompt.md). The [runner](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L1586-L1669) runs the command in the workdir under the launching account, records full output and returns a bounded excerpt plus exit code. The optional timeout defaults to 120 seconds. Interactive sessions also require a short command description. A final reply without a tool finishes the turn. The [footer](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L1759-L1768) reports context and cumulative input, cached input, output, estimated cost when known and elapsed time. The [cost guard](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L1467-L1477) checks before the next request, so a call can cross the limit.
- The model edits the provider-format `transcript.json` through Bash. The user can open it with `/context`. The [runtime adopts the edited prefix and appends the fresh call and tool output](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L1022-L1072). A scripted [fake-provider test](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/tests/test_runtime.py#L210-L269) keeps the first work stage, replaces verbose second-stage history with a short file verification checkpoint and confirms the tool pairs and full local output survive. It proves runtime behavior under the scripted edit. The paper also records image insertion and stale image removal via the same file. Malformed edits leave existing history in place and provider validation failures can restore the last accepted transcript.
- Current code retains [automatic fallback compaction](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L1483-L1583). With proactive compaction disabled, the preflight ignores the optional fixed threshold and needs a known model window. It triggers above that window minus a configured reserve of 16,384 tokens by default. A provider overflow can force one summary and retry even without a known window. The separate tool-free summary call uses the current model, keeps a recent suffix with safe tool boundaries and writes the original to `<session>/log/outputs/compaction-*.json`. A concurrent edit wins and unsuccessful summaries leave the original in place. The archive is plain JSON within the normally private FreeHand home. The [writer](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/runtime/agent.py#L350-L355) sets no archive-specific file mode. The [tests](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/tests/test_compaction.py#L492-L527) use scripted responses to verify the preflight and overflow paths.
- Terminal, web and desktop share local sessions. The workbench exposes explicit Git actions and a [rewind preview](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/docs/workbench.md#L70-L88). Starting and ending snapshots support reversing a turn's file changes while preserving edits on other lines. Same-line conflicts require confirmation and overlapping sessions can make attribution impossible. File tracking excludes ignored paths and files over 1 MB. Rewind covers local workspace snapshots only. Trusted project instructions and discoverable skill paths are put in the [first message](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/src/freehand/session.py#L1037-L1092). The Bash process retains the user's permissions. Project trust controls instruction loading and a user-defined `pre_bash` hook can block commands. Built-in per-command approval and sandboxing are absent. [Security model](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/docs/security.md#L1-L45).
- Headless mode and Harbor support benchmark or CI harnesses. The [ACP adapter](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/docs/acp.md#L81-L141) supports editor sessions with local command execution and no ACP permission callback. Configured MCP services are discovered and invoked through the Bash CLI without adding model tool schemas. Client-supplied MCP connection details remain session-local and server results can persist in history. The [Copilot bridge](https://github.com/microsoft/FreeHand/blob/deb58939a78916349ffe50c50deeae555c7e770f/docs/copilot.md#L72-L104) sends the edited history through a temporary SDK session on each call and accepts no managed-policy connection. Copilot can still summarize the imported history internally.
- The upstream [main results](https://arxiv.org/html/2612.02442v1#S4.SS2) report 63.2% and $3.23 per task for FreeHand versus 58.4% and $6.70 for official clients averaged across ten Astra and Opus settings. In the [controlled ablation](https://arxiv.org/html/2612.02442v1#A5.T6), GPT-6 Astra used the same FreeHand runner. Replacing editable context and its footer with a 90% summary threshold plus image viewing changed scores from 57.1% to 56.8% on Terminal-Bench 4 (63 tasks, five rounds) and from 67.5% to 67.7% on Agents' Last Exam (105 tasks, three rounds). Mean listed cost per task went from $3.12 to $3.35 and from $1.92 to $2.28. The separate Codex prompt and tool arm changed both together. The results cannot assign the observed differences to either component independently. On the [lower-tier comparison](https://arxiv.org/html/2612.02442v1#A5.T7), Codex with GPT-6 Sol scored 34.9% versus FreeHand's 29.2%, with respective mean costs of $2.42 and $0.97 per task.

## Actions

Use the existing [task context selection](../../../general/knowledge/README.md#task-context-selection) and [task resumption](../../../general/knowledge/README.md#task-resumption) procedures. Keep the active task record concise at phase boundaries, retaining permissions, evidence pointers, unresolved items and the next step. This offers an existing place for the transferable practice without replacing the client's context. The prior [scoped startup decision](2026-11-14-knowledge-base-scoped-startup-resumption.md#evaluation-decision) closed its optional evaluation. The [December 19 context-livelock deferral](2026-12-19-agents-practice-review-weekly-early-1.md#recommendations) retains its trigger of repeated reads and compaction without a completed subgoal. The paper establishes no new local need to reopen either decision. Keep Codex approval boundaries for production and publication.

The operation tag also appears in the [December 15 harness catalog review](2026-12-15-agents-best-of-agent-harnesses.md#actions). Both used source inspection and local comparison, while scheduled catalog intake needed candidate accounting beyond this standalone URL request. The existing research skill already covers the shared procedure. No repeated deterministic step here warrants a new helper.

## Changes

Saved this research note and recorded the local review. Sources were read without executing upstream code. No new pilot or backlog entry.

## Status and risks

The inspected tests use fixtures and scripted providers. The reviewed benchmarks are upstream experiments in isolated environments. This research did not measure local quality, cost or how a local Codex client resumes from FreeHand transcript edits. Local task guidance and deferred work retain their current scope.

## Task metrics: agents-freehand-research-2026-12-20

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-freehand-research-2026-12-20",
  "created": "2026-12-20T01:02:10.997957+03:00",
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
  "evidence": "Reviewed pinned FreeHand implementation and tests, controlled comparisons and local decisions. Findings and limitations in the linked research note.",
  "operations": {
    "research-agent-practices": "2026-12-20T01:02:10.998020+03:00"
  },
  "updated": "2026-12-20T01:02:10.998029+03:00"
}
```
