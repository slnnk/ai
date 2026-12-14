---
system: agents
status: verified
checked: 2026-12-12
tags: [agents, codex, skills, retrieval]
---
# DeepSeek Harness practices for Codex and local knowledge

## Task

Assess DeepSeek Harness for first-attempt use of local instructions, examples and prior decisions. Research only.

## Context

Codex CLI 0.177.1 uses the shared AGENTS.md symlink. The user [retained Codex](2026-11-19-agents-local-decision-examples.md#p31-closure). The earlier [paragraph comparison](2026-11-18-agents-p15-adoption-decision.md#findings) scored 4/4 in both arms. The variant used 70,049 additional input tokens. This measures a local change, not DSH. The [hook comparison](2026-11-18-agents-p15-adoption-decision.md#p21-closure) was closed without a trial.

## Actions

Read the [preview README](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/README.md#developer-preview), repository instructions, skills, implementation and selected test cases at `741a7ae1a55f760398cf93ae3fd9dbd97cb07e90` (December 11). Checked Codex documentation and local configuration. Searched personal and general notes using `kb_find.py`. No prior DeepSeek-specific assessment surfaced. Checked scoped rules using `agent_learning.py query` and followed the example links.

## Findings

- **Use the reason for rejecting an alternative in existing findings.** The [Agent Notes convention](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/.agents/notes/README.md#alternatives-considered--mandatory) asks for actual alternatives and why they lost. Its [check](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/scripts/verify-agent-note-format.ts#L75-L84) checks the heading or a legacy exception. A heading alone says nothing about the evidence. The P1.5 numbers above explain why the extra paragraph lost. The [P3.1 decision](2026-11-19-agents-local-decision-examples.md#p31-closure) also gives the condition for reconsideration. Preserve those reasons where a decision is already recorded. A new template, archive or mandatory field would duplicate that work.
- **Keep the existing example lookup.** The [tool design guidance](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/preset/agent-preset/skills/dsh-doc/references/tool-design.md#L1-L6) keeps constraints visible and points to detail. Both `inspect supplied capabilities` and `reopen a source` returned the matching example first here, consistent with the [local search change](2026-12-12-knowledge-base-decision-search-and-pilot-check.md#findings). In [C01](2026-11-14-agents-p01-decision-cases-metrics.md#c01-inspect-supplied-capabilities-before-adding-acquisition-machinery) the agent had read the rule but skipped inspecting inherited tools. A higher search rank does not establish that the agent will inspect the image next time.
- **Skip the repeat reminder.** [The detector](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/guard/repeat-tool-reminder/src/index.ts#L205-L235) counts consecutive tracked calls with the same tool and normalized arguments. [Tests](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/guard/repeat-tool-reminder/tests/repeat-tool-reminder.spec.ts#L68-L89) expect the first default reminder on call three. A second read or a different command for the same text can escape it. Keep the existing [source reuse check](2026-11-13-agents-agent-learning-record-scoped-startup-resumption-9c040213e95f80a242c6.md#decision-example) open for its specified natural follow-up. This standalone assessment is not that event.
- **Keep explicit skill selection.** DSH [checks model eligibility](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/skill/tool-skill/src/index.ts#L171-L226) and [tests explicit user invocation](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/skill/tool-skill/tests/tool-skill.spec.ts#L1334-L1424). The [November 26 incident](2026-10-19-agents-agent-learning-record-superpowers-explicit-request-only-bdb10daec674929b6537.md) involved a loaded rule that the agent failed to follow. [Codex](https://developers.openai.com/codex/skills/#optional-metadata) supports `policy.allow_implicit_invocation: false` in a skill's `agents/openai.yaml`. The local Superpowers plugin is disabled entirely. A per-skill setting does not enable that plugin. No rationale to edit vendor files or activate it.
- **Skip the runtime integration.** DSH discovers nested guidance on [successful file results](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/context/agent-instructions/src/index.ts#L508-L540) for [read, write and edit](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/context/agent-instructions/src/index.ts#L168-L186). This misses ordinary shell navigation and can follow the first write. [Codex startup](https://developers.openai.com/codex/guides/agents-md/#how-codex-discovers-guidance) uses the working directory. Retain the local pre-action checks. The DSH [experimental bridge](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/experimental/hooks-codex/src/index.ts#L90-L107) loads JSON. Our `PostToolUse` hook is inline TOML with an `apply_patch` matcher. Porting it would require separate configuration and validating the event payload against [kb_post_edit.py](../../../general/scripts/kb_post_edit.py).

## How Harness creates plugins

The follow-up asked whether DSH can author plugins itself. In Web and Desktop the [page planning skill](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/creation-recommendations/skills/personalized-pages.md#when-to-propose) may suggest a new interface for a continuing need. It checks official plugins first. For example, weekly bug counts that the user wants to maintain can become a chart with manual entry. A one-off table alone does not qualify.

The [card handler](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/creation-recommendations/src/index.ts#L245-L325) starts a Creator after the user chooses Create. It passes a short brief, placement and optional data. The child writes a bundle in the workspace. The host checks package structure, copies it into the profile, rechecks and installs it. [Undo retains files and Restore reuses them](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/creation-recommendations/README.md#outcomes-and-recovery). The [integration test](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/creation-recommendations/tests/loader-composition.spec.ts#L61-L137) scripts generation and exercises installation, hot reload and removal. It cannot establish model output quality.

A [direct request](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/preset/agent-preset/skills/dsh-doc/references/plugin-development.md) can also produce a Host or UI bundle. The [tool contract](https://deepseek-harness.github.io/deepseek-harness/en/reference/tool-catalog#plugin_manager) requires call approval or full access. A profile installation persists across sessions. [Structural checks](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/creation-recommendations/src/generated-bundle.ts) do not guarantee safe execution. This follow-up reused the startup rules and prior revision, then inspected the newly relevant plugin sources. No generation or installation was requested or performed.

## First review coverage

The initial assessment missed a relevant practice. The [repository map](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/AGENTS.md#L54) identified runtime self-modification, but the first source selection covered context, guards, skills, compaction and experimental packages. It omitted `packages/extensions` and the profile plugin manager. Local fit was used too early to select mechanisms. The conclusion about changing runtimes was narrower than the question of what could transfer to Codex.

The user supplied the missing lead. The follow-up traced the offer, explicit acceptance, Creator and host installation. The [local adaptation](2026-12-12-knowledge-base-recurring-operations.md) applies that pattern to repeat work. DSH's page workflow itself does not mine agent failures. The original first-pass rating overstated coverage. The corrected rating distinguishes the miss from recovery. No change to research instructions was requested.

## Changes

The initial assessment changed only research evidence. The user subsequently approved the procedure update below. No installation, upstream execution, pilot or settings changes.

## Research procedure update

On December 12 the user approved changing the [research skill](../../../general/skills/research-agent-practices/SKILL.md) and its [shared prompt](../../../general/prompts/research-agent-practices.md). A broad assessment now maps the source before applying local criteria, verifies distinctive mechanisms and then considers local adoption. The final coverage check compares that map with the conclusions and flags material gaps. Narrow questions follow only relevant dependencies.

Checked the Codex symlink, both skill references, ordering and read-only boundary. Two documentary checks used the source excerpts already pinned above.

- A URL-only review follows the architecture entry at line 54 to the [extension packages](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/extensions/README.md#packages). The old shortlist omitted page creation. The card handler requires a user action before spawning Creator. The integration test supplies the package through a fixture. The review should separate runtime adoption from the reusable proposal pattern.
- A question about the [repeat threshold](https://github.com/deepseek-ai/deepseek-harness/blob/741a7ae1a55f760398cf93ae3fd9dbd97cb07e90/packages/guard/repeat-tool-reminder/src/index.ts#L60) needs the guard defaults and counting logic. It does not require the extension subsystem.

These checks establish coverage in the instructions. Independent first-attempt discovery by a future agent remains unmeasured.

## Status and risks

Completed December 12. Static inspection establishes implementation boundaries. No evidence of better first attempts on local work. No new action in the [backlog](../../../TODO.md#knowledge-base). The prior runtime and hook decisions stand.

## Portable lesson

[Correction learning](../../../general/knowledge/agents/correction-learning.md).

## Task metrics: 2026-12-12-deepseek-harness

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-12-deepseek-harness",
  "created": "2026-12-12T02:12:14.101948+03:00",
  "first_result": "fail",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 1,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "First review coverage: omitted runtime self-modification despite the repository map. User supplied the lead. Follow-up traced creation and distinguished it from the local adaptation.",
  "updated": "2026-12-12T02:26:58.937641+03:00"
}
```

## Task metrics: kb-20261212-research-source-coverage

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "kb-20261212-research-source-coverage",
  "created": "2026-12-12T02:27:44.420965+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "instructions",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified skill and prompt order, links, broad discovery and focused guard cases by inspection. No new model run or causal effect claim.",
  "updated": "2026-12-12T02:29:07.548870+03:00"
}
```
